# GATE 5 — Reprodução de comportamento: o QBHA se mantém?

> **Revisado em 2026-11-17 após a auditoria independente** (`docs/audit/`). Mudanças: números do A-orig após substituir 28 arquivos defasados; efeito condicional do A-orig com a definição de exposição do próprio modelo (E1); tabela pareada no subconjunto de C; braços B-crn com p_swap = 1 e C-v2 (perfil `nv_phenom_v2`); limiar de entrega útil estrito F > 0,5 (M1); ressalvas sobre ordem das topologias, monitoramento e terminologia. As tabelas do artigo são geradas por `scripts/make_paper_tables.py`.

**Terminologia.** Não há dados do estudo original, portanto não há reprodução de *valores*. A-orig é uma **reprodução de comportamento** do código original; A-swap, B e C têm **comparabilidade limitada** (A-swap é outro modelo, com sucesso de base 28 p.p. maior). O perfil do nível C é **fenomenológico, inspirado em NV**, não um dispositivo demonstrado.

Dados: `results/processed/replication_{runs,paired,summary}.csv`; figuras: `results/figures/replication_*.png`.
Desenho e métricas: [`experimental_methodology.md`](experimental_methodology.md). Configuração (igual ao código original): ⌊0.2n⌋ atacantes, um alvo por atacante casado com a origem, 100 requisições por execução, orçamento de 2 falhas de swap, rotas de menor número de saltos. No modelo textual, intensidade 0.5 sobre P_swap = 0.8 (≙ fator 0.4 do original).

## 1. Resposta à pergunta decisiva

**Sinal:** positivo em todos os níveis. **Magnitude:** ~0.2–0.35 p.p. no agregado e ~30 p.p. nas requisições elegíveis. **Tendência:** decrescente com o tamanho e a densidade da rede. O sinal e a queda com o tamanho **se mantêm** do código original (A-orig) ao modelo textual (A-swap), ao SeQUeNCe ideal (B-crn) e ao SeQUeNCe com o perfil inspirado em NV (C, no subconjunto simulado). A **ordem entre topologias não se mantém**: no A-orig a grade e o BA m=1 são as séries menos afetadas (efeito condicional 9,8 e 12,5 p.p., contra 22–33 nas demais), enquanto em A-swap, B-crn e C as séries têm efeitos condicionais parecidos (24–39 p.p.). Por isso só o sinal e a tendência com o tamanho são afirmados. O que **não** se mantém são os valores específicos do código original (A-orig) e a aparente aleatoriedade de sinal da Fig. 3 do artigo. Esta última é explicada pelo desenho não pareado, não pela rede.

Agregado de todos os cenários (média pareada de T_s por cenário, IC 95 %):

| nível | cenários | T_p (%) | T_a (%) | **T_s (p.p.)** | DP por cenário | cenários com T_s<0 | T_s nas elegíveis (p.p., ponderado) | T_s nas não elegíveis (p.p.) |
|---|---|---|---|---|---|---|---|---|
| A-orig (código original) | 11200 | 60.64 | 60.37 | 0.275 [0.236, 0.313] | 2.08 | 9 % | 20.1 [19.4, 20.8]¹ | 0.006 [−0.030, 0.042]¹ |
| A-swap (0.8 por swap) | 11200 | 88.89 | 88.63 | 0.263 [0.247, 0.279] | 0.87 | 4 % | 29.9 | −0.004 [−0.015, 0.007] |
| B (SeQUeNCe ideal, fracamente pareado) | 1680 | 87.15 | 86.93 | 0.214 [0.024, 0.404] | 3.97 | **41 %** | 31.0 | −0.068 [−0.257, 0.121] |
| **B-crn** (SeQUeNCe ideal, NAC por requisição) | 1680 | 87.17 | 86.90 | **0.277 [0.244, 0.309]** | 0.68 | 0 % | 30.2 | 0 (exato) |
| **C** (SeQUeNCe físico NV, NAC; subconjunto) | 240 | 99.80 | 99.47 | **0.338 [0.248, 0.427]** | 0.71 | 0 % | 28.5 | 0 (exato) |

