# 08 — Campanha MVP do framework de IDS: geração, validação e baselines

Data: 2026-11-17. Código: tag `campaign-mvp-2026-11-17` (commit `cd80870`). Configs: `configs/framework/mvp_ideal.yaml` e `configs/framework/mvp_nv.yaml`; desenho e decisões em `04_scenario_matrix.md` §7. Dados em `results/datasets/mvp_{ideal,nv}/` (fora do git, 189 MB + 394 MB, regeneráveis por chave). Relatórios versionados em `results/framework/mvp_{ideal,nv}/`.

## 1. O que foi gerado

| item | ideal (p_swap 0,8) | `nv_phenom_v2` |
|---|---|---|
| cenários | 120 (2 topologias × 3 condições × 20 sementes) | 120 |
| tráfego | Poisson, 1 000 requisições, 200 req/s, janela de reserva de 10 ms | 1 000 requisições, 2 req/s, janela de 1 s |
| sinalização | causal (desfecho conhecido pela origem após o atraso de fibra) | idem |
| ataque | 1 atacante de maior betweenness; alvo = uma origem; intensidade 1,0; um episódio com prior estacionário | idem |
| visões | G0 (verdade), G1 controlador, G2 nó, G3 medida; 8 níveis de observação (atraso 0/10 ms × perda 0/1 % × orçamento G3 0/5 %) | idem |
| custo medido | 93 s por cenário, 3,1 CPU·h | 270 s por cenário, 9,0 CPU·h |

Desfechos (% das requisições, média das 40 execuções por condição):

| perfil | condição | sucesso | FAIL_SWAP | TIMEOUT | REJECTED | ações maliciosas executadas por cenário (média / mediana) | cenários atacados sem nenhuma ação |
|---|---|---|---|---|---|---|---|
| ideal | none | 81,93 | 4,98 | — | 13,10 | 0 | — |
| ideal | abort | 81,45 | 5,46 | — | 13,10 | 6,1 / 2,5 | 8 de 40 |
| ideal | operation_success | 81,93 | 4,98 | — | 13,10 | 4,0 / 1,0 | 8 de 40 |
| nv_phenom_v2 | none | 86,38 | 0 | 0,52 | 13,10 | 0 | — |
| nv_phenom_v2 | abort | 86,02 | 0,41 | 0,47 | 13,10 | 8,3 / 4,0 | 7 de 40 |
| nv_phenom_v2 | operation_success | 86,38 | 0 | 0,52 | 13,10 | 4,5 / 2,5 | 7 de 40 |

Leitura:
- **A exposição é pequena**, como na replicação. Um atacante com um único alvo executa poucas ações em 1 000 requisições, e 19 % dos cenários atacados não executam nenhuma: o alvo não roteou pelo atacante enquanto o episódio estava ativo. O rótulo `attack_active` marca essas janelas como positivas mesmo sem ação. Por isso o rótulo principal para detecção é `active_and_executed`.
- **REJECTED = 13,1 % em todas as células** vem de conflitos de reserva no tráfego concorrente. Não depende do ataque.
- **operation_success não altera desfechos.** O par é entregue em estado errado e relatado como sucesso, de modo que só G3 (medida de pares) pode vê-lo.

## 2. Validação (`scripts/framework_validate.py`)

| verificação | ideal | nv_phenom_v2 |
|---|---|---|
| total | 847 verificações, **0 falhas** | 846 verificações, **21 falhas** (todas `no_ground_truth_values_in_views`, explicadas abaixo) |
| causalidade temporal; nenhuma coluna `g0_` fora de G0; ações só dentro do episódio; um par medido uma vez | passa (120/120) | passa (120/120) |
| uids permutados por cenário; atacante não constante; grupos de split inteiros | passa | passa |
| vazamento por metadados (tempo relativo, topologia, n, carga) | AUC 0,402, dentro da faixa [0,4; 0,6] ⇒ passa sem teste de permutação | AUC 0,398, logo abaixo da faixa; o teste de permutação parou após 1 sorteio com aprovação já garantida (p = 1) ⇒ passa |
| reprodutibilidade por chave (regeneração independente) | 3/3 bit a bit | 2/2 bit a bit |

**As 21 falhas do NV não são vazamento do pipeline.** O validador acusou que, em 21 cenários, a feature `n_reporting_nodes` (número de nós que relataram falha do próprio swap na janela) é igual ao rótulo `active_and_executed`. A causa é física:
- no perfil `nv_phenom_v2`, p_swap = 1 e a BSM é determinística, então **não existem falhas naturais de swap**;
- todo relato de falha vem de um atacante executando abort.

A verificação está correta ao marcar a feature como um proxy perfeito do rótulo, e o resultado fica registrado como FAIL, não silenciado. Isso é uma propriedade do modelo, não um defeito do dataset. Ela tem duas consequências:
1. sob física sem falhas naturais, abort é trivialmente detectável pela telemetria do plano de controle, a menos que o atacante minta;
2. qualquer afirmação de detectabilidade de abort no NV depende da hipótese "swap determinístico". O braço ideal, com falhas naturais de 20 % por swap, é o caso em que o ataque se esconde no ruído.

