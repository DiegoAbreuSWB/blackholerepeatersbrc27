# A1 — Inventário, proveniência e ambiente

Auditoria independente executada em 2026-11-02. Os relatórios anteriores (`docs/*.md`, `paper/main.tex`) foram tratados como **alegações**, não como evidência. Nenhum arquivo de `src/`, `configs/`, `results/raw/`, `results/processed/` ou `paper/` foi alterado. Tudo o que a auditoria produziu está em `docs/audit/`, `scripts/audit/`, `tests/audit/` e `results/audit/`.

**Conflito de interesse declarado:** o código auditado foi escrito por uma sessão anterior do mesmo assistente. Para reduzir o viés de ancoragem, três revisões de código foram feitas por agentes sem acesso às conclusões anteriores: modelo original (A2), física (A4) e ataque/métricas (A5). Elas receberam só o código e as perguntas. Todo achado delas citado aqui foi **reconferido por execução própria** ou está marcado como "relatado pelo revisor, não reexecutado".

## 1. Repositório e ambiente

| item | valor | evidência |
|---|---|---|
| controle de versão | **nenhum**: o projeto não é repositório git, então não há branch, HEAD nem `git status` | `git` não encontra repositório |
| código original (somente leitura, nunca executado) | `external/Black-Hole-Quantum-Attack`, commit `809522ad7d7f` (2025-01-30) | `git log -1` |
| Python | 3.12.14 (MSC v.1944, x64), uv venv em `.venv` | `python -c "import sys"` |
| SeQUeNCe | 1.3.1 (pacote `sequence`) | `importlib.metadata` |
| demais | numpy 2.5.4, scipy 1.18.1, networkx 3.7, pandas 3.1.0, matplotlib 3.11.2, pytest 9.2.0, pyyaml 6.0.3 | idem |
| SO | Windows 11 Enterprise 10.0.26100 | manifestos |
| hash atual de `src/` | `4c4944c5e3baa123…` (SHA-256 de todos os `src/**/*.py`, `qra.metrics.provenance.source_hash`) | `results/audit/00_baseline_hashes.csv` |
| inventário congelado antes da auditoria | 45 669 arquivos com SHA-256, tamanho e mtime | `results/audit/00_baseline_hashes.csv` (gerado por `scripts/audit/hash_inventory.py`) |

**Scripts de execução:**
- `scripts/reproduce_original.py`: A_orig e A_swap.
- `scripts/run_experiments.py`: lotes por *shard*.
- `scripts/analyze_replication.py`: análise.
- `scripts/run_monitoring.py`, `run_expansions.py`, `run_routing_defense.py`, `validate_swapping.py`, `validate_multihop.py`.

## 2. Manifestos e proveniência dos dados brutos

| conjunto bruto | arquivos | gerado em (mtime local) | manifesto | hash de código registrado |
|---|---|---|---|---|
| `replication/A_orig` | 11 200 | 01/11 23:41 → 02/11 09:32 | `manifest_A_orig_A_swap.json` (23:28) | `cfe8b7fc…`, **diferente** do código atual |
| `replication/A_swap` | 11 200 | 01/11 23:44 → 23:57 | o mesmo | `cfe8b7fc…` |
| `replication/B` | 1 680 | 01/11 23:55 → 02/11 01:10 | **nenhum** (sobrescrito) | — |
| `replication/B_crn` | 1 680 | 02/11 03:19 → 04:54 | **nenhum** (sobrescrito) | — |
| `replication/C` | 240 | 02/11 01:25 → 03:25 | **nenhum** (sobrescrito) | — |
| `monitoring/*` | 450 (150 execuções × 3 arquivos) | 02/11 00:00 → 05:15 | **nenhum** | — |
| `exp_*` (expansões) | 19 070 | 02/11 05:15 → 07:21 | **nenhum** | — |
| routing defense | processado apenas | 02/11 00:10 | **nenhum** | — |

**Achados de proveniência:**