¹ A-orig com a exposição definida pela mecânica do próprio modelo (rota `nx.shortest_path`, destino atacante incluído, ≥ 2 saltos; 14 979 requisições expostas). A flag de roteamento usada nos outros níveis classifica errado 0,6 % das requisições do A-orig e dava 17,2 p.p. nas elegíveis e +0,12 p.p. nas não elegíveis; o segundo valor era só erro de classificação (`scripts/audit/recompute_A_orig_eligibility.py`).

**As linhas acima vêm de desenhos diferentes** (sementes, séries e tamanhos distintos) e **não** devem ser comparadas entre si (por exemplo, "C maior que B-crn"). A comparação entre níveis é feita no mesmo subconjunto de cenários.

**Subconjunto pareado** (os 240 cenários de C: grade, BA m=3, ER p=0,3; n = 12–48; sementes 0–19; mesmos grafos, atacantes, alvos e requisições em todos os níveis; `results/audit/stats/pooled_matched_C_subset.csv`):

| nível | T_p (%) | T_s (p.p.) | elegíveis (p.p.) | entregas úteis (F > 0,5) | F̄ entregue | U_s (p.p.) |
|---|---|---|---|---|---|---|
| A-orig | 64.76 | 0.675 [0.343, 1.007] | 22.2 | — | — | — |
| A-swap | 91.70 | 0.304 [0.170, 0.439] | 26.8 | — | — | — |
| B (fracamente pareado) | 90.50 | 0.329 [−0.162, 0.821] | 30.6 | — | — | — |
| B-crn (p_swap 0,8) | 90.24 | 0.350 [0.263, 0.437] | 29.6 | 100 % | 1.000 | 0.350 |
| **B-crn, p_swap = 1** | 99.80 | 0.312 [0.230, 0.395] | 26.4 | 100 % | 1.000 | 0.313 |
| C (perfil NV v1) | 99.80 | 0.338 [0.248, 0.427] | 28.5 | 61 % | 0.596 | 0.125 |
| **C-v2** (`nv_phenom_v2`) | 96.30 | 0.371 [0.277, 0.465] | 31.3 | 80 % | 0.660 | 0.158 |

Contrastes pareados (mesmos 240 cenários; `results/audit/stats/paired_level_contrasts.csv`):
- C − B-crn: T_s −0.012 [−0.058, 0.033]. B-crn (p_swap = 1) − B-crn: T_s −0.04 [−0.08, 0.005]; T_p +9.6 [8.4, 10.7].
- C e B-crn com p_swap = 1 têm o mesmo T_p (99.80 %). **Em sucesso, o nível C se comporta como a rede ideal sem falhas naturais de swap**: a diferença de T_p entre B e C vem de p_swap (0,8 → 1), não da física NV. A física muda a qualidade dos pares entregues.
- C-v2 − C: T_s +0.03 [−0.01, 0.08]; T_p −3.5 [−4.4, −2.6] (interface óptica única e cutoff de 50 ms causam timeouts).

Diferença pareada B − A-swap nos mesmos 1680 cenários: −0.05 p.p. [−0.24, 0.14]. Não há evidência de que a física ideal do SeQUeNCe mude o efeito do modelo textual.

Figuras: `replication_levels.png` (A-orig, A-swap, B-crn, C por série e tamanho), `replication_pairing_B_vs_Bcrn.png` (efeito do desenho), `replication_Ts_<nível>.png` (formato da Fig. 3 do artigo), `replication_conditional_<nível>.png` (H4).

## 2. Divergências e suas causas

