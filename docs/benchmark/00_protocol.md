# Protocolo experimental — benchmark de detecção e localização de QBHA seletivo

**Versão 1, congelada antes da campanha final, 2026-11-17.** Branch `ids-benchmark`, tag `bench-protocol-v1`. A versão 0 (pré-piloto, commit `c31546c`) está no histórico do git. A §8 e o registro de desvios dizem o que o piloto mudou e com base em quê.

Regras de congelamento:
- Os dados da campanha final usam sementes novas (2000+ e 3000+); as do piloto (1000+) nunca são reutilizadas.
- Desenho, métodos primários, regras temporais e estimandos abaixo estão fixados.
- Qualquer mudança depois da abertura do split de teste final é marcada como **exploratória** no relatório, ou é avaliada numa campanha nova.

## 1. Perguntas

- **RQ1 — Detectabilidade.** Quais observações separam sabotagem de swapping (abort, operation_success) de operação normal e de falhas benignas de aparência semelhante?
- **RQ2 — Atraso e orçamento.** Sob o mesmo orçamento de falsos alarmes, em quanto tempo, após quantas requisições e com quantas medidas cada método produz evidência?
- **RQ3 — Localização.** Quando o repetidor é identificável, quando só se identifica um conjunto de suspeitos e qual observação ou rota adicional resolve a ambiguidade?
- **RQ4 — Custo da evidência.** Quantas requisições, tentativas de geração e pares de Bell são consumidos até detectar ou localizar? Qual a cobertura obtida com cada orçamento?

Detecção de anomalia, localização de componente e atribuição maliciosa são tarefas distintas e são avaliadas separadamente.

## 2. Modelo de ameaça e observadores

**Atacante.** Um repetidor com controle clássico total do próprio equipamento, sem ações físicas novas. Ele age só nos swaps de reservas cuja origem é o alvo (seletividade por origem), com intensidade q (probabilidade de agir numa oportunidade), num episódio [t_on, t_off) sorteado com prior estacionário e desconhecido do detector.
- **abort:** não executa a BSM e relata falha. Os pares são consumidos, a disponibilidade cai e não há amostra quântica.
- **operation_success:** mede Z⊗Z em vez da BSM e relata sucesso. O par entregue tem ⟨XX⟩ = ⟨YY⟩ = 0 e ZZ = ±1 aleatório, ou seja, λ = 0 nos três eixos de Pauli (verificado nos dados).

O atacante escolhe uma vítima cujo tráfego retransmite (`target_choice: relayed`), entre os nós que retransmitem alguma rota (`placement: relay`).

**Controles benignos** (mesmo nó e mesmo cronograma do atacante, sem seletividade):
- **benign_avail:** falha intermitente de swap com probabilidade p (mesmo ponto da pilha que o abort).
- **benign_integ:** canal despolarizante de dois qubits antes da BSM com probabilidade p. O mesmo efeito por par do operation_success.
- **Emparelhamento por incidência**, calculado do desenho e nunca do teste: p = q · (swaps planejados de primeira tentativa da origem visada no nó, durante o episódio) / (todos os swaps planejados no nó, durante o episódio). O número esperado de swaps afetados é o mesmo do ataque pareado; só a seletividade muda.

**Observadores e visões** (extremos confiáveis na campanha principal):

| visão | conteúdo | conhece |
|---|---|---|
| `ctrl_full` | G1: emissão, origem, destino, rota declarada, desfecho conhecido pela origem, **relatos de swap por nó** | topologia, rota, origem, relatos (falsificáveis pelo atacante) |
| `endpoint` | G1 sem os relatos por nó (sensibilidade "sem telemetria do equipamento") | topologia, rota, origem, desfecho |
| `quantum` | G3: paridade de um par entregue por amostra (base XX/YY/ZZ sorteada uma vez; par consumido) + rota | rota, origem, paridade |
| `joint` | `endpoint` + `quantum` | — |
| `joint_full` | `ctrl_full` + `quantum` | — |

