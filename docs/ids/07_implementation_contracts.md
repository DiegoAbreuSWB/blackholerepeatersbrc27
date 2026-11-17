# 07 — Contratos de implementação (Sprint 0 + Sprint 1)

Documento normativo para a implementação aprovada em 2026-11-16. Fixa interfaces entre frentes que são implementadas em paralelo. Toda nova funcionalidade fica **desligada por padrão**: com os valores padrão, o simulador deve produzir resultados **bit a bit idênticos** aos atuais (os 26 000 cenários guardados continuam válidos).

## Frente A — física `nv_phenom_v2` (arquivos: `src/qra/physical/*`, `src/qra/quantum/*`, `configs/nv_phenom_v2.yaml`, `tests/test_physics_v2.py`, `docs/physical_parameters_v2.md`)

Novos campos de `HardwareProfile` (padrões = comportamento atual):

| campo | padrão | significado (Rozpędek et al., PRA 99, 052330 (2019), Ap. B) |
|---|---|---|
| `noise_model` | `"legacy"` | `"legacy"` = canal de Pauli com T_coh (convenção SeQUeNCe, coerência e^{−2t/T}); `"rozpedek"` = canais abaixo |
| `dephasing_per_attempt` | 0.0 | a₀: por tentativa de entrelaçamento **do nó que tenta**, aplicada às memórias **armazenadas** desse nó: λ₁ = (1 + e^{−a₀·n})/2, ρ → λ₁ρ + (1−λ₁)ZρZ (Eq. 33, 35) |
| `dephasing_rate_hz` | 0.0 | a₁ (s⁻¹): por tempo de armazenamento, toda memória: λ₁ = (1 + e^{−a₁·t})/2 |
| `depolarizing_per_attempt` | 0.0 | b₀: λ₂ = e^{−b₀·n}, ρ → λ₂ρ + (1−λ₂)I/2 (Eq. 34, 36) |
| `depolarizing_rate_hz` | 0.0 | b₁ (s⁻¹): λ₂ = e^{−b₁·t} |
| `meas_error_model` | `"flip"` | `"flip"`: inverte cada bit com 1 − F_m (atual); `"depolarizing"`: canal despolarizante F_m antes da medida ⇒ inversão (1 − F_m)/2 |
| `readout_noise_mode` | `"trajectory"` | `"trajectory"`: bits sorteados (atual); `"channel"`: bits verdadeiros enviados e o erro de leitura aplicado como canal de Pauli no qubit corrigido do destino: {I:(1−q)², Z:q(1−q), X:q(1−q), ZX:q²} (bit m0 ↔ Z, m1 ↔ X), q = prob. de inversão |
| `transfer_fidelity` | `None` | F_swap = F_g² : despolarização de 1 qubit (λ = F_swap) aplicada ao qubit anunciado num nó **intermediário** da reserva (transferência elétron→¹³C para liberar a interface óptica) |
| `optical_interfaces_per_node` | `None` | `None` = ilimitado (atual: cada memória é um emissor). `1` = interface única: as tentativas de um nó em enlaces diferentes são **sequenciais**; um enlace só começa a tentar quando as interfaces dos dois extremos estão livres |

Regra de contagem para a₀/b₀: ao anunciar um par no enlace (u,v) após n tentativas no intervalo [t_ini, t_herald], cada memória já armazenada em u (ou v), nascida em t_b, recebe n_ef = n · (t_herald − max(t_b, t_ini)) / (t_herald − t_ini) tentativas (exato no modo sequencial, em que t_b ≤ t_ini).