1. **Desenho experimental, e não a física, produz sinais erráticos.** Com grafo, atacantes e requisições iguais, mas sequências aleatórias independentes entre os braços (B), 41 % dos cenários têm T_s < 0 e os ICs por ponto têm ±1–3 p.p. Com números aleatórios comuns por requisição (B-crn), são 0,2 % (3 de 1680) e ±0.1–0.4 p.p. O artigo subtraiu médias de execuções independentes (grafos, pares e moedas diferentes). Com um efeito verdadeiro de ~0.3 p.p. e ruído de ~4 p.p. por execução, a Fig. 3 é compatível com um efeito pequeno e positivo coberto por ruído. A reprodução do estimador não pareado no A-orig está na §4.
2. **Semântica do 0.8.** No código original o 0.8 entra três vezes por swap (0.512 por swap honesto). Somado ao esgotamento dos estoques de EPR, isso dá T_p ≈ 60.7 % (vs 88.9 % no A-swap), chegando a 17 % na grade de 96 nós. Com tão pouco sucesso de base, o ataque tem pouco a remover, e T_s cai a ≈ 0 nas grades grandes (figura `replication_levels.png`).
3. **Requisições não expostas no A-orig.** A versão anterior deste relatório atribuía +0.12 p.p. nas não elegíveis a um acoplamento por estoque compartilhado de EPR. Com a exposição definida pela mecânica do próprio modelo, o efeito nas não expostas é 0.006 p.p. [−0.030, 0.042], ou seja, nulo: os +0.12 p.p. eram erro de classificação (a flag ignorava o atacante como destino e usava outra rota). Não há acoplamento mensurável no A-orig com 100 requisições por execução. Em B-crn e C, com números aleatórios comuns, as não elegíveis são idênticas por construção; em A-swap e B, que não reutilizam a aleatoriedade por requisição, elas **não** são idênticas entre os braços, apenas não mudam em média.
4. **Esquema aninhado do SeQUeNCe.** Uma falha num swap de nível alto destrói pares produzidos por swaps de nível baixo, que precisam ser refeitos (com nova chance de falha). Por isso T_p no B fica 1.7 p.p. abaixo do A-swap (−4.6 na grade, −4.5 em BA m=1), embora T_s não mude.
5. **Física (C, C-v2): o sucesso deixa de ser a métrica relevante.** Com p_swap = 1, falhas naturais praticamente somem (T_p ≈ 99.8 %, igual ao B-crn com p_swap = 1). O ataque remove entregas sem alterar a fidelidade das que restam (F médio 0.596 nos dois braços em C). A qualidade depende do perfil:
   - **C (perfil v1, `configs/realistic.yaml`)**: ~61 % das entregas úteis (36 % na grade); na métrica útil, T_s = 0.125 p.p. [0.065, 0.185]. A auditoria mostrou que esse perfil decai a coerência 2× rápido demais (convenção e^{−2t/T} do SeQUeNCe), aplica *dephasing* só por relógio, não tem despolarização e trata cada memória como emissor independente (F2–F4). Seus números de **qualidade** ficam como históricos; os de **disponibilidade** (T_p, T_s) não dependem disso.
   - **C-v2 (`nv_phenom_v2`, canais de Rozpędek et al. 2019, App. B; `docs/physical_parameters_v2.md`)**: 80 % das entregas úteis, F̄ = 0.660; na métrica útil, U_s = 0.158 p.p. O cutoff de 50 ms foi escolhido para manter 2 saltos acima de F = 0,5; com 3 ou mais saltos nenhum cutoff mantém F > 0,5.
   - Nas duas versões, o dano a entregas **úteis** é menor que o dano a entregas (0.13–0.16 contra 0.34–0.37 p.p.): as requisições expostas atravessam ≥ 1 repetidor e tendem a ser longas, justamente as que a física já empurra para F ≤ 0,5.
   - "Útil" passou a ser F(Φ⁺) > 0,5 estritamente (com margem numérica de 1e-9; achado M1). Nenhum registro armazenado muda de classe.

## 3. Custos do ataque (requisições elegíveis, ≈ 1 % do tráfego)

Linhas de B-crn: desenho completo (1680 cenários, 1540 requisições elegíveis); demais linhas: subconjunto pareado de 240 cenários (284 elegíveis). No subconjunto, B-crn vai de 81,7 % para 52,1 % de sucesso e de 2,11 para 3,64 pares desperdiçados.

