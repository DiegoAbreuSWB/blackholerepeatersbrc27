# Fase 0 — Auditoria do artigo original

**Documento de referência:** `35282-2546-28381-1-10-20250523.pdf` — Smith, Abreu, Abelém, *"Ataques de Repetidores em Redes de Entrelaçamento Quântico"* (6 p.). Doravante **[C]** (curto).

**Fonte complementar encontrada no diretório:** `35137-157-28237-1-10-20250514.pdf` — Smith, Abreu, Pimentel, Abelém, *"Redes Quânticas Sob Ataque: Black Hole Repeaters"* (14 p.). Doravante **[L]** (longo). A Fig. 7 de [L] é idêntica à Fig. 3 de [C], e [L] traz parâmetros omitidos em [C] e o link do repositório de artefatos. O código desse repositório foi auditado em [`original_code_audit.md`](original_code_audit.md) (**[K]**).

Regra: todo valor abaixo cita a origem. "—" significa que a informação **não consta** nem no PDF nem no código.

## 1. Ameaças descritas

- **QHA (Quantum Hijacking Attack)** — [C] §2.1, Fig. 1: o repetidor sequestrado manipula o swapping, redireciona conexões e pode entrelaçar estados com qubits próprios. É ativo, altera estados e por isso é, segundo [C] §3, detectável por QST/QNT quando a amostragem dos pares de Bell é aleatória e criptograficamente segura (citando Satoh et al. 2018). **Não foi avaliado experimentalmente** em [C] nem em [L].
- **QBHA (Quantum Black Hole Attack / Black Hole Repeater)** — [C] §2.2, Fig. 2: o repetidor comprometido "introduz erros de operação, reduzindo a probabilidade de sucesso do entanglement swapping"; os EPRs já alocados na rota são consumidos e desperdiçados. [C] §4: os repetidores comprometidos "deliberadamente falham nas operações de entanglement swapping quando há requisições provindas de um alvo específico, sem alterar diretamente outras métricas". [L] §4.1-4.2 acrescenta: intensidade ajustável (redução de P_swap), modos sem alvo e com alvo, e uma variante de falsificação de métricas que [L] admite ser detectável por QST/QNT.
- **Afirmação central a testar** ([C] §3, §5): QST e QNT "continuam reportando valores normais", tornando o QBHA "praticamente invisível". Em [C] isso é **argumentado**, não medido: nenhum experimento de QST/QNT é executado (nem em [L], nem em [K]).

## 2. Tabela de parâmetros

| parâmetro | valor | unidade | origem | interpretação | confiança | lacuna |
|---|---|---|---|---|---|---|
| Topologia grade | 12 nós ([C]); 12…96 nós com formas 3×4…8×12 ([K]) | nós | [C] §4; [K] TOPO cell 5 | `grid_2d_graph(r,c)` | alta ([K]) | [C] fala em "grade com 12 nós" e a Fig. 3(a) vai até ~100 |
| Barabási–Albert | m ∈ {1,3,5} | arestas/novo nó | [C] Fig. 3(b); [K] | `barabasi_albert_graph(n,m)` | alta | — |
| Erdős–Rényi | p ∈ {0.1,0.3,0.5} | prob. de aresta | [C] Fig. 3(c); [K] | `erdos_renyi_graph(n,p)`; grafos desconexos não tratados ([K]) | alta | [C] não discute desconexão |
| Nº de nós | "até 100" ([C]); 12,24,…,96 ([K]) | nós | [C] §4; [K] | eixo x das figuras | alta ([K]) | [C] arredonda para 100 |
| Roteamento | Dijkstra por nº de saltos | — | [C] §4; [L] cita qDijkstra (Van Meter 2013) | BFS sem peso no código ([K] NL:74) | alta | desempate não documentado |
| % maliciosos | 20 % | fração de n | [C] §4; [L] §5.3 | `int(0.2·n)` (piso) ([K]) | alta | — |
| P_swap "inicial" | 0.8 | probabilidade | [C] §4; [L] §5.1 | **no código é fator por nó**, 3 fatores por swap ⇒ 0.512 por swap honesto ([K] NL:178-200) | alta ([K]) | [C]/[L] descrevem como probabilidade do swap |
| Intensidade do ataque | 0.4 (figuras de topologia) | redução de P_swap | [L] §5.3; ausente em [C] | atacante usa 0.4 no lugar de 0.8 no seu fator ([K]) | alta | [C] diz "deliberadamente falham", o que sugere p = 0 |
| Faixa de intensidade | 0.1–0.7 | — | [L] §5.1 (Figs. 4-5) | só para a grade 4×3 | alta | — |
| Alvo | um alvo por atacante, sorteado entre nós honestos; casado com a **origem** | — | [C] §4 ("requisições provindas de um alvo"); [K] NL:191 | — | alta | — |
| Métrica | T_s = T_p − T_a | **pontos percentuais** | [C] §4; [K] SF:356, TOPO cell 15 | médias independentes de 100 execuções | alta ([K]) | [C] não informa unidade (eixo vai a 1.5) |
| Execuções por ponto | 100 | execuções | [K] TOPO cell 5 | — | alta | ausente em [C]/[L] |
| Requisições por execução | 100 | req. | [K] | — | alta | ausente em [C]/[L] |
| Tentativas por requisição | 2 | — | [K] | 2ª tentativa recomeça do ponto de falha | alta | ausente em [C]/[L] |
| Geração de EPR | determinística por limiar q1·q2 ≥ 0.8, repetição ilimitada | — | [K] PL:184-217 | não há probabilidade de geração | alta | [C] diz "probabilidades de sucesso na geração" |
| Fidelidade inicial dos EPRs | 1.0 (10 por enlace); reabastecidos em [0.8,1] | — | [K] | — | alta | ausente em [C] |
| Fidelidade pós-swap | F1F2/(F1F2+(1−F1)(1−F2)) | — | [K] NL:213 | fórmula do tipo purificação: não diminui | alta | não é a fórmula de swapping de estados de Werner |
| Sementes | nenhuma | — | [K] | baseline e ataque **não pareados** | alta | — |
| Distâncias, perdas, memória, decoerência, tempos | — | — | não especificados em [C], [L] nem [K] (decoerência desligada) | modelo sem tempo físico | — | **lacuna total** |
| QST/QNT | não executados | — | [C] §3 | afirmação qualitativa | — | **lacuna total** |