Perfil `configs/nv_phenom_v2.yaml`: L = 2 km, 0,2 dB/km (padrão telecom, **não** da fonte), F₀ = 0,92 (Hensen 2015, fora de contexto), η_mem = 0,46·0,49·0,3 (p_zpl, p_ce da Tabela 1; conversão 0,3 da Fig. 17), η_det = 0,8, dark 10 Hz, F_g = 0,98, F_m = 0,95 com `meas_error_model: depolarizing`, `readout_noise_mode: channel`, `noise_model: rozpedek`, a₀ = 1/2000, a₁ = 1/3, b₀ = 1/5000, b₁ = 1/3, `transfer_fidelity` = 0,98², `optical_interfaces_per_node: 1`, cutoff escolhido por F alvo (documentar), `generation_model: fast`, `swap_success_prob: 1.0`. O nome do perfil e a documentação dizem "fenomenológico inspirado em NV", nunca "realista".

## Frente B — sinalização causal, eventos, tráfego concorrente, janela de ataque (arquivo: `src/qra/experiments/sequence_net.py`, `tests/test_signalling.py`)

Novos campos de `RunSpec` (padrões = comportamento atual):

| campo | padrão | significado |
|---|---|---|
| `signalling` | `"omniscient"` | `"causal"`: o desfecho de uma requisição é conhecido pela **origem** (controlador da requisição) só quando a informação chega: falha de swap em R ⇒ t_swap + d(R, src); entrega ⇒ quando os dois extremos confirmaram + d(dst, src); teardown de cada nó em t_conhecido + d(src, nó). d = saltos·L/c. O orçamento de falhas conta falhas **conhecidas** pela origem |
| `issue_times_ps` | `None` | lista de instantes de emissão (tráfego concorrente, p.ex. Poisson). Cada requisição usa setup e janela próprios; sem restrição de sequência. Incompatível com `reseed_modulo` (erro explícito) |
| `attack_end_ps` | `None` | fim da época de ataque (política não consultada fora de [attack_start_ps, attack_end_ps)) |
| `attack_start_ps` | `None` | início explícito (alternativa a `attack_from_request`) |
| `record_events` | `False` | se `True`, o controlador preenche `ctrl.event_log: list[dict]` (contrato abaixo) |

### Contrato do log de eventos G0 (`ctrl.event_log`)

Uma linha por evento, chaves fixas (ausente ⇒ `None`):

| chave | tipo | descrição |
|---|---|---|
| `t_ps` | int | instante do evento (relógio de simulação) |
| `kind` | str | `REQUEST_ISSUED`, `RSVP_RESULT`, `EG_HERALD`, `SWAP`, `SWAP_RESULT_RECEIVED`, `DELIVERY`, `OUTCOME_KNOWN`, `TEARDOWN` |
| `request_id` | int | requisição (rid) |
| `node` | str | nó onde ocorre (`n<v>`) |
| `peer` | str | outro nó relevante (destino da requisição, nó remoto, remetente da mensagem) |
| `src`, `dst` | str | extremos da requisição (só em `REQUEST_ISSUED`) |
| `route` | str | rota planejada `"0-1-2"` (só em `REQUEST_ISSUED`) |
| `approved` | bool | `RSVP_RESULT` |
| `n_attempts` | int | `EG_HERALD`: tentativas até o anúncio |
| `label_fidelity` | float | rótulo heurístico do ResourceManager (`EG_HERALD`, `DELIVERY`) |
| `reported_success` | bool | `SWAP` (o que o nó relata), `SWAP_RESULT_RECEIVED` (fidelity > 0 na mensagem) |
| `meas_bits` | str | `SWAP`: bits enviados ao nó da direita (`"01"`), ou `None` |
| `outcome` | str | `OUTCOME_KNOWN`: SUCCESS/FAIL_SWAP/TIMEOUT/REJECTED/NO_ROUTE |
| `latency_ps` | int | `OUTCOME_KNOWN`: t_conhecido − t_issue |
| `g0_natural_success` | bool | **G0** `SWAP`: moeda natural |
| `g0_decided` | bool | **G0** `SWAP`: política decidiu agir |
| `g0_executed` | bool | **G0** `SWAP`: ação maliciosa aplicada |
| `g0_stage` | str | **G0** `SWAP`: estágio da ação |
| `g0_f_phi_plus`, `g0_concurrence` | float | **G0** `DELIVERY`: estado verdadeiro |
| `g0_correlators` | str | **G0** `DELIVERY`: `"xx,yy,zz"` (para amostragem G3) |
| `g0_outcome_true` | str | **G0** `OUTCOME_KNOWN`: desfecho no instante físico |