| nível | braço | sucesso | pares elementares gerados | pares desperdiçados | tentativas BK falhas | swaps | latência (sucessos) |
|---|---|---|---|---|---|---|---|
| B-crn | sem ataque | 76.6 % | 5.48 | 2.84 | 5.6 | 3.31 | 0.171 ms |
| B-crn | ataque | 46.4 % | 5.87 | **4.30** | 6.0 | 3.34 | 0.178 ms |
| C | sem ataque | 100 % | 4.70 | 1.09 | 3465 | 3.09 | 78.5 ms |
| C | ataque | 71.5 % | 6.10 | **3.56** | 4456 | 3.73 | 86.2 ms |
| B-crn, p_swap = 1 | sem ataque | 100 % | 4.15 | 0.54 | 4.2 | — | 0.150 ms |
| B-crn, p_swap = 1 | ataque | 73.6 % | 5.29 | **2.63** | 5.3 | — | 0.181 ms |
| C-v2 | sem ataque | 90.8 % | 12.12 | 9.15 | 8973 | — | 183.3 ms |
| C-v2 | ataque | 59.5 % | 12.15 | **10.31** | 9066 | — | 178.7 ms |

Requisições não elegíveis: valores idênticos entre os braços nos níveis com números aleatórios comuns (B-crn, B-crn com p_swap = 1, C, C-v2). No C-v2, a interface óptica única serializa a geração e o cutoff descarta pares: mesmo sem ataque, cada requisição exposta gera 12 pares e descarta 9. A latência dos sucessos sob ataque é menor porque os sucessos restantes são um subconjunto selecionado. O desperdício de recursos descrito no artigo existe e é mensurável (×1.5 no B-crn, ×3.3 no C), mas fica restrito ao tráfego do alvo.

## 4. Estimador não pareado do artigo (A-orig)

Mesmo modelo (A-orig), dois estimadores (`replication_unpaired_original_design.csv`, figura `replication_unpaired_vs_paired.png`):

- **Desenho do artigo:** média de 100 execuções sem ataque (sementes 0–99) menos a média de 100 **outras** execuções com ataque (sementes 100–199). Grafos, pares e moedas são independentes entre os braços.
  - Nos 56 pontos (7 séries × 8 tamanhos), **27 % das estimativas são negativas** e **93 % dos ICs de 95 % contêm zero**.
  - Os valores ficam entre −1.2 e +1.75 p.p., a mesma faixa e o mesmo padrão errático da Fig. 3 do artigo (grade −0.3…0.7; BA −0.4…0.85; ER −0.5…1.5).
- **Pareado:** mesmas 200 sementes, mesmo cenário nos dois braços.
  - T_s agregado = **0.274 p.p. [0.236, 0.313]** (11200 cenários), com 22 dos 56 pontos com IC excluindo zero.
  - O efeito existe, é pequeno e positivo. O desenho original não tem poder para resolvê-lo ponto a ponto.

Conclusão: os valores negativos e a oscilação da Fig. 3 são o comportamento esperado do estimador não pareado com 100 + 100 execuções. Não indicam "variações naturais da rede" nem ausência de efeito.

## 4a. Expansões (Fase 7; `scripts/run_expansions.py`, `results/processed/expansions_summary.csv`)

n = 48. A-swap: 7 séries × 200 sementes. B-crn: grade, BA m=3, ER p=0.3 × 20 sementes. Figuras: `expansion_frac.png`, `expansion_int.png`, `expansion_placement.png`.

**Fração de atacantes (A-swap, média das 7 séries):**

| atacantes | 0 % | 5 % | 10 % | 20 % | 30 % | 40 % |
|---|---|---|---|---|---|---|
| T_s agregado (p.p.) | 0 | 0.04 | 0.11 | 0.23 | 0.37 | 0.70 |
| requisições elegíveis | 0 | 0.1 % | 0.3 % | 0.8 % | 1.4 % | 2.2 % |
| T_s nas elegíveis (p.p.) | — | 23 | 33 | 32 | 29 | 32 |

