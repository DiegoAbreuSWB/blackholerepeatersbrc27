# A8 — Matriz de achados

**Status possíveis:**
- **OPEN:** confirmado, sem correção aplicada.
- **MITIGATED:** a auditoria acrescentou teste ou script que cobre o problema, mas o código de produção não mudou.
- **NOT_VERIFIED:** não foi possível confirmar.

Nenhum arquivo de `src/`, `configs/`, `results/raw|processed/` ou `paper/` foi alterado. As correções propostas estão no § 2.

"Reprodução" indica o teste ou script que demonstra o achado. [rev] = revisor independente; quando não há outra indicação, o achado foi reconferido pela auditoria.

## 1. Achados ordenados por severidade

| ID | sev. | evidência (arquivo:linha) | impacto científico | reprodução | recomendação | status |
|---|---|---|---|---|---|---|
| P1 | high | projeto sem git | versões que geraram cada lote são irrecuperáveis | `git status` falha | `git init`; commit por mudança; tag por campanha | OPEN |
| P2 | high | `scripts/run_experiments.py:59`; `run_monitoring.py`, `run_expansions.py`, `run_routing_defense.py` sem `write_manifest` | B, B_crn, C, monitoramento e expansões sem registro de versão | `results/raw/replication/manifest_run_experiments.json` registra só `--only A_orig2` | manifesto imutável **por cenário** (hash de código + config + semente + argumentos) dentro do próprio arquivo de saída | OPEN |
| F2 | high | `src/qra/physical/noise.py:25-32`; `configs/realistic.yaml:12` | dephasing 2× mais rápido que a fonte (Rozpędek 2019, Ap. B). As métricas de qualidade de C (60,6 % útil; grade 35,7 %) ficam **pessimistas** | conferência numérica [rev] + fonte primária | T_coh → 0,2 s na convenção do SeQUeNCe, ou reparametrizar por taxa de coerência; refazer as métricas de qualidade de C | OPEN |
| ST1 | high | `docs/replication_report.md:14-18`; `paper/main.tex:72-76` | compara médias de desenhos diferentes. No mesmo subconjunto: C − B_crn = −0,012 [−0,058; 0,033]. C muda física **e** p_swap (0,8 → 1,0) **e** janela | `scripts/audit/recompute_stats.py` → `pooled_matched_C_subset.csv`, `paired_level_contrasts.csv` | tabela pareada no subconjunto de C; braço B com p_swap = 1 (ou C com 0,8) para isolar a física | OPEN |
| F1 | high (latente) | `src/qra/quantum/protocols.py:57-66` | o modo fotônico com decoerência usa o timestamp do par anterior; a fidelidade passa a depender do espaçamento entre requisições. Nenhum resultado relatado é afetado | `scripts/audit/check_f1_stale_timestamp.py` (0,92 → 0,53) | patch § 2.1 | OPEN |
| L1 | medium | `scripts/run_monitoring.py:76-79, 114-131` | avaliação de detecção conhece o instante de início do ataque; P_detect otimista | leitura (confirmada) | início sorteado e desconhecido; detecção online com janela deslizante | OPEN |
| L2 | medium | `run_monitoring.py:84-87, 118, 120`; `detectors.py:40-48` | tomografia ressorteada a cada olhada sobre os mesmos pares; pares medidos ainda contam como entregues | leitura (confirmada) | medir cada par uma vez; descontar os pares consumidos da vazão | OPEN |
| L3 | medium | `run_monitoring.py:114` vs `:137` | horizontes desiguais (300 vs. 150, 12 vs. 6 olhadas); falso alarme subestimado | leitura | mesmo horizonte; correção para múltiplas olhadas (alfa-*spending*) | OPEN |
| L4 | medium | `run_monitoring.py:33, 99-101, 126-128` | detectores NODE usam a p_fail verdadeira do simulador | leitura | estimar a taxa honesta de uma referência ou de um período de calibração | OPEN |
| F3 | med–high | `noise.py:99-108`; `sequence_net.py:169-178` | dephasing por relógio em memórias ociosas; na fonte, a₀ é por **tentativa** | fonte primária (Tabela 1) | dephasing induzido por tentativa nos nós que tentam; a₁ por tempo em todos | OPEN |
| F4 | med–high | `sequence_net.py:96-105` | nós com vários emissores paralelos; NV tem uma interface óptica | leitura [rev] | perfil "NV" com geração sequencial e transferência elétron→¹³C, ou renomear o perfil | OPEN |
| F3b | medium | `realistic.yaml:13` | despolarização do ¹³C (b₀, b₁) ausente | Tabela 1 da fonte | incluir, ou declarar a omissão | OPEN |
| F3c | medium | `protocols.py:135-136` | F_m é um parâmetro de despolarização na fonte; o código inverte com 1 − F_m | Tabela 1 (rótulo) | ler o Ap. B; se confirmado, usar (1 − F_m)/2 | NOT_VERIFIED (plausível) |
| P3 | medium | `replication.py:151-153`; `monitoring/experiment.py:33-35` | cache indexado só pelo caminho; resultados velhos reaproveitados em silêncio | P4 é a consequência | chave = hash(código, config, semente, parâmetros) | OPEN |
| P4 | medium | `results/raw/replication/A_orig/er0.3_n96_s{0..26,28}` | 28 cenários de uma versão anterior de `level_a.py`; estatisticamente inócuo | `scripts/audit/repro_level_a_sample.py` (0/28 idênticos) | substituir pelos arquivos regenerados em `results/audit/repro_level_a/A_orig/`, **com autorização** | OPEN |
| P5 | medium | `replication_report.md:12-18`; `paper/main.tex:72-76` | números agregados transcritos à mão, sem script | `recompute_stats.py` (45/45 conferem) | gerar as tabelas do artigo por script | MITIGATED (script de auditoria) |
| E1 | medium (análise condicional do A_orig) | `replication.py:80-86` vs `level_a.py:93-100` | a flag de elegibilidade ignora o Bob atacante e usa outra rota; contamina 17,2 p.p. e +0,12 p.p. do A_orig | [rev] 32 de 4 000 e 14/9/9 de 1 500 | recalcular a elegibilidade com a mecânica do próprio modelo | OPEN |
| ST2 | medium | `pooled_by_series.csv` | o A_orig inverte a ordem das topologias (grade e BA1 menos afetadas) | `recompute_stats.py` | qualificar "a tendência se mantém" no relatório e no artigo | OPEN |
| S3/F6 | medium | `protocols.py:135-136` | ruído de leitura por trajetória vs. porta e memória por canal; "útil" por requisição é variável de trajetória | `tests/audit/test_noise_end_to_end.py` | escolher uma convenção (canal médio, ou trajetória para tudo) e documentar | OPEN |
| F5 | medium | `fast_generation.py:62-72`; SeQUeNCe `barret_kok.py` | cerca de 46 µs por tentativa vêm do protocolo do SeQUeNCe, não do hardware | [rev] + regimes A4 | declarar; não derivar T de "52 µs por tentativa" sem ressalva | OPEN |
| F9 | medium | `configs/degraded.yaml` | o perfil "degradado" é dominado pelo cutoff | [rev] | redefinir, ou declarar como "regime de expiração" | OPEN |
| F10 | medium | `realistic.yaml:14` | cutoff = T não garante F > 0,5 | [rev]; `label_vs_true_C.csv` | cutoff derivado de F alvo | OPEN |
| S2 | low | `tests/` | só 1 teste mata o mutante de unidade de atenuação; nenhum matava `gate_noise_off` | `scripts/audit/run_mutants.py` | testes de valores de canal; `tests/audit/test_noise_end_to_end.py` | MITIGATED |
| E2/M4 | low | `level_a.py:203`; docstring `replication.py:3-7` | A_swap e A_orig com pareamento parcial; a docstring afirma CRN em todos os níveis | `pooled_own_design.csv` (não elegíveis discordantes) | RNG de sabotagem separado no A_swap; corrigir a docstring | OPEN |
| M1 | low | `sequence_net.py:355` | limiar F ≥ 0,5 inclui estados separáveis, salvo por arredondamento | [rev] | patch § 2.2 | OPEN |
| M2 | low | `analyze_replication.py:113-123` | IC de `Ts_elig` usa só cenários com elegíveis; `seeds` engana | `pooled_own_design.csv` (`share_scen_no_elig`) | reportar n efetivo e IC por razão (bootstrap) | MITIGATED (A6) |
| M3 | low | `analyze_replication.py:123` | `elig_share` divide por 100 fixo | leitura | dividir por `n_req` | OPEN |
| M5 | info | `sequence_net.py:302-308` | `decision` ≠ `triggered` | [rev] | rótulos separados no IDS | OPEN |
| M6/F12 | low | `sequence_net.py:267-281` | teardown e FAIL_SWAP oniscientes | leitura | sinalização com atraso no framework | OPEN |
| F7/F8/F11/F13/F14 | low | ver A4 | dark counts e janela; enlace < 0,1 km; `eg_fail` em TIMEOUT; `t_coherence_s=None` derruba a execução; `count_rate` | ver A4 | ver A4; patch § 2.3 para F13 | OPEN |
| S1 | info | `protocols.py:112` | sucesso do swap é uma moeda exógena | leitura | declarar como abstração | — |
| V1 | — | `external/…` | repositório original sem dados; reprodução de valores impossível | [rev] | digitalizar a Fig. 3 e comparar estatisticamente | NOT_VERIFIED |
| V2 | — | `results/raw/monitoring`, `results/raw/exp_*` | proveniência não verificada (sem manifesto, não regenerados) | — | regenerar após P2 | NOT_VERIFIED |

