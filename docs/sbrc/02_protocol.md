# Protocolo — detecção, localização e mitigação de QBHA em malha fechada (SBRC)

**Versão:** v1 (congelada antes da campanha final; tag `sbrc-protocol-v1`). Mudanças posteriores ficam no registro de desvios ao final. Arquitetura: `docs/sbrc/01_architecture.md`. Perfil físico: `docs/sbrc/03_nv_profile.md`. Inventário de reaproveitamento: `docs/sbrc/00_inventory.md`.

## 1. Perguntas

- **Q1 Detecção.** Quais observações detectam abort e operation_success, com e sem alvo, quando aumentam as falhas honestas de swap?
- **Q2 Localização.** Em que condições rotas e medidas distinguem os repetidores candidatos? Qual a contribuição da QNT (paridades) frente aos desfechos fim a fim e aos relatos dos repetidores?
- **Q3 Mitigação.** Em quanto tempo o controlador protege o tráfego por mudança efetiva de rota? Em quantos episódios antes do fim do ataque? Quanto do serviço é recuperado e quantas intervenções atingem nós inocentes?

## 2. Hipóteses pré-registradas

- **H1.** Abort com alvo é detectado sobretudo pelos relatos e desfechos; a detecção cai com a taxa de falha honesta. operation_success só é detectável por paridades e essa detecção quase não depende da falha honesta. Na mesma intensidade por swap elegível, o ataque sem alvo é mais detectável que o com alvo (mais ações); com ações esperadas equiparadas, o ataque sem alvo é observacionalmente equivalente à falha benigna emparelhada (limite de atribuição).
- **H2.** Com relatos, abort é localizado no nó certo; operation_success raramente é localizado com orçamento 0,2. No R1/R2 com rotas mínimas, desfechos e paridades não separam R1 de R2; o diagnóstico por rota separa abort em poucas requisições e operation_success só com muitas medidas.
- **H3.** Em alta exposição, a resposta protege a maioria dos episódios de abort antes do fim; o tempo até a proteção é dominado pela detecção (segundos), não pelas latências de controle (milissegundos). Em baixa exposição a maior parte dos episódios não é detectada, logo não é mitigada.
- **H4.** Intervenções em tráfego limpo ocorrem na taxa de falso alarme vezes a probabilidade de uma localização acionável; falhas benignas levam a intervenções não seletivas sobre o nó com defeito.
- **H5.** Depois da proteção, o atacante deixa de atingir o fluxo protegido e a taxa de sucesso volta perto da do gêmeo limpo; as rotas desviadas são mais longas e podem ter fidelidade menor.

## 3. Desenho

**Topologia principal: família BA(12, 2)** (uma instância por semente, como no benchmark), escolhida no piloto 1 (`results/sbrc/pilot/report/`): diversidade e carga comparáveis às da grade 3×4 (alternativa ao atacante em 97,5 % vs 100 % dos pares que o cruzam; esticamento médio do desvio 0,65 vs 0,71 salto; carga no atacante 0,158 vs 0,142 das rotas), custo ~5× menor (≈31 s vs ≈150 s por cenário com 7 processos), o que permite 20 sementes de teste e 5 h limpas por grupo de calibração. A grade fica como evidência do piloto. Casos sem alternativa: naturais na BA (pontos de articulação, 2,5 % dos pares) e controlado no R1/R2 com atacante em H.

**Caso controlado R1/R2** (`topologies.r1r2_graph`, 12 nós): origem S = 0 com 1/3 do tráfego para {3, 4, 5, 6}; atacante em R1 = 1, R2 = 2 ou H = 3 (H: sem alternativa viável para S → {4, 5, 6}).

**Perfil:** `nv_phenom_v2` com falha honesta de swap p_falha ∈ {0; 0,1; 0,2; 0,3} por tentativa (`swap_success_prob = 1 − p_falha`); 0 é o controle determinístico. O ideal legado não entra na campanha (sanidade nos testes).

**Tráfego:** Poisson 2 req/s, 600 requisições (≈ 300 s), janela de reserva 1 s, sinalização causal, até 4 memórias por nó.
- **Baixa exposição (regime principal):** alvo com 1/12 do tráfego e destinos uniformes.
- **Alta exposição (diagnóstico de observabilidade):** alvo com 1/3 do tráfego, destinos cujas rotas cruzam o atacante.