B-crn reproduz a tendência (grade: 0 → 0.15 → 0.40 → 0.95 → 1.25 p.p. de 10 % a 40 %). O dano por requisição atingida é constante (~30 p.p.). O efeito agregado cresce porque cresce a **exposição** (fração do tráfego elegível).

**Intensidade (fração de swaps elegíveis sabotados):** T_s nas elegíveis 12 / 32 / 54 / 85 p.p. para 0.25 / 0.5 / 0.75 / 1.0 (A-swap); agregado 0.10 / 0.23 / 0.43 / 0.66 p.p. Mesmo padrão no B-crn (grade: 0.15 → 1.20 p.p.).

**Posicionamento:** atacantes nos nós de maior grau ou betweenness triplicam o T_s agregado (A-swap: 0.23 → 0.68 / 0.70 p.p.) ao triplicar a exposição (0.8 % → 2.3 % elegíveis). O dano por requisição atingida não muda (~29 p.p.). O efeito é forte em redes livres de escala (BA m=1: 0.30 → 1.92 / 2.16 p.p.) e nulo em grades (graus homogêneos). B-crn: BA m=3 0.45 → 0.90 / 0.95 p.p.

**Física (nível C, grade n=24, 10 sementes):**

| variação | T_p | T_s (p.p.) | T_s elegíveis | entregas úteis F≥0.5 (sem → com ataque) |
|---|---|---|---|---|
| base (L = 2 km, T = 0.1 s, F_g 0.98, F_m 0.95) | 100 % | 0.6 | 28 | 36.5 % → 36.5 % |
| F_g 0.95 / F_m 0.90 | 100 % | 0.6 | 28 | 32.9 % → 32.9 % |
| F_g 0.995 / F_m 0.99 | 100 % | 0.6 | 28 | 41.3 % → 41.3 % |
| T = cutoff = 1 s | 100 % | 0.6 | 28 | 72.8 % → 72.4 % |
| T = cutoff = 0.01 s | 71.1 % | 0.2 | 10 | 25.5 % → 25.4 % |
| L = 1 km | 100 % | 0.6 | 28 | 50.0 % → 49.8 % |
| L = 5 km | 89.9 % | 0.5 | 23 | 29.5 % → 29.5 % |
| L = 10 km | 47.2 % | 0.3 | 15 | 22.9 % → 22.8 % |
| 2 memórias por roteador | 100 % | 0.6 | 28 | 36.5 % → 36.5 % |

Leitura:
- **Ruído de porta/medida, tempo de coerência e número de memórias não alteram sucesso nem T_s** (com NAC, os desfechos são idênticos), apenas a qualidade. Isso confere com o modelo: com P_swap = 1, o sucesso depende só de geração e expiração.
- **Enlaces longos e cutoff curto criam falhas naturais** (timeouts, expiração). Então **T_s diminui**: o ataque atinge requisições que já falhariam. A física **mascara** o ataque.
- **O dano a entregas úteis é quase nulo** (≤ 0.4 p.p.). As requisições elegíveis atravessam ≥ 1 repetidor e tendem a ser longas, justamente as que a decoerência já empurra para F < 0.5. Sob física NV de curto prazo, o QBHA remove majoritariamente entregas que não seriam utilizáveis.

**Roteamento com evitação de nós suspeitos (A-swap, n=48; `scripts/run_routing_defense.py`):**
- Nós sinalizados apenas por telemetria observável (falhas relatadas por nó × origem; teste binomial com Bonferroni) e evitados na fase seguinte.
- Precisão 1.0 em todos os horizontes. Revocação < 0.2 % com 100 requisições de monitoramento, 0.4–3.7 % com 1000 e 3–12 % com 5000.
- Ganho de sucesso estatisticamente nulo (ICs incluem 0, às vezes negativo pelos desvios mais longos). Ver `results/processed/routing_defense_summary.csv`.

**Consumo/desperdício e escalabilidade:** §3 e §5.

## 4b. Monitoramento, QST e furtividade (Fase 8)