## 2. Patches propostos (não aplicados)

Os patches não foram aplicados porque mudariam o hash de `src/`, desalinhando o código dos dados brutos existentes. Aplicar só após `git init` e com uma campanha de regeneração planejada.

### 2.1 F1: timestamp de nascimento antes do `super()`

```diff
--- a/src/qra/quantum/protocols.py
+++ b/src/qra/quantum/protocols.py
@@ class QraBarretKokA(BarretKokA):
     def _entanglement_succeed(self):
-        super()._entanglement_succeed()
         ctx = ctx_of(self)
+        if ctx is not None and ctx.noise is not None:
+            # the pair is born at the click: set the clock BEFORE super() triggers the RM update
+            self.memory._qra_last_update = getattr(self, "_qra_click_time", self.owner.timeline.now())
+        super()._entanglement_succeed()
         if ctx is not None:
             now = self.owner.timeline.now()
-            born = getattr(self, "_qra_click_time", now)
             if ctx.noise is not None:
-                self.memory._qra_last_update = born
                 ctx.noise.decohere(self.memory, now)
             ctx.on_generation(self, True)
```

Teste de aceitação: `scripts/audit/check_f1_stale_timestamp.py`. Fotônico deve dar F = 0,92 em todas as requisições, nos dois espaçamentos. **Validado por monkeypatch** sem editar `src/` (`scripts/audit/check_f1_patch.py`): F = 0,9199 nas 5 requisições, com slot de 2 ms e de 100 ms, igual ao gerador rápido.