**Ataques** (`placement: relay`, `target_choice: relayed`; cronograma `onset_range` com início em 20–40 % e duração 40–60 % do horizonte; a política maliciosa fica ativa até o fim programado, com ou sem resposta):
- abort e operation_success, **com alvo** (só swaps de reservas da origem-alvo são elegíveis) e **sem alvo** (todos os swaps do atacante), ambos com intensidade 1 por swap elegível;
- **sem alvo com ações equiparadas:** intensidade q = (swaps planejados da origem-alvo no atacante durante o episódio) / (todos os swaps planejados no atacante no episódio) (`runner.matched_benign_prob`, calculada do desenho, nunca do teste);
- **controles:** limpo; benign_avail (falha intermitente de swap) e benign_integ (despolarizante de 2 qubits antes da BSM), no mesmo nó e cronograma, com a mesma probabilidade emparelhada q.
- A moeda de falha honesta é sorteada antes da decisão do atacante, que só age em swaps que teriam sucesso: ações efetivas = q × (1 − p_falha) × oportunidades. Falha de geração, expiração de memória (cutoff 50 ms) e degradação dos pares são mecanismos separados (gerador rápido, `NoiseModel`).

**Observação e controle:** visão `full` (desfechos + relatos + paridades) no controlador; orçamento de verificação b = 0,2; Δ = 1 s, W = 60 s; coleta 10 ms; comando 1 ms; instalação 1 ms; diagnóstico por rota ligado (exceto no braço R1/R2 "sem diagnóstico").

**Modos e pareamento:** cada cenário de ataque roda em `monitor` (sem resposta; replay pareado) e `respond` (resposta automática), com a mesma semente; no subconjunto de alta exposição também `oracle` (regra contra o atacante instalada no início, sem atraso; rotulado como oráculo). Controles limpos e benignos rodam em `monitor` e `respond` (intervenções indevidas).

### Campanhas (`configs/sbrc/final/`)

| campanha | conteúdo | sementes |
|---|---|---|
| `calib`, `calib_r1r2`, `calib_b05` | limpos em `monitor`: BA baixa e alta exposição × 4 níveis; R1/R2 com p_falha 0,1; alta exposição com b = 0,5 e p_falha 0,1 | 3000–3059 (BA), 3000–3029 (R1/R2) |
| `core` | BA baixa exposição × 4 níveis × {abort, op} × {com alvo, sem alvo, sem alvo equiparado} × {monitor, respond} + {limpo, benign_avail, benign_integ} × {monitor, respond} | 2000–2019 |
| `diag` | BA alta exposição × 4 níveis × {abort, op} com alvo × {monitor, respond, oracle} + {limpo, benign_avail, benign_integ} × {monitor, respond} | 2000–2019 |
| `r1r2` | R1/R2, p_falha 0,1 × atacante {R1, R2} × {abort, op} × {monitor, respond com diagnóstico, respond sem diagnóstico}; atacante H × {abort, op} × {monitor, respond}; limpo × {monitor, respond}; benign_avail e benign_integ em R1 × {monitor, respond} | 2000–2011 |
| `sens` | BA alta exposição, p_falha 0,1, com alvo: relatos suprimidos (abort; monitor e respond), canal com atraso exponencial de 50 ms em média e 5 % de perda (abort e op; respond), visão sem relatos `norep` (abort e op; respond), orçamento de verificação 0,5 (op; monitor e respond) | 2000–2019 |

Pilotos: sementes 1000–1003 e 1100–1111 (nunca reaparecem).

## 4. Detectores e visões

- **Re-baselining:** depois de cada regra (enviada ou, no modo monitor, só registrada), estatísticas e localizações usam só itens disponíveis após a regra, na janela e na referência; um fluxo não dá evidência até ter ≥ 30 itens de referência pós-regra antes da janela (acomodação). Uma nova regra só sai de um novo incidente (decisões dos pilotos 2b e 2c).

