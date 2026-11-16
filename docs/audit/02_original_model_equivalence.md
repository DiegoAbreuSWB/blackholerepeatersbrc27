# A2 — Equivalência semântica com o modelo e o código originais

Fontes:
- **Código original:** `external/Black-Hole-Quantum-Attack` @ `809522a`, lido e nunca executado.
- **Reimplementação:** `src/qra/experiments/level_a.py`, `replication.py`, `attacks/qbha.py`.
- **Revisão independente:** um agente sem acesso aos relatórios anteriores comparou os dois códigos linha a linha. Os resultados dele estão marcados [rev]. Os números que esse revisor obteve por execução usaram só `qra`; os scripts estão no scratchpad da sessão, `agent_a2/`.

Abreviações:
- Do lado original: **SF** = `BHA_functions/simulations_functions.py`, **NW** = `quantumnet/components/network.py`, **NL** = `quantumnet/components/layers/network_layer.py`.
- Do lado reimplementado: **LA** = `level_a.py`, **RP** = `replication.py`.

## 1. Vocabulário usado daqui em diante

| termo | significado | aplica-se a |
|---|---|---|
| **reprodução de comportamento** | mesmo mecanismo e mesmas tendências qualitativas (sinal, dependência de tamanho e densidade, exposição) | A_orig vs. código original |
| **reprodução de valores** | números dentro da incerteza estatística dos resultados originais | **impossível**: o repositório original não contém nenhum dado de resultado (§ 5) |
| **comparabilidade limitada** | modelos diferentes; só a direção e a ordem de grandeza são comparáveis | A_swap, B, B_crn e C vs. código original |

O termo "replicação exata" **não se aplica** a nenhum nível deste projeto e não deve ser usado.

## 2. Diferenças semânticas (A_orig vs. código original)

| aspecto | original | reimplementação | efeito | severidade |
|---|---|---|---|---|
| famílias, parâmetros e tamanhos | grade `grid_2d_graph`, ER `erdos_renyi_graph(n,p)`, BA `m=int(p·10)`; n = 12…96 (`range(12,108,12)`) | `RP:30-49`: as mesmas | nenhum. Os dois param em 96 nós, não 100 como diz o artigo | nenhuma |
| ER desconexo | sem tratamento; requisição sem caminho conta como falha (NL:88-90, 127-129; SF:354-356) | A_orig: −1, falha; A_swap: `NO_ROUTE` com success=0 | mesmo denominador | nenhuma |
| atacantes | `int(n·0.2)`, uniforme, sem repetição (SF:86-97) | `qbha.py:75-79` | nenhum | nenhuma |
| alvos | um por atacante, uniforme entre os honestos, com repetição (SF:100-107) | `qbha.py:91-94` | nenhum | nenhuma |
| requisições | 100 por execução; Alice uniforme entre honestos; Bob qualquer outro nó, **pode ser atacante** (SF:129-143) | `LA:142-155`: idem; a mesma lista é usada nos dois braços | nenhum | nenhuma |
| roteamento A_orig | `nx.shortest_path` sem arestas virtuais (NL:68-74) | `nx.shortest_path` (LA:93-100) | caminhos idênticos [rev, verificado em BA48 com 300 pares]; versões do networkx diferentes (3.4.2 vs 3.7), desempate não verificado | baixa |
| **probabilidade de swap** | `sp = (f1f2 + (1−f1)(1−f2)) · p(A)·p(n_k)·p(n_{k+1})`, com p = 0,8 por nó, 0,4 se atacante com alvo = Alice (NL:178-203) | idêntica (LA:67-70, 120-124) | nenhum | nenhuma |
| tentativas | 2 chamadas sobre a mesma lista de rota, **mutada no lugar** (`route.pop(1)`, NL:233; SF:312-316) | idêntica (LA:138, 171-175) | nenhum | nenhuma |
| estoque e reabastecimento de EPR | 10 EPR por aresta com F=1; reabastecimento a cada 10 requisições em **todas** as arestas, inclusive virtuais; heralding até q1·q2 ≥ 0,8 (SF:424, 463; PL:199-209) | idêntico (LA:54-56, 72-88) | nenhum | nenhuma |
| ordem do reabastecimento | ordem da *view* de arestas | arestas físicas antes das virtuais (LA:86) | só muda qual qubit de memória pareia com qual aresta | baixa |
| id de EPR virtual | tupla orientada (NL:214) | chave ordenada (LA:134) | remoção pode apagar EPR de orientação oposta (raro) | baixa |
| RNG | `random` global sem semente; um grafo, atacantes e requisições novos por execução | `SeedSequence` por cenário; Mersenne Twister nos eventos | reprodutível; mesma distribuição | nenhuma |
| pareamento | **não pareado**: baseline = 100 execuções, ataque = 100 **outras** execuções | pareado por cenário; os braços compartilham grafo, atacantes, requisições e semente de eventos | mesmo valor esperado de T_s, variância muito menor | escolha de desenho, declarada |
| modos cobertos | direcionado e não direcionado (`TOPO-nb` célula 11); varredura de intensidade em grade 12 (`DEF-nb`) | só o modo direcionado com p_mal = 0,4 | a Fig. 3 do artigo só mostra o modo direcionado | baixa |