## 3. Baselines (`scripts/framework_baselines.py`)

Treino em 72 cenários (12 sementes), limiar na validação (24), teste em 24, com split por semente (grupos de cenários pareados nunca cruzam splits). As features vêm só da visão G1 (controlador): desfechos, latência, relatos de swap. Valores no teste, mediana entre os 8 níveis de observação. A AUC quase não varia com atraso e perda; o ponto de operação varia (no braço ideal, a revocação da regressão logística vai de 0,18 a 1,00 conforme o nível de observação).

**Janela de 1 s, rótulo `active_and_executed`:**

| modelo | ideal: prevalência 14,5 % | nv_phenom_v2: prevalência 0,45 % |
|---|---|---|
| maioria | AUC 0,50 | AUC 0,50 |
| limiar na taxa de falha | AUC 0,60; precisão 0,13; revocação 0,78 | AUC 0,74; precisão 0,03; revocação 0,22 |
| regressão logística | AUC 0,63; precisão 0,16; revocação 0,94 | AUC 0,82; **precisão 1,00; revocação 0,52** |
| CUSUM por nó × origem | AUC 0,72; precisão 0,60; revocação 0,35; cenários detectados 58 %; falso alarme por cenário 15 % | AUC 0,71; precisão 0,02; revocação 0,53; cenários detectados 50 %; falso alarme 0 |

**Rótulo `attack_active`** (episódio ativo, com ou sem ação): AUC 0,50–0,65 em todos os modelos e perfis. O CUSUM detecta todos os cenários atacados do braço ideal, mas com 83 % de falso alarme por cenário. Com janela de 100 ms (`results/framework/*/baselines.md`) a prevalência cai (ideal 3,3 %, NV 0,06 %), o CUSUM do braço ideal detecta só 17 % dos cenários com ação e a AUC da regressão logística no NV sobe para 0,94–0,98 (o proxy físico do §2 fica mais nítido em janelas curtas).

Leitura:
- **Ideal:** o ataque se esconde nas falhas naturais. O melhor detector, um CUSUM condicionado a nó × origem como na telemetria do relatório de replicação, acha cerca de metade dos cenários com ação, com 15 % de falso alarme.
- **NV:** a regressão logística acerta toda janela que aponta (precisão 1,0), mas só acha metade das janelas com ação. É exatamente a metade abort, identificável por qualquer relato de falha. A outra metade, operation_success, não deixa rastro em G1.
- **G3 não entrou nas baselines** (features só de G1). O orçamento G3 de 0 ou 5 % não muda nenhum número acima. Detectar operation_success exige um detector sobre G3 (paridades por base, como na §4b do relatório de replicação). É o próximo passo.

## 4. Problemas encontrados e corrigidos durante a campanha

| problema | correção |
|---|---|
| 37/120 cenários ideais falharam: coluna sem valores virava `double` e quebrava o esquema Arrow da tabela | `exporter._frame` (commit `cd80870`, teste de regressão); campanha regenerada do zero |
| um processo de shard morreu duas vezes com erro fatal do CPython (`drop_gil`) no thread que vigia o processo pai, e o coordenador saiu com código 0 | `framework_generate.py` passa a acusar shards mortos e cenários sem resultado (commit `59b0d5b`); os 8 cenários restantes foram gerados num processo único. A causa raiz (CPython no Windows) não foi isolada |
| janela de 10 ms no perfil NV: ~81 % de TIMEOUT | MVP separado por perfil, com janela de 1 s e 2 req/s no NV (mesma carga média) |
| intensidade 0,5 com alvo único: quase nenhuma ação | intensidade 1,0 (ainda 19 % de cenários sem ação) |

## 5. Critério de aceite do MVP (`04_scenario_matrix.md` §7)

| critério | estado |
|---|---|
| todas as verificações do validador passam | ideal: **sim**. NV: **não** (21 falhas de proxy de rótulo, explicadas pela física; ver §2) |
| teste de vazamento por metadados ≈ acaso | **sim** nos dois braços (AUC 0,40; no NV, logo abaixo da faixa, confirmado pelo teste de permutação) |
| rápido ≡ fotônico na amostra | **não refeito nesta campanha**. Vale a validação do Gate 3 e da auditoria (A4) para o perfil legado; o perfil v2 rejeita o modo fotônico para as opções exclusivas do gerador rápido |
| recall máximo teórico por janela publicado | **pendente**. A §1 dá a base (19 % dos cenários atacados sem ação; operation_success invisível em G1) |

## 6. Próximos passos

1. Detector sobre G3 (paridade por base, por origem) e baselines que usem G1 + G3.
2. Recall máximo teórico por janela e por visão.
3. Um braço NV com falhas naturais de swap (p_swap < 1, ou BSM com perdas) para separar "detectável por física sem ruído" de "detectável".
4. Mais exposição: vários alvos ou várias origens por atacante, como fator de campanha, sem mudar o modelo de ameaça direcionado.
5. Regenerar monitoramento e expansões antigos no esquema de proveniência novo (achado V2).