### 2.2 M1: limiar de utilidade estrito

```diff
--- a/src/qra/experiments/sequence_net.py
+++ b/src/qra/experiments/sequence_net.py
-        s["above_threshold"] = int(summ["F_phi_plus"] >= self.fidelity_threshold)
+        # F = 0.5 is reachable by separable states: require strictly more (with numerical margin)
+        s["above_threshold"] = int(summ["F_phi_plus"] > self.fidelity_threshold + 1e-9)
```

### 2.3 F13: `t_coherence_s=None`

```diff
-    if spec.hw.t_coherence_s > 0 or spec.hw.gate_fidelity < 1 or spec.hw.meas_fidelity < 1:
+    if (spec.hw.t_coherence_s or 0) > 0 or spec.hw.gate_fidelity < 1 or spec.hw.meas_fidelity < 1:
```

### 2.4 P2/P3: manifesto e chave de cache por cenário

Gravar, junto de cada `*.csv.gz`, um `*.json` com `source_hash()`, a config resolvida (`HardwareProfile` completo), a semente, o nível, os parâmetros e as versões. O teste de cache passa a ser "o arquivo existe **e** o hash do manifesto confere". Um esboço da chave está em `docs/ids/05_publication_and_reproducibility.md` § 3.

## 3. Classificação dos gates

