# 02 — Proposta de schema do dataset (multivisão, normalizado)

Um experimento gera **quatro produtos** a partir do mesmo barramento de eventos. Todos compartilham as chaves `campaign_id`, `scenario_id`, IDs estáveis **dentro** do cenário, e as colunas de proveniência.

## 1. Convenções comuns

| convenção | regra |
|---|---|
| tempo | inteiro em picossegundos (`*_ps`), relógio de simulação do cenário, origem no início do cenário. Nunca tempo absoluto de parede. `t_event_ps` = quando o fato ocorreu; `t_available_ps` = quando o observador da vista o recebe |
| unidades | sufixo no nome (`_ps`, `_m`, `_db_per_m`, `_hz`, `_prob`); tabela `units` no schema |
| IDs | `node_uid` e `link_uid` aleatorizados **por cenário** (permutação sorteada; o mesmo índice não identifica o mesmo papel entre cenários); `request_id` sequencial **no cenário**, sem relação com o rótulo; nunca expor `seed` nem caminhos de arquivo nas vistas |
| observabilidade | toda tabela tem `view` ∈ {G0, G1, G2, G3} e, quando aplicável, `observer` e `trust` |
| proveniência | `prov_ns` = `"<campaign>/<scenario>/<engine>@<engine_version>/<schema_version>"`; `manifest_sha256` liga à linha do `ExperimentRegistry` |
| nulos | ausência de observação (sensor ausente, perda de telemetria) ≠ valor zero: coluna `missing_reason` |
| formato | Parquet (zstd), Arrow schema embutido; amostra CSV pequena para inspeção |
| particionamento | `campaign=<id>/view=<G>/table=<t>/split=<train|val|test|ood_*>/scenario=<id>.parquet` |

## 2. Tabelas normalizadas

### 2.1 Configuração (G0 salvo metadados públicos indicados)

| tabela | chave | colunas principais | público em G1? |
|---|---|---|---|
| `scenario` | scenario_id | spec_version, engine, topology_family, n_nodes, traffic_model, load, duration_ps, hardware_profile@versão, attack_schedule_kind (none/fixed/random), split, sampling_weight, manifest_sha256 | só colunas não reveladoras (família de topologia, n, carga, perfil); **nunca** atacantes, variante, intensidade |
| `node` | (scenario_id, node_uid) | role (router/bsm), memo_size, degree, betweenness (calculável pelo operador), hardware_profile | sim (exceto `is_attacker`, que fica em `attack_ground_truth`) |
| `link` | (scenario_id, link_uid) | node_a, node_b, length_m, attenuation_db_per_m, bsm_node_uid, eta_link (nominal) | sim (parâmetros nominais conhecidos pelo operador) |
| `hardware` | (profile, version) | cada parâmetro, unidade, fonte (DOI), classe (experimental/derivado/hipotético/aspiracional), convenção (ex.: T_coh = 1/e coerência) | sim |

### 2.2 Eventos (tabelas longas)