- **P1 (high): não há controle de versão.** As versões intermediárias do código que produziram cada lote não podem ser recuperadas. Só existe o estado final.
- **P2 (high): o manifesto do lote principal é sobrescrito a cada invocação.** `scripts/run_experiments.py:59` grava sempre `manifest_run_experiments.json`. O arquivo atual só registra a última execução (`--only A_orig2`). Os lotes B, B_crn e C ficaram sem manifesto. `run_monitoring.py`, `run_expansions.py` e `run_routing_defense.py` não gravam manifesto nenhum.
- **P3 (medium): o cache de resultados é indexado só pelo caminho do arquivo** (`replication.py:151-153`, `monitoring/experiment.py:33-35`). Não entram hash de código nem parâmetros. Um arquivo antigo é reaproveitado em silêncio.
- **P4 (medium, confirmado): 28 arquivos A_orig foram produzidos por uma versão anterior de `level_a.py`.** São `er0.3_n96`, sementes 0–26 e 28. Os arquivos foram gravados entre 23:41:19 e 23:42:26, logo após a edição de `level_a.py` às 23:40:47, que trocou o RNG escalar numpy por `random.Random`. Foram reaproveitados como "cached" quando o lote recomeçou. Regenerados com o código atual, 28/28 diferem: mesmos pares e saltos, desfechos diferentes, sucessos ±18 em 200. Arquivos: `results/audit/repro_level_a/comparison.csv`. Impacto: 28 de 11 200 cenários (0,25 %). Os dois RNGs são válidos e o modelo é o mesmo, então o efeito estatístico é desprezível; o defeito é de reprodutibilidade.
- **P5 (medium): os números agregados das tabelas principais não vêm de nenhum script.** É o caso de `docs/replication_report.md:12-18` e `paper/main.tex:72-76`. `analyze_replication.py` só produz resumos por ponto, sem agregado por nível, e os valores foram calculados fora de script. A auditoria recomputou todos a partir dos brutos (§ 4) e deixou o script que os regenera: `scripts/audit/recompute_stats.py`.

## 3. Reprodução determinística com o código atual

`scripts/audit/repro_subset.py` e `scripts/audit/repro_level_a_sample.py` regeneram cenários em `results/audit/repro*/` e comparam coluna a coluna com os brutos guardados, sem tocar neles.

| subconjunto | cenários | idênticos bit a bit | observação |
|---|---|---|---|
| A_orig (7 séries × n∈{12,96} × sementes {0,150}) | 28 | 27 | o divergente é `er0.3_n96_s0`, um dos 28 de P4 |
| A_orig, amostra aleatória (semente 2026) | 200 | **200** | — |
| A_orig, os 28 suspeitos de P4 | 28 | **0** | confirma P4 |
| A_swap (subconjunto + amostra aleatória) | 228 | **228** | — |
| B (7 séries n=12 s0 + grade n=24 s1) | 8 | **8** | gerado antes da última edição de `sequence_net.py`; reproduz mesmo assim |
| B_crn (idem) | 8 | **8** | — |
| C (grade/BA3/ER0.3 n=12 s0; ER0.3 n=24 s3) | 4 | **4** | — |

**Determinismo:** o mesmo cenário em processos novos, com `PYTHONHASHSEED` em {padrão, 1, 2}, dá o mesmo digest (`scripts/audit/determinism_check.py`).

**Comparações descartadas por defeito da ferramenta de auditoria:** duas comparações iniciais acusaram falsas diferenças. Uma vinha de NaN contra NaN em colunas de texto; a outra, do rótulo de série `ba3.0`. As duas ferramentas foram corrigidas e as comparações refeitas antes de qualquer conclusão.

## 4. Regeneração de tabelas sem números editados à mão

`scripts/audit/recompute_stats.py` foi escrito sem importar nada de `analyze_replication.py`. Ele recomputa a tabela principal a partir dos 26 000 arquivos brutos. Resultado em `results/audit/stats/claims_vs_recomputed.csv`: **45/45 quantidades conferem**. São T_p, T_a, T_s, IC, DP, fração negativa e efeito condicional, para os cinco níveis, com tolerância de arredondamento. O efeito condicional relatado é o estimador de razão (ponderado). Esse estimador não era identificado no artigo e não tinha IC; os ICs foram acrescentados em `06_statistical_reproducibility.md`.