## 3. Leitura das figuras (Fig. 3 de [C] = Fig. 7 de [L])

- Os valores de T_s são pequenos (até ~0.7 p.p. na grade, ~0.85 em BA, ~1.5 em ER) e oscilam em sinal, inclusive negativos (grade n ≈ 50 e n ≈ 85; BA em vários pontos; ER p = 0.1 em n = 12).
- [C] interpreta os negativos como "variações naturais da rede". Pelo código [K], a explicação suficiente é estatística: diferença de duas médias **independentes** (100 vs 100 execuções, grafos e pares diferentes) quando o efeito verdadeiro do ataque direcionado é pequeno. Um ataque que só afeta requisições originadas em ≈ 1 alvo por atacante, e só quando a rota atravessa o atacante, mexe em poucas requisições entre 100.
- Rotas de 1 salto são sempre bem-sucedidas e inatacáveis no código ([K] §4), o que dilui T_s em redes densas (ER p = 0.5, BA m = 5).

## 4. Limitações metodológicas identificadas

1. "0.8" tem semântica diferente no texto (probabilidade de swap) e no código (fator por nó, com 3 fatores por swap).
2. Sem sementes, sem pareamento e sem intervalos de confiança: T_s ≈ 0 não distingue "ataque sem efeito" de "ruído amostral".
3. Sem modelo físico: não há tempo, perda, decoerência, ocupação de memória nem sinalização clássica.
4. A fórmula de fidelidade pós-swap faz a fidelidade crescer, o que impede qualquer leitura de integridade do estado.
5. A métrica agregada (todas as requisições) dilui um ataque que por construção só atinge requisições do alvo (relação direta com H4).
6. A indetectabilidade por QST/QNT é argumentada, não medida.
7. O texto de [C] fala em "grade de 12 nós" e "até 100 nós"; a conclusão de [C] menciona só a "topologia em treliça".

## 5. Hipóteses formuladas para este trabalho

- **H1.** O QBHA seletivo reduz o sucesso fim a fim das requisições cujas rotas atravessam um atacante que tem como alvo a origem.
- **H2.** O impacto depende da posição do atacante, da topologia, do número de swaps e da capacidade de memória.
- **H3.** Perdas, decoerência e sinalização clássica alteram quantitativamente os resultados do modelo original.
- **H4.** Métricas agregadas ocultam degradações seletivas que ficam visíveis em métricas condicionadas ao alvo ou à rota.
- **H5.** A detectabilidade depende da variante de ameaça, da amostragem, da telemetria e do método de monitoramento; em particular, **QST de pares entregues não pode detectar indisponibilidade** (pares que não são entregues), mas detecta variantes que alteram o estado.
