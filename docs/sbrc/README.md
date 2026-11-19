# Artigo SBRC: detecção, localização e mitigação de QBHA em malha fechada

Branch `sbrc-mitigation` (a partir de `ids-benchmark@5a943eb`); protocolo congelado na tag `sbrc-protocol-v1`.

| documento | conteúdo |
|---|---|
| `00_inventory.md` | ponto de partida, o que foi reaproveitado (commit, arquivo), fontes primárias e edital |
| `01_architecture.md` | ciclo de controle, mensagens, verificação de pares, atrasos, confiança, política |
| `02_protocol.md` | perguntas, hipóteses, desenho, calibração, métricas, pilotos e decisões, execução |
| `03_nv_profile.md` | auditoria do perfil NV contra fontes primárias e experimentos de três nós |
| `04_report.md` | relatório curto: respostas, resultados negativos, divergências e pendências |

## Reprodução

Ambiente: `uv` + Python 3.12, SeQUeNCe 1.3.1 (`pyproject.toml`); Windows 11, 7 processos.

```
python -m pytest -q                                   # suíte completa (inclui tests/test_control_plane.py)
python scripts/sbrc/nv_chain_check.py                 # cadeia curta NV (Tabela 1 do artigo)
python scripts/sbrc/run_final.py --workers 7          # campanha final (retomável; inclui r1r2_tie, desvio D-final-1)
python scripts/sbrc/run_campaign.py configs/sbrc/final/core.yaml --out results/sbrc/final/core \
       --thresholds results/sbrc/final/thresholds.json --only-pending-count   # completude de um bloco
python scripts/sbrc/analyze.py --roots results/sbrc/final/core results/sbrc/final/diag results/sbrc/final/r1r2 \
       results/sbrc/final/sens results/sbrc/final/r1r2_tie --thresholds results/sbrc/final/thresholds.json \
       --calib results/sbrc/final/calib --out results/sbrc/final/analysis --workers 7 [--reuse <análise anterior>]
python scripts/sbrc/forward_fit.py results/sbrc/final/calib results/sbrc/final/diag --out results/sbrc/final/analysis/forward_fit.csv
python scripts/sbrc/figures.py --analysis results/sbrc/final/analysis --out paper/sbrc/figures
python scripts/sbrc/paper_numbers.py --analysis results/sbrc/final/analysis --out paper/sbrc/generated/numbers.tex --check paper/sbrc/main.tex
python scripts/sbrc/build_overleaf.py                 # paper/sbrc/dist/sbrc_overleaf.zip (main.tex na raiz)
```

Saídas brutas por cenário (`results/sbrc/<campanha>/scenario=<id>/`) não vão para o git: são regeneráveis pela chave de conteúdo em `scenario.json`; o inventário SHA-256 de cada bloco fica em `results/sbrc/final/<bloco>/inventory.csv`.
