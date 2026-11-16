# GATE 5 — Reprodução: o comportamento do QBHA se mantém?

Dados: `results/processed/replication_{runs,paired,summary}.csv`; figuras: `results/figures/replication_*.png`.
Desenho e métricas: [`experimental_methodology.md`](experimental_methodology.md). Configuração (igual ao código original): ⌊0.2n⌋ atacantes, um alvo por atacante casado com a origem, 100 requisições por execução, orçamento de 2 falhas de swap, rotas de menor número de saltos. No modelo textual, intensidade 0.5 sobre P_swap = 0.8 (≙ fator 0.4 do original).

## 1. Resposta à pergunta decisiva

**Sinal:** positivo em todos os níveis. **Magnitude:** ~0.2–0.35 p.p. no agregado e ~30 p.p. nas requisições elegíveis. **Tendência:** decrescente com o tamanho e a densidade da rede. Esses três aspectos **se mantêm** do modelo textual (A-swap) para o SeQUeNCe ideal (B-crn) e para o SeQUeNCe com parâmetros NV (C, no subconjunto simulado). O que **não** se mantém são os valores específicos do código original (A-orig) e a aparente aleatoriedade de sinal da Fig. 3 do artigo. Esta última é explicada pelo desenho não pareado, não pela rede.

Agregado de todos os cenários (média pareada de T_s por cenário, IC 95 %):

| nível | cenários | T_p (%) | T_a (%) | **T_s (p.p.)** | DP por cenário | cenários com T_s<0 | T_s nas elegíveis (p.p., ponderado) | T_s nas não elegíveis (p.p.) |
|---|---|---|---|---|---|---|---|---|
| A-orig (código original) | 11200 | 60.65 | 60.37 | 0.274 [0.236, 0.313] | 2.08 | 9 % | 17.2 | 0.123 [0.085, 0.160] |
| A-swap (0.8 por swap) | 11200 | 88.89 | 88.63 | 0.263 [0.247, 0.279] | 0.87 | 4 % | 29.9 | −0.004 [−0.015, 0.007] |
| B (SeQUeNCe ideal, fracamente pareado) | 1680 | 87.15 | 86.93 | 0.214 [0.025, 0.404] | 3.97 | **41 %** | 31.0 | −0.068 [−0.257, 0.121] |
| **B-crn** (SeQUeNCe ideal, NAC por requisição) | 1680 | 87.17 | 86.90 | **0.277 [0.244, 0.309]** | 0.68 | 0 % | 30.2 | 0 (exato) |
| **C** (SeQUeNCe físico NV, NAC; subconjunto) | 240 | 99.80 | 99.47 | **0.338 [0.248, 0.427]** | 0.71 | 0 % | 28.5 | 0 (exato) |

Diferença pareada B − A-swap nos mesmos 1680 cenários: −0.05 p.p. [−0.24, 0.14]. Não há evidência de que a física ideal do SeQUeNCe mude o efeito do modelo textual.

Figuras: `replication_levels.png` (A-orig, A-swap, B-crn, C por série e tamanho), `replication_pairing_B_vs_Bcrn.png` (efeito do desenho), `replication_Ts_<nível>.png` (formato da Fig. 3 do artigo), `replication_conditional_<nível>.png` (H4).

## 2. Divergências e suas causas

1. **Desenho experimental, e não a física, produz sinais erráticos.** Com grafo, atacantes e requisições iguais, mas sequências aleatórias independentes entre os braços (B), 41 % dos cenários têm T_s < 0 e os ICs por ponto têm ±1–3 p.p. Com números aleatórios comuns por requisição (B-crn), são 0 % e ±0.1–0.4 p.p. O artigo subtraiu médias de execuções independentes (grafos, pares e moedas diferentes). Com um efeito verdadeiro de ~0.3 p.p. e ruído de ~4 p.p. por execução, a Fig. 3 é compatível com um efeito pequeno e positivo coberto por ruído. A reprodução do estimador não pareado no A-orig está na §4.
2. **Semântica do 0.8.** No código original o 0.8 entra três vezes por swap (0.512 por swap honesto). Somado ao esgotamento dos estoques de EPR, isso dá T_p ≈ 60.7 % (vs 88.9 % no A-swap), chegando a 17 % na grade de 96 nós. Com tão pouco sucesso de base, o ataque tem pouco a remover, e T_s cai a ≈ 0 nas grades grandes (figura `replication_levels.png`).
3. **Acoplamento entre requisições no A-orig.** Swaps falhos consomem estoques compartilhados e afetam também requisições não elegíveis (+0.12 p.p.). No SeQUeNCe, com requisições sequenciais, esse efeito é zero. Ele reapareceria com tráfego concorrente (§6, limitações).
4. **Esquema aninhado do SeQUeNCe.** Uma falha num swap de nível alto destrói pares produzidos por swaps de nível baixo, que precisam ser refeitos (com nova chance de falha). Por isso T_p no B fica 1.7 p.p. abaixo do A-swap (−4.6 na grade, −4.5 em BA m=1), embora T_s não mude.
5. **Física NV (C): o sucesso deixa de ser a métrica relevante.** Com BSM determinística, falhas naturais praticamente somem (T_p ≈ 99.8 %), mas apenas ~60 % das entregas têm F(Φ⁺) ≥ 0.5 (36 % na grade; F médio 0.49–0.67 por série). O ataque remove entregas sem alterar a fidelidade das que restam (F médio 0.596 nos dois braços). Na métrica "útil" (entrega com F ≥ 0.5), T_s cai para 0.125 p.p. [0.065, 0.185].

## 3. Custos do ataque (requisições elegíveis, ≈ 1 % do tráfego)

| nível | braço | sucesso | pares elementares gerados | pares desperdiçados | tentativas BK falhas | swaps | latência (sucessos) |
|---|---|---|---|---|---|---|---|
| B-crn | sem ataque | 76.6 % | 5.48 | 2.84 | 5.6 | 3.31 | 0.171 ms |
| B-crn | ataque | 46.4 % | 5.87 | **4.30** | 6.0 | 3.34 | 0.178 ms |
| C | sem ataque | 100 % | 4.70 | 1.09 | 3465 | 3.09 | 78.5 ms |
| C | ataque | 71.5 % | 6.10 | **3.56** | 4456 | 3.73 | 86.2 ms |

Requisições não elegíveis: valores idênticos entre os braços (B-crn, C). O desperdício de recursos descrito no artigo existe e é mensurável (×1.5 no B-crn, ×3.3 no C), mas fica restrito ao tráfego do alvo.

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
- C cobre grade, BA m=3 e ER p=0.3 com n ≤ 48 e 20 sementes. As tendências para n > 48 vêm de A e B.
- Requisições sequenciais (como no original): sem contenção por memória entre requisições.
- A geração BK no C é a versão rápida calibrada (validada no Gate 3), e o sucesso de swap continua sendo uma moeda do SeQUeNCe (P = 1 no C).
- A "elegibilidade" usa a rota de menor número de saltos dos níveis B/C. No A-orig as rotas vêm de `nx.shortest_path` e o atacante também age como 3º nó da tripla (inclusive como destino), o que explica parte do T_s fora das elegíveis no A-orig.