> **Ressalva da auditoria (L1–L4).** Esta avaliação conhece o instante de início do ataque (L1), ressorteia a tomografia sobre os mesmos pares (L2), usa horizontes desiguais para detecção e falso alarme (L3) e usa a taxa honesta verdadeira como referência (L4). Os números abaixo **não** devem ser citados como evidência quantitativa de detecção. A conclusão qualitativa (QST de pares entregues é cega a abort e drop) permanece. A avaliação que os substitui é a do framework de IDS (`docs/ids/`, campanha MVP, §7 abaixo).

Experimento (`scripts/run_monitoring.py`; dados `results/raw/monitoring/`, resumos `results/processed/monitoring_*.csv`):
- Nível B (SeQUeNCe ideal, P_swap = 0.8) em grade n=24, BA m=3 n=48 e ER p=0.3 n=48, 10 sementes por topologia e 5 variantes (30 execuções por variante).
- Cada execução tem 300 requisições limpas seguidas de 300 sob ataque (requisições novas, mesma rede e mesmos atacantes).
- **Detectores usam apenas observáveis:**
  - desfecho por requisição;
  - resultado de swap *relatado* por cada repetidor (logs do plano de controle);
  - amostras tomográficas de **um disparo** em base XX/YY/ZZ sorteada, consumindo 25 % dos pares entregues.
  - O estado verdadeiro nunca é usado como medida. As amostras são geradas a partir dos coeficientes de Bell do estado entregue, o que é exato para os correlatores usados na estimativa de F.
- Referência = 1ª metade do período limpo. Falso alarme = mesmo procedimento sequencial (janelas crescentes de 25 em 25) aplicado à 2ª metade limpa. Detecção = procedimento aplicado às 300 requisições sob ataque. α = 0.01 com Bonferroni nos detectores por origem/nó.

Efeito de cada variante (médias sobre as 30 execuções):

| variante | sucesso limpo → ataque | F entregue limpo → ataque | concorrência entregue |
|---|---|---|---|
| abort (int. 0.5) | 0.908 → 0.903 | 1.000 → 1.000 | 1.000 |
| abort (int. 1.0) | 0.908 → 0.900 | 1.000 → 1.000 | 1.000 |
| control-drop | 0.908 → 0.902 (+1 % timeouts) | 1.000 → 1.000 | 1.000 |
| control-flip | 0.908 → 0.911 | 1.000 → **0.989** | 1.000 (quadro errado) |
| operation (relata sucesso) | 0.908 → 0.911 | 1.000 → **0.992** | **0.989** |

Probabilidade de detecção em até 300 requisições sob ataque / probabilidade de falso alarme em 150 limpas:

| detector | abort 0.5 | abort 1.0 | drop | flip | operation | falso alarme |
|---|---|---|---|---|---|---|
| QST agregado (pares entregues) | 0 | 0 | 0 | 0 | 0 | 0 |
| QST por origem | 0 | 0 | 0 | **0.10** | 0.03 | 0 |
| sucesso agregado | 0 | 0.03 | 0.03 | 0 | 0 | 0 |
| sucesso por origem | 0 | 0 | 0 | 0 | 0 | 0 |
| falhas relatadas por nó | 0.07 | **0.20** | 0.03 | 0.03 | 0.03 | 0 |
| falhas relatadas por nó × origem | 0.07 | **0.27** | 0 | 0 | 0 | 0.03 |

Atribuição: quando os detectores por nó disparam sob abort, a precisão é 1.0 (só atacantes são apontados), mas a revocação média é de 0.4–2.4 % dos atacantes.

