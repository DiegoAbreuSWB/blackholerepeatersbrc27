# Resultados do benchmark final — detecção e localização de QBHA seletivo

> **Gerado** de `docs/benchmark/04_results.template.md` por `scripts/benchmark/paper_numbers.py --render`. Todo número vem dos resultados versionados em `results/benchmark/final/`; não edite `04_results.md` à mão.

## Escopo e leitura

- **Campanha final:** 790 cenários, protocolo v1 congelado antes da geração (tag `bench-protocol-v1`).
- **Split de teste:** 12 episódios por variante e braço no ideal principal; 8 e 4 nos perfis NV; 8 por roteamento e variante no `r1r2`; 3 no OOD.
- **Calibração:** orçamento de 1 falso alarme por hora limpa, calibrado em `train` + `val` (aprendidos só em `val`).
- **Intervalos:** bootstrap por semente.
- **Tabelas completas:** `results/benchmark/final/report/` (T0–T11), mais as figuras e as predições do teste para auditoria (`predictions_test.parquet`).

### Calibração obtida no teste

- **Ideal principal** (9.2 h limpas): falsos alarmes por hora limpa dos detectores primários:

  | visão | FA/h |
  |---|---|
  | ctrl_full | 0.0 |
  | endpoint | 0.0 |
  | quantum (b = 0,2) | 0.0 |

  O orçamento foi respeitado.
- **Fora do orçamento:**
  - NV determinístico, visão quantum: 3.0/h;
  - NV p_swap 0,9, joint_full: 5.2/h (2 sementes de calibração);
  - `r1r2`, endpoint: 8.1/h;
  - detectores aprendidos da visão endpoint: até 5.3/h (calibrados só em `val`).

  Nessas células a detecção fica inflada por alarmes que caem no episódio por acaso. Ela é reportada, mas não interpretada.

## RQ1 — detectabilidade

**abort** (disponibilidade):

| visão | ideal, diagnóstico | ideal, q = 0,5 | ideal, baixa | NV det., diagnóstico | NV det., baixa |
|---|---|---|---|---|---|
| ctrl_full (relatos por nó) | 100% [100, 100] | 58% | 40% | 100% | 100% |
| endpoint (sem relatos) | 42% | — | 0% | 62% | — |
| quantum (b = 0,2) | 0% | — | — | — | — |

- Com swap determinístico, todo relato de falha é anômalo (H4).
- A visão quântica é estruturalmente cega ao abort.

**operation_success** (integridade):

| visão | ideal, diagnóstico | ideal, q = 0,5 | ideal, baixa | NV det., diagnóstico | NV det., baixa |
|---|---|---|---|---|---|
| ctrl_full | 0% | — | — | — | — |
| endpoint | 0% | — | — | — | — |
| quantum, b = 0,2 | 83% [50, 100] | 83% | 40% | 25% | 20% |
| quantum, b = 1,0 | 100% | 100% | 70% | — | — |

As visões clássicas não veem o operation_success no ideal (H1). No NV, a infidelidade dos pares honestos reduz o contraste.

**Fusão ingênua perde poder.** No ideal diagnóstico com b = 0,2:

| detector | operation_success |
|---|---|
| GLR quantum | 83% |
| GLR joint | 0% |
| GLR joint_full | 17% |
| árvore aprendida sobre atributos joint_full | 83% |

A árvore detecta também 92% do abort.

**Benignos vs. ataque (H2).**
- Os controles emparelhados disparam como o ataque: benign_avail 92% com ctrl_full; benign_integ 92% com quantum.
- A estatística de seletividade, 120 s após o alarme e entre os detectados, separa os dois:

  | perfil | ataques seletivos | benignos seletivos |
  |---|---|---|
  | ideal | 75% | 0% |
  | NV determinístico | 88% | 0% |

- Só com paridades a atribuição é fraca: 25% dos ataques, mesmo com b = 1.

**Controle só com metadados.**
- Nenhum episódio detectado: 0% (abort) e 0% (operation_success).
- Por janela, porém, ROC-AUC 0.67 e PR-AUC 0.27, com prevalência 0.172. O tempo relativo carrega informação do prior do episódio, então métricas por janela devem ser lidas contra esse controle.

## RQ2 — atraso e orçamento

Ideal diagnóstico; medianas censuradas desde a primeira ação, com não detectado = ∞:

| caso | mediana |
|---|---|
| abort, ctrl_full | 15 s |
| abort, endpoint | ∞ (menos da metade detectada) |
| operation_success, quantum, b = 0,2 | 17 s |
| operation_success, quantum, b = 1,0 | 5 s |

Curva de orçamento do operation_success (ideal diagnóstico):