| tabela | grão | colunas | vista |
|---|---|---|---|
| `request` | 1 por requisição | request_id, src, dst, class, t_issue_ps, deadline_ps, route_planned (lista de node_uid), hops | G1 |
| `request_outcome_observed` | 1 por requisição | request_id, outcome_reported ∈ {DELIVERED, FAILED_REPORTED, TIMEOUT, REJECTED, NO_ROUTE}, t_outcome_available_ps, failure_reported_by (node_uid ou null), latency_observed_ps | G1 |
| `path` | (request_id, hop) | node_uid, link_uid, reservation_status, t_reserve_ps | G1 |
| `entanglement_attempt_agg` | (link_uid, janela) | n_attempts, n_heralds, n_fail_r1, n_fail_r2, reporter (endpoint) | G2 (local; G1 se reportado) — agregado: tentativas individuais são ~750 por par em perfis NV, inviáveis evento a evento |
| `herald` | 1 por par elementar | link_uid, request_id, t_herald_ps, label_fidelity_reported | G2 |
| `swap_event` | 1 por swap | node_uid, request_id, t_swap_ps, reported_success, reported_meas_bits (se o operador os vê), t_report_available_ps | G2 → G1 (**autorrelato**, `trust = possibly_compromised`) |
| `classical_message` | 1 por mensagem de controle | src, dst, kind (RSVP, SWAP_RES, …), t_sent_ps, t_received_ps, lost (bool), request_id | G1 (cabeçalhos) |
| `resource_snapshot` | (node_uid, t) | memories_total, memories_entangled, memories_reserved, rules_active | G2 (G1 com período de coleta) |
| `telemetry_event` | 1 por amostra | observer, source, metric, value, unit, t_event_ps, t_available_ps, missing_reason, trust | G1/G2 |
| `quantum_measurement` | 1 por medida destrutiva | request_id, pair_id, basis (XX/YY/ZZ), outcome_parity, t_measured_ps, t_available_ps, cost_pairs (=1), measurer | G3 |
| `quantum_estimate` | (janela, escopo) | scope (global/src/node/link), n_samples, F_hat, F_ci_low, F_ci_high, method | G3 (derivada causal de `quantum_measurement`) |
| `delivery_truth` | 1 por entrega | request_id, F_phi_plus, concurrence, negativity, best_bell, state_hash | **G0 apenas** |
| `swap_truth` | 1 por swap | natural_success, bsm_outcome_true, decided, executed, stage, cause | **G0 apenas** |
| `attack_ground_truth` | (scenario_id, node_uid) | is_attacker, variant, intensity, targets, target_role, schedule (t_on_ps, t_off_ps), lies_in_telemetry | **G0 apenas** |
| `time_window` | (scenario_id, window_id) | t_start_ps, t_end_ps, t_decision_ps (= t_end_ps), stride_ps | todas |
| `labels` | (task, unidade, t_decision_ps) | ver `03_labels_observability.md` | separada, nunca juntada às features por padrão |

## 3. Produtos derivados

| produto | conteúdo | uso | restrições |
|---|---|---|---|
| **Global/Oracle** | todas as tabelas G0 + G1 + G2 + G3 | análise causal, geração de rótulos, teto de desempenho ("oracle IDS") | nunca usado para treinar um IDS realista; publicado separadamente com aviso |
| **Controller-Observable** (principal) | `request`, `request_outcome_observed`, `path`, `classical_message` (cabeçalhos), `swap_event` reportado, `telemetry_event` com observer=controller, `resource_snapshot` coletado, `quantum_estimate` se houver serviço de medida | IDS centralizado realista | só registros com `t_available_ps`; atrasos/perdas do modelo de telemetria aplicados; autorrelatos marcados |
| **Node-Local** | por nó: `herald`, `entanglement_attempt_agg`, `swap_event` próprio, mensagens recebidas, snapshots locais | IDS distribuído, cooperação entre nós | um nó comprometido produz visão própria possivelmente falsificada; vizinhos honestos veem só o que recebem |
| **Quantum-Measurement** | `quantum_measurement` + `quantum_estimate` + custo (pares consumidos, tempo de medida) | estudos de detecção por QST/QNT com orçamento | cada par medido **uma vez**; pares medidos não contam como entregues ao usuário; orçamento explícito (fração amostrada) |

## 4. Recomputação sem olhar o futuro

As vistas guardam eventos com `t_available_ps`, não janelas prontas. Qualquer janela é recomputável pela regra:

```
features(t_decision, escopo) = agg{ obs ∈ vista : obs.t_available_ps ≤ t_decision ∧ obs.t_event_ps ≥ t_decision − W }
```

O `FeaturePipeline` publica janelas de referência (W = 10 ms, 100 ms, 1 s; stride = W/2), mas os eventos brutos de cada vista também são publicados para que terceiros redefinam janelas.

## 5. Estimativas de volume (base: medições da auditoria)

| item | medida | projeção |
|---|---|---|
| registro de requisição (CSV gz atual) | ~32 B/requisição | Parquet zstd similar |
| registro de swap | ~8,5 B/swap; ~1,6 swaps/requisição (BA48) | — |
| mensagens de controle | ~10–30 por requisição (RSVP ida/volta, SWAP_RES por swap, teardown) | ~0,5–1 KB/requisição comprimido |
| tentativas de geração | ~750 por par em perfil NV-like | **agregar por enlace e janela** (evento a evento seria ~10⁵ linhas por cenário) |
| cenário típico (5 000 requisições, todas as vistas) | — | ~5–10 MB |
| dataset v1 (≈ 2 000 cenários) | — | ~10–20 GB (Parquet), Controller-Observable ~2–4 GB |