As figuras (`results/figures/*.png`) são geradas por `analyze_replication.py` a partir de `results/processed/*`, que por sua vez vêm dos brutos. Não há figura editada à mão. As tabelas do artigo, porém, foram transcritas manualmente (P5).

## 5. Mapa de rastreabilidade

| alegação | teste | função / classe | config | script | saída bruta | relatório / figura |
|---|---|---|---|---|---|---|
| swapping é uma BSM real e bate com referência independente | `tests/test_swapping_physics.py`; `tests/audit/test_independent_swap_reference.py` | `EntanglementSwappingA/B_Circuit` (SeQUeNCe), `qra.quantum.protocols.QraSwappingA._run` | — | `scripts/validate_swapping.py` | `results/validation/swapping_validation.csv` | `docs/swapping_validation_report.md`; `03_…md` |
| cadeia multi-hop correta | `tests/test_multihop_swapping.py`; teste de cadeia em `tests/audit/test_independent_swap_reference.py` | `sequence_net.run_sequence` | `HardwareProfile` | `scripts/validate_multihop.py` | `results/validation/multihop_*` | `docs/multihop_validation_report.md` |
| decoerência e ruído de BSM corretos | `tests/test_memory_decoherence.py`; `tests/audit/test_noise_end_to_end.py` | `physical.noise.pauli_idle_probs`, `NoiseModel.decohere`, `apply_two_qubit_depolarizing` | `realistic.yaml` | `scripts/audit/physics_checks.py` | `results/audit/physics/*` | `04_…md` |
| gerador BK rápido ≡ fotônico | `test_fast_bk_matches_photonic_bk` | `quantum.fast_generation` | `realistic.yaml` | `physics_checks.py regimes` | `results/audit/physics/regime_*` | `04_…md` |
| QBHA só age em swap elegível | `tests/test_black_hole_attack.py`; `tests/audit/test_attack_invariants.py` | `attacks.qbha.QBHAPolicy.eligible/decide`; `QraSwappingA._run` | `RunSpec.policies` | `scripts/audit/attack_data_checks.py` | `results/raw/replication/{B,B_crn,C}` | `05_…md` |
| T_s agregado ≈ 0,2–0,35 p.p.; ≈ 30 p.p. em elegíveis | — | `replication.run_level`, `eligible_flags` | `LEVEL_PROFILES` | `run_experiments.py` → `scripts/audit/recompute_stats.py` | `results/raw/replication/*` | `replication_report.md:12-18`; `paper/main.tex:72-76`; `06_…md` |
| estimador não pareado explica a Fig. 3 | — | `analyze_replication.unpaired_original` | — | `recompute_stats.py` §6 | `A_orig` | `replication_unpaired_vs_paired.png` |
| custos do ataque (sucesso, desperdício, latência) | — | `RequestController` | — | `scripts/audit/attack_costs.py` | `B_crn`, `C` | `replication_report.md` §3 |
| detecção por monitoramento | — (sem testes) | `monitoring.detectors`, `run_monitoring.evaluate` | `ideal.yaml` | `run_monitoring.py` | `results/raw/monitoring` | `replication_report.md` §4b; `07_…md` |

## 6. Faltas

- **Código-fonte das versões intermediárias:** irrecuperável (P1). Não dá para atribuir hash de código a B, B_crn, C, monitoramento e expansões. Para B, B_crn, C e A_swap, a reprodução com o código atual (§ 3) mostra que ele gera exatamente os mesmos dados no subconjunto testado. Para monitoramento e expansões a reprodução **não foi executada**: elas ficam NOT_VERIFIED quanto à proveniência.
- **Dados de resultado do artigo original:** não existem. `Simulations_Data/` e `Graphics/` contêm só `.gitkeep`, e os notebooks não têm saídas gravadas (A2).

**Status do gate A1: PASS_WITH_LIMITATIONS.** Os dados são reprodutíveis com o código atual, exceto 28 arquivos, mas a proveniência é fraca (P1, P2, P3, P5).
