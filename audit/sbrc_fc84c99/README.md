# Auditoria SBRC — base `fc84c99` (2026-11-20)

Auditoria pontual da campanha final SBRC (branch `sbrc-mitigation`, protocolo `sbrc-protocol-v1`), feita sem nenhuma
simulação nova. Os dados brutos, `results/sbrc/final/analysis/`, `paper/sbrc/` e `paper/sbrc/dist/` ficaram intactos.

| caminho | conteúdo |
|---|---|
| `RELATORIO_AUDITORIA_SBRC.md` | relatório: verificações, correções, afirmações, comandos, respostas |
| `TABELAS_AUDITORIA.md` | tabelas por célula com contagens k/N, denominadores, falsos alarmes e métricas (geradas dos CSV) |
| `tables/*.csv` | saídas dos scripts de auditoria (`scripts/sbrc/audit_*.py`) |
| `analysis_v2/*.csv` | análise corrigida (`LOOP_VERSION = 2`); os `.pkl` são regeneráveis e `scenarios.csv` é idêntico ao de `results/sbrc/final/analysis/`: ficam fora do git |
| `paper/` | cópia do manuscrito com os números corrigidos e os ajustes factuais (`scripts/sbrc/audit_patch_paper.py`) |
| `dist/sbrc_overleaf_auditoria_fc84c99.zip` | pacote Overleaf correspondente aos resultados conferidos (`main.tex` na raiz) |
| `dist/main.pdf` | PDF compilado do pacote (TeX Live 2026, 14 páginas) |
| `logs/` | HEAD verificado, reprodução das tabelas de fc84c99, logs da análise e dos testes |

Pacote: `sbrc_overleaf_auditoria_fc84c99.zip`, sha256
`344a29d475b89ecfae8f9b412b7e86c50c9f51f53943b2a295c564c711f18fe2`; `main.pdf` sha256
`d46582411f0082a6021f010e55b087a449defa336d7f643be97707b14e3b8691`. Gerado por `scripts/sbrc/build_overleaf.py` e
`compile_pdf.py` a partir de `paper/` (comandos no relatório, §11).
