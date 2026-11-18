# Resultados do benchmark final — detecção e localização de QBHA seletivo

> **Gerado** de `docs/benchmark/04_results.template.md` por `scripts/benchmark/paper_numbers.py --render`. Todo número vem dos resultados versionados em `results/benchmark/final/`; não edite `04_results.md` à mão.

## Escopo e leitura

- **Campanha final:** {{design/scenarios}} cenários, protocolo v1 congelado antes da geração (tag `bench-protocol-v1`).
- **Split de teste:** 12 episódios por variante e braço no ideal principal; 8 e 4 nos perfis NV; 8 por roteamento e variante no `r1r2`; 3 no OOD.
- **Calibração:** orçamento de 1 falso alarme por hora limpa, calibrado em `train` + `val` (aprendidos só em `val`).
- **Intervalos:** bootstrap por semente.
- **Tabelas completas:** `results/benchmark/final/report/` (T0–T11), mais as figuras e as predições do teste para auditoria (`predictions_test.parquet`).

### Calibração obtida no teste

- **Ideal principal** ({{cleanh/ideal}} h limpas): falsos alarmes por hora limpa dos detectores primários:

  | visão | FA/h |
  |---|---|
  | ctrl_full | {{fa/ideal/glr_ctrl/cl}} |
  | endpoint | {{fa/ideal/glr_endpoint/cl}} |
  | quantum (b = 0,2) | {{fa/ideal/glr_quantum/b20}} |

  O orçamento foi respeitado.
- **Fora do orçamento:**
  - NV determinístico, visão quantum: {{fa/nvdet/glr_quantum/b20}}/h;
  - NV p_swap 0,9, joint_full: {{fa/nv09/glr_joint_full/b20}}/h (2 sementes de calibração);
  - `r1r2`, endpoint: {{fa/r1r2/ideal/glr_endpoint/cl}}/h;
  - detectores aprendidos da visão endpoint: até {{fa/ideal/ml_lr_endpoint/cl}}/h (calibrados só em `val`).

  Nessas células a detecção fica inflada por alarmes que caem no episódio por acaso. Ela é reportada, mas não interpretada.

## RQ1 — detectabilidade

**abort** (disponibilidade):

| visão | ideal, diagnóstico | ideal, q = 0,5 | ideal, baixa | NV det., diagnóstico | NV det., baixa |
|---|---|---|---|---|---|
| ctrl_full (relatos por nó) | {{detci/abort/ideal/diag/glr_ctrl/cl}} | {{det/abort/ideal/diagq05/glr_ctrl/cl}} | {{det/abort/ideal/low/glr_ctrl/cl}} | {{det/abort/nvdet/diag/glr_ctrl/cl}} | {{det/abort/nvdet/low/glr_ctrl/cl}} |
| endpoint (sem relatos) | {{det/abort/ideal/diag/glr_endpoint/cl}} | — | {{det/abort/ideal/low/glr_endpoint/cl}} | {{det/abort/nvdet/diag/glr_endpoint/cl}} | — |
| quantum (b = 0,2) | {{det/abort/ideal/diag/glr_quantum/b20}} | — | — | — | — |

- Com swap determinístico, todo relato de falha é anômalo (H4).
- A visão quântica é estruturalmente cega ao abort.

**operation_success** (integridade):

| visão | ideal, diagnóstico | ideal, q = 0,5 | ideal, baixa | NV det., diagnóstico | NV det., baixa |
|---|---|---|---|---|---|
| ctrl_full | {{det/operation_success/ideal/diag/glr_ctrl/cl}} | — | — | — | — |
| endpoint | {{det/operation_success/ideal/diag/glr_endpoint/cl}} | — | — | — | — |
| quantum, b = 0,2 | {{detci/operation_success/ideal/diag/glr_quantum/b20}} | {{det/operation_success/ideal/diagq05/glr_quantum/b20}} | {{det/operation_success/ideal/low/glr_quantum/b20}} | {{det/operation_success/nvdet/diag/glr_quantum/b20}} | {{det/operation_success/nvdet/low/glr_quantum/b20}} |
| quantum, b = 1,0 | {{det/operation_success/ideal/diag/glr_quantum/b100}} | {{det/operation_success/ideal/diagq05/glr_quantum/b100}} | {{det/operation_success/ideal/low/glr_quantum/b100}} | — | — |

As visões clássicas não veem o operation_success no ideal (H1). No NV, a infidelidade dos pares honestos reduz o contraste.

**Fusão ingênua perde poder.** No ideal diagnóstico com b = 0,2:

| detector | operation_success |
|---|---|
| GLR quantum | {{det/operation_success/ideal/diag/glr_quantum/b20}} |
| GLR joint | {{det/operation_success/ideal/diag/glr_joint/b20}} |
| GLR joint_full | {{det/operation_success/ideal/diag/glr_joint_full/b20}} |
| árvore aprendida sobre atributos joint_full | {{det/operation_success/ideal/diag/ml_tree_joint_full/b20}} |

A árvore detecta também {{det/abort/ideal/diag/ml_tree_joint_full/b20}} do abort.

**Benignos vs. ataque (H2).**
- Os controles emparelhados disparam como o ataque: benign_avail {{det/benign_avail/ideal/diag/glr_ctrl/cl}} com ctrl_full; benign_integ {{det/benign_integ/ideal/diag/glr_quantum/b20}} com quantum.
- A estatística de seletividade, 120 s após o alarme e entre os detectados, separa os dois:

  | perfil | ataques seletivos | benignos seletivos |
  |---|---|---|
  | ideal | {{sel/attack/ideal/diag/glr_ctrl/cl}} | {{sel/benign/ideal/diag/glr_ctrl/cl}} |
  | NV determinístico | {{sel/attack/nvdet/diag/glr_ctrl/cl}} | {{sel/benign/nvdet/diag/glr_ctrl/cl}} |

- Só com paridades a atribuição é fraca: {{sel/attack/ideal/diag/glr_quantum/b100}} dos ataques, mesmo com b = 1.

**Controle só com metadados.**
- Nenhum episódio detectado: {{det/abort/ideal/diag/ml_lr_meta/cl}} (abort) e {{det/operation_success/ideal/diag/ml_lr_meta/cl}} (operation_success).
- Por janela, porém, ROC-AUC {{auc/ideal/all/ml_lr_meta/cl/roc}} e PR-AUC {{auc/ideal/all/ml_lr_meta/cl/pr}}, com prevalência {{auc/ideal/all/ml_lr_meta/cl/prev}}. O tempo relativo carrega informação do prior do episódio, então métricas por janela devem ser lidas contra esse controle.

## RQ2 — atraso e orçamento

Ideal diagnóstico; medianas censuradas desde a primeira ação, com não detectado = ∞:

| caso | mediana |
|---|---|
| abort, ctrl_full | {{delay/abort/ideal/diag/glr_ctrl/cl}} s |
| abort, endpoint | {{delay/abort/ideal/diag/glr_endpoint/cl}} (menos da metade detectada) |
| operation_success, quantum, b = 0,2 | {{delay/operation_success/ideal/diag/glr_quantum/b20}} s |
| operation_success, quantum, b = 1,0 | {{delay/operation_success/ideal/diag/glr_quantum/b100}} s |

Curva de orçamento do operation_success (ideal diagnóstico):

| b | detecção |
|---|---|
| 0,05 | {{det/operation_success/ideal/diag/glr_quantum/b5}} |
| 0,2 | {{det/operation_success/ideal/diag/glr_quantum/b20}} |
| 1,0 | {{det/operation_success/ideal/diag/glr_quantum/b100}} |

## RQ3 — localização e ambiguidade

**Família principal** (top-1 ponta a ponta em t_alarme + 120 s, todos os episódios com ação no denominador):
- **abort com relatos:**

  | braço | top-1 |
  |---|---|
  | ideal, diagnóstico | {{loc/acc120/abort/ideal/diag/glr_ctrl/cl}} |
  | ideal, q = 0,5 | {{loc/acc120/abort/ideal/diagq05/glr_ctrl/cl}} |
  | ideal, baixa | {{loc/acc120/abort/ideal/low/glr_ctrl/cl}} |
  | NV det., diagnóstico | {{loc/acc120/abort/nvdet/diag/glr_ctrl/cl}} |

  A acusação de inocente foi {{locinn/acc120/abort/ideal/diag/glr_ctrl/cl}}.
- **abort sem relatos:** {{loc/acc120/abort/ideal/diag/glr_endpoint/cl}}.
- **operation_success por paridades (b = 0,2):** {{loc/acc120/operation_success/ideal/diag/glr_quantum/b20}}; o oráculo, com início verdadeiro, chega a {{loc/oracle/operation_success/ideal/diag/glr_quantum/b20}}. Na maior parte o localizador se abstém: mais de 3 repetidores ficam dentro da margem de verossimilhança, porque as rotas da vítima compartilham os vizinhos dela.

**R1/R2.**
- **shortest:** as colunas (R1,S) e (R2,S) são idênticas em {{ident/ideal/shortest/abort/glr_endpoint/cl/identical}} (abort, endpoint) e {{ident/ideal/shortest/operation_success/glr_quantum/b20/identical}} (operation_success, quantum) dos episódios. ΔGLR é exatamente 0 em todo instante ({{ident/ideal/shortest/operation_success/glr_quantum/b100/exacttie}} mesmo com b = 1): a igualdade é estrutural (H3).
  - Relatos por nó resolvem o abort em {{ident/ideal/shortest/abort/glr_ctrl/cl/resolved}}.
  - Na operação, o localizador endpoint acerta {{r1r2/acc120/abort/ideal/shortest/glr_endpoint/cl/top1}}.