- **Fluxos:** `outcome` (desfechos fim a fim), `report` (relatos dos repetidores), `parity` (paridades de QNT). Estatística = máximo GLR sobre todas as hipóteses (nó, origem), (nó, ∗), (enlace) na janela W, referência causal (itens anteriores à janela se ≥ 30, senão todos os disponíveis).
- **Visões:** `e2e` (outcome), `rep` (report), `qnt` (parity), `norep` (outcome + parity), `full` (os três). Fusão = união com limiares por fluxo calibrados conjuntamente. Visões que não são a do controlador são avaliadas por **replay offline** das execuções `monitor` (o mesmo código de política sobre as mensagens recebidas; equivalência testada).
- **Baseline de paridade por rota:** z de discordância por rota na janela, máximo sobre rotas; detecta mudança local sem estimar componente; só detecção.
- **QNT:** modelo direto ⟨σσ⟩ = s_σ Π_c λ_c,σ por rota (s = +1, −1, +1), λ de referência por (saltos, base) estimado de pares saudáveis anteriores à janela; inversão por GLR com κ ∈ [0, 1] por hipótese; conjunto de suspeitos por χ²₁(0,95); abstenção registrada (sem evidência, abaixo do limiar, só enlaces, conjunto > 3, empate). A heterogeneidade entre rotas NV entra pela referência por número de saltos; o ajuste do modelo direto é verificado fora do detector com o estado simulado (`results/sbrc/<id>/analysis/forward_fit.csv`).

## 5. Calibração (antes de abrir o teste)

- Horas limpas: execuções `none` em `monitor` das sementes de calibração (3000+), por grupo = família × p_falha × exposição (R1/R2 à parte). Sementes de teste nunca entram.
- Regra (`scripts/sbrc/calibrate.py`): orçamento B = ⌊1 × H⌋ alarmes (subidas) em H horas limpas; limiar por fluxo τ_e(k) = menor limiar com ≤ k subidas do fluxo sozinho; k* = maior k cuja união tem ≤ B subidas. O mesmo arquivo de limiares serve a todas as visões.
- Reporta-se o falso alarme obtido no teste (execuções `none` das sementes de teste). Se exceder 1/h numa célula, a célula é marcada e comparações de poder nela são inconclusivas. **Limiares não são reajustados depois de olhar o teste.**

## 6. Métricas e regras

**Episódio** (por cenário de ataque ou benigno): t_on, primeira oportunidade, primeira ação, primeiro alerta causal, localização acionável, comando, instalação (na origem do fluxo protegido), confirmação (ACK), regra verificada, primeira requisição protegida, t_off.

- **Fluxo protegido F:** requisições cuja rota padrão tem o atacante (ou o nó com falha) como nó interior; só da origem-alvo no ataque com alvo.
- **Detecção:** primeiro alerta em [primeira ação, t_off + 60 s). Alertas antes da primeira ação são falsos alarmes. Denominador primário: episódios com ≥ 1 ação; também sobre todos os episódios.
- **Localização:** primeira localização acionável após a detecção; correta se o nó é o atacante. Reporta-se top-1 correto, acusação errada, abstenção (sem localização acionável), tamanho do conjunto de suspeitos e cobertura.
- **Mitigação efetiva:** emissão da primeira requisição de F que usa rota instalada pela regra contra o atacante e cujo caminho reservado não contém o atacante. **Tempo primário:** da primeira ação até a mitigação efetiva; não mitigado antes de t_off = censurado (+∞). Curva cumulativa com denominador = todos os episódios com ação. Medianas censuradas; medianas condicionadas só como descrição.
- **Desfechos de falha:** sem ação; sem detecção; suspeito errado; sem rota (requisições de F marcadas `no_alternative`); não mitigado antes do fim. Separados: requisições de F em trânsito na instalação, ações maliciosas ainda sobre F depois da proteção.
- **Serviço de F:** em [instalação, t_off) e em [t_on, t_off), resposta vs gêmeo `monitor` (mesma janela): requisições, entregues anunciadas, consumidas pela auditoria, disponíveis à aplicação, boas (disponíveis com F(Φ⁺) > 0,5, auditado no estado entregue; o controlador nunca usa a qualidade verdadeira), falhas, rejeitadas, F média, saltos médios. Desaparecimento do efeito (ações sobre F) separado da recuperação da qualidade.
- **Intervenções:** regras sobre nós inocentes por hora limpa (execuções limpas `respond`), em episódios benignos (sobre o nó com falha e sobre outros), e em ataques (sobre nó ≠ atacante); requisições desviadas e saltos extras.
- **Falso alarme por hora limpa** por visão e célula (execuções `none`); **alerta em falha benigna**: fração de episódios benignos com alerta e escopo atribuído.
- **Incerteza:** bootstrap percentil por semente (1 000 réplicas), gêmeos e diferenças pareadas reamostrados juntos; n por célula sempre ao lado. Janelas de um mesmo episódio nunca são tratadas como observações independentes.

