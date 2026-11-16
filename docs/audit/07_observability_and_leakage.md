# A7 — Observabilidade e possíveis vazamentos

Este passo decide o que pode virar *feature* num IDS e o que é só verdade interna do simulador.

**Classes:**
- **G0:** ground truth, só no simulador.
- **G1:** telemetria operacional potencialmente observável por um controlador central.
- **G2:** telemetria local de um dispositivo. Só existe se houver instrumentação e se o equipamento for confiável; distinguir o que é local do que chega ao controlador.
- **G3:** medições quânticas adquiridas experimentalmente, com custo de consumo de pares.

## 1. Classificação das variáveis existentes

Campos dos registros brutos: `results/raw/replication/*/*.csv.gz` (por requisição), `results/raw/monitoring/*/*_{requests,swaps,truth}` e `policy.log` em memória.

| variável | classe | origem | timestamp de evento / de recepção | custo e frequência | falsificável por atacante? | risco de vazamento |
|---|---|---|---|---|---|---|
| identidade do atacante, `target` (`*_truth.csv`) | **G0** | configuração | — | — | — | rótulo direto |
| `eligible` (flag estática), `eligible_swaps`, `triggered`, `n_fail_malicious`, `n_fail_natural` | **G0** | análise / `RequestController` com acesso a `proto.qbha_*` | — | — | — | rótulo ou causa |
| `swap_log.natural_success`, `.eligible`, `.triggered`, `.stage`, `.decision`; `policy.log` | **G0** | protocolo instrumentado | t do swap | — | — | rótulo, inclusive contrafactual (`natural_success`) |
| `del_F_*`, `del_best_bell`, `del_F_best`, `del_concurrence`, `del_negativity` | **G0** | `pair_density` lê a matriz densidade sem medir (`sequence_net.py:349-352`) | entrega | só estimável por tomografia **destrutiva** (G3) | — | o estado verdadeiro **não** é observável |
| `above_threshold` (útil) | **G0** | derivada de `del_F_phi_plus` | entrega | idem | — | rótulo de qualidade |
| `epoch` (baseline / ataque, limpo / ataque) | **G0** | desenho do experimento | — | — | — | **rótulo direto** |
| `rid` em monitoramento | **G0 por construção** | índice | — | — | — | o ataque começa sempre em `rid = K = 300` (`monitoring/experiment.py:48, 52`): **o índice revela o rótulo** |
| `level`, `series`, `n`, `seed`, `n_attackers`, `intensity`, `variant`, `frac`, `placement`, `wall_s`, nome do arquivo | metadado (G0) | experimento | — | — | — | `variant` e o caminho `monitoring/<variante>/` revelam o rótulo; `n_attackers` revela a contagem |
| `src`, `dst`, `t_issue` | **G1** | requisição da aplicação | emissão; recepção = emissão + atraso até o controlador (não modelado) | uma por requisição | origem pode mentir (fora do escopo) | baixo |
| `route` (planejada), `hops` | **G1** | roteamento do controlador | emissão | uma por requisição | não | baixo |
| `approved`, `path` (RSVP) | **G1** | resposta RSVP | t de aprovação (não gravado em separado) | uma por requisição | um atacante poderia aprovar e depois sabotar | baixo |
| `outcome` (SUCCESS / FAIL_SWAP / TIMEOUT / NO_ROUTE / REJECTED), `success`, `delivered` | **G1** com ressalva | `RequestController` | `t_done` | uma por requisição | **FAIL_SWAP é decidido pelo `is_success` do próprio nó intermediário** | o simulador sabe a falha no instante do swap; um controlador real só a sabe depois que as mensagens SWAP_RES chegam e as reporta (A4-F12, A5-M6) |
| `t_start`, `t_end`, `t_done`, `latency_ps` | **G1** com ressalva | controlador | `t_done` instantâneo (teardown onisciente) | uma por requisição | não | os tempos de falha são otimistas |
| `swaps`, `swaps_ok`, `swap_log.reported_success`, `.node`, `.request_id` | **G2 → G1** se reportados | autorrelato do **nó que fez o swap** | t do swap; a recepção no controlador não é modelada | um por swap | **sim: o atacante relata o que quiser** (em `operation_success` relata sucesso) | os detectores NODE e NODE_SRC usam isso; supõem relato honesto da falha |
| `eg_success`, `eg_fail`, `pairs_wasted` | **G2** | extremos do enlace | anúncio | um por anúncio (centenas de tentativas por par em C) | um extremo atacante pode mentir | alto volume |
| `esb_accept`, `esb_reject` | **G2** | receptores de SWAP_RES | chegada da mensagem | um por mensagem | não (receptor honesto) | baixo |
| `del_label_fidelity` (rótulo do ResourceManager) | **G2** | heurística f1·f2·degradação | entrega | grátis | sim (a mensagem SWAP_RES carrega a fidelidade relatada) | **não mede qualidade**: diverge do estado real em 39 % das entregas em C (A4). Em `operation_success` vale 1,0 com F real 0,5 [rev]. Não deve ser usado como feature de qualidade, só como "valor relatado" |
| amostras de tomografia (`sample_tomography`: base, paridade) | **G3** | medida destrutiva em pares entregues | entrega + tempo de medida | consome o par; 25 % dos pares | não (medida nas pontas honestas) | ver § 2 |

## 2. Vazamentos encontrados na avaliação de monitoramento existente

`scripts/run_monitoring.py` e `src/qra/monitoring/detectors.py` não leem a identidade do atacante nem os flags de ataque como entrada (a docstring de `detectors.py:3` está correta). A **avaliação**, porém, vaza informação:

| ID | sev. | arquivo:linha | vazamento | efeito |
|---|---|---|---|---|
| L1 | **medium** | `run_monitoring.py:76-79, 91, 114-131` | **o instante de início do ataque é conhecido:** a referência é garantidamente limpa (rid < K/2), e a janela de monitoramento começa **exatamente** em rid = K, a primeira requisição atacada | P_detect300 e o tempo até a detecção supõem um detector que conhece o ponto de mudança; um detector online com início desconhecido faria pior. **Os números de detecção relatados são otimistas** |
| L2 | **medium** | `run_monitoring.py:84-87, 118, 120, 142-143`; `detectors.py:40-48` | **a tomografia é ressorteada a cada olhada:** cada verificação sequencial chama `tomo()` de novo e sorteia outra amostra de 25 %, com bases e paridades novas, sobre **os mesmos pares**. Fisicamente, cada par só pode ser medido uma vez. Além disso, os pares medidos continuam contando como entregas com sucesso | detecção **e** falso alarme de QST e QST_SRC inflados, com até 12 resorteios quase independentes; vazão superestimada em 25 % |
| L3 | medium | `run_monitoring.py:114` vs `:137` | detecção com 12 olhadas em 300 requisições, falso alarme com 6 olhadas em 150, sem correção para múltiplas olhadas | P_falsealarm150 subestima o falso alarme do procedimento usado em P_detect300 |
| L4 | medium | `run_monitoring.py:33, 99, 101, 126-128, 149-151` | os detectores NODE e NODE_SRC usam a **probabilidade natural de falha verdadeira** (1 − P_SWAP = 0,2), um parâmetro do simulador | um operador teria de estimar a taxa honesta; o teste binomial com taxa conhecida é otimista |
| L5 | info | `monitoring/experiment.py:47-49` | o monitoramento usa só o perfil ideal: pares honestos com F = 1 exatamente, sem variância de referência na QST | o poder de detecção não se transfere para hardware ruidoso |

**Consequência:** os resultados de detecção do relatório (`replication_report.md` § 4b) **não podem ser usados como evidência de detectabilidade nem como baseline de IDS** sem refazer a avaliação, com início desconhecido, uma medida por par, horizontes iguais e taxa honesta estimada. Em todas as variantes os números já eram baixos (≤ 27 %), e L1 a L4 os tornam **otimistas**, não pessimistas. A conclusão qualitativa "QST de pares entregues é estruturalmente cega a abort e drop" **continua válida**, porque é estrutural: o ataque elimina pares, não os piora.

## 3. Riscos de vazamento para o futuro dataset

1. **Tempo e índice como rótulo.** Com o desenho atual (K requisições limpas e depois K atacadas, sempre na mesma ordem), `rid`, `t_issue` e a posição na série predizem o rótulo perfeitamente. O framework deve sortear o instante de início e a duração do ataque, incluir episódios sem ataque e episódios com mais de um início, e nunca expor índices globais.
2. **Identificadores que codificam o cenário.** Nomes de arquivo, `variant`, `seed`, `n_attackers` e `placement` não podem entrar na matriz de features. IDs de nós e de requisições devem ser **estáveis dentro do cenário e aleatorizados entre cenários**: um mesmo nome de nó não pode ser atacante em todos os cenários de treino.
3. **Desfecho decidido no instante do swap.** `outcome = FAIL_SWAP` e `t_done` saem do controlador onisciente. O dataset G1 precisa gerar a falha a partir de mensagens que chegam com atraso, com timestamp de **recepção**.
4. **Autorrelato de nós.** `reported_success` e `swaps_ok` são relatos do próprio repetidor. Um atacante pode falsificá-los, e o framework deve ter uma variante "atacante que mente na telemetria".
5. **Verdade quântica.** Toda fidelidade por requisição atual é G0. O G3 precisa de um processo de medida explícito: consumo do par, amostra única, custo, atraso e intervalo de confiança.
6. **Rótulo do ResourceManager.** É G2 "valor relatado", não qualidade.
7. **Decidido vs. executado vs. efeito.** `decision` ≠ `triggered` ≠ "falha induzida" ≠ "efeito observado" (A5-M5). São quatro rótulos distintos.
8. **Rótulos de futuro.** "Requisição falhou" só fica disponível em `t_done`. Uma janela que termina em t não pode usar o desfecho de requisições que ainda não terminaram.

## 4. Contagem de positivos disponível hoje

Nos dados de replicação, a classe "ação maliciosa executada" tem:

| nível | ações executadas | em requisições | em cenários |
|---|---|---|---|
| B_crn | 883 swaps sabotados | 699 | 1 680 |
| C | 222 | 142 | 240 |

Cerca de 1 % das requisições. Um IDS treinado nesses dados teria prevalência de cerca de 0,4 % por requisição e cerca de 50 % de cenários sem nenhum evento positivo. Isso fundamenta a recomendação de campanhas enriquecidas, com probabilidade de amostragem registrada (`docs/ids/04_scenario_matrix.md`).

**Status do gate A7:**
- **Classificação de variáveis:** concluída.
- **Avaliação de detecção existente: FAIL**, por vazamento de início (L1), ressorteio de tomografia (L2), horizontes desiguais (L3) e taxa honesta conhecida (L4).
- **Os dados brutos existentes servem só como G0/G1 de análise, não como dataset de IDS.** Eles misturam G0 e G1 nos mesmos arquivos e não têm timestamp de recepção.
