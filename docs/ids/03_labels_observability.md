# 03 — Tarefas de IDS, rótulos e observabilidade

## 1. Hierarquia de rótulos (sempre derivados de G0, nunca de features)

| rótulo | definição | granularidade | exemplo de discordância |
|---|---|---|---|
| `attacker_present` | existe ≥ 1 nó comprometido no cenário | cenário | — |
| `attack_active` | política habilitada (t_on ≤ t < t_off) em ≥ 1 nó | tempo | ativo sem nenhuma requisição elegível ⇒ nada acontece |
| `exposure` | requisição cuja rota tem atacante interior (ou extremo, conforme variante) e satisfaz a condição de alvo | requisição | — |
| `action_decided` | política decidiu agir (`decide` → variante) | swap | moeda natural falhou ⇒ decidido, não executado (auditoria M5) |
| `action_executed` | ação maliciosa efetivamente aplicada (`triggered`) | swap | — |
| `failure_induced` | desfecho da requisição difere do contrafactual sem ataque (só calculável com par pareado / CRN) | requisição | ação executada mas a requisição teria falhado naturalmente |
| `effect_observable` | a ação alterou algo visível na vista V até t (falha relatada, atraso, paridade errada medida) | requisição × vista | `operation_success` sem medida G3 ⇒ efeito invisível em G1 |

Regra: cada tarefa declara **qual** rótulo usa e em **qual vista**; relatórios de desempenho por tarefa trazem a prevalência desse rótulo no split.

## 2. Tarefas

| tarefa | unidade de amostra | instante de decisão | horizonte | rótulo | observabilidade necessária | viabilidade por variante |
|---|---|---|---|---|---|---|
| T1 detecção binária de presença em janela | janela (escopo rede) | fim da janela | W ∈ {10 ms, 100 ms, 1 s} | `attack_active` ∧ (≥ 1 `action_executed` na janela) — e variante "só ativo" para estudo | G1 | abort/drop: viável só se a janela contém requisições elegíveis (≈ 1 % do tráfego) — muitas janelas positivas são **indistinguíveis** de negativas; operation_success: inviável em G1 sem G3; delay: viável por latência |
| T2 detecção de ação executada | requisição (após `t_outcome_available`) | `t_outcome_available` | requisição | `action_executed` em algum swap da requisição | G1 (+G2) | abort/drop: viável com falha relatada pelo próprio nó (autorrelato!); operation_report_fail: idem; operation_success: requer G3 |
| T3 classificação multiclasse da variante | episódio de ataque (janela com `action_executed`) | fim da janela | W | variante ∈ {abort, operation_ok, operation_fail, drop, delay, flip, lie} | G1+G2+G3 | abort vs. operation_fail: **indistinguíveis** em G1 (ambos relatam falha); exigem G2/G3 |
| T4 localização do nó comprometido | (nó, janela) ou ranking por janela | fim da janela | W | `is_attacker` | G1 (rotas + falhas por nó) + G2 | viável quando o atacante é ponto de falha recorrente; ambíguo quando atacantes compartilham rotas; impossível se o atacante mente e não há testemunhas independentes |
| T5 identificação do alvo | (nó-origem, janela) | fim da janela | W | origem ∈ alvos de algum atacante | G1 (taxa por origem) | viável para alvos com tráfego suficiente; inviável para alvos raros |
| T6 detecção online / anomalia | fluxo contínuo | cada chegada de observação | sequencial | `attack_active` (avaliação) — treino **sem** rótulos | G1 | métricas: atraso de detecção, falso alarme por hora, ARL; início do ataque desconhecido e sorteado (corrige auditoria L1) |
| T7 falha natural vs. sabotagem | requisição com falha | `t_outcome_available` | requisição | `failure_induced` (contrafactual) e `action_executed` | G1+G2 (+G3) | intrinsecamente ruidosa: com p_swap natural 0,8, uma falha isolada é ambígua; viável em agregado por (nó, origem) |

## 3. Matriz de observabilidade (variante × vista)

| variante | sinal em G1 (controlador) | sinal em G2 (local) | sinal em G3 (medida) |
|---|---|---|---|
| abort | falha relatada pelo nó (se honesto no relato) ↑ por (nó, origem); desperdício ↑ | vizinhos: SWAP_RES de falha; pares consumidos | nenhum (não há par entregue) |
| operation_report_fail | idêntico a abort em G1 | idem | nenhum |
| operation_report_success | **nenhum** (sucesso relatado) | rótulo de fidelidade relatado normal | paridades erradas (F̂ ≈ 0,5) — exige orçamento |
| control_drop | TIMEOUT ↑ (sem mensagem) | memórias presas até expirar | nenhum |
| control_delay | latência ↑; possível expiração | mensagens tardias | queda de F por decoerência extra |
| control_flip | nenhum | nenhum | frame errado (paridade errada) |
| lie (telemetria falsa) | contadores inconsistentes com testemunhas | inconsistência local vs. vizinhos | — |

## 4. Regras anti-vazamento para rótulos e janelas

1. Rótulos ficam em tabela separada (`labels`), juntados só no momento do treino por (`scenario_id`, unidade, `t_decision_ps`).
2. Uma feature em `t_decision` só usa observações com `t_available_ps ≤ t_decision`. O desfecho de uma requisição só existe a partir de `t_outcome_available`.
3. O início do ataque é sorteado por cenário (incluindo cenários sem ataque e com vários episódios); nenhuma feature de posição absoluta (índice de requisição, tempo desde o início do cenário) é publicada sem normalização por episódio.
4. IDs de nós aleatorizados por cenário; nenhum nó é atacante em todos os cenários de treino.
5. Parâmetros do simulador (p_swap natural, T_coh, η) não entram como features; o operador pode conhecer valores **nominais** do perfil (tabela `hardware`), mas taxas honestas devem ser estimadas de dados (auditoria L4).
6. Teste obrigatório no `QualityValidator`: um classificador treinado só em metadados permitidos (família de topologia, n, carga, tempo relativo) deve ter desempenho ≈ prevalência.

## 5. Inviabilidades a declarar no data card

- Em G1, `operation_report_success` e `control_flip` não deixam sinal: tarefas T1–T3 para essas variantes só são viáveis com G3, e o desempenho depende do orçamento de medidas.
- Com exposição de ~1 % do tráfego, janelas curtas raramente contêm uma requisição elegível: limite superior de recall por janela = P(janela contém ≥ 1 requisição elegível com ação executada). O data card publica esse limite por janela/carga.
- Um atacante que mente na telemetria e não tem testemunhas honestas (vizinhos) é não identificável por construção em G1.