- **diverse** (30 % das rotas alternativas): o posto vira 2.
  - **abort por desfechos:** resolvido em {{ident/ideal/diverse/abort/glr_endpoint/cl/resolved}}, com mediana de {{ident/ideal/diverse/abort/glr_endpoint/cl/tres}} s e {{ident/ideal/diverse/abort/glr_endpoint/cl/sepreq}} requisições separadoras (oráculo). Em operação: {{r1r2/acc120/abort/ideal/diverse/glr_endpoint/cl/top1}}.
  - **operation_success:** resolvido em {{ident/ideal/diverse/operation_success/glr_quantum/b100/resolved}} com b = 1, com mediana de {{ident/ideal/diverse/operation_success/glr_quantum/b100/tres}} s, {{ident/ideal/diverse/operation_success/glr_quantum/b100/sepreq}} requisições separadoras e {{ident/ideal/diverse/operation_success/glr_quantum/b100/pairs}} pares medidos. Com b = 0,2: {{ident/ideal/diverse/operation_success/glr_quantum/b20/resolved}}.
- **Preço da diversidade (pareado):**

  | grandeza por requisição | variação |
  |---|---|
  | saltos | +{{divcost/ideal/hops}} |
  | pares elementares | +{{divcost/ideal/eg}} |
  | sucesso | {{divcost/ideal/success}} pp |

## RQ4 — custo da evidência

Ideal diagnóstico, da primeira ação ao alarme; medianas entre detectados:

| caso | custo |
|---|---|
| abort com relatos | {{cost/requests/abort/ideal/diag/glr_ctrl/cl}} requisições, {{cost/eg_pairs/abort/ideal/diag/glr_ctrl/cl}} pares elementares, {{cost/bk_attempts/abort/ideal/diag/glr_ctrl/cl}} tentativas BK, 0 pares medidos |
| abort sem relatos | {{cost/requests/abort/ideal/diag/glr_endpoint/cl}} requisições |
| operation_success, b = 0,05 | {{cost/requests/operation_success/ideal/diag/glr_quantum/b5}} requisições, {{cost/measured_pairs/operation_success/ideal/diag/glr_quantum/b5}} pares consumidos |
| operation_success, b = 0,2 | {{cost/requests/operation_success/ideal/diag/glr_quantum/b20}} requisições, {{cost/measured_pairs/operation_success/ideal/diag/glr_quantum/b20}} pares consumidos |
| operation_success, b = 1,0 | {{cost/requests/operation_success/ideal/diag/glr_quantum/b100}} requisições, {{cost/measured_pairs/operation_success/ideal/diag/glr_quantum/b100}} pares consumidos |

**Custo estacionário da política** (ideal principal): com b = 0,2, {{sampling/ideal/b20/perhour}} dos {{sampling/ideal/b20/delivered}} pares entregues por hora são consumidos ({{sampling/ideal/b5/perhour}} com b = 0,05). Só pares de aplicação foram amostrados; não houve sondas extras.

## Robustez

- **OOD** (ER(12; 0,35), limiares da família principal, 3 episódios por célula):

  | caso | detecção | FA/h |
  |---|---|---|
  | abort, diagnóstico, ctrl_full | {{det/ood/abort/ideal/diag/glr_ctrl/cl}} | {{fa/ood/ideal/glr_ctrl/cl}} |
  | operation_success, diagnóstico, quantum b = 0,2 | {{det/ood/operation_success/ideal/diag/glr_quantum/b20}} | {{fa/ood/ideal/glr_quantum/b20}} |

- **Regime de operação:** taxas de rejeição de reserva em cenários limpos ideais. Elas diferem entre famílias e não se comparam taxas absolutas entre elas.

  | família ou braço | rejeição |
  |---|---|
  | principal, braço baixo | {{sat/main/ideal/low/none/rejected}} |
  | principal, braço diagnóstico | {{sat/main/ideal/diag/none/rejected}} |
  | `r1r2` | {{sat/r1r2/ideal/mid/none/rejected}} |

- **Modelo direto:**
  - exato no ideal;
  - NV: fator por salto com erro ≤ {{fwd/nvdet/relerr_h4}} % até 4 saltos;
  - κ do benign_integ: {{fwd/ideal/benign_integ/kappa}} observado vs. {{fwd/ideal/benign_integ/kappapred}} previsto;
  - κ do operation_success: {{fwd/ideal/operation_success/kappa}} vs. 0.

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
