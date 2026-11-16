# A6 — Auditoria estatística e de reprodutibilidade

Todas as tabelas abaixo foram **reconstruídas dos brutos** por `scripts/audit/recompute_stats.py`, que não importa nada de `analyze_replication.py`. Saídas em `results/audit/stats/`:
- `pooled_own_design.csv`
- `pooled_matched_C_subset.csv`
- `paired_level_contrasts.csv`
- `pooled_by_series.csv`
- `power_by_point.csv`
- `unpaired_original_estimator.csv`
- `claims_vs_recomputed.csv`
- `scenarios_<nível>.csv`

## 1. Unidade de replicação, estimandos e ICs

- **Unidade de replicação:** o **cenário** (série, n, semente), que fixa grafo, atacantes, alvos e 100 requisições. Os dois braços (baseline e ataque) são calculados no mesmo cenário, então T_s é uma diferença **pareada** por cenário. A inferência nunca é feita por requisição, o que evita pseudorreplicação: as requisições de um cenário compartilham grafo e atacantes.
- **Pontos percentuais:** T = 100 · sucessos / 100 requisições. T_s está em p.p., como no original.
- **Três métodos de IC 95 % para o T_s agregado:**
  - **t sobre cenários**, o usado no relatório;
  - **estratificado por ponto de desenho:** pontos como efeitos fixos, sementes como réplicas;
  - **bootstrap por cluster de semente:** cada índice de semente é compartilhado por todos os pontos de um nível.

| nível | cenários | sementes × pontos | T_s | IC t | IC estratificado | IC bootstrap (semente) | fração T_s = 0 |
|---|---|---|---|---|---|---|---|
| A_orig | 11 200 | 200 × 56 | 0,274 | [0,236; 0,313] | [0,236; 0,313] | [0,237; 0,313] | 74 % |
| A_swap | 11 200 | 200 × 56 | 0,263 | [0,247; 0,279] | [0,247; 0,278] | [0,247; 0,279] | 77 % |
| B | 1 680 | 30 × 56 | 0,214 | [0,024; 0,404] | [0,025; 0,404] | [0,040; 0,388] | 13 % |
| B_crn | 1 680 | 30 × 56 | 0,277 | [0,244; 0,309] | [0,246; 0,308] | [0,252; 0,301] | 81 % |
| C | 240 | 20 × 12 | 0,338 | [0,248; 0,427] | [0,250; 0,425] | [0,267; 0,404] | 76 % |

- **Os três métodos concordam.** O T_s agregado é robusto à escolha do IC.
- **Confronto com o relatado:** 45/45 quantidades da tabela principal (`replication_report.md:12-18`, `paper/main.tex:72-76`) conferem (`claims_vs_recomputed.csv`).

## 2. Efeito nas requisições elegíveis: eventos reais e incerteza

O relatório dá o estimador de razão **sem IC**. A auditoria acrescenta o IC por bootstrap de semente:

| nível | requisições elegíveis | cenários sem nenhuma elegível | ações disparadas (swaps / requisições) | sucessos perdidos (n10) / ganhos (n01) | efeito condicional (p.p.) e IC 95 % |
|---|---|---|---|---|---|
| A_orig | 9 985 (0,9 %) | 60 % | — | 1 967 / 248 | 17,2 [16,4; 18,1] (flag inexata, A2-E1) |
| A_swap | 9 985 (0,9 %) | 60 % | — | 3 352 / 365 | 29,9 [28,8; 30,9] |
| B | 1 540 (0,9 %) | 59 % | 887 / 692 | 592 / 115 | 31,0 [28,1; 33,8] |
| B_crn | 1 540 (0,9 %) | 59 % | 883 / 699 | 475 / 10 | 30,2 [28,1; 32,3] |
| C | 284 (1,2 %) | 52 % | 222 / 142 | **81 / 0** | 28,5 [23,8; 33,3] |

**Leitura:**
- **A exposição ao ataque é cerca de 1 % do tráfego.** O efeito agregado de cerca de 0,3 p.p. é a diluição de cerca de 30 p.p. por esse 1 %.
- **Em C, toda a evidência do efeito são 81 requisições que perderam o sucesso, em 240 cenários.** O efeito é significativo, mas o IC condicional tem cerca de ±5 p.p.
- **Nas não elegíveis**, B_crn e C têm **zero** desfechos discordantes entre os braços. O controle por números aleatórios comuns é exato. A_orig, A_swap e B não têm essa propriedade (§ 3).

## 3. Números aleatórios comuns (CRN): inventário e efeito