Nenhuma visão contém G0, estados reais, sementes, parâmetros escondidos, início do ataque ou rotas futuras. Cada registro só é usado depois do seu `t_available_ps` (atraso de coleta de 10 ms, o mesmo para os resultados de paridade). Um par não entregue não gera paridade.

## 3. Verdade de referência (G0, nunca usada pelos detectores)

`g0_episode` guarda, por cenário:
- tipo (none/attack/benign), mecanismo, nó, alvo, braço de exposição;
- t_on e t_off;
- primeira oportunidade e primeira ação executada;
- contagens de oportunidades, ações, requisições afetadas, requisições expostas planejadas e requisições no episódio.

Episódios sem ação ficam no denominador operacional. A análise condicionada a pelo menos uma ação é reportada à parte.

## 4. Desenho da campanha final

| família | conteúdo | uso |
|---|---|---|
| principal | grade 3×4 e BA(12, 2); `placement: relay`; `target_choice: relayed`; menor número de saltos | RQ1, RQ2, RQ4, localização |
| ambiguidade | `r1r2` (`src/qra/framework/topologies.py`); atacante fixo em R1 ou R2; alvo S; `shortest` ou `diverse` (fração 0,3 de rotas alternativas de até +2 saltos, pela interface normal de reserva, rota executada verificada) | RQ3 |
| fora de distribuição | Erdős–Rényi ER(12; 0,35), só teste, limiares e modelos da família principal | robustez |

**Perfis**, todos com a mesma demanda (Poisson 2 req/s, 600 requisições, janela de reserva 1 s, sinalização causal):
- `ideal`, p_swap 0,8: falhas naturais;
- `nv_phenom_v2` determinístico, p_swap 1: controle;
- `nv_phenom_v2` com p_swap 0,9: sensibilidade fenomenológica.

**Braços de exposição.** A exposição do alvo é controlada pela fração de tráfego que ele emite e pelos destinos dele:
- `low`: fração 1/12 e destinos uniformes, q = 1. Exposição realista e baixa: mediana de 2,5 requisições expostas planejadas por episódio, com episódios sem exposição.
- `diag`: fração 1/3 e destinos cujas rotas atravessam o atacante (`target_dest: via_attacker`), q = 1. Mediana de 64 requisições expostas.
- `diagq05`: como `diag`, com q = 0,5. Varia a intensidade; só no perfil ideal.

Gêmeos de condição (mesma semente) compartilham tráfego, colocação e alvo (teste `test_condition_twins_share_traffic_and_placement`). Sementes iguais entre perfis dão o mesmo tráfego, então a comparação física é pareada.

**Orçamento de medida:** fração de pares entregues medidos ∈ {0; 0,05; 0,2; 1,0}, por replay com subamostragem sobre a mesma simulação. O custo é o número de pares consumidos.

**Sementes e splits.** Ciclo `train, val, test, test` pelo posto da semente (`split_cycle`). Gêmeos ficam no mesmo split; sementes iguais têm o mesmo split em todos os perfis.

| campanha (`configs/benchmark/final/`) | cenários | sementes | train/val/test |
|---|---|---|---|
| `main_ideal_{low,diag,diagq05}` | 3 × 120 | 2000–2011 | 3/3/6 |
| `main_nvdet_{low,diag}` | 2 × 80 | 2000–2007 | 2/2/4 |
| `main_nv09_{low,diag}` | 2 × 40 | 2000–2003 | 1/1/2 |
| `r1r2` (ideal) | 160 | 2000–2007 | 2/2/4 |
| `ood_er_{low,diag}` (ideal) | 2 × 15 | 3000–3002 | só teste |

Total: 790 cenários (3 × 120 + 2 × 80 + 2 × 40 + 160 + 2 × 15; correção aritmética em 2026-11-18 de um total digitado como 795, sem mudança de desenho). O `scripts/benchmark/dry_check.py` construiu todos sem simular: grafos conexos, exposição e splits conferidos (`results/benchmark/final/dry_check.csv`).

## 5. Métodos

Todo método produz uma série de escores s(t) em instantes de decisão a cada Δ = 5 s, sobre uma janela móvel W = 60 s, usando só registros com `t_available_ps ≤ t`. Alarme = cruzamento ascendente de um limiar τ.