## 7. Pilotos: o que fixaram

Pilotos com sementes 1000–1009 e 1100–1123 (`results/sbrc/pilot*/`); números do piloto servem só para dimensionar.

- **Piloto 1** (80 cenários, grade 3×4 vs BA(12, 2), 4 níveis, monitor): custo, exposição e topologia (§3). Em baixa exposição o abort com alvo teve mediana de 2,5 ações por episódio na BA e 8 na grade; operation_success quase nunca separou do tempo limpo por paridades. **Decisão:** BA(12, 2) como família principal; alta exposição como subconjunto diagnóstico.
- **Piloto 2a** (horas limpas, 12 sementes por grupo): escala dos limiares (desfechos ≈ 19–28, relatos ≈ 14–30, paridades ≈ 10–15 em 1 h limpa). **Decisão:** 60 sementes de calibração por grupo (5 h limpas), para que o orçamento de 1 FA/h admita mais de um alarme.
- **Piloto 2b** (malha fechada, alta exposição e R1/R2): abort detectado e mitigado em 4/4 episódios em alta exposição (mediana de 9 s da 1ª ação à 1ª requisição protegida; instalação ≈ 2 ms e ACK ≈ 1 ms após o comando); no R1/R2 os relatos separam R1 de R2 sob abort. Depois de uma regra correta, o desvio deslocou carga para outros repetidores e a comparação dos desfechos pós-regra com a referência pré-regra acusou nós inocentes (1/4 na BA; H no R1/R2, deixando a origem sem rota). **Decisão:** após cada regra, todas as estatísticas e localizações usam só evidência posterior à última regra (janela e referência; *re-baselining*); o diagnóstico por rota não reinicia a referência. operation_success não foi detectado por nenhuma visão com b = 0,2. **Decisão:** braço de sensibilidade com b = 0,5 (op com alvo, alta exposição, p_falha 0,1), com calibração própria (o limiar de paridades depende de b; grupo `…_b0.50`).
- **Piloto 2c** (sementes 1004–1009, `results/sbrc/pilot2c_loop/`): com o re-baselining, abort em alta exposição foi mitigado em 6/6 episódios (p_falha 0,1 e 0,3); operation_success em 2/6 com b = 0,2. Regras indevidas restantes vieram de falsos alarmes em tempo limpo (limiares de 1 h limpa), de novos incidentes logo após o re-baselining (estatística com referência curta) e de localizações por paridade com pouca evidência em baixa exposição. **Decisão:** acomodação após a regra (nenhuma estatística até 30 itens de referência pós-regra) e fim da relocalização dentro do incidente; as demais fontes de intervenção indevida são resultado medido, não ajustado.
- **Piloto 2d** (sementes 1004–1009, código congelado, `results/sbrc/pilot2d/`): alta exposição, abort com alvo mitigado em 6/6 (mediana de 8 s desde a 1ª ação); R1/R2 abort em 6/6 (19 s); baixa exposição em 2/6; operation_success (b = 0,2) em 2/6. Regras indevidas restantes: falsos alarmes em tempo limpo (um mesmo evento repetido nos braços pareados de uma semente), localizações por paridade com pouca evidência em baixa exposição e um alarme de paridade logo após a acomodação. **Nada mais foi ajustado:** essas intervenções são medidas na campanha final, com limiares de 5 h limpas.