## 3. Semântica de "0,8": expressões efetivamente implementadas

Rota A = n₀, n₁, …, n_h = B. O passo k usa a tripla (A, n_k, n_{k+1}), porque `route[0]` nunca é removido [rev, confirmado na leitura de NL:178-200]:

P_k = [f₁f₂ + (1 − f₁)(1 − f₂)] · p(A) · p(n_k) · p(n_{k+1})

| quantidade | código original e A_orig | A_swap (modelo "textual") |
|---|---|---|
| swap honesto, EPR novos (F=1) | 0,8³ = **0,512** | 0,8 |
| swap honesto, EPR reabastecidos (F ∈ [0,8;1]) | entre 0,348 e 0,512 | 0,8 |
| atacante em n₁ (alvo = Alice) | o passo vira 0,8·0,4·0,8 = 0,256; a cadeia é multiplicada por 0,5 | 0,8·(1−0,5) = 0,4, só no próprio swap |
| atacante interior n_k, k ≥ 2 | entra em **dois** passos: cadeia × 0,25 | idem, × 0,5 |
| atacante como **Bob** (alvo = Alice) | entra no último passo: × 0,5 | **sem efeito** |
| rota de 1 salto | sempre sucesso, nenhum EPR consumido, mesmo com Bob atacante | sempre sucesso |
| sucesso de requisição honesta de h saltos (rede nova) | 2 saltos 0,762; 3 saltos 0,390; 4 saltos 0,200 | 0,96 / 0,896 / 0,819, via 0,8^{h−1}·[1 + 0,2(h−1)] |

**Conferências:**
- **Por teste:** `tests/test_level_a.py:19-34` confere as formas fechadas de 2 saltos e de 1 salto. O mutante `level_a_pnet` (0,8 → 0,9) é morto por esses testes (`results/audit/mutation/summary.csv`).
- **Por Monte Carlo [rev]:** 3 saltos honesto 0,394 vs. 0,390 analítico; atacante em n₁ 0,227 vs. 0,229; atacante em n₂ 0,110 vs. 0,114; Bob atacante 0,448 vs. 0,4465.

**Consequência:**
- **A_orig reproduz o comportamento do código original.** A divergência é baixa: só desempates e ordem de reabastecimento.
- **A_swap é outro modelo**, com sucesso de base 28 p.p. maior (88,9 % vs. 60,6 %; contraste pareado +28,2 p.p. [27,95; 28,53] em `results/audit/stats/paired_level_contrasts.csv`). Ele tem orçamento de falhas em vez de duas tentativas sobre rota mutada, não tem estoque de EPR e Bob atacante não tem efeito.

**Rotulagem:** os relatórios chamam A_swap de "modelo textual" ou "0,8 por swap". O rótulo é aceitável desde que fique claro que **não reproduz o código** e tem comparabilidade limitada com ele.

## 4. Conversão A → A_swap → B: o que muda