1. **Baselines:**
   - constante;
   - z agregado de falha;
   - CUSUM e EWMA de falha por origem (endpoint) e por nó × origem (ctrl_full);
   - CUSUM de discordância de paridade por origem e z agregado de paridade (quantum);
   - anomalia de paridade por rota (`route_anom`; localização por interseção de rotas).
2. **QNT** (`src/qra/benchmark/`):
   - **Modelo direto:** ⟨σσ⟩ = s_σ Π_c λ_{c,σ} com s = (+1, −1, +1); o ataque ou falha num nó multiplica por κ os pares que o têm como nó interior. A disponibilidade segue p_falha = p0(h) + (1 − p0(h))·δ; os relatos por nó, r = r0 + (1 − r0)·δ.
   - **Inversão:** varredura GLR sobre (nó, origem), (nó, ∗) e (enlace, ∗).
   - **Referência causal:** itens anteriores à janela quando houver ≥ 30, senão todos os disponíveis; encolhimento à taxa agregada.
3. **Localização:**
   - **Conjunto de suspeitos:** hipóteses com GLR ≥ máximo − χ²₁(0,95).
   - **Abstenção:** máximo abaixo do limiar, só enlaces, mais de 3 nós ou empate.
   - **Ponto de avaliação:** no alarme (janela W) e acumulando a evidência em (t_alarme − W, t_alarme + h], h ∈ {60, 120} s. O limite superior "oráculo" acumula desde o início verdadeiro, usa a verdade e é reportado à parte.
4. **Atribuição maliciosa:** GLR da melhor hipótese seletiva (nó, origem) menos a não seletiva (nó, ∗) do nó apontado; seletivo se ≥ χ²₁(0,95).
5. **Aprendizado de máquina:**
   - **Modelos:** regressão logística, árvore, k-NN e Naive Bayes sobre atributos de janela de cada visão.
   - **Treino e seleção:** ajuste em `train`, hiperparâmetros por precisão média em `val`, limiar em `val`.
   - **Controle:** um controle só com metadados (família, perfil, fração-alvo, tempo relativo) mede vazamento.
6. **Identificabilidade R1/R2** (`scripts/benchmark/r1r2_identifiability.py`):
   - assinaturas de rota e posto de incidência das hipóteses (R1, S) e (R2, S), igual ao posto do Jacobiano no nulo;
   - itens separadores e ΔGLR na janela e acumulado;
   - resolução estável: ΔGLR ≥ χ²₁(0,95) com o candidato certo no topo, do instante até o fim do episódio;
   - custo da resolução e preço pareado da diversidade de rotas.

**Calibração.** O limiar τ é o menor que dá ≤ 1 falso alarme por hora de tempo limpo:
- detectores sem parâmetros ajustados: no tempo limpo de `train` + `val`;
- detectores aprendidos: só em `val`;
- grupos de calibração separados: família principal e `r1r2`, por perfil. O OOD usa os limiares da principal.

Reporta-se o falso alarme obtido no teste.

## 6. Métricas e regras

**Regras de alarme** (`src/qra/benchmark/evaluate.py`, testadas em `tests/test_bench_evaluate.py`):
- Alarmes são cruzamentos ascendentes sobre a série inteira. Um escore que continua acima do limiar ao entrar num segmento limpo não é alarme novo.
- **Detecção:** primeiro alarme em [t_first_action, t_off + 60 s). Alarmes seguintes no mesmo intervalo são repetições: nem detecção nem falso alarme.
- **Falso alarme:**
  - alarme em tempo limpo: cenários `none`, antes de t_on e a partir de t_off + 60 s;
  - alarme em [t_on, t_first_action);
  - alarme em qualquer ponto de um episódio sem ação.

  O tempo dessas partes entra no denominador da taxa.
- **Censura:** sem detecção, o atraso é censurado em t_off + 60 s. O episódio continua no denominador.