| RNG | onde | reinicializado por requisição? |
|---|---|---|
| geradores dos roteadores (`Node.generator`) | moeda do swap, `meas_samp`, inversões de leitura, `Memory.reset`, BK rápido e fotônico | sim em B_crn, C e `exp_*` com `reseed_modulo` (`sequence_net.py:239-247`); não em B, monitoramento e testes |
| geradores das estações BSM | detecção no BK fotônico | idem (fazem parte de `all_nodes`) |
| `QBHAPolicy.rng` | decisão de sabotagem | **não**; persiste entre requisições e só é consumido em swaps elegíveis com intensidade < 1 |
| `SeedSequence.spawn(4)` do cenário | topologia, atacantes e alvos, tráfego, `event_seed` | fixo por cenário, igual nos dois braços |
| A_orig | `random.Random(event_seed)` | os braços se dessincronizam quando o estado diverge |
| A_swap | `default_rng(event_seed)`, **compartilhado com a sabotagem** (`level_a.py:203`) | se dessincroniza no primeiro sorteio de sabotagem (A2-E2) |
| fallback do SeQUeNCe `default_rng()` sem semente | — | 0 chamadas observadas [rev] |
| numpy global e `random` global | — | não usados no caminho de execução [rev] |

**Verificações:**
- **Marginais corretas:** a semente por (cenário, índice da requisição mod K, nó) é distinta dentro de uma época. Cada requisição recebe um fluxo independente; as requisições i e i+K recebem o mesmo, por desenho, para parear.
- **Colisões possíveis:** a fórmula é linear, `base·1 000 003 + (rid mod K)·7919 + i·104 729 mod (2³¹−1)`. Há 11 colisões de semente-base entre células e nenhuma dentro de uma célula [rev]. Desprezível.
- **Sem vazamento de estado entre requisições:** as requisições são estritamente sequenciais (`sequence_net.py:416`, `t += max(slot, setup + janela + 1 µs)`). Nos dados não há sobreposição de janelas: 0 em 81 958 pares consecutivos de B e B_crn e em 47 666 de C. Memórias e regras são expiradas no fim; eventos de `_herald` velhos são inócuos [rev]. Confirmação empírica: zero discordâncias nas não elegíveis de B_crn e C, que seria impossível se houvesse vazamento.
- **Realismo:** com tráfego sequencial e memórias limpas a cada requisição, reinicializar os RNGs não altera nenhuma distribuição marginal. **Com tráfego concorrente, a técnica seria inválida:** o reseed no meio de uma requisição em andamento correlacionaria fluxos e perturbaria os tempos. Para o framework IDS, o pareamento precisa ser feito por subfluxos por (enlace, tentativa) ou abandonado em favor do pareamento por cenário (`docs/ids/04_scenario_matrix.md`).
- **B e B_crn respondem à mesma hipótese.** O contraste pareado B_crn − B no T_s é +0,062 [−0,125; 0,250], e no T_p +0,024 [−0,158; 0,207]. B tem DP por cenário de 3,97 contra 0,68, e 41 % de cenários negativos contra 0,2 %, porque 99 % dos cenários de B têm não elegíveis discordantes.

## 4. Comparabilidade entre níveis: o subconjunto de C

**Achado ST1 (high para a interpretação).** A tabela principal (`replication_report.md:14-18`, `paper/main.tex:72-76`) põe lado a lado médias de **desenhos diferentes**:
- C cobre 3 séries, n ≤ 48 e 20 sementes (240 cenários);
- os demais níveis cobrem 7 séries, n ≤ 96 e 30 ou 200 sementes.

A leitura "C 0,338 > B_crn 0,277" não é uma comparação válida. No **mesmo** subconjunto de cenários (mesmo grafo, atacantes e requisições):

| nível (240 cenários de C) | T_p | T_s | IC bootstrap | efeito condicional |
|---|---|---|---|---|
| A_orig | 64,8 | **0,675** | [0,362; 0,983] | 22,2 [16,0; 28,0] |
| A_swap | 91,7 | 0,304 | [0,150; 0,475] | 26,8 [20,3; 32,0] |
| B | 90,5 | 0,329 | [−0,012; 0,667] | 30,6 [24,6; 37,0] |
| B_crn | 90,2 | **0,350** | [0,275; 0,429] | 29,6 [25,2; 34,1] |
| C | 99,8 | **0,338** | [0,267; 0,404] | 28,5 [23,8; 33,3] |

Contrastes pareados (`paired_level_contrasts.csv`):

| contraste | ΔT_s | ΔT_p |
|---|---|---|
| C − B_crn | **−0,012 [−0,058; 0,033]** | +9,6 [8,4; 10,7] |
| B_crn − A_swap | +0,046 [−0,089; 0,181] | −1,5 [−2,0; −1,0] |
| A_swap − A_orig | **−0,371 [−0,734; −0,008]** | +26,9 [25,3; 28,6] |

**Conclusões corrigidas:**
1. **B_crn e C são estatisticamente indistinguíveis no T_s**, nos mesmos cenários. O enunciado "o efeito se mantém de B para C" está correto e mais forte do que o relatado. Não existe "C maior que B".
2. **O nível C muda duas coisas ao mesmo tempo em relação a B:**
   - **física:** perdas, decoerência e geração;
   - **parâmetros de protocolo:** probabilidade de swap 0,8 → 1,0 (`realistic.yaml`) e janela de 10 ms → 1 s.

   A diferença de +9,6 p.p. no T_p vem sobretudo da p_swap. Para atribuir qualquer diferença à física, falta um braço B com p_swap = 1, ou C com p_swap = 0,8. A recomendação está em `00_executive_verdict.md`.
