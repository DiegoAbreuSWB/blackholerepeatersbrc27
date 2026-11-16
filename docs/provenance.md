# Proveniência dos resultados

## Esquema atual (a partir do commit que introduz este arquivo)

| elemento | onde | conteúdo |
|---|---|---|
| controle de versão | git (`main`) | todo código, testes, configs, docs, resultados processados e figuras; `results/raw/` fica fora do git (grande e regenerável) |
| manifesto por saída | `<arquivo>.manifest.json` ao lado de cada `*.csv.gz` bruto | `key` = SHA-256(spec canônica ‖ hash de `src/` ‖ versões de Python e pacotes); `spec` completa (inclui o `HardwareProfile` resolvido); `data_sha256` do arquivo; carimbo de tempo, plataforma, comando, tempo de parede, motivo de recomputação |
| cache | `qra.metrics.provenance.cache_status` | um resultado só é reaproveitado se o manifesto existe, a chave confere com a execução pedida e o hash dos dados confere. Estados: `valid`, `stale` (outro código ou outra spec), `corrupt` (dados alterados), `legacy` (sem manifesto), `missing` |
| dados legados | arquivos sem manifesto | reaproveitados **somente** com `QRA_ALLOW_LEGACY_CACHE=1`; por padrão são recomputados |
| manifesto de campanha | `manifest_<campanha>_<UTC>.json` | um por invocação dos scripts de lote; nunca sobrescrito |

Consequência deliberada: qualquer mudança em `src/` muda a chave e invalida o cache inteiro. Reprodutibilidade tem prioridade sobre custo; uma campanha deve fixar um commit (tag) antes de rodar.

## Dados legados (gerados antes deste esquema, 01–02/11/2026)

- `results/raw/replication/{A_orig, A_swap, B, B_crn, C}`, `results/raw/monitoring/*`, `results/raw/exp_*`: sem manifesto por arquivo.
- Inventário SHA-256 de todos os arquivos em `results/audit/00_baseline_hashes.csv` (antes da auditoria) e `99_post_audit_hashes.csv` (depois).
- Evidência de reprodutibilidade (auditoria, `docs/audit/01_inventory_provenance.md` §3): ~500 cenários regenerados bit a bit com o código de 02/11; os 28 arquivos `A_orig/er0.3_n96_s{0..26,28}` vinham de uma versão anterior de `level_a.py` e foram substituídos (ver abaixo).
- Os patches F1, M1 e F13 (commits `32f0ae5`, `24d10c8`, `b3b9f75`) não alteram nenhum desses resultados: F1 só afeta geração fotônica com ruído (nunca usada nos lotes); M1 reclassifica 0 de 984 000 registros; F13 só evita um erro.

## Substituição dos 28 arquivos A_orig defasados

Ver `results/audit/replaced_stale_A_orig/README.md` (arquivos antigos preservados, novos com manifesto, efeito nas estatísticas antes/depois).
