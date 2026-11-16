# 01 — Arquitetura do framework de datasets de IDS para redes de entrelaçamento

Escopo: estudo e desenho preliminar. **Nada aqui está implementado.** O desenho parte das conclusões da auditoria (`docs/audit/00_executive_verdict.md`, decisão CONDITIONAL GO) e começa pelo QBHA e suas variantes.

**Princípio central:** o simulador sabe tudo; o dataset publica, separadamente, **o que cada observador poderia saber, e quando**. Toda variável nasce com classe de observabilidade (G0–G3), timestamp de evento, timestamp de disponibilidade e namespace de proveniência.

## 1. Visão geral

```
ScenarioSpec (YAML + JSON Schema, versionado)
   │ validação + resolução (perfis, sementes, DOE)
   ▼
ExperimentRegistry ── chave = hash(spec resolvida, código, versões) ──► cache / manifesto
   │
   ├─► TopologyFactory ──► grafo físico, distâncias, roteamento
   ├─► HardwareProfileRegistry ──► perfil coerente por nó/enlace (com fontes)
   ├─► TrafficGenerator ──► requisições (+ verdade de tráfego)
   ├─► AttackPolicyRegistry ──► políticas por nó (+ verdade de ataque)
   ▼
SimulatorAdapter (motor: abstract | sequence-fast | sequence-photonic)
   │ eventos internos (barramento de eventos do simulador, G0 bruto)
   ▼
Observer / TelemetryExporter
   ├─► G0 oracle stream         (verdade completa)
   ├─► G1 controller stream     (mensagens que chegam ao controlador, com atraso/perda/falsificação)
   ├─► G2 node-local streams    (contadores locais, por dispositivo)
   └─► G3 quantum-measurement   (amostras de medidas destrutivas, com custo)
   ▼
DatasetBuilder (tabelas normalizadas, Parquet/Arrow, particionadas)
   ▼
FeaturePipeline (janelas causais por instante de decisão)  +  LabelBuilder (rótulos por tarefa)
   ▼
QualityValidator (física, estatística, vazamento, tempo) ──► relatório de qualidade por release
```

## 2. Módulos

| # | módulo | responsabilidade | entradas → saídas | reaproveita do projeto atual | decisões de desenho |
|---|---|---|---|---|---|
| 1 | **ScenarioSpec** | configuração declarativa versionada | YAML → objeto validado (JSON Schema + pydantic) | `RunSpec`, `HardwareProfile` | `spec_version` semântica; campos com unidades no nome (`_ps`, `_km`, `_hz`); nenhum default implícito no código; resolução determinística (perfil + overrides → spec resolvida gravada) |
| 2 | **TopologyFactory** | nós, enlaces, distâncias, roteamento, variação por semente | spec → `nx.Graph` com atributos (comprimento por enlace, tipo de nó), tabela de rotas | `make_graph`, `HopRouting` | distâncias **por enlace** (não um L global); roteamento plugável (menor nº de saltos, menor custo físico, k-caminhos); IDs de nós aleatorizados por cenário (anti-vazamento) |
| 3 | **HardwareProfileRegistry** | perfis físicos coerentes, com fontes e restrições | nome@versão → parâmetros + metadados (fonte por parâmetro, classe experimental/derivado/hipotético/aspiracional, nível de abstração, operações permitidas) | `configs/*.yaml`, `physical/params.py` | validação de **compatibilidade** (ex.: perfil "NV" exige `memo_size_optical=1`, geração sequencial; proíbe misturar F₀ de 637 nm com η de telecom sem ruído de conversão); recalibração de T_coh por convenção explícita (auditoria F2/F3) |
| 4 | **TrafficGenerator** | padrões, carga, concorrência, classes de origem/destino | spec → lista de requisições (t_issue, src, dst, classe, prazo) + verdade de tráfego | `sample_pairs_original` | processos: sequencial (compatibilidade), Poisson, ON/OFF, rajadas (MMPP), Zipf de pares; distribuição de comprimentos de rota; carga ρ como fator; sem reseed por requisição em tráfego concorrente (auditoria A6 §3) |
| 5 | **AttackPolicyRegistry** | variantes, intensidade, alvo, momento | spec → políticas por nó + cronograma (início/fim sorteados) | `attacks/qbha.py`, ganchos de `protocols.py` | variantes: abort, operation(report ok/fail), control(drop/delay/flip), combinações justificadas, **mentira na telemetria**; alvos: origem, destino, origem∨destino, grupo, sem alvo; colocação: aleatória, centralidade, gargalo, coordenada; RNG de ataque separado do físico (auditoria E2) |
| 6 | **SimulatorAdapter** | integra motores com instrumentação uniforme | spec resolvida → barramento de eventos G0 | `sequence_net.py`, `protocols.py`, `fast_generation.py`, `level_a.py` | três motores com o **mesmo** contrato de eventos: `abstract` (probabilístico, tipo A_swap, para varreduras grandes), `sequence-fast` (padrão), `sequence-photonic` (só validação, após patch F1); controlador **não onisciente** (falhas e teardown por mensagens com atraso, auditoria F12) |
| 7 | **Observer / TelemetryExporter** | separa G0/G1/G2/G3 | eventos G0 → quatro fluxos com `t_event`, `t_available`, `observer`, `trust` | novo | modelo de telemetria parametrizável: atraso de coleta, perda, período de amostragem, sensores ausentes, ruído, contadores falsificados pelo nó comprometido; G3 por `QuantumMeasurementService` que **consome** pares e registra custo (auditoria L2) |
| 8 | **FeaturePipeline** | agregações causais | tabelas G1/G2/G3 + instantes de decisão → matriz de features | novo | regra dura: feature em t usa só registros com `t_available ≤ t`; janelas deslizantes/saltitantes; normalização por referência estimada (nunca parâmetros do simulador, auditoria L4) |
| 9 | **LabelBuilder** | rótulos de evento, requisição, repetidor, janela | G0 + instantes de decisão → rótulos por tarefa | `policy.log`, `swap_log` | hierarquia: `attack_active` ⊃ `action_decided` ⊃ `action_executed` ⊃ `failure_induced` ⊃ `effect_observable` (auditoria M5); rótulos com horizonte explícito |
| 10 | **DatasetBuilder** | tabelas normalizadas, schema, particionamento | fluxos → Parquet/Arrow + `schema.json` + `manifest.json` | novo | partição `campaign=/split=/scenario=`; unidades no schema; IDs estáveis no cenário |
| 11 | **QualityValidator** | integridade física, estatística, vazamento, tempo | release → relatório (pass/fail por verificação) | `tests/audit/*`, `scripts/audit/*` | ver § 4 |
| 12 | **ExperimentRegistry** | sementes, parâmetros, custo, versões, hashes | spec resolvida → chave de conteúdo, manifesto, cache | `metrics/provenance.py` | chave = SHA-256(spec resolvida + hash de código + versões); manifesto **por cenário**, imutável; custo (wall, eventos, memória) registrado; nunca sobrescrever (auditoria P2/P3) |