**Estimandos primários (pré-especificados):**
- **Método primário por visão:** o GLR da própria visão (`glr_endpoint`, `glr_ctrl`, `glr_quantum`, `glr_joint`, `glr_joint_full`). Baselines e ML são secundários. Escolher o melhor método no teste é proibido.
- **Detecção:** fração de episódios com ≥ 1 ação detectados (`det_action`) sob 1 FA/h limpo, por perfil, braço, condição e visão. Reporta-se também a fração sobre todos os episódios (`det_all`).
- **Orçamento primário das visões quânticas:** 0,2, com a curva completa {0,05; 0,2; 1,0}.
- **Atraso:** curva cumulativa de detecção por atraso desde a primeira ação, com censurados no denominador. Medianas censuradas: não detectado = +∞. A mediana entre detectados aparece só como descrição.
- **Localização:** top-1 ponta a ponta em t_alarme + 120 s (denominador: todos os episódios com ação). Também: top-3, cobertura, tamanho do conjunto, abstenção e acusação de inocente, no alarme e condicionais ao alarme.
- **Ataque vs. benigno:** taxa de alarme nos dois e fração atribuída como seletiva.
- **Custo até o alarme:** requisições, pares de aplicação consumidos por medida, pares elementares gerados e desperdiçados, e tentativas BK agregadas (não pulsos), desde t_on e desde a primeira ação. O custo estacionário da política de medida é medido em pares consumidos por hora.
- **Incerteza:** bootstrap percentil por semente (1 000 réplicas), com gêmeos reamostrados juntos.

## 7. Hipóteses pré-registradas

- **H1:** sem relatos por nó, operation_success não é detectável em visões clássicas, porque os desfechos não mudam. Com G3 é detectável, e o atraso cai com o orçamento e com a exposição.
- **H2:** sob visão agregada, os controles benignos emparelhados produzem alarmes como o ataque. A estatística seletiva separa ataque de controle.
- **H3:** no caso `r1r2` com `shortest`, (R1, S) e (R2, S) têm verossimilhanças idênticas em toda visão fim a fim (igualdade estrutural). Com `diverse`, a localização correta torna-se possível; o custo extra é medido.
- **H4:** com p_swap = 1, o relato de falha por nó identifica abort trivialmente. Isso é sinal físico legítimo, não vazamento. Com p_swap = 0,9 a vantagem diminui.
- **H5:** com exposição baixa (`low`), a maior parte dos episódios não é detectável em nenhuma visão sob 1 FA/h. Esse resultado negativo é parte da resposta, não um defeito do desenho.

## 8. Piloto: o que fixou

Piloto em `results/benchmark/pilot/`, com sementes 1000 (calibração) e 1001 (avaliação). Ele serviu para dimensionar; os números abaixo são do piloto, não da campanha final.

- **Exposição** (`bench_pilot_main2`, 120 cenários): com fração 1/12 e destinos uniformes, a mediana de requisições expostas planejadas foi 1 e houve episódios sem ação; com 1/3 uniforme, de 7 a 15.
  - Detecção na semente de avaliação, qualitativa (n = 2 por célula): abort a 1/3 foi detectado pelos métodos de falha em todos os perfis; a 1/12, só com NV determinístico. operation_success foi detectado só com medida total no ideal a 1/3, e nunca no NV.
  - **Decisão:** braço `diag` com destinos via atacante, para caracterizar o regime em que a detecção é possível, mantendo `low` como regime realista.
- **Calibração:** com uma semente de calibração (cerca de 1,25 h limpas por perfil), o falso alarme no teste variou de 0 a 16/h na família principal, e chegou a 46/h no `r1r2` NV. Limiares não se transferem entre configurações (colocação, alvo e tráfego).
  - **Decisão:** calibrar os detectores fixos em `train` + `val`, com grupo de calibração próprio para o `r1r2` e ciclo `train, val, test, test`.
  - No ideal são cerca de 7 h limpas de calibração; no NV determinístico, cerca de 3 h; no NV 0,9, cerca de 1,6 h. A calibração do NV 0,9 é declarada fraca.