3. **O código original (A_orig) tem T_s maior que os demais no subconjunto de C** (0,675) e menor no agregado (0,274). A magnitude do A_orig depende do desenho; "0,2–0,35 p.p. em todos os níveis" só vale para a média sobre o desenho completo.

## 5. Inferência por topologia: a tendência não é a mesma no código original

T_s por série (todas as n e sementes; `pooled_by_series.csv`):

| série | A_orig T_s / condicional | A_swap | B_crn | C |
|---|---|---|---|---|
| grade | **0,178 / 7,5** | **0,532** / 27,7 | **0,425** / 23,7 | **0,562** / 29,0 |
| BA m=1 | 0,242 / 11,3 | 0,460 / 28,8 | 0,538 / 30,4 | — |
| BA m=3 | 0,469 / 27,0 | 0,221 / 33,5 | 0,271 / 35,3 | 0,300 / 28,2 |
| BA m=5 | 0,314 / 31,4 | 0,168 / 32,5 | 0,167 / 34,8 | — |
| ER p=0,1 | 0,243 / 19,2 | 0,183 / 29,2 | 0,238 / 30,3 | — |
| ER p=0,3 | 0,316 / 28,8 | 0,158 / 31,3 | 0,192 / 38,7 | 0,150 / 27,3 |
| ER p=0,5 | 0,159 / 32,2 | 0,117 / 34,9 | 0,108 / 32,5 | — |

**Achado ST2 (medium).**
- A_swap, B_crn e C concordam na ordem das topologias: grade e BA m=1 são as mais afetadas, e o efeito cai com a densidade.
- **O A_orig inverte a ordem na grade e em BA m=1**, com dano condicional de só 7,5 e 11,3 p.p. Nas rotas longas e esparsas, o sucesso de base do código original já é baixo (0,512 por swap, com o fator de Alice repetido), e sobra pouco a perder.
- **Correção da alegação:** "a tendência com tamanho e densidade se mantém do original para o SeQUeNCe" vale para o **sinal** e para a queda com o tamanho, **não** para a ordem entre topologias.

## 6. Poder estatístico por ponto

| nível | pontos | pontos com IC ≠ 0 | efeito mínimo detectável a 80 % (mediana / máximo, p.p.) | elegíveis por ponto (mediana / mínimo) |
|---|---|---|---|---|
| A_orig | 56 | 22 | 0,40 / 0,67 | 136 / 23 |
| A_swap | 56 | 54 | 0,14 / 0,38 | 136 / 23 |
| B | 56 | 4 | 1,78 / 4,03 | 21 / 2 |
| B_crn | 56 | 31 | 0,28 / 1,05 | 21 / 2 |
| C | 12 | 6 | 0,44 / 0,80 | 20 / 6 |

- **O efeito por ponto (cerca de 0,1 a 0,6 p.p.) fica no limite do detectável em B_crn e C.** Conclusões ponto a ponto (por exemplo, "em ER p=0,5 n=96 não há efeito") não são sustentadas. As conclusões agregadas e por série são.
- **Alguns pontos têm só 2 requisições elegíveis em 30 sementes.** O efeito condicional por ponto é muito instável; reportar só o agregado e o por série.

## 7. Estimador não pareado do original (Fig. 3)

Recomputado dos brutos (A_orig, sementes 0–99 no baseline contra 100–199 no ataque):
- 26,8 % dos 56 pontos negativos;
- 92,9 % dos ICs cobrem zero;
- faixa de −1,20 a +1,75 p.p.

Confere com o relatado. A explicação "os sinais erráticos da Fig. 3 vêm do desenho não pareado" é **compatível** com os dados, mas não foi confrontada com os valores digitalizados da figura (A2 § 5). Ela é uma explicação suficiente, não uma demonstração.

## 8. Reprodução em ambiente limpo

- **Regeneração parcial:** ver `01_inventory_provenance.md` § 3. São cerca de 500 cenários distintos regenerados (76 de controle, os 28 suspeitos e 400 aleatórios), todos idênticos exceto os 28 arquivos antigos do A_orig.
- **Campanhas completas:** não foram reexecutadas, por custo (horas). Os hashes do inventário congelado (`results/audit/00_baseline_hashes.csv`) permitem detectar qualquer alteração futura.
- **Monitoramento e expansões:** NOT_VERIFIED quanto à proveniência, porque não têm manifesto e não foram regenerados.

**Status do gate A6: PASS_WITH_LIMITATIONS.**
- Os números relatados conferem exatamente e os ICs são robustos ao método.
- A comparação entre níveis precisa ser refeita **no subconjunto pareado** (ST1), e C mistura física com p_swap.
- A ordem das topologias não se mantém no A_orig (ST2), e o poder por ponto é baixo.