**Composição final:** 570 cenários de calibração (480 BA + 30 R1/R2 + 60 BA com b = 0,5) e 2 836 de avaliação (núcleo 1 440, alta exposição 960, R1/R2 216, sensibilidades 220): 3 406 no total.

## 8. Execução e validação

Ordem: regressão da base (suíte completa + `legacy_regression`), testes de física e mensagens (`tests/test_control_plane.py`), cenário determinístico de integração (teste de malha fechada), pilotos, protocolo congelado, calibração, campanha final. Execução em blocos retomáveis:

```
python scripts/sbrc/run_final.py --workers 7          # calib -> thresholds (congelados) -> core -> diag -> r1r2 -> sens
python scripts/sbrc/run_campaign.py configs/sbrc/final/<c>.yaml --out results/sbrc/final/<c> --workers 7 [--thresholds results/sbrc/final/thresholds.json]
python scripts/sbrc/calibrate.py results/sbrc/final/calib --out results/sbrc/final/thresholds.json
python scripts/sbrc/run_campaign.py ... --only-pending-count     # completude
```

Prioridade: `calib` → `core` → `diag` → `r1r2` → `sens`. Em bloqueio técnico real, conclui-se o maior subconjunto comparável e registra-se o que faltou, por quê e o comando de retomada. O código-fonte não é editado durante a campanha (a chave de conteúdo inclui o hash do gerador).

## Registro de desvios e mudanças

(vazio na congelação)

- **D-final-0 (execução, 2026-11-19).** O passo de calibração ficou lento (laços Python O(candidatos × execuções)) e o
  notebook suspendeu durante ele; `calibrate.py` foi vetorizado (mesmo resultado, teste `rising_counts`) antes de abrir o
  teste. Durante a campanha o notebook hibernou por bateria crítica (10:58--14:18); os processos retomaram sem erro. Nenhum
  efeito sobre resultados (chaves de conteúdo e sementes inalteradas).
- **D-final-1 (braço adicional após abrir o teste, 2026-11-19).** No bloco R1/R2 congelado, a visão completa nunca enfrentou
  o empate R1/R2 no abort: o relato do próprio atacante aponta o nó (conjunto de suspeitos unitário em todos os episódios),
  e o diagnóstico por rota nunca foi acionado. Para exercitá-lo, `configs/sbrc/final/r1r2_tie.yaml` (120 cenários) remove
  os relatos da evidência pelos dois mecanismos já previstos no protocolo -- atacante que omite os relatos dos swaps
  sabotados (`report_policy: suppress`) e controlador sem relatos (`view: norep`) --, com e sem diagnóstico, nas mesmas
  sementes, limiares e código. Nenhum limiar ou regra da política mudou; o resultado é reportado como braço adicional.
- **D-final-2 (análise).** `analyze.py --reuse` reaproveita registros de análises anteriores com a mesma chave de conteúdo
  (mesmo cenário e mesmo código); a tabela de intervenções passou a separar `report_policy` (antes, os braços com relatos
  suprimidos entravam no grupo nominal de alta exposição).
- **D-audit-1 (auditoria da análise, 2026-11-20; `audit/sbrc_fc84c99/RELATORIO_AUDITORIA_SBRC.md`).** Nenhuma simulação
  nova, nenhum limiar ou regra da política alterados. Correções de análise na origem, regeneradas em
  `audit/sbrc_fc84c99/analysis_v2/` (a análise original fica preservada): (1) `sbrc_lib.closed_loop` passou a seguir a
  definição de mitigação efetiva deste protocolo (rota instalada pela regra contra o atacante): rotas de diagnóstico e
  desvios causados por regras contra outros nós não contam mais (4 de 403 episódios deixam de ser mitigados; 32 têm o
  tempo aumentado); (2) o gêmeo limpo do serviço R1/R2 usava o "atacante" sorteado na execução limpa (sempre R1); o
  fluxo protegido passou a ser recalculado com o atacante da execução com ataque; (3) o agregado de falsos alarmes de
  "baixa exposição" incluía o grupo R1/R2; (4) a coluna $n$ da tabela de serviço passou a ser o número de episódios que
  entram nas taxas. A versão do registro de malha fechada (`LOOP_VERSION = 2`) impede o reaproveitamento de registros
  antigos por `--reuse`.