| b | detecção |
|---|---|
| 0,05 | 58% |
| 0,2 | 83% |
| 1,0 | 100% |

## RQ3 — localização e ambiguidade

**Família principal** (top-1 ponta a ponta em t_alarme + 120 s, todos os episódios com ação no denominador):
- **abort com relatos:**

  | braço | top-1 |
  |---|---|
  | ideal, diagnóstico | 83% |
  | ideal, q = 0,5 | 50% |
  | ideal, baixa | 20% |
  | NV det., diagnóstico | 100% |

  A acusação de inocente foi 0%.
- **abort sem relatos:** 33%.
- **operation_success por paridades (b = 0,2):** 8%; o oráculo, com início verdadeiro, chega a 25%. Na maior parte o localizador se abstém: mais de 3 repetidores ficam dentro da margem de verossimilhança, porque as rotas da vítima compartilham os vizinhos dela.

**R1/R2.**
- **shortest:** as colunas (R1,S) e (R2,S) são idênticas em 100% (abort, endpoint) e 100% (operation_success, quantum) dos episódios. ΔGLR é exatamente 0 em todo instante (100% mesmo com b = 1): a igualdade é estrutural (H3).
  - Relatos por nó resolvem o abort em 94%.
  - Na operação, o localizador endpoint acerta 0%.
- **diverse** (30 % das rotas alternativas): o posto vira 2.
  - **abort por desfechos:** resolvido em 69%, com mediana de 29 s e 4 requisições separadoras (oráculo). Em operação: 50%.
  - **operation_success:** resolvido em 44% com b = 1, com mediana de 30 s, 6 requisições separadoras e 42 pares medidos. Com b = 0,2: 0%.
- **Preço da diversidade (pareado):**

  | grandeza por requisição | variação |
  |---|---|
  | saltos | +0.37 |
  | pares elementares | +0.41 |
  | sucesso | -3.3 pp |

## RQ4 — custo da evidência

Ideal diagnóstico, da primeira ação ao alarme; medianas entre detectados:

| caso | custo |
|---|---|
| abort com relatos | 34 requisições, 90 pares elementares, 187 tentativas BK, 0 pares medidos |
| abort sem relatos | 99 requisições |
| operation_success, b = 0,05 | 110 requisições, 3 pares consumidos |
| operation_success, b = 0,2 | 30 requisições, 5 pares consumidos |
| operation_success, b = 1,0 | 13 requisições, 11 pares consumidos |

**Custo estacionário da política** (ideal principal): com b = 0,2, 1112 dos 5566 pares entregues por hora são consumidos (280 com b = 0,05). Só pares de aplicação foram amostrados; não houve sondas extras.

## Robustez

- **OOD** (ER(12; 0,35), limiares da família principal, 3 episódios por célula):

  | caso | detecção | FA/h |
  |---|---|---|
  | abort, diagnóstico, ctrl_full | 100% | 1.5 |
  | operation_success, diagnóstico, quantum b = 0,2 | 100% | 0.0 |

- **Regime de operação:** taxas de rejeição de reserva em cenários limpos ideais. Elas diferem entre famílias e não se comparam taxas absolutas entre elas.

  | família ou braço | rejeição |
  |---|---|
  | principal, braço baixo | 13% |
  | principal, braço diagnóstico | 18% |
  | `r1r2` | 26% |

- **Modelo direto:**
  - exato no ideal;
  - NV: fator por salto com erro ≤ 4.3 % até 4 saltos;
  - κ do benign_integ: 0.414 observado vs. 0.414 previsto;
  - κ do operation_success: -0.005 vs. 0.

## Hipóteses pré-registradas

- **H1:** confirmada. operation_success é invisível às visões clássicas e detectável com G3; o atraso cai com o orçamento e com a exposição. No NV, a detecção é fraca.
- **H2:** confirmada com relatos por nó. Ataque e benigno disparam alarmes semelhantes; a seletividade os separa. Só com paridades, não.
- **H3:** confirmada. Igualdade estrutural com `shortest` e identificabilidade com `diverse`, ao custo medido acima. O operation_success exige medida total para ser resolvido dentro do episódio.
- **H4:** confirmada. Com p_swap = 1, o abort é detectado trivialmente pelos relatos. Com p_swap = 0,9 a calibração saiu do orçamento, e a comparação é inconclusiva.
- **H5:** confirmada no ideal. Na exposição baixa, a maior parte dos episódios não é detectada com b = 0,2.

## Limitações

- Topologias de 12 nós, um atacante e um alvo, 600 requisições por cenário, NV fenomenológico.
- Poucas sementes de teste por célula; os intervalos são largos.
- Calibração fraca nos perfis NV e no `r1r2`.
- Métricas por janela confundidas pelo prior temporal (ver o controle de metadados).