- **R1/R2** (61 de 80 cenários; 19 perdidos numa falha de shard do monitor antigo e não regerados):
  - Com `shortest`, as visões endpoint, quantum e joint dão colunas idênticas e ΔGLR ≡ 0 em todo instante.
  - Os relatos por nó separam R1 de R2 sob abort, mas não sob operation_success.
  - Com `diverse`, o posto é 2. Sob operation_success com medida total no ideal, a evidência acumulada desde o início resolveu em cerca de 50 s, com cerca de 5 requisições separadoras e 63 pares medidos. Com 0,2 não resolveu dentro do episódio.
  - **Decisão:** localização acumulada após o alarme como ponto primário, em lugar da janela fixa.
- **Preço da diversidade de rotas** (pareado, piloto): +0,35 salto por requisição; sucesso −3,3 pp no ideal e −5,7 pp no NV 0,9.
- **Custo de geração** (mediana por cenário com ~12 processos concorrentes): ideal grade 187 s, BA 142 s; NV determinístico grade 543 s, BA 168 s; NV 0,9 grade 539 s, BA 282 s; `r1r2` ideal 86 s, NV 0,9 522 s.
  - **Decisão:** sementes do NV reduzidas (8 no determinístico, 4 no 0,9), intensidade variada só no ideal, `r1r2` final só no ideal (o piloto NV 0,9 fica como evidência complementar), OOD em ER(12) em vez da grade 4×6.
- **Janela e horizonte:** W = 60 s e 600 requisições mantidos da versão 0. Não foram ajustados pelo piloto: episódios de 22 a 182 s, mediana de cerca de 90 a 115 s; a localização acumulada compensa a janela curta.
- **Passo de séries:** vetorizado de cerca de 62 para cerca de 6 s por cenário, com resultados idênticos bit a bit.

## 9. Execução

```
python scripts/benchmark/dry_check.py configs/benchmark/final/*.yaml --out results/benchmark/final/dry_check.csv
python scripts/benchmark/run_final.py --workers 7     # gera e calcula séries; retomável (chave de conteúdo)
```

A ordem prioriza `ideal_low`, `ideal_diag`, `r1r2` e o OOD; depois vêm `ideal_diagq05` e os perfis NV.

Estimativa: cerca de 47 h-CPU a taxas do piloto, ou 5 a 7 h de relógio com 7 processos. Se o tempo acabar, o maior subconjunto completo é analisado e o restante é retomado pelo mesmo comando.

Análise:

```
python scripts/benchmark/bench_evaluate.py --series <dir::root ...> --ood <dir::root ...> --ml --out results/benchmark/final/eval
python scripts/benchmark/bench_report.py --eval results/benchmark/final/eval --series <dirs> --out results/benchmark/final/report
```

## Registro de desvios e mudanças

- **2026-11-17, piloto principal 1** (`bench_pilot_main`, tag `bench-pilot-2026-11-17`): com colocação aleatória e alvo uniforme, as 4 colocações sorteadas puseram o atacante em nós que nenhuma rota do alvo atravessa. A exposição foi 0 e nenhum ataque agiu. **Mudança:** `placement: relay` e `target_choice: relayed`; piloto refeito como `bench_pilot_main2`. Decidido só com a tabela G0.
- **2026-11-17, v0 → v1, antes da campanha final**, com base no piloto 2 (§8):
  - braços de exposição com `target_dest: via_attacker`;
  - ciclo de splits configurável `train, val, test, test`;
  - calibração dos detectores fixos em `train` + `val` e grupos de calibração;
  - localização acumulada após o alarme, mais o limite oráculo; a localização "no fim" com janela fixa num instante escolhido pela verdade foi retirada;
  - regra de cruzamento sobre a série inteira (a regra anterior contava como novo alarme um escore que permanecia alto após o episódio);
  - tempo pré-ação no denominador do falso alarme;
  - OOD em ER(12; 0,35) em vez da grade 4×6, por custo;
  - sementes do NV reduzidas; `r1r2` final só no perfil ideal.
- **Engenharia, sem efeito nos dados:** a chave de conteúdo da geração passou a cobrir só o código gerador (`src/` menos `src/qra/benchmark/`), para que mudanças de análise não invalidem campanhas. O código gerador não mudou durante os pilotos, exceto pela coluna `target_dest`, que é posterior a eles.