**Conclusões (H5):**
1. **QST de pares entregues é estruturalmente cega a abort e drop.** Essas variantes não entregam pares corrompidos, apenas deixam de entregar (F entregue = 1.000 nos dois períodos). Isso confirma, agora com medida, a afirmação qualitativa do artigo para o QBHA "puro".
2. **Variantes que corrompem o estado (flip, operation-success) são detectáveis em princípio:** um par corrompido revela uma paridade errada com probabilidade 2/3 quando medido. Como só ~1 % das entregas é corrompida (≈ 1 % do tráfego é elegível) e 25 % dos pares são amostrados, 300 requisições bastam apenas em 3–10 % das execuções, e só com QST **condicionada à origem**. A QST agregada nunca detectou nada.
3. **A telemetria do plano de controle condicionada (nó × origem) é a mais eficaz contra abort**, mas ainda fraca: 27 % de detecção em 300 requisições com intensidade 1 e 7 % com intensidade 0.5. Isso é coerente com o experimento de roteamento (§6.5): precisão 1.0, revocação < 13 % mesmo com 5000 requisições.
4. **Limite de visibilidade:** a detectabilidade é limitada pela quantidade de tráfego do alvo, não só pelo método. Com um alvo por atacante, poucos dados existem sobre o comportamento malicioso.
5. **QNT** no sentido de De Andrade *et al.* (estimar parâmetros de enlace por medidas multipartidas nos extremos) **não foi implementada**. Pela mesma razão do item 1, uma QNT de enlace não veria alteração de estado no abort; os detectores "por nó" aqui são uma tomografia de *disponibilidade* a partir de logs relatados, que um atacante também poderia falsificar (não modelado).

## 5. Custo computacional
- A-orig: 1–5 s por cenário (Python puro; densidade domina pelo reabastecimento).
- A-swap: < 0.1 s.
- B-crn: 9 s (n=12) a 29 s (n=96).
- C: 30 s (n=12), 73 s (24), 184 s (36), 428 s (48). Re-tentativas de pareamento do gerenciador de recursos durante dezenas de ms simulados dominam o custo. Isso limitou C a n ≤ 48 e a 3 séries.

## 6. Limitações desta reprodução
- **O poder por ponto é baixo**: o efeito mínimo detectável mediano por ponto é 0,28 p.p. (B-crn) e 0,44 (C), contra efeitos por ponto tipicamente entre 0,05 e 0,55 (percentis 10–90). As conclusões usam o agregado e as séries, não pontos isolados.
- C cobre grade, BA m=3 e ER p=0.3 com n ≤ 48 e 20 sementes. As tendências para n > 48 vêm de A e B.
- Requisições sequenciais (como no original): sem contenção por memória entre requisições.
- A geração BK no C é a versão rápida calibrada (validada no Gate 3), e o sucesso de swap continua sendo uma moeda do SeQUeNCe (P = 1 no C).
- A "elegibilidade" usa a rota de menor número de saltos dos níveis B/C. No A-orig as rotas vêm de `nx.shortest_path` e o atacante também age como 3º nó da tripla (inclusive como destino); por isso o efeito condicional do A-orig é calculado com a exposição do próprio modelo (§1, nota ¹).
- Os 28 arquivos `A_orig/er0.3_n96_s*`, gerados por uma versão anterior do código, foram substituídos (originais preservados em `results/audit/replaced_stale_A_orig/`); só o ponto er0.3 n=96 mudou.

## 7. Avaliação de detecção sem viés (framework de IDS, campanha MVP)

A avaliação de detecção da §4b foi substituída pela campanha MVP do framework de IDS (`docs/ids/08_mvp_results.md`):
- 240 cenários com tráfego concorrente, sinalização causal, um episódio de ataque com prior estacionário, uids permutados, visões G1/G2/G3 com atraso e perda, cada par medido uma vez e rótulos só na visão G0;
- validador com 847 verificações sem falha no braço ideal; vazamento por metadados no acaso; regeneração bit a bit.

Resultados:
- A **exposição** limita a detecção: mediana de 1–4 ações maliciosas por 1 000 requisições, e 19 % dos cenários atacados sem ação.
- **Braço ideal (falhas naturais de swap):** o CUSUM por nó × origem acha 58 % dos cenários de teste com ação, com 15 % de falso alarme por cenário.
- **Braço `nv_phenom_v2` (sem falhas naturais):**
  - todo relato de falha é abort, e uma regressão logística aponta janelas com precisão 1,0;
  - a revocação fica em 0,52, porque operation_success não deixa rastro na telemetria do controlador;
  - o validador marca esse proxy físico como falha de verificação, de propósito.