Regra: toda chave G0 começa com `g0_`. Os exportadores G1/G2/G3 **nunca** copiam chaves `g0_` (exceto o serviço de medida G3, que usa `g0_correlators` para **sortear** uma medida por par).

## Frente C — pacote `src/qra/framework/` (arquivos novos apenas; testes em `tests/framework/`)

| módulo | API pública |
|---|---|
| `spec.py` | `SPEC_SCHEMA` (JSON Schema), `load_spec(path_or_dict) -> dict` (valida), `expand_campaign(spec) -> list[dict]` (produto de fatores e sementes ⇒ specs de cenário resolvidas), `scenario_id(resolved) -> str` (sha256 curto da spec canônica) |
| `traffic.py` | `poisson_issue_times(n, rate_per_s, rng, t0_ps) -> list[int]`; `sample_pairs(graph, n, rng, exclude_src=()) -> list[tuple]` |
| `attacks.py` | `place_attackers(graph, k, placement, rng) -> list[int]`; `choose_targets(graph, attackers, mode, rng) -> dict`; `random_schedule(duration_ps, onset_frac, duration_frac, rng) -> (t_on, t_off)`; `truth_table(...) -> pd.DataFrame` |
| `exporter.py` | `export_views(events: pd.DataFrame, scenario: dict, obs: dict, rng) -> dict[str, pd.DataFrame]` com chaves `g1_controller`, `g2_node`, `g3_measurement`; IDs de nós permutados por cenário (`node_uid`); colunas `t_event_ps`, `t_available_ps`, `observer`, `source`, `trust`, `kind`, …; perda e atraso de coleta aplicados; G3: amostra de cada par entregue com prob. `g3_budget`, uma base (XX/YY/ZZ) e uma paridade sorteadas **uma vez**, par consumido (`consumed_by_measurement=True` na visão G1 do desfecho) |
| `labels.py` | `make_windows(t_end_ps, width_ps, stride_ps)`; `window_labels(events, truth, windows) -> pd.DataFrame` (attack_active, n_executed, n_exposed, attacker uids); `request_labels(events, truth) -> pd.DataFrame` (exposure, action_executed, failure_with_action) |
| `features.py` | `window_features(g1, windows) -> pd.DataFrame` usando só linhas com `t_available_ps ≤ t_decision` |
| `builder.py` | `write_dataset(root, scenario, tables: dict[str, DataFrame])` (Parquet zstd, partição `view=/table=/scenario=`), `write_schema(root)`, manifest por cenário via `qra.metrics.provenance.write_sidecar` |
| `validator.py` | `validate_scenario(dir) -> list[Check]`, `validate_campaign(root) -> pd.DataFrame` (causalidade de tempo, ausência de `g0_` em G1/G2/G3, ações só na janela de ataque, IDs não constantes entre cenários, teste de vazamento por metadados com regressão logística ≈ acaso, reprodutibilidade por chave) |
| `baselines.py` | `majority`, `threshold_rate`, `cusum_per_node_src`, `logistic_regression` (scipy, sem sklearn); avaliação por split de cenário |
| `runner.py` (integração, depois das frentes A e B) | `run_scenario(resolved_spec, out_root) -> dict`: monta grafo, atacantes, tráfego, `RunSpec(record_events=True, signalling="causal", issue_times_ps=...)`, roda, salva G0 + vistas + rótulos + manifesto |

Scripts: `scripts/framework_generate.py` (campanha a partir de YAML, *shards* independentes), `scripts/framework_validate.py`, `scripts/framework_baselines.py`. Campanha MVP: `configs/framework/mvp_ideal.yaml` + `configs/framework/mvp_nv.yaml` (`04_scenario_matrix.md` §7; separadas por perfil porque janela e taxa de tráfego diferem).