| gate | escopo | status | motivo principal |
|---|---|---|---|
| A1 | inventário e proveniência | **PASS_WITH_LIMITATIONS** | reprodutível com o código atual (exceto 28 arquivos); sem git; manifestos ausentes (P1, P2) |
| A2 | equivalência com o original | **PASS_WITH_LIMITATIONS** | comportamento reproduzido (A_orig); A_swap com comparabilidade limitada; valores NOT_VERIFIED (V1); E1 |
| A3 | swapping | **PASS** | referência independente (36 casos matriciais + Born); 16/16 mutantes mortos |
| A4 | física e hardware | **PASS_WITH_LIMITATIONS**; perfil "NV realista": **FAIL** como alegação | unidades, geração e sanidade corretas; F2 confirmado; F3/F4 arquitetura; F1 latente |
| A5 | ataque e métricas | **PASS** | invariantes confirmados nos dados e em execução; M1–M8 menores |
| A6 | estatística | **PASS_WITH_LIMITATIONS** | números conferem; comparação entre níveis não pareada (ST1); ST2; poder por ponto |
| A7 | observabilidade | **FAIL** (avaliação de detecção existente); classificação concluída | L1–L4 |
| Gate 1 original (swap A—R—B) | — | **PASS** | A3 |
| Gate 2 original (multi-hop) | — | **PASS** | A3 (cadeia A—R1—R2—B independente) |
| Gate 3 original (física) | — | **PASS_WITH_LIMITATIONS** | A4 |
| Gate 4 original (QBHA) | — | **PASS** | A5 |
| Gate 5 original (comparação de níveis) | — | **PASS_WITH_LIMITATIONS** | A6-ST1, ST2 |
| Gate 6 original (expansões e monitoramento) | — | expansões **NOT_VERIFIED** (proveniência); monitoramento **FAIL** (A7) | — |
| Gate 7 original (artigo) | — | **NOT_VERIFIED** (não compilado) e exige revisões (`00_executive_verdict.md` § 2) | — |

## 4. Status após o sprint de correções (2026-11-16/17)

As seções 1–3 acima são o registro da auditoria de 2026-11-02 e ficam inalteradas. Esta seção registra o que foi feito depois, com a evidência de cada item. Status novos: **FIXED** (corrigido no código ou nos documentos, com teste ou script), **FIXED (opt-in)** (corrigido por uma opção nova, desligada por padrão para manter os dados legados bit a bit), **SUPERSEDED** (substituído por outra avaliação; o resultado antigo fica com ressalva), **PARTIAL**.

Commits em `main` (git iniciado em 2026-11-16): `00a93da` linha de base; tags `campaign-2026-11-16` (braços do P1) e `campaign-mvp-2026-11-17` (campanha MVP do IDS). Identidade legada: `scripts/audit/repro_subset.py --levels B_crn C` dá 12/12 idênticos depois de todas as mudanças de `src/` (log: `results/audit/repro_subset_after_sprint.log`).

