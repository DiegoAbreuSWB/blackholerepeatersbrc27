# Substituição dos 28 arquivos A_orig defasados (achado de auditoria P1/E1)

## O que foi feito (2026-11-16)

- Os arquivos `results/raw/replication/A_orig/er0.3_n96_s{0..26,28}.csv.gz` tinham sido gerados por uma versão anterior de `src/qra/experiments/level_a.py`. A auditoria mostrou isso: 28 de 28 divergem da regeneração com o código de 02/11, enquanto ~500 outros cenários são idênticos bit a bit (`docs/audit/01_inventory_provenance.md` §3).
- Os 28 arquivos originais foram copiados para `old/`, e a cópia foi verificada contra o hash da linha de base (`results/audit/00_baseline_hashes.csv`). Depois foram regenerados com o código atual, via `replication._task`, com manifesto por arquivo (`*.manifest.json`).
- `replacement_log.csv` registra, para cada arquivo:
  - os hashes antigo e novo;
  - os sucessos totais antes e depois (4 737 → 4 700 somando os 28 arquivos);
  - `identical_to_audit_regeneration = True` em 28/28: o arquivo novo é idêntico ao regenerado de forma independente durante a auditoria.
- `before/` guarda cópias das estatísticas **antes** da substituição. Depois da substituição foram reexecutados:
  - `scripts/audit/recompute_stats.py`, com log em `../recompute_stats_after_replacement.log`;
  - `scripts/analyze_replication.py`, com log em `../analyze_replication_after_replacement.log`.

## Efeito (antes → depois)

| quantidade | antes | depois |
|---|---|---|
| A_orig, Ts agregado (p.p.) | 0,2745 [0,2360; 0,3129] | 0,2746 [0,2361; 0,3130] |
| A_orig, Ts condicional à elegibilidade (flag de análise) | 17,22 | 17,20 [16,38; 18,03] |
| A_orig er0.3 (série), Ts | 0,3156 | 0,3163 |
| A_orig er0.3 n=96, Ts (pareado) | 0,085 [−0,099; 0,269] | 0,090 [−0,107; 0,287] |
| A_orig er0.3 n=96, Ts elegível | 32,4 | 26,7 |
| A_orig er0.3 n=96, Ts não pareado (estimador do artigo original) | 0,18 [−0,82; 1,18] | 0,00 [−1,02; 1,02] |
| pontos com IC excluindo 0 (A_orig) | 22/56 | 22/56 |
| `claims_mismatch` (afirmações do relatório vs. recálculo) | [] | [] |

Conclusão: nenhuma afirmação do relatório muda. As diferenças ficam todas dentro da 3ª casa decimal dos agregados. O único ponto afetado é er0.3 n=96.

## Elegibilidade/exposição em A_orig (achado E1)

`scripts/audit/recompute_A_orig_eligibility.py` produz `results/audit/stats/A_orig_eligibility_recomputed.{csv,json}`. Ele mede a exposição com a definição do próprio modelo:
- `eligible_route`, gravado por `level_a.simulate_orig` no braço de ataque;
- usa a rota `nx.shortest_path` do modelo original;
- inclui o destino atacante;
- exige pelo menos 2 saltos.

| definição | requisições expostas | efeito condicional (p.p.) | efeito nas não expostas (p.p.) |
|---|---|---|---|
| flag de análise antiga (`eligible`, rota HopRouting, só interiores) | 9 985 | 17,20 [16,38; 18,03] | 0,12 (relatado) |
| flag do modelo (`eligible_route` ∧ saltos ≥ 2) | 14 979 | **20,11 [19,43; 20,81]** | **0,006 [−0,030; 0,042]** |

Concordância entre as classificações: 99,4 % das 1 120 000 requisições. Os IC são *bootstrap* de 4 000 réplicas, reamostrando sementes.

Consequência: o efeito de "+0,12 p.p. nas não elegíveis" do relatório era **erro de classificação**. A flag antiga não via o atacante no papel de destino nem a rota real do modelo. Ele não indica acoplamento por estoque compartilhado de EPR. Com a definição correta, o efeito fora da rota é nulo.