## 3. Contratos centrais

### 3.1 Evento interno (barramento G0)

```
SimEvent {
  scenario_id, event_id (monotônico no cenário), t_event_ps,
  kind: {REQUEST_ISSUED, RSVP_REQ, RSVP_APPROVE, RSVP_REJECT, EG_ATTEMPT_BATCH, EG_HERALD, EG_FAIL,
         SWAP_START, BSM_RESULT, SWAP_REPORT_SENT, CORRECTION_APPLIED, MEMORY_EXPIRED, DELIVERY,
         TEARDOWN, ATTACK_DECISION, ATTACK_ACTION, TELEMETRY_SAMPLE, QM_MEASUREMENT},
  node, peer, link, request_id, reservation_id,
  payload {…},                # campos específicos; estado quântico só em G0
  truth {…}                   # campos de verdade (natural_success, decided, executed, cause)
}
```

### 3.2 Observação publicada (G1/G2/G3)

```
Observation {
  scenario_id, obs_id, observer (controller | node:<id> | qm_service),
  source (node que emitiu), t_event_ps, t_available_ps, channel (control-plane | local | measurement),
  trust (honest | possibly_compromised), kind, value, unit, provenance_ns
}
```

`t_available_ps` = `t_event_ps` + atraso de propagação clássica + atraso de coleta + período de amostragem (+ perda ⇒ ausente). Um nó comprometido pode alterar `value` das suas próprias observações (variante "mentira na telemetria").

### 3.3 Motores

| motor | física | custo por requisição (medido na auditoria) | uso |
|---|---|---|---|
| `abstract` | probabilidades por swap/enlace, sem estado quântico (como A_swap, com RNGs separados) | ~1e-4 s | varreduras grandes, pré-triagem de fatores, OOD de escala |
| `sequence-fast` | SeQUeNCe com BSM por circuito, BK rápido calibrado, decoerência explícita | ideal: ~0,07 s; NV-like: mediana ~0,12 s, cauda até ~20 s | padrão para datasets |
| `sequence-photonic` | BK fóton a fóton | ~5 s por par elementar com η≈0,05 | só validação cruzada em amostras pequenas |

O contrato de eventos é o mesmo nos três; cada linha do dataset registra `engine` e `engine_version`. Datasets nunca misturam motores dentro de um split sem a coluna `engine`.

## 4. QualityValidator: verificações mínimas por release

| grupo | verificação | origem |
|---|---|---|
| física | rápido ≡ fotônico em amostra do domínio da campanha (KS latência, MW tentativas, F) | auditoria A4 §2 |
| física | estados normalizados, probabilidades em [0,1], monotonicidade L/T, limite analítico sem decoerência | A4 §4 |
| física | referência independente de swap (subconjunto) e mutantes críticos | A3 |
| ataque | zero ações fora de elegíveis; intensidade 0 ≡ baseline; ações só na época ativa | A5 |
| tempo | `t_available ≥ t_event`; nenhuma feature usa `t_available > t_decision`; ordem causal das mensagens | A7 |
| vazamento | nenhuma coluna G0 em vistas G1/G2/G3; IDs não constantes entre cenários; início de ataque não correlacionado com índice/tempo absoluto; teste "modelo trivial sobre metadados" ≈ acaso | A7 §3 |
| estatística | prevalência por split, positivos por classe ≥ mínimo, pesos de amostragem presentes, splits disjuntos por cenário/topologia | B4 |
| proveniência | manifesto por cenário, hash confere, versão de schema | A1 |

## 5. O que muda em relação ao código atual

1. **Controlador não onisciente:** FAIL_SWAP e teardown passam a ser eventos de mensagens com atraso (hoje instantâneos, auditoria F12/M6).
2. **Tráfego concorrente:** o SeQUeNCe suporta reservas simultâneas; abandona-se o reseed por requisição; pareamento só por cenário (ou subfluxos por enlace/tentativa).
3. **Medição quântica explícita:** fidelidade por requisição deixa de ser publicada fora de G0; G3 vem de um serviço de medida que consome pares (amostra única por par).
4. **Correções obrigatórias** antes de gerar dados: patch F1, limiar estrito (M1), manifesto por cenário (P2/P3), recalibração ou renomeação do perfil NV (F2–F4).
5. **Ruído de leitura:** convenção única (trajetória para todo o ruído, ou canais médios para todo), documentada no perfil (auditoria S3).