| item | A_orig | A_swap | B / B_crn | C |
|---|---|---|---|---|
| probabilidade por operação | 0,512 (F=1) por swap, com fator de Alice repetido | 0,8 por swap | 0,8 por swap (moeda do SeQUeNCe, `protocols.py:112`) | **1,0** (`realistic.yaml`) |
| retry | 2 tentativas sobre rota mutada | orçamento de 2 falhas; repete o swap que falhou | orçamento de 2 falhas (`RequestController`) | idem |
| reposição | estoque compartilhado + reabastecimento a cada 10 requisições | nenhuma (sem estoque) | geração sob demanda por requisição; memórias liberadas no fim | idem, com perdas reais |
| elegibilidade (análise) | `eligible_flags`: atacante **interior** na rota `HopRouting`, alvo = origem (`RP:80-86`) | idem | idem; em tempo de execução, `QBHAPolicy.eligible` = iniciador ∈ alvos (`qbha.py:47-55`) | idem |

**Achado E1 (low; medium para a análise condicional do A_orig).** A flag `eligible` não corresponde à exposição real no A_orig, por dois motivos:
- ela usa a rota do `HopRouting` (BFS com vizinhos ordenados), enquanto o A_orig roteia com `nx.shortest_path`;
- ela ignora o atacante **destino**, que no código original também sabota.

Os dois revisores mediram isso de forma independente:
- 32 de 4000 requisições mal classificadas, 14 delas com Bob atacante;
- 14/9/9 de 1500 em grade, BA3 e ER0.3.

Isso contamina o efeito condicional do A_orig: 17,2 p.p. nas "elegíveis" e +0,12 p.p. nas "não elegíveis". O relatório atribui os +0,12 p.p. só ao acoplamento por estoque compartilhado (`replication_report.md:28`). Parte vem da classificação. Em B, B_crn e C a flag é **consistente** com a execução: zero swaps elegíveis em requisições com flag 0, nos 1920 cenários (`results/audit/attack/data_invariants.csv`).

**Achado E2 (low): o A_swap não usa números aleatórios comuns de forma exata.** O sorteio de sabotagem consome o mesmo RNG da física (`LA:203`). Depois do primeiro sorteio os braços se dessincronizam: 8 981 desfechos não elegíveis mudam em uma direção e 9 026 na outra (`results/audit/stats/pooled_own_design.csv`). O estimador continua não viesado (T_s não elegível −0,004 [−0,015; 0,007]), só mais ruidoso. A docstring de `replication.py:3-7` ("event stream is shared between arms") é falsa para A_swap, A_orig e B.

## 5. Dados originais e comparação de valores

O repositório original **não contém resultados**: `Simulations_Data/**` e `Graphics/**` têm só `.gitkeep`, e os quatro notebooks não têm saídas gravadas [rev, por parse do JSON]. O código original:
- não calcula intervalo de confiança;
- só calcula o desvio populacional dos braços com ataque, e esse cálculo está desligado nos gráficos.

A única referência numérica é a Fig. 3 do artigo, em baixa resolução, com um ponto não pareado por (série, n). Uma comparação justa seria estatística: os pontos digitalizados caem dentro das faixas do estimador não pareado? Uma comparação ponto a ponto não faz sentido. Essa digitalização **não foi feita** (NOT_VERIFIED).

## 6. Reprodução determinística de um subconjunto

| verificação | resultado | arquivo |
|---|---|---|
| A_orig: 28 cenários de controle + 200 aleatórios | 227/228 idênticos; o divergente é um dos 28 arquivos antigos de A1-P4 | `results/audit/repro/comparison_all.csv`, `results/audit/repro_level_a/comparison.csv` |
| A_swap: 228 cenários | 228/228 idênticos | idem |
| estimador não pareado (sementes 0–99 contra 100–199) | 26,8 % dos pontos negativos; 92,9 % dos ICs cobrem 0; faixa −1,20 a +1,75 p.p. Confere com o relatado (27 %, 93 %, −1,2 a +1,75) | `results/audit/stats/unpaired_original_estimator.csv` |

**Status do gate A2: PASS_WITH_LIMITATIONS.**
- A_orig reproduz o **comportamento** do código original.
- A_swap tem **comparabilidade limitada**.
- **Reprodução de valores:** NOT_VERIFIED, por falta de dados originais.
- A flag de elegibilidade do A_orig precisa ser recalculada com a mecânica real (E1).