| ID | status | evidência |
|---|---|---|
| P1 | FIXED | repositório git, um commit por mudança, tag por campanha |
| P2 | FIXED (dados novos) | `src/qra/metrics/provenance.py`: manifesto por arquivo de saída com chave sha256(spec ‖ hash de `src/` ‖ versões) e hash dos dados; manifestos de campanha com carimbo de tempo (commit `7137b31`; `docs/provenance.md`). Os dados legados continuam sem manifesto por arquivo (inventário de hashes em `results/audit/00_baseline_hashes.csv`) |
| P3 | FIXED | cache por chave de conteúdo: `valid`/`stale`/`corrupt`/`legacy`; legado só com `QRA_ALLOW_LEGACY_CACHE=1` (`tests/test_provenance.py`) |
| P4 | FIXED | 28 arquivos substituídos, originais preservados (`results/audit/replaced_stale_A_orig/`, commit `0cc7ef4`); só o ponto er0.3 n=96 muda; `claims_mismatch = []` |
| P5 | FIXED | `scripts/make_paper_tables.py` gera `paper/tables/*.tex`; o artigo usa `\input` (commit `70cdb20`) |
| F1 | FIXED | commit `32f0ae5`; `tests/test_regressions.py` (falha sem o patch) |
| F2 | FIXED (opt-in) | perfil `configs/nv_phenom_v2.yaml` com taxas da fonte e convenção documentada (`docs/physical_parameters_v2.md`); o perfil v1 (`realistic.yaml`) fica como histórico, com as métricas de qualidade marcadas assim no relatório e no artigo |
| F3, F3b | FIXED (opt-in) | `noise_model: rozpedek`: a₀/b₀ por tentativa nas memórias armazenadas do nó que tenta (contagem n_ef), a₁/b₁ por tempo (`tests/test_physics_v2.py`) |
| F3c | FIXED (opt-in) | `meas_error_model: depolarizing` ⇒ inversão (1 − F_m)/2, conforme o Ap. B |
| F4 | FIXED (opt-in) | `optical_interfaces_per_node: 1` serializa as tentativas por nó; transferência elétron→¹³C com F_g² nos nós intermediários. Um defeito de reservas sobrepostas, achado na revisão adversarial, foi corrigido antes do commit |
| F10 | FIXED (v2) | cutoff de 50 ms derivado de F alvo para 2 saltos (análise e varredura em `docs/physical_parameters_v2.md`); v1 inalterado |
| S3/F6 | FIXED (opt-in) | `readout_noise_mode: channel` aplica o erro de leitura como canal de Pauli médio (usado no v2) |
| ST1 | FIXED | tabela pareada no subconjunto de C (`pooled_matched_C_subset.csv`, `paper/tables/matched.tex`); braço B-crn com p_swap = 1 (240 cenários): T_p idêntico ao de C (99,80 %), T_s 0,312 [0,230; 0,395]. A diferença B → C em T_p vem de p_swap, não da física |
| ST2 | FIXED | relatório e artigo afirmam só sinal e tendência com o tamanho; a inversão persiste com a flag correta (grade 9,8, BA1 12,5 p.p. contra 22–33) |
| E1 | FIXED | `scripts/audit/recompute_A_orig_eligibility.py`: condicional 20,1 [19,4; 20,8] p.p.; não expostas 0,006 [−0,030; 0,042]. Os +0,12 p.p. eram erro de classificação |
| E2/M4 | PARTIAL | docstring corrigida (NAC exato só em B_crn, B_crn_p1 e C*); RNG de sabotagem separado no A_swap não implementado |
| M1 | FIXED | commit `24d10c8` (0 de 984 000 registros mudam) |
| F13 | FIXED | commit `b3b9f75` |
| M5 | FIXED (IDS) | o log de eventos separa `g0_decided` de `g0_executed`; os rótulos do IDS usam a ação executada |
| M6/F12 | FIXED (opt-in) | `signalling="causal"`: desfecho conhecido pela origem após o atraso de fibra; teardown propagado por nó (`tests/test_signalling.py`) |
| L1–L4 | SUPERSEDED | o monitoramento antigo fica com ressalva explícita (relatório §4b, artigo §Monitoring) e não é citado como evidência. A avaliação nova (framework de IDS, campanha MVP) tem início sorteado com prior estacionário (L1), cada par medido uma vez e consumido (L2), detecção e falso alarme medidos nas mesmas janelas dos mesmos cenários de teste, com limiares escolhidos na validação (L3) e nenhuma taxa verdadeira nas vistas; o validador verifica ausência de verdade de campo por nome e por valor (L4) |
| F5, F7, F8, F9, F11, F14, M3 | OPEN | não tratados neste sprint |
| V1 | NOT_VERIFIED | sem dados originais |
| V2 | NOT_VERIFIED | monitoramento e expansões antigos não foram regenerados; o artigo marca as expansões como não reverificadas |

**Gates após o sprint:** A1 → **PASS** para dados novos (legado: PASS_WITH_LIMITATIONS); A4 → perfil `nv_phenom_v2` **PASS_WITH_LIMITATIONS** (fenomenológico, combinação de parâmetros não demonstrada); A6 → **PASS_WITH_LIMITATIONS** (ST1/ST2 resolvidos; poder por ponto continua baixo); A7 → avaliação antiga continua **FAIL**, substituída pela do framework (resultado na campanha MVP, `docs/ids/08_mvp_results.md`).
