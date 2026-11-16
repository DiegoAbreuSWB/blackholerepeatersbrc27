# Auditoria do código original (Nível A) — `quantumgercom/Black-Hole-Quantum-Attack`

- Repositório citado pelo artigo longo (35137, nota de rodapé 1): <https://github.com/quantumgercom/Black-Hole-Quantum-Attack.git>
- Commit auditado: `809522ad7d7f3463b881eec3173f3756785d3d1c` (clonado em `../external/Black-Hole-Quantum-Attack`, somente leitura; **nenhum código do repositório foi executado**).
- Os notebooks **não possuem saídas armazenadas** (`"outputs": []`), portanto os números das figuras do artigo não podem ser conferidos contra dados brutos do repositório.
- Abreviações: SF = `BHA_functions/simulations_functions.py`; NL = `quantumnet/components/layers/network_layer.py`; PL = `.../physical_layer.py`; NET = `quantumnet/components/network.py`; TOPO = `Simulations/topology_simulations.ipynb` (linhas do JSON bruto); DEF = `Simulations/default_simulations.ipynb`.
- Verificação: as afirmações marcadas com ✔ foram conferidas diretamente no código por mim; as demais vêm de leitura sistemática por um agente auxiliar com referências de linha e foram consideradas consistentes com as partes conferidas.

## 1. Caminho de execução usado pelas figuras
`asyncSimulations_Linux` → `runSimulations_Linux` → `simulation()` (SF:378-495). Camadas de enlace (purificação), transporte, aplicação e `Controller` **não** são usadas nesse caminho.

## 2. Topologias
| item | valor no código | ref |
|---|---|---|
| Grade | `nx.grid_2d_graph(r, c)`; formas 12:(3,4), 24:(4,6), 36:(6,6), 48:(6,8), 60:(6,10), 72:(8,9), 84:(7,12), 96:(8,12) ✔ | NET:291, TOPO cell 5 |
| BA | `nx.barabasi_albert_graph(n, m)`, `m = int(p*10)` ∈ {1,3,5}, sem semente ✔ | NET:327, TOPO cell 11 |
| ER | `nx.erdos_renyi_graph(n, p)`, p ∈ {0.1,0.3,0.5}, sem semente; **sem tratamento de desconexão** | NET:321 |
| Nº de nós | `range(12, 108, 12)` = 12…**96** (não 100) ✔ | TOPO cell 5 |

## 3. Modelo de recursos
- 10 EPRs por enlace com fidelidade exatamente 1.0 no início (PL:100, NET:387-390).
- Reabastecimento: antes das requisições 11, 21, …, 91 (`request % 10 == 0`) ✔ (SF:463), +10 EPRs **bem-sucedidos** por aresta, inclusive arestas virtuais criadas por swaps (EdgeView "viva"). Geração determinística por limiar `q1·q2 ≥ 0.8` com repetição ilimitada; F ∈ [0.8, 1].
- Sem decoerência ativa (`timeslot_decoherence = False`, NET:27). Consumo FIFO.

## 4. Modelo de swapping (NL:113-240) ✔
Rota mutada in-place; Alice = `route[0]` fixa. O swap k ∈ {1,…,h−1} usa a tripla (A, v_k, v_{k+1}):

```
success_prob = F1*F2 + (1-F1)*(1-F2)                    # NL:178 ✔
success_prob *= p(A) * p(v_k) * p(v_{k+1})               # NL:181-200 ✔
falha se uniform(0,1) > success_prob                     # NL:203 ✔
F' = F1F2 / (F1F2 + (1-F1)(1-F2))                        # NL:213 ✔ (fórmula tipo purificação)
```

Consequências: com nós honestos (p = 0.8) e F = 1, **cada swap tem sucesso 0.8³ = 0.512**, não 0.8; o fator de Alice entra em todos os swaps; nós v_2…v_{h−1} entram duas vezes; rotas de **1 salto sempre têm sucesso** (nenhuma probabilidade aplicada, nenhum EPR consumido). Não há limiar de fidelidade.

## 5. Requisições ✔
- 100 requisições por execução; 2 tentativas por requisição; a segunda tentativa recomeça da posição de falha (rota mutada).
- Alice uniforme entre nós **não maliciosos**; Bob uniforme entre os demais (pode ser malicioso) ✔ (SF:115-147).
- Roteamento: `nx.shortest_path` sem peso = BFS por saltos sobre o grafo físico (arestas virtuais excluídas) (NL:74). Só o primeiro salto é verificado quanto a EPR disponível.
- Sucesso = `Entangled == 1`; desfechos: 1 sucesso, 0 falha de swap, −1 impossível (sem rota/EPR) ✔ (SF:344-352).

## 6. Ataque ✔
- `int(0.2·n)` atacantes uniformes (2, 4, 7, 9, 12, 14, 16, 19 para n = 12…96).
- Alvo: cada atacante sorteia **um** alvo entre nós não maliciosos; o alvo é comparado com **Alice (origem)** apenas (NL:191) ✔.
- O atacante usa `p_mal = BHA_PROB = 0.4` **no lugar** de 0.8 no seu fator do produto (não há subtração no código; "intensidade 0.4" = 0.8 − 0.4) ✔.
- Modo direcionado: requisições fora do alvo não são afetadas ✔.

## 7. Métrica ✔
- `Success Tax = 100·sucessos/requisições` (SF:356) — **porcentagem**.
- Ponto = média aritmética sobre `RUNS_PER_POINT = 100` execuções ✔ (TOPO cell 5).
- `Ts = média(baseline) − média(ataque)` em **pontos percentuais** (TOPO cell 15, `default_arithmetic_mean - arithmetic_mean`). Assim, valores como 1.5 na Fig. 3 do artigo curto são 1.5 p.p., não fração.
- Sem sementes; baseline e ataque são **conjuntos independentes e não pareados** (grafo, pares, coin flips diferentes).

## 8. Implicações para a reprodução
1. `0.8` no código é um fator **por nó** e não a probabilidade por swap; usar "0.8 por swap" seria outra semântica. O Nível A deste projeto implementa **as duas**: `A-orig` (fiel ao código) e `A-swap` (0.8 por operação de swap, semântica do texto).
2. O desenho não pareado explica por si só valores negativos de Ts com efeito verdadeiro pequeno.
3. Rotas de 1 salto inatacáveis e contadas no denominador diluem Ts.
4. "Até 100 nós" corresponde a 96 no código.
