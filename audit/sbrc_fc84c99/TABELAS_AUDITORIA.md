# Tabelas da auditoria SBRC (base fc84c99, análise corrigida `analysis_v2`)

Geradas por `scripts/sbrc/audit_render.py` a partir dos CSV em `tables/` (nenhum número transcrito à mão).

## 1. População

Fonte: `tables/pop_totals.csv`

| split | campaign | n |
|---|---|---|
| calibração | sbrc_final_calib | 480 |
| calibração | sbrc_final_calib_b05 | 60 |
| calibração | sbrc_final_calib_r1r2 | 30 |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | 120 |
| teste | sbrc_final_core | 1440 |
| teste | sbrc_final_diag | 960 |
| teste | sbrc_final_r1r2 | 216 |
| teste | sbrc_final_sens | 220 |

## 1. Inventário de cenários (calibração, teste, exploratório)

Fonte: `tables/pop_inventory.csv`

| split | campaign | family | exposure | kind | variant | target | intensity_kind | mode | view | diagnose | report_policy | channel | budget | n | p_f | seeds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| calibração | sbrc_final_calib | ba | diag | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 240 | 0,0.1,0.2,0.3 | 3000-3059 (60) |
| calibração | sbrc_final_calib | ba | low | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 240 | 0,0.1,0.2,0.3 | 3000-3059 (60) |
| calibração | sbrc_final_calib_b05 | ba | diag | none | clean | - | - | monitor | full | True | honest | nominal | 0.5 | 60 | 0.1 | 3000-3059 (60) |
| calibração | sbrc_final_calib_r1r2 | r1r2 | r1r2 | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 30 | 0.1 | 3000-3029 (30) |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | monitor | full | True | suppress | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | full | False | suppress | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | full | True | suppress | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | norep | False | honest | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| exploratório (D-final-1) | sbrc_final_r1r2_tie | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | norep | True | honest | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_core | ba | low | attack | abort | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | abort | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | abort | U | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | abort | U | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | abort | U= | equiparada | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | abort | U= | equiparada | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | U | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | U | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | U= | equiparada | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | attack | op | U= | equiparada | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | benign | benign_avail | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | benign | benign_avail | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | benign | benign_integ | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | benign | benign_integ | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_core | ba | low | none | clean | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | abort | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | abort | T | 1 (toda oportunidade) | oracle | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | abort | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | op | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | op | T | 1 (toda oportunidade) | oracle | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | attack | op | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | benign | benign_avail | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | benign | benign_avail | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | benign | benign_integ | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | benign | benign_integ | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_diag | ba | diag | none | clean | - | - | respond | full | True | honest | nominal | 0.2 | 80 | 0,0.1,0.2,0.3 | 2000-2019 (20) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 36 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | full | False | honest | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | abort | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 36 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | op | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.2 | 36 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | op | T | 1 (toda oportunidade) | respond | full | False | honest | nominal | 0.2 | 24 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | attack | op | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.2 | 36 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | none | clean | - | - | monitor | full | True | honest | nominal | 0.2 | 12 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_r1r2 | r1r2 | r1r2 | none | clean | - | - | respond | full | True | honest | nominal | 0.2 | 12 | 0.1 | 2000-2011 (12) |
| teste | sbrc_final_sens | ba | diag | attack | abort | T | 1 (toda oportunidade) | monitor | full | True | suppress | nominal | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | abort | T | 1 (toda oportunidade) | respond | full | True | honest | jitter | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | abort | T | 1 (toda oportunidade) | respond | full | True | suppress | nominal | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | abort | T | 1 (toda oportunidade) | respond | norep | True | honest | nominal | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | op | T | 1 (toda oportunidade) | monitor | full | True | honest | nominal | 0.5 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | op | T | 1 (toda oportunidade) | respond | full | True | honest | jitter | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | op | T | 1 (toda oportunidade) | respond | full | True | honest | nominal | 0.5 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | attack | op | T | 1 (toda oportunidade) | respond | norep | True | honest | nominal | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | none | clean | - | - | respond | full | True | honest | jitter | 0.2 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | none | clean | - | - | respond | full | True | honest | nominal | 0.5 | 20 | 0.1 | 2000-2019 (20) |
| teste | sbrc_final_sens | ba | diag | none | clean | - | - | respond | norep | True | honest | nominal | 0.2 | 20 | 0.1 | 2000-2019 (20) |

## 1. Células de ataque: contagens por braço (todas as células)

Fonte: `tables/celulas_ataque.csv`

Detecção no braço `monitor` = replay da visão completa; nos braços com resposta = alerta online. Localização = primeira localização a partir do alerta, entre os episódios com ação. `regra_atacante_F_antes_fim` = regra contra o atacante instalada numa origem do fluxo protegido antes de t_off. `protegidos_v2` = definição do protocolo §6 (corrigida); `protegidos_v1` = fc84c99. `sem_acao_gemeo_com_acao` = episódios com resposta sem ação cujo gêmeo sem resposta teve ação (intervenção anterior à primeira ação).

| campaign | exposure | variant | target | p_fail | budget | report_policy | channel | view | diagnose | mode | attacker_pos | programados | com_oportunidade | com_acao | detectados | loc_correta | loc_errada | abstencao | regra_hipotetica_antes_fim | regra_atacante_antes_fim | regra_atacante_F_antes_fim | protegidos_v2 | protegidos_v1 | com_regra_inocente | sem_acao_gemeo_com_acao | sem_acao_gemeo_com_acao_protegidos | saida_sem_oportunidade | saida_oportunidade_sem_acao | saida_nao_detectado | saida_regra_sem_protecao | saida_regra_sem_req_na_janela |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sbrc_final_core | low | abort | T | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 18 | 18 | 0 | 0 | 18 |  |  |  |  |  |  |  | 2 | 0 | 0 |  |  |
| sbrc_final_core | low | abort | T | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 18 | 18 | 0 | 0 |  | 18 | 18 | 15 | 15 | 1 | 0 | 0 | 2 | 0 | 0 | 3 | 2 |
| sbrc_final_core | low | abort | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 10 | 10 | 0 | 0 | 10 |  |  |  |  |  |  |  | 2 | 0 | 8 |  |  |
| sbrc_final_core | low | abort | T | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 10 | 10 | 0 | 0 |  | 10 | 10 | 6 | 6 | 0 | 0 | 0 | 2 | 0 | 8 | 4 | 4 |
| sbrc_final_core | low | abort | T | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 7 | 7 | 0 | 0 | 7 |  |  |  |  |  |  |  | 2 | 0 | 11 |  |  |
| sbrc_final_core | low | abort | T | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 7 | 7 | 0 | 0 |  | 7 | 7 | 6 | 6 | 0 | 0 | 0 | 2 | 0 | 11 | 1 | 1 |
| sbrc_final_core | low | abort | T | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 4 | 4 | 0 | 0 | 4 |  |  |  |  |  |  |  | 2 | 0 | 14 |  |  |
| sbrc_final_core | low | abort | T | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 4 | 4 | 0 | 0 |  | 4 | 4 | 4 | 4 | 0 | 0 | 0 | 2 | 0 | 14 | 0 | 0 |
| sbrc_final_core | low | abort | U | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 20 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_core | low | abort | U | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |
| sbrc_final_core | low | abort | U | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 18 | 17 | 1 | 0 | 17 |  |  |  |  |  |  |  | 0 | 0 | 2 |  |  |
| sbrc_final_core | low | abort | U | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 18 | 17 | 1 | 0 |  | 17 | 17 | 17 | 17 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| sbrc_final_core | low | abort | U | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 16 | 16 | 0 | 0 | 16 |  |  |  |  |  |  |  | 0 | 0 | 4 |  |  |
| sbrc_final_core | low | abort | U | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 16 | 16 | 0 | 0 |  | 16 | 16 | 16 | 16 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| sbrc_final_core | low | abort | U | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 18 | 17 | 1 | 0 | 16 |  |  |  |  |  |  |  | 0 | 0 | 2 |  |  |
| sbrc_final_core | low | abort | U | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 18 | 17 | 1 | 0 |  | 16 | 16 | 15 | 15 | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 |
| sbrc_final_core | low | abort | U= | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 17 | 17 | 0 | 0 | 17 |  |  |  |  |  |  |  | 0 | 3 | 0 |  |  |
| sbrc_final_core | low | abort | U= | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 17 | 17 | 0 | 0 |  | 17 | 17 | 17 | 17 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| sbrc_final_core | low | abort | U= | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 3 | 2 | 1 | 0 | 2 |  |  |  |  |  |  |  | 0 | 3 | 14 |  |  |
| sbrc_final_core | low | abort | U= | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 3 | 2 | 1 | 0 |  | 2 | 2 | 2 | 2 | 1 | 0 | 0 | 0 | 3 | 14 | 0 | 0 |
| sbrc_final_core | low | abort | U= | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 1 | 0 | 1 | 0 | 0 |  |  |  |  |  |  |  | 0 | 3 | 16 |  |  |
| sbrc_final_core | low | abort | U= | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 1 | 0 | 1 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 | 16 | 0 | 0 |
| sbrc_final_core | low | abort | U= | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 16 | 1 | 1 | 0 | 0 | 1 |  |  |  |  |  |  |  | 0 | 4 | 15 |  |  |
| sbrc_final_core | low | abort | U= | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 16 | 1 | 1 | 0 | 0 |  | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 15 | 0 | 0 |
| sbrc_final_core | low | op | T | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 2 | 0 | 18 |  |  |
| sbrc_final_core | low | op | T | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 18 | 0 | 0 |
| sbrc_final_core | low | op | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 2 | 0 | 18 |  |  |
| sbrc_final_core | low | op | T | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 18 | 0 | 0 |
| sbrc_final_core | low | op | T | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 2 | 0 | 18 |  |  |
| sbrc_final_core | low | op | T | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 18 | 0 | 0 |
| sbrc_final_core | low | op | T | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 18 | 18 | 1 | 0 | 1 | 0 | 0 |  |  |  |  |  |  |  | 2 | 0 | 17 |  |  |
| sbrc_final_core | low | op | T | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 1 | 0 | 1 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 17 | 0 | 0 |
| sbrc_final_core | low | op | U | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 20 |  |  |
| sbrc_final_core | low | op | U | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 |
| sbrc_final_core | low | op | U | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 1 | 0 | 1 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 19 |  |  |
| sbrc_final_core | low | op | U | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 1 | 0 | 1 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| sbrc_final_core | low | op | U | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 20 |  |  |
| sbrc_final_core | low | op | U | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 |
| sbrc_final_core | low | op | U | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 2 | 0 | 2 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 18 |  |  |
| sbrc_final_core | low | op | U | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 2 | 0 | 2 | 0 |  | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 18 | 0 | 0 |
| sbrc_final_core | low | op | U= | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 3 | 17 |  |  |
| sbrc_final_core | low | op | U= | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 17 | 0 | 0 |
| sbrc_final_core | low | op | U= | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 3 | 17 |  |  |
| sbrc_final_core | low | op | U= | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 17 | 0 | 0 |
| sbrc_final_core | low | op | U= | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 3 | 17 |  |  |
| sbrc_final_core | low | op | U= | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 17 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 17 | 0 | 0 |
| sbrc_final_core | low | op | U= | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 16 | 1 | 0 | 1 | 0 | 0 |  |  |  |  |  |  |  | 0 | 4 | 15 |  |  |
| sbrc_final_core | low | op | U= | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 16 | 1 | 0 | 1 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 4 | 15 | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 20 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_diag | diag | abort | T | 0 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 4 | 4 |  | 0 | 0 | 0 |  | 4 | 4 | 4 | 4 | 0 | 16 | 16 | 16 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 20 | 19 | 1 | 0 |  | 20 | 20 | 20 | 20 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 20 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_diag | diag | abort | T | 0.1 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 3 | 3 |  | 0 | 0 | 0 |  | 3 | 3 | 3 | 3 | 0 | 17 | 17 | 17 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 20 | 20 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 20 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_diag | diag | abort | T | 0.2 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 6 | 6 |  | 0 | 0 | 0 |  | 6 | 6 | 6 | 6 | 0 | 14 | 14 | 14 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 18 | 18 | 0 | 0 |  | 18 | 18 | 18 | 18 | 2 | 2 | 1 | 2 | 0 | 0 | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 | 20 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_diag | diag | abort | T | 0.3 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 4 | 3 |  | 0 | 0 | 0 |  | 3 | 3 | 3 | 3 | 0 | 17 | 17 | 16 | 1 |  | 0 | 0 |
| sbrc_final_diag | diag | abort | T | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 1 | 0 | 1 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 19 |  |  |
| sbrc_final_diag | diag | op | T | 0 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 4 | 4 |  | 0 | 0 | 0 |  | 4 | 4 | 4 | 4 | 0 | 16 | 16 | 16 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 1 | 0 | 1 | 0 |  | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 3 | 3 | 0 | 0 | 2 |  |  |  |  |  |  |  | 0 | 0 | 17 |  |  |
| sbrc_final_diag | diag | op | T | 0.1 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 3 | 3 |  | 0 | 0 | 0 |  | 3 | 3 | 3 | 3 | 0 | 17 | 17 | 17 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.1 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 3 | 3 | 0 | 0 |  | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.2 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 2 | 2 | 0 | 0 | 3 |  |  |  |  |  |  |  | 0 | 0 | 18 |  |  |
| sbrc_final_diag | diag | op | T | 0.2 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 6 | 6 |  | 0 | 0 | 0 |  | 6 | 6 | 6 | 6 | 0 | 14 | 14 | 14 | 0 |  | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.2 | 0.2 | honest | nominal | full | True | respond | - | 20 | 18 | 18 | 2 | 2 | 0 | 0 |  | 2 | 2 | 2 | 2 | 0 | 2 | 1 | 2 | 0 | 16 | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.3 | 0.2 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 4 | 2 | 1 | 1 | 2 |  |  |  |  |  |  |  | 0 | 0 | 16 |  |  |
| sbrc_final_diag | diag | op | T | 0.3 | 0.2 | honest | nominal | full | True | oracle | - | 20 | 4 | 3 |  | 0 | 0 | 0 |  | 3 | 3 | 3 | 3 | 0 | 17 | 17 | 16 | 1 |  | 0 | 0 |
| sbrc_final_diag | diag | op | T | 0.3 | 0.2 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 4 | 2 | 1 | 1 |  | 2 | 2 | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 16 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | False | respond | 1 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | False | respond | 2 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 1 | 12 | 12 | 12 | 12 | 12 | 0 | 0 | 12 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 2 | 12 | 12 | 12 | 12 | 12 | 0 | 0 | 12 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 3 | 12 | 12 | 12 | 12 | 12 | 0 | 0 | 12 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 1 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 2 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 3 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | False | respond | 1 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | False | respond | 2 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 1 | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 12 |  |  |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 2 | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 12 |  |  |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | monitor | 3 | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 1 |  |  |  |  |  |  |  | 0 | 0 | 12 |  |  |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 1 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 2 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| sbrc_final_r1r2 | r1r2 | op | T | 0.1 | 0.2 | honest | nominal | full | True | respond | 3 | 12 | 12 | 12 | 0 | 0 | 0 | 0 |  | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 1 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | norep | False | respond | 1 | 12 | 12 | 12 | 12 | 2 | 0 | 10 |  | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | norep | False | respond | 2 | 12 | 12 | 12 | 12 | 0 | 3 | 9 |  | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | norep | True | respond | 1 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | honest | nominal | norep | True | respond | 2 | 12 | 12 | 12 | 12 | 8 | 4 | 0 |  | 8 | 8 | 8 | 9 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | False | respond | 1 | 12 | 12 | 12 | 12 | 10 | 0 | 2 |  | 10 | 10 | 10 | 10 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | False | respond | 2 | 12 | 12 | 12 | 12 | 6 | 3 | 3 |  | 5 | 5 | 5 | 5 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | monitor | 1 | 12 | 12 | 12 | 12 | 10 | 0 | 2 | 10 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | monitor | 2 | 12 | 12 | 12 | 12 | 6 | 3 | 3 | 5 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | respond | 1 | 12 | 12 | 12 | 12 | 12 | 0 | 0 |  | 12 | 12 | 12 | 12 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_r1r2_tie | r1r2 | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | respond | 2 | 12 | 12 | 12 | 12 | 8 | 4 | 0 |  | 8 | 8 | 8 | 9 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_sens | diag | abort | T | 0.1 | 0.2 | honest | jitter | full | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_sens | diag | abort | T | 0.1 | 0.2 | honest | nominal | norep | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 20 | 20 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_sens | diag | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | monitor | - | 20 | 20 | 20 | 20 | 15 | 0 | 5 | 15 |  |  |  |  |  |  |  | 0 | 0 | 0 |  |  |
| sbrc_final_sens | diag | abort | T | 0.1 | 0.2 | suppress | nominal | full | True | respond | - | 20 | 20 | 20 | 20 | 20 | 0 | 0 |  | 20 | 20 | 20 | 20 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sbrc_final_sens | diag | op | T | 0.1 | 0.2 | honest | jitter | full | True | respond | - | 20 | 20 | 20 | 1 | 0 | 0 | 1 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| sbrc_final_sens | diag | op | T | 0.1 | 0.2 | honest | nominal | norep | True | respond | - | 20 | 20 | 20 | 3 | 2 | 0 | 1 |  | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 0 |
| sbrc_final_sens | diag | op | T | 0.1 | 0.5 | honest | nominal | full | True | monitor | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0 | 20 |  |  |
| sbrc_final_sens | diag | op | T | 0.1 | 0.5 | honest | nominal | full | True | respond | - | 20 | 20 | 20 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 |

## 2. Tabela 3: reconciliação detecção / mitigação (k/N)

Fonte: `tables/tabela3_reconciliacao.csv`

`mitigacao_pareada_itt`: denominador = episódios cujo gêmeo sem resposta teve ação (protegidos sem ação contam).

| exposure | variant | target | p_fail | deteccao | mitigacao | mitigacao_fc84c99 | N_mon_com_acao | N_resp_com_acao | resp_sem_acao_gemeo_com_acao | pre_regra_contra_atacante | pre_regra_inocente | mitigado_sem_deteccao_no_gemeo | detectado_nao_mitigado | mitigacao_pareada_itt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| diag | abort | T | 0 | 20/20 | 20/20 | 20/20 | 20 | 20 | 0 | 0 | 0 |  |  | 20/20 |
| diag | abort | T | 0.1 | 20/20 | 20/20 | 20/20 | 20 | 20 | 0 | 0 | 0 |  |  | 20/20 |
| diag | abort | T | 0.2 | 20/20 | 18/18 | 18/18 | 20 | 18 | 2 | 1 | 1 |  | 2010,2013 | 19/20 |
| diag | abort | T | 0.3 | 20/20 | 20/20 | 20/20 | 20 | 20 | 0 | 0 | 0 |  |  | 20/20 |
| diag | op | T | 0 | 1/20 | 0/20 | 1/20 | 20 | 20 | 0 | 0 | 0 |  | 2004 | 0/20 |
| diag | op | T | 0.1 | 3/20 | 2/20 | 2/20 | 20 | 20 | 0 | 0 | 0 |  | 2004 | 2/20 |
| diag | op | T | 0.2 | 2/20 | 2/18 | 2/18 | 20 | 18 | 2 | 1 | 1 |  |  | 3/20 |
| diag | op | T | 0.3 | 4/20 | 2/20 | 3/20 | 20 | 20 | 0 | 0 | 0 |  | 2004,2010 | 2/20 |
| low | abort | T | 0 | 18/18 | 15/18 | 15/18 | 18 | 18 | 0 | 0 | 0 |  | 2007,2008,2012 | 15/18 |
| low | abort | T | 0.1 | 10/18 | 6/18 | 6/18 | 18 | 18 | 0 | 0 | 0 |  | 2010,2014,2015,2016 | 6/18 |
| low | abort | T | 0.2 | 7/18 | 6/18 | 6/18 | 18 | 18 | 0 | 0 | 0 |  | 2006 | 6/18 |
| low | abort | T | 0.3 | 4/18 | 4/18 | 4/18 | 18 | 18 | 0 | 0 | 0 |  |  | 4/18 |
| low | abort | U | 0 | 20/20 | 18/20 | 18/20 | 20 | 20 | 0 | 0 | 0 |  | 2012,2013 | 18/20 |
| low | abort | U | 0.1 | 18/20 | 17/20 | 17/20 | 20 | 20 | 0 | 0 | 0 |  | 2009 | 17/20 |
| low | abort | U | 0.2 | 16/20 | 16/20 | 16/20 | 20 | 20 | 0 | 0 | 0 |  |  | 16/20 |
| low | abort | U | 0.3 | 18/20 | 15/20 | 15/20 | 20 | 20 | 0 | 0 | 0 |  | 2002,2006,2009 | 15/20 |
| low | abort | U= | 0 | 17/17 | 17/17 | 17/17 | 17 | 17 | 0 | 0 | 0 |  |  | 17/17 |
| low | abort | U= | 0.1 | 3/17 | 2/17 | 2/17 | 17 | 17 | 0 | 0 | 0 |  | 2015 | 2/17 |
| low | abort | U= | 0.2 | 1/17 | 0/17 | 0/17 | 17 | 17 | 0 | 0 | 0 |  | 2016 | 0/17 |
| low | abort | U= | 0.3 | 1/16 | 1/16 | 1/16 | 16 | 16 | 0 | 0 | 0 |  |  | 1/16 |
| low | op | T | 0 | 0/18 | 0/18 | 0/18 | 18 | 18 | 0 | 0 | 0 |  |  | 0/18 |
| low | op | T | 0.1 | 0/18 | 0/18 | 0/18 | 18 | 18 | 0 | 0 | 0 |  |  | 0/18 |
| low | op | T | 0.2 | 0/18 | 0/18 | 0/18 | 18 | 18 | 0 | 0 | 0 |  |  | 0/18 |
| low | op | T | 0.3 | 1/18 | 0/18 | 0/18 | 18 | 18 | 0 | 0 | 0 |  | 2016 | 0/18 |
| low | op | U | 0 | 0/20 | 0/20 | 0/20 | 20 | 20 | 0 | 0 | 0 |  |  | 0/20 |
| low | op | U | 0.1 | 1/20 | 0/20 | 0/20 | 20 | 20 | 0 | 0 | 0 |  | 2009 | 0/20 |
| low | op | U | 0.2 | 0/20 | 0/20 | 0/20 | 20 | 20 | 0 | 0 | 0 |  |  | 0/20 |
| low | op | U | 0.3 | 2/20 | 0/20 | 0/20 | 20 | 20 | 0 | 0 | 0 |  | 2009,2016 | 0/20 |
| low | op | U= | 0 | 0/17 | 0/17 | 0/17 | 17 | 17 | 0 | 0 | 0 |  |  | 0/17 |
| low | op | U= | 0.1 | 0/17 | 0/17 | 0/17 | 17 | 17 | 0 | 0 | 0 |  |  | 0/17 |
| low | op | U= | 0.2 | 0/17 | 0/17 | 0/17 | 17 | 17 | 0 | 0 | 0 |  |  | 0/17 |
| low | op | U= | 0.3 | 1/16 | 0/16 | 0/16 | 16 | 16 | 0 | 0 | 0 |  | 2016 | 0/16 |

## 2. Equivalência dos braços pareados até a primeira intervenção

Fonte: `tables/gemeos_equivalencia.csv`

Diferenças em mensagens recebidas no oráculo: só a ordem de eventos no mesmo instante (conteúdo e instantes idênticos). Jitter e visão `norep` mudam legitimamente mensagens/estatísticas.

| campaign | mode | channel | view | report_policy | pares | sem_comando | req_concluidas_antes_diferem | req_emitidas_antes_diferem | mensagens_recebidas_antes_diferem | estatisticas_antes_diferem | primeira_acao_antes_intervencao | primeira_acao_igual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sbrc_final_core | respond | nominal | full | honest | 720 | 541 | 0 | 0 | 0 | 0 | 581 | 581 |
| sbrc_final_diag | oracle | nominal | full | honest | 160 | 0 | 0 | 0 | 134 | 0 | 0 | 0 |
| sbrc_final_diag | respond | nominal | full | honest | 400 | 210 | 0 | 2 | 0 | 0 | 312 | 312 |
| sbrc_final_r1r2 | respond | nominal | full | honest | 132 | 66 | 0 | 2 | 0 | 0 | 110 | 110 |
| sbrc_final_r1r2_tie | respond | nominal | full | suppress | 48 | 5 | 0 | 0 | 0 | 0 | 44 | 44 |
| sbrc_final_r1r2_tie | respond | nominal | norep | honest | 48 | 19 | 0 | 0 | 0 | 48 | 48 | 48 |
| sbrc_final_sens | respond | jitter | full | honest | 60 | 39 | 0 | 0 | 60 | 60 | 40 | 40 |
| sbrc_final_sens | respond | nominal | full | honest | 20 | 20 | 0 | 0 | 0 | 0 | 20 | 20 |
| sbrc_final_sens | respond | nominal | full | suppress | 20 | 0 | 0 | 1 | 0 | 0 | 20 | 20 |
| sbrc_final_sens | respond | nominal | norep | honest | 60 | 38 | 0 | 0 | 0 | 60 | 40 | 40 |

## 3. Serviço (Tabela 4): auditoria dos denominadores

Fonte: `tables/servico_auditoria.csv`

| exposure | variant | target | p_fail | n_tabela | n_com_requisicoes | n_protecao_confirmada | regra_sem_requisicao_na_janela | requisicoes_sem_protecao | sem_acao | com_regra_inocente | com_mais_de_uma_regra_contra_atacante | janela_inicia_antes_t_on | req_janela | req_designadas_verificacao | entregues_resp | disponiveis_resp | bons_resp | disponiveis_mon | disponiveis_limpo | req_limpo | req_mon |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| diag | abort | T | 0 | 20 | 20 | 20 | 0 | 0 | 0 | 3 | 0 | 0 | 1901 | 248 | 1277 | 1029 | 522 | 2 | 1165 | 1901 | 1901 |
| diag | abort | T | 0.1 | 20 | 20 | 20 | 0 | 0 | 0 | 1 | 0 | 0 | 1705 | 208 | 1076 | 868 | 464 | 2 | 1029 | 1705 | 1705 |
| diag | abort | T | 0.2 | 19 | 19 | 19 | 0 | 0 | 1 | 2 | 0 | 1 | 1627 | 169 | 884 | 715 | 396 | 0 | 927 | 1627 | 1627 |
| diag | abort | T | 0.3 | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1528 | 125 | 701 | 576 | 346 | 0 | 787 | 1528 | 1528 |
| diag | op | T | 0.1 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 114 | 15 | 74 | 59 | 31 | 80 | 80 | 114 | 114 |
| diag | op | T | 0.2 | 3 | 3 | 3 | 0 | 0 | 1 | 0 | 0 | 1 | 228 | 27 | 136 | 109 | 50 | 135 | 135 | 228 | 228 |
| diag | op | T | 0.3 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 10 | 48 | 38 | 18 | 61 | 61 | 97 | 97 |
| low | abort | T | 0 | 18 | 16 | 15 | 2 | 1 | 0 | 1 | 0 | 0 | 85 | 10 | 71 | 61 | 32 | 0 | 61 | 85 | 85 |
| low | abort | T | 0.1 | 10 | 6 | 6 | 4 | 0 | 0 | 0 | 0 | 0 | 43 | 9 | 39 | 30 | 21 | 0 | 30 | 43 | 43 |
| low | abort | T | 0.2 | 7 | 6 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 43 | 6 | 34 | 28 | 20 | 0 | 29 | 43 | 43 |
| low | abort | T | 0.3 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 34 | 4 | 20 | 16 | 13 | 0 | 21 | 34 | 34 |
| low | abort | U | 0 | 20 | 19 | 18 | 1 | 1 | 0 | 0 | 14 | 0 | 809 | 43 | 175 | 132 | 68 | 1 | 527 | 809 | 809 |
| low | abort | U | 0.1 | 17 | 17 | 17 | 0 | 0 | 0 | 1 | 0 | 0 | 702 | 93 | 474 | 381 | 231 | 2 | 441 | 702 | 702 |
| low | abort | U | 0.2 | 16 | 16 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 672 | 81 | 378 | 297 | 194 | 2 | 395 | 672 | 672 |
| low | abort | U | 0.3 | 16 | 15 | 15 | 1 | 0 | 0 | 1 | 0 | 0 | 646 | 61 | 304 | 243 | 152 | 2 | 336 | 646 | 646 |
| low | abort | U= | 0 | 17 | 17 | 17 | 0 | 0 | 0 | 0 | 1 | 0 | 657 | 97 | 514 | 417 | 328 | 401 | 416 | 657 | 657 |
| low | abort | U= | 0.1 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 4 | 15 | 11 | 7 | 13 | 15 | 22 | 22 |
| low | abort | U= | 0.3 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 1 | 8 | 7 | 4 | 7 | 8 | 14 | 14 |
| r1r2 | abort | T | 0.1 | 36 | 36 | 24 | 0 | 12 | 0 | 2 | 0 | 1 | 2645 | 158 | 821 | 663 | 6 | 3 | 1245 | 2645 | 2645 |
| r1r2 | op | T | 0.1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 93 | 8 | 44 | 36 | 0 | 39 | 39 | 93 | 93 |

## 4. Alcance da mitigação (abort; braço com resposta e oráculo)

Fonte: `tables/alcance_mitigacao.csv`

| exposure | target | p_fail | mode | N_com_acao | mitigados | origens_F_mediana | origens_F_cobertas_antes_fim | req_F_apos_protecao | req_F_apos_protecao_evitam | req_F_apos_protecao_atravessam | acoes_F_apos_protecao | acoes_F_resp | acoes_F_gemeo | reducao_F | acoes_todas_resp | acoes_todas_gemeo | reducao_todas | reducao_n_actions_artigo | exposto_ativo_gemeo | exposto_ativo_resp_evitou | em_transito_na_instalacao | episodios_sem_alternativa | primeira_regra_escopo_unico | primeira_regra_escopo_todos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| diag | T | 0 | oracle | 4 | 4/4 | 1 | 4/4 | 386 | 254 | 22 | 42 | 50 | 2939 | 0.983 | 50 | 2939 | 0.983 | 0.983 | 2442 | 1363 | 4 | 1 | 4 | 0 |
| diag | T | 0 | respond | 20 | 20/20 | 1 | 20/20 | 1895 | 1305 | 31 | 60 | 120 | 2939 | 0.959 | 120 | 2939 | 0.959 | 0.959 | 2442 | 1550 | 4 | 3 | 1 | 19 |
| diag | T | 0.1 | oracle | 3 | 3/3 | 1 | 3/3 | 264 | 150 | 22 | 34 | 38 | 2568 | 0.985 | 38 | 2568 | 0.985 | 0.985 | 2442 | 1363 | 2 | 1 | 3 | 0 |
| diag | T | 0.1 | respond | 20 | 20/20 | 1 | 20/20 | 1701 | 1193 | 20 | 30 | 329 | 2568 | 0.872 | 329 | 2568 | 0.872 | 0.872 | 2442 | 1277 | 2 | 2 | 6 | 14 |
| diag | T | 0.2 | oracle | 6 | 6/6 | 1 | 6/6 | 552 | 361 | 22 | 33 | 42 | 2221 | 0.981 | 42 | 2221 | 0.981 | 0.981 | 2442 | 1363 | 5 | 1 | 6 | 0 |
| diag | T | 0.2 | respond | 18 | 18/18 | 1 | 18/18 | 1505 | 1054 | 21 | 26 | 293 | 2221 | 0.868 | 293 | 2221 | 0.868 | 0.868 | 2442 | 1306 | 2 | 2 | 5 | 13 |
| diag | T | 0.3 | oracle | 3 | 3/3 | 1 | 3/3 | 246 | 161 | 22 | 15 | 18 | 1837 | 0.99 | 18 | 1837 | 0.99 | 0.99 | 2442 | 1363 | 5 | 1 | 3 | 0 |
| diag | T | 0.3 | respond | 20 | 20/20 | 1 | 20/20 | 1518 | 1078 | 14 | 14 | 386 | 1837 | 0.79 | 386 | 1837 | 0.79 | 0.79 | 2442 | 1122 | 2 | 1 | 8 | 12 |
| low | T | 0 | respond | 18 | 15/18 | 1 | 18/18 | 79 | 72 | 0 | 0 | 36 | 182 | 0.802 | 36 | 182 | 0.802 | 0.802 | 834 | 115 | 5 | 1 | 12 | 6 |
| low | T | 0.1 | respond | 18 | 6/18 | 1 | 10/18 | 43 | 39 | 0 | 0 | 90 | 161 | 0.441 | 90 | 161 | 0.441 | 0.441 | 834 | 39 | 0 | 0 | 9 | 1 |
| low | T | 0.2 | respond | 18 | 6/18 | 1 | 7/18 | 43 | 39 | 0 | 0 | 84 | 151 | 0.444 | 84 | 151 | 0.444 | 0.444 | 834 | 39 | 0 | 0 | 7 | 0 |
| low | T | 0.3 | respond | 18 | 4/18 | 1 | 4/18 | 34 | 30 | 0 | 0 | 71 | 119 | 0.403 | 71 | 119 | 0.403 | 0.403 | 834 | 30 | 0 | 0 | 4 | 0 |
| low | U | 0 | respond | 20 | 18/20 | 5.5 | 107/125 | 599 | 180 | 301 | 602 | 984 | 1323 | 0.256 | 984 | 1323 | 0.256 | 0.256 | 834 | 180 | 2 | 1 | 14 | 6 |
| low | U | 0.1 | respond | 20 | 17/20 | 5.5 | 119/125 | 697 | 510 | 25 | 43 | 232 | 1152 | 0.799 | 232 | 1152 | 0.799 | 0.799 | 834 | 510 | 0 | 1 | 0 | 17 |
| low | U | 0.2 | respond | 20 | 16/20 | 5.5 | 106/125 | 667 | 482 | 32 | 48 | 249 | 1005 | 0.752 | 249 | 1005 | 0.752 | 0.752 | 834 | 482 | 1 | 1 | 1 | 15 |
| low | U | 0.3 | respond | 20 | 15/20 | 5.5 | 115/125 | 639 | 471 | 21 | 26 | 230 | 875 | 0.737 | 230 | 875 | 0.737 | 0.737 | 834 | 471 | 0 | 2 | 0 | 17 |
| low | U= | 0 | respond | 17 | 17/17 | 6 | 82/119 | 562 | 226 | 228 | 21 | 49 | 114 | 0.57 | 49 | 114 | 0.57 | 0.57 | 834 | 226 | 3 | 1 | 5 | 12 |
| low | U= | 0.1 | respond | 17 | 2/17 | 6 | 5/119 | 18 | 10 | 7 | 2 | 95 | 99 | 0.0404 | 95 | 99 | 0.0404 | 0.0404 | 834 | 10 | 0 | 0 | 1 | 1 |
| low | U= | 0.2 | respond | 17 | 0/17 | 6 | 0/119 | 0 | 0 | 0 | 0 | 108 | 108 | 0 | 108 | 108 | 0 | 0 | 834 | 0 | 0 | 0 | 0 | 0 |
| low | U= | 0.3 | respond | 16 | 1/16 | 6 | 9/109 | 14 | 12 | 0 | 0 | 78 | 81 | 0.037 | 78 | 81 | 0.037 | 0.037 | 834 | 12 | 0 | 0 | 0 | 1 |
| r1r2 | T | 0.1 | respond | 36 | 24/36 | 1 | 36/36 | 1884 | 1243 | 32 | 34 | 1455 | 3325 | 0.562 | 1455 | 3325 | 0.562 | 0.562 | 4986 | 1478 | 10 | 14 | 24 | 12 |

## 5. Falsos alarmes e intervenções indevidas

Fonte: `tables/falsos_alarmes.csv`

IC: intervalo exato de Poisson (Garwood) de 95 %. Calibração: meta = floor(1/h × horas) subidas da união.

| fonte | group | view | calib_h | calib_meta_alarmes | calib_alarmes | calib_taxa | teste_h | teste_alarmes | teste_taxa | ic95_lo | ic95_hi | acima_1_por_h | ic_exclui_1 | regras_inocentes | execucoes | execucoes_com_regra_inocente |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| replay monitor (subidas da união) | ba/pfail0.00/share0.0833_uniform | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.0833_uniform | full | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.0833_uniform | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.0833_uniform | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.0833_uniform | rep | 4.99 | 4 | 0 | 0 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.3333_via_attacker | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.3333_via_attacker | full | 4.99 | 4 | 4 | 0.801 | 1.65 | 3 | 1.82 | 0.376 | 5.33 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.3333_via_attacker | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 3 | 1.82 | 0.376 | 5.33 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.3333_via_attacker | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.00/share0.3333_via_attacker | rep | 4.99 | 4 | 0 | 0 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.0833_uniform | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.0833_uniform | full | 4.99 | 4 | 3 | 0.601 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.0833_uniform | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.0833_uniform | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.0833_uniform | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.3333_via_attacker | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.3333_via_attacker | full | 4.99 | 4 | 3 | 0.601 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.3333_via_attacker | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 3 | 1.82 | 0.376 | 5.33 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.3333_via_attacker | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.10/share0.3333_via_attacker | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 5 | 3.04 | 0.987 | 7.09 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.0833_uniform | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.0833_uniform | full | 4.99 | 4 | 3 | 0.601 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.0833_uniform | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.0833_uniform | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.0833_uniform | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.3333_via_attacker | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.3333_via_attacker | full | 4.99 | 4 | 3 | 0.601 | 1.65 | 3 | 1.82 | 0.376 | 5.33 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.3333_via_attacker | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.3333_via_attacker | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.20/share0.3333_via_attacker | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.0833_uniform | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.0833_uniform | full | 4.99 | 4 | 2 | 0.401 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.0833_uniform | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.0833_uniform | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.0833_uniform | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.3333_via_attacker | e2e | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.3333_via_attacker | full | 4.99 | 4 | 3 | 0.601 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.3333_via_attacker | norep | 4.99 | 4 | 4 | 0.801 | 1.65 | 0 | 0 | 0 | 2.24 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.3333_via_attacker | qnt | 4.99 | 4 | 4 | 0.801 | 1.65 | 1 | 0.608 | 0.0154 | 3.39 | False | False |  |  |  |
| replay monitor (subidas da união) | ba/pfail0.30/share0.3333_via_attacker | rep | 4.99 | 4 | 4 | 0.801 | 1.65 | 2 | 1.22 | 0.147 | 4.39 | True | False |  |  |  |
| replay monitor (subidas da união) | r1r2/pfail0.10/share0.3333_uniform | e2e | 2.49 | 2 | 2 | 0.803 | 0.991 | 1 | 1.01 | 0.0256 | 5.62 | True | False |  |  |  |
| replay monitor (subidas da união) | r1r2/pfail0.10/share0.3333_uniform | full | 2.49 | 2 | 0 | 0 | 0.991 | 1 | 1.01 | 0.0256 | 5.62 | True | False |  |  |  |
| replay monitor (subidas da união) | r1r2/pfail0.10/share0.3333_uniform | norep | 2.49 | 2 | 2 | 0.803 | 0.991 | 0 | 0 | 0 | 3.72 | False | False |  |  |  |
| replay monitor (subidas da união) | r1r2/pfail0.10/share0.3333_uniform | qnt | 2.49 | 2 | 2 | 0.803 | 0.991 | 0 | 0 | 0 | 3.72 | False | False |  |  |  |
| replay monitor (subidas da união) | r1r2/pfail0.10/share0.3333_uniform | rep | 2.49 | 2 | 2 | 0.803 | 0.991 | 2 | 2.02 | 0.245 | 7.29 | True | False |  |  |  |
| braço com resposta (aberturas de incidente) | diag/pf0.0/b0.2/nominal | full |  |  |  |  | 1.64 | 2 | 1.22 | 0.148 | 4.4 | True | False | 1 | 20 | 1 |
| braço com resposta (aberturas de incidente) | diag/pf0.1/b0.2/jitter | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | diag/pf0.1/b0.2/nominal | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | diag/pf0.1/b0.2/nominal | norep |  |  |  |  | 1.64 | 3 | 1.83 | 0.377 | 5.34 | True | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | diag/pf0.1/b0.5/nominal | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | diag/pf0.2/b0.2/nominal | full |  |  |  |  | 1.64 | 3 | 1.83 | 0.377 | 5.34 | True | False | 3 | 20 | 3 |
| braço com resposta (aberturas de incidente) | diag/pf0.3/b0.2/nominal | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | low/pf0.0/b0.2/nominal | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | low/pf0.1/b0.2/nominal | full |  |  |  |  | 1.64 | 1 | 0.609 | 0.0154 | 3.39 | False | False | 1 | 20 | 1 |
| braço com resposta (aberturas de incidente) | low/pf0.2/b0.2/nominal | full |  |  |  |  | 1.64 | 0 | 0 | 0 | 2.25 | False | False | 0 | 20 | 0 |
| braço com resposta (aberturas de incidente) | low/pf0.3/b0.2/nominal | full |  |  |  |  | 1.64 | 2 | 1.22 | 0.148 | 4.4 | True | False | 2 | 20 | 2 |
| braço com resposta (aberturas de incidente) | r1r2/pf0.1/b0.2/nominal | full |  |  |  |  | 0.989 | 1 | 1.01 | 0.0256 | 5.63 | True | False | 1 | 12 | 1 |
| monitor limpo: regras hipotéticas (reinício da referência) | diag/pf0.0 | full |  |  |  |  |  |  |  |  |  |  |  | 1 | 20 | 1 |
| monitor limpo: regras hipotéticas (reinício da referência) | diag/pf0.1 | full |  |  |  |  |  |  |  |  |  |  |  | 0 | 20 | 0 |
| monitor limpo: regras hipotéticas (reinício da referência) | diag/pf0.2 | full |  |  |  |  |  |  |  |  |  |  |  | 3 | 20 | 3 |
| monitor limpo: regras hipotéticas (reinício da referência) | diag/pf0.3 | full |  |  |  |  |  |  |  |  |  |  |  | 0 | 20 | 0 |
| monitor limpo: regras hipotéticas (reinício da referência) | low/pf0.0 | full |  |  |  |  |  |  |  |  |  |  |  | 0 | 20 | 0 |
| monitor limpo: regras hipotéticas (reinício da referência) | low/pf0.1 | full |  |  |  |  |  |  |  |  |  |  |  | 1 | 20 | 1 |
| monitor limpo: regras hipotéticas (reinício da referência) | low/pf0.2 | full |  |  |  |  |  |  |  |  |  |  |  | 0 | 20 | 0 |
| monitor limpo: regras hipotéticas (reinício da referência) | low/pf0.3 | full |  |  |  |  |  |  |  |  |  |  |  | 2 | 20 | 2 |
| monitor limpo: regras hipotéticas (reinício da referência) | r1r2/pf0.1 | full |  |  |  |  |  |  |  |  |  |  |  | 1 | 12 | 1 |

## 5. Falsos alarmes recontados como na calibração (estatística bruta)

Fonte: `tables/falsos_alarmes_estatistica_bruta.csv`

| sid | exposure | p_fail | seed | would_be_rules | rises_replay_policy | rises_raw_statistic |
|---|---|---|---|---|---|---|
| 78fca8afe687546c | low | 0.3 | 2016 | 1 | 1 | 1 |
| 9948e7063f1c5606 | low | 0.3 | 2009 | 1 | 1 | 1 |
| 9afece8a2172af25 | low | 0.1 | 2009 | 1 | 1 | 2 |
| 0f32a4571ab6ddae | diag | 0.2 | 2008 | 1 | 1 | 1 |
| 1a11b5602de10f6a | diag | 0.2 | 2013 | 1 | 1 | 1 |
| 4060e28d0f3a0b6e | diag | 0.2 | 2010 | 1 | 1 | 1 |
| 4a14cc46b5affba9 | diag | 0 | 2000 | 1 | 1 | 1 |
| 8672706338bd47b6 | r1r2 | 0.1 | 2001 | 1 | 1 | 2 |

## 6. Localização por visão (replay, braço sem resposta)

Fonte: `tables/localizacao.csv`

| exposure | variant | target | p_fail | budget | report_policy | view | N_com_acao | detectados | loc_correta | loc_correta_dado_deteccao | loc_errada | abstencao | conjunto_unitario |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| diag | abort | T | 0 | 0.2 | honest | e2e | 20 | 20 | 14/20 | 14/20 | 0 | 6 | 12 |
| diag | abort | T | 0 | 0.2 | honest | full | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0 | 0.2 | honest | norep | 20 | 20 | 14/20 | 14/20 | 0 | 6 | 12 |
| diag | abort | T | 0 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | abort | T | 0 | 0.2 | honest | rep | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.1 | 0.2 | honest | e2e | 20 | 20 | 13/20 | 13/20 | 1 | 6 | 14 |
| diag | abort | T | 0.1 | 0.2 | honest | full | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.1 | 0.2 | honest | norep | 20 | 20 | 14/20 | 14/20 | 0 | 6 | 14 |
| diag | abort | T | 0.1 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | abort | T | 0.1 | 0.2 | honest | rep | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.1 | 0.2 | suppress | e2e | 20 | 20 | 13/20 | 13/20 | 1 | 6 | 14 |
| diag | abort | T | 0.1 | 0.2 | suppress | full | 20 | 20 | 15/20 | 15/20 | 0 | 5 | 14 |
| diag | abort | T | 0.1 | 0.2 | suppress | norep | 20 | 20 | 14/20 | 14/20 | 0 | 6 | 14 |
| diag | abort | T | 0.1 | 0.2 | suppress | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | abort | T | 0.1 | 0.2 | suppress | rep | 20 | 19 | 19/20 | 19/19 | 0 | 0 | 19 |
| diag | abort | T | 0.2 | 0.2 | honest | e2e | 20 | 20 | 16/20 | 16/20 | 0 | 4 | 15 |
| diag | abort | T | 0.2 | 0.2 | honest | full | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.2 | 0.2 | honest | norep | 20 | 20 | 16/20 | 16/20 | 0 | 4 | 15 |
| diag | abort | T | 0.2 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | abort | T | 0.2 | 0.2 | honest | rep | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.3 | 0.2 | honest | e2e | 20 | 20 | 14/20 | 14/20 | 0 | 6 | 13 |
| diag | abort | T | 0.3 | 0.2 | honest | full | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | abort | T | 0.3 | 0.2 | honest | norep | 20 | 18 | 13/20 | 13/18 | 0 | 5 | 13 |
| diag | abort | T | 0.3 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | abort | T | 0.3 | 0.2 | honest | rep | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| diag | op | T | 0 | 0.2 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 0 | 1 | 0 |
| diag | op | T | 0 | 0.2 | honest | full | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| diag | op | T | 0 | 0.2 | honest | norep | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| diag | op | T | 0 | 0.2 | honest | qnt | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| diag | op | T | 0 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | op | T | 0.1 | 0.2 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 0 | 1 | 0 |
| diag | op | T | 0.1 | 0.2 | honest | full | 20 | 3 | 3/20 | 3/3 | 0 | 0 | 3 |
| diag | op | T | 0.1 | 0.2 | honest | norep | 20 | 3 | 2/20 | 2/3 | 0 | 1 | 2 |
| diag | op | T | 0.1 | 0.2 | honest | qnt | 20 | 3 | 3/20 | 3/3 | 0 | 0 | 3 |
| diag | op | T | 0.1 | 0.2 | honest | rep | 20 | 4 | 2/20 | 2/4 | 2 | 0 | 3 |
| diag | op | T | 0.1 | 0.5 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 0 | 1 | 0 |
| diag | op | T | 0.1 | 0.5 | honest | full | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | op | T | 0.1 | 0.5 | honest | norep | 20 | 4 | 3/20 | 3/4 | 0 | 1 | 3 |
| diag | op | T | 0.1 | 0.5 | honest | qnt | 20 | 4 | 3/20 | 3/4 | 0 | 1 | 3 |
| diag | op | T | 0.1 | 0.5 | honest | rep | 20 | 4 | 2/20 | 2/4 | 2 | 0 | 3 |
| diag | op | T | 0.2 | 0.2 | honest | e2e | 20 | 1 | 1/20 | 1/1 | 0 | 0 | 1 |
| diag | op | T | 0.2 | 0.2 | honest | full | 20 | 2 | 2/20 | 2/2 | 0 | 0 | 2 |
| diag | op | T | 0.2 | 0.2 | honest | norep | 20 | 2 | 2/20 | 2/2 | 0 | 0 | 2 |
| diag | op | T | 0.2 | 0.2 | honest | qnt | 20 | 1 | 1/20 | 1/1 | 0 | 0 | 1 |
| diag | op | T | 0.2 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| diag | op | T | 0.3 | 0.2 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| diag | op | T | 0.3 | 0.2 | honest | full | 20 | 4 | 2/20 | 2/4 | 1 | 1 | 3 |
| diag | op | T | 0.3 | 0.2 | honest | norep | 20 | 4 | 2/20 | 2/4 | 1 | 1 | 3 |
| diag | op | T | 0.3 | 0.2 | honest | qnt | 20 | 4 | 2/20 | 2/4 | 1 | 1 | 3 |
| diag | op | T | 0.3 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | abort | T | 0 | 0.2 | honest | e2e | 18 | 18 | 18/18 | 18/18 | 0 | 0 | 13 |
| low | abort | T | 0 | 0.2 | honest | full | 18 | 18 | 18/18 | 18/18 | 0 | 0 | 18 |
| low | abort | T | 0 | 0.2 | honest | norep | 18 | 14 | 14/18 | 14/14 | 0 | 0 | 12 |
| low | abort | T | 0 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | abort | T | 0 | 0.2 | honest | rep | 18 | 18 | 18/18 | 18/18 | 0 | 0 | 18 |
| low | abort | T | 0.1 | 0.2 | honest | e2e | 18 | 11 | 11/18 | 11/11 | 0 | 0 | 11 |
| low | abort | T | 0.1 | 0.2 | honest | full | 18 | 10 | 10/18 | 10/10 | 0 | 0 | 10 |
| low | abort | T | 0.1 | 0.2 | honest | norep | 18 | 11 | 11/18 | 11/11 | 0 | 0 | 11 |
| low | abort | T | 0.1 | 0.2 | honest | qnt | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | abort | T | 0.1 | 0.2 | honest | rep | 18 | 14 | 14/18 | 14/14 | 0 | 0 | 14 |
| low | abort | T | 0.2 | 0.2 | honest | e2e | 18 | 6 | 6/18 | 6/6 | 0 | 0 | 6 |
| low | abort | T | 0.2 | 0.2 | honest | full | 18 | 7 | 7/18 | 7/7 | 0 | 0 | 7 |
| low | abort | T | 0.2 | 0.2 | honest | norep | 18 | 4 | 4/18 | 4/4 | 0 | 0 | 4 |
| low | abort | T | 0.2 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | abort | T | 0.2 | 0.2 | honest | rep | 18 | 10 | 9/18 | 9/10 | 1 | 0 | 10 |
| low | abort | T | 0.3 | 0.2 | honest | e2e | 18 | 2 | 2/18 | 2/2 | 0 | 0 | 2 |
| low | abort | T | 0.3 | 0.2 | honest | full | 18 | 4 | 4/18 | 4/4 | 0 | 0 | 4 |
| low | abort | T | 0.3 | 0.2 | honest | norep | 18 | 1 | 1/18 | 1/1 | 0 | 0 | 1 |
| low | abort | T | 0.3 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | abort | T | 0.3 | 0.2 | honest | rep | 18 | 6 | 6/18 | 6/6 | 0 | 0 | 6 |
| low | abort | U | 0 | 0.2 | honest | e2e | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 17 |
| low | abort | U | 0 | 0.2 | honest | full | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| low | abort | U | 0 | 0.2 | honest | norep | 20 | 19 | 19/20 | 19/19 | 0 | 0 | 17 |
| low | abort | U | 0 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | abort | U | 0 | 0.2 | honest | rep | 20 | 20 | 20/20 | 20/20 | 0 | 0 | 20 |
| low | abort | U | 0.1 | 0.2 | honest | e2e | 20 | 17 | 16/20 | 16/17 | 1 | 0 | 17 |
| low | abort | U | 0.1 | 0.2 | honest | full | 20 | 18 | 17/20 | 17/18 | 1 | 0 | 18 |
| low | abort | U | 0.1 | 0.2 | honest | norep | 20 | 18 | 17/20 | 17/18 | 1 | 0 | 18 |
| low | abort | U | 0.1 | 0.2 | honest | qnt | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | abort | U | 0.1 | 0.2 | honest | rep | 20 | 19 | 19/20 | 19/19 | 0 | 0 | 19 |
| low | abort | U | 0.2 | 0.2 | honest | e2e | 20 | 14 | 14/20 | 14/14 | 0 | 0 | 14 |
| low | abort | U | 0.2 | 0.2 | honest | full | 20 | 16 | 16/20 | 16/16 | 0 | 0 | 16 |
| low | abort | U | 0.2 | 0.2 | honest | norep | 20 | 11 | 11/20 | 11/11 | 0 | 0 | 11 |
| low | abort | U | 0.2 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | abort | U | 0.2 | 0.2 | honest | rep | 20 | 17 | 16/20 | 16/17 | 1 | 0 | 17 |
| low | abort | U | 0.3 | 0.2 | honest | e2e | 20 | 11 | 11/20 | 11/11 | 0 | 0 | 11 |
| low | abort | U | 0.3 | 0.2 | honest | full | 20 | 18 | 17/20 | 17/18 | 1 | 0 | 18 |
| low | abort | U | 0.3 | 0.2 | honest | norep | 20 | 12 | 10/20 | 10/12 | 2 | 0 | 12 |
| low | abort | U | 0.3 | 0.2 | honest | qnt | 20 | 2 | 0/20 | 0/2 | 2 | 0 | 2 |
| low | abort | U | 0.3 | 0.2 | honest | rep | 20 | 17 | 17/20 | 17/17 | 0 | 0 | 17 |
| low | abort | U= | 0 | 0.2 | honest | e2e | 17 | 7 | 7/17 | 7/7 | 0 | 0 | 6 |
| low | abort | U= | 0 | 0.2 | honest | full | 17 | 17 | 17/17 | 17/17 | 0 | 0 | 17 |
| low | abort | U= | 0 | 0.2 | honest | norep | 17 | 5 | 5/17 | 5/5 | 0 | 0 | 5 |
| low | abort | U= | 0 | 0.2 | honest | qnt | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | abort | U= | 0 | 0.2 | honest | rep | 17 | 17 | 17/17 | 17/17 | 0 | 0 | 17 |
| low | abort | U= | 0.1 | 0.2 | honest | e2e | 17 | 4 | 3/17 | 3/4 | 1 | 0 | 4 |
| low | abort | U= | 0.1 | 0.2 | honest | full | 17 | 3 | 2/17 | 2/3 | 1 | 0 | 3 |
| low | abort | U= | 0.1 | 0.2 | honest | norep | 17 | 3 | 2/17 | 2/3 | 1 | 0 | 3 |
| low | abort | U= | 0.1 | 0.2 | honest | qnt | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | abort | U= | 0.1 | 0.2 | honest | rep | 17 | 7 | 7/17 | 7/7 | 0 | 0 | 7 |
| low | abort | U= | 0.2 | 0.2 | honest | e2e | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | abort | U= | 0.2 | 0.2 | honest | full | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | abort | U= | 0.2 | 0.2 | honest | norep | 17 | 2 | 0/17 | 0/2 | 1 | 1 | 1 |
| low | abort | U= | 0.2 | 0.2 | honest | qnt | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | abort | U= | 0.2 | 0.2 | honest | rep | 17 | 3 | 1/17 | 1/3 | 2 | 0 | 3 |
| low | abort | U= | 0.3 | 0.2 | honest | e2e | 16 | 0 | 0/16 | 0/0 | 0 | 0 | 0 |
| low | abort | U= | 0.3 | 0.2 | honest | full | 16 | 1 | 1/16 | 1/1 | 0 | 0 | 1 |
| low | abort | U= | 0.3 | 0.2 | honest | norep | 16 | 1 | 0/16 | 0/1 | 0 | 1 | 0 |
| low | abort | U= | 0.3 | 0.2 | honest | qnt | 16 | 1 | 0/16 | 0/1 | 0 | 1 | 0 |
| low | abort | U= | 0.3 | 0.2 | honest | rep | 16 | 2 | 2/16 | 2/2 | 0 | 0 | 2 |
| low | op | T | 0 | 0.2 | honest | e2e | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | op | T | 0 | 0.2 | honest | full | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0 | 0.2 | honest | norep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0 | 0.2 | honest | rep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.1 | 0.2 | honest | e2e | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | op | T | 0.1 | 0.2 | honest | full | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.1 | 0.2 | honest | norep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.1 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.1 | 0.2 | honest | rep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.2 | 0.2 | honest | e2e | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.2 | 0.2 | honest | full | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.2 | 0.2 | honest | norep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.2 | 0.2 | honest | qnt | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.2 | 0.2 | honest | rep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.3 | 0.2 | honest | e2e | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | T | 0.3 | 0.2 | honest | full | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | op | T | 0.3 | 0.2 | honest | norep | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | op | T | 0.3 | 0.2 | honest | qnt | 18 | 1 | 0/18 | 0/1 | 1 | 0 | 1 |
| low | op | T | 0.3 | 0.2 | honest | rep | 18 | 0 | 0/18 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0 | 0.2 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0 | 0.2 | honest | full | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0 | 0.2 | honest | norep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0 | 0.2 | honest | qnt | 20 | 1 | 1/20 | 1/1 | 0 | 0 | 1 |
| low | op | U | 0 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.1 | 0.2 | honest | e2e | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0.1 | 0.2 | honest | full | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0.1 | 0.2 | honest | norep | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0.1 | 0.2 | honest | qnt | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0.1 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.2 | 0.2 | honest | e2e | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.2 | 0.2 | honest | full | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.2 | 0.2 | honest | norep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.2 | 0.2 | honest | qnt | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.2 | 0.2 | honest | rep | 20 | 1 | 0/20 | 0/1 | 1 | 0 | 1 |
| low | op | U | 0.3 | 0.2 | honest | e2e | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U | 0.3 | 0.2 | honest | full | 20 | 2 | 0/20 | 0/2 | 2 | 0 | 2 |
| low | op | U | 0.3 | 0.2 | honest | norep | 20 | 2 | 0/20 | 0/2 | 2 | 0 | 2 |
| low | op | U | 0.3 | 0.2 | honest | qnt | 20 | 2 | 0/20 | 0/2 | 2 | 0 | 2 |
| low | op | U | 0.3 | 0.2 | honest | rep | 20 | 0 | 0/20 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0 | 0.2 | honest | e2e | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0 | 0.2 | honest | full | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0 | 0.2 | honest | norep | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0 | 0.2 | honest | qnt | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0 | 0.2 | honest | rep | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.1 | 0.2 | honest | e2e | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0.1 | 0.2 | honest | full | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.1 | 0.2 | honest | norep | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.1 | 0.2 | honest | qnt | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.1 | 0.2 | honest | rep | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.2 | 0.2 | honest | e2e | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.2 | 0.2 | honest | full | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.2 | 0.2 | honest | norep | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.2 | 0.2 | honest | qnt | 17 | 0 | 0/17 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.2 | 0.2 | honest | rep | 17 | 1 | 0/17 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0.3 | 0.2 | honest | e2e | 16 | 0 | 0/16 | 0/0 | 0 | 0 | 0 |
| low | op | U= | 0.3 | 0.2 | honest | full | 16 | 1 | 0/16 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0.3 | 0.2 | honest | norep | 16 | 1 | 0/16 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0.3 | 0.2 | honest | qnt | 16 | 1 | 0/16 | 0/1 | 1 | 0 | 1 |
| low | op | U= | 0.3 | 0.2 | honest | rep | 16 | 0 | 0/16 | 0/0 | 0 | 0 | 0 |
| r1r2 | abort | T | 0.1 | 0.2 | honest | e2e | 36 | 34 | 12/36 | 12/34 | 3 | 19 | 15 |
| r1r2 | abort | T | 0.1 | 0.2 | honest | full | 36 | 36 | 36/36 | 36/36 | 0 | 0 | 36 |
| r1r2 | abort | T | 0.1 | 0.2 | honest | norep | 36 | 34 | 12/36 | 12/34 | 3 | 19 | 15 |
| r1r2 | abort | T | 0.1 | 0.2 | honest | qnt | 36 | 0 | 0/36 | 0/0 | 0 | 0 | 0 |
| r1r2 | abort | T | 0.1 | 0.2 | honest | rep | 36 | 36 | 36/36 | 36/36 | 0 | 0 | 36 |
| r1r2 | abort | T | 0.1 | 0.2 | suppress | e2e | 24 | 24 | 2/24 | 2/24 | 3 | 19 | 5 |
| r1r2 | abort | T | 0.1 | 0.2 | suppress | full | 24 | 24 | 16/24 | 16/24 | 3 | 5 | 6 |
| r1r2 | abort | T | 0.1 | 0.2 | suppress | norep | 24 | 24 | 2/24 | 2/24 | 3 | 19 | 5 |
| r1r2 | abort | T | 0.1 | 0.2 | suppress | qnt | 24 | 0 | 0/24 | 0/0 | 0 | 0 | 0 |
| r1r2 | abort | T | 0.1 | 0.2 | suppress | rep | 24 | 19 | 19/24 | 19/19 | 0 | 0 | 19 |
| r1r2 | op | T | 0.1 | 0.2 | honest | e2e | 36 | 3 | 1/36 | 1/3 | 2 | 0 | 3 |
| r1r2 | op | T | 0.1 | 0.2 | honest | full | 36 | 0 | 0/36 | 0/0 | 0 | 0 | 0 |
| r1r2 | op | T | 0.1 | 0.2 | honest | norep | 36 | 0 | 0/36 | 0/0 | 0 | 0 | 0 |
| r1r2 | op | T | 0.1 | 0.2 | honest | qnt | 36 | 0 | 0/36 | 0/0 | 0 | 0 | 0 |
| r1r2 | op | T | 0.1 | 0.2 | honest | rep | 36 | 3 | 0/36 | 0/3 | 0 | 3 | 0 |

## 6. R1/R2: campanha planejada e braço exploratório lado a lado

Fonte: `tables/r1r2_lado_a_lado.csv`

| campaign | variant | report_policy | view | mode | diagnose | attacker | bloco | N_com_acao | detectados | loc_correta | diagnostico | mitigados | mitigados_fc84c99 | regra_inocente | sem_rota | mediana_condicional_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sbrc_final_r1r2 | abort | honest | full | monitor | True | 1 | planejado | 12 | 12 | 12 | 0 | - | - | 1/12 | 0 |  |
| sbrc_final_r1r2 | abort | honest | full | monitor | True | 2 | planejado | 12 | 12 | 12 | 0 | - | - | 1/12 | 0 |  |
| sbrc_final_r1r2 | abort | honest | full | monitor | True | 3 | planejado | 12 | 12 | 12 | 0 | - | - | 0/12 | 0 |  |
| sbrc_final_r1r2 | abort | honest | full | respond | False | 1 | planejado | 12 | 12 | 12 | 0 | 12/12 | 12/12 | 1/12 | 1 | 15.5 |
| sbrc_final_r1r2 | abort | honest | full | respond | False | 2 | planejado | 12 | 12 | 12 | 0 | 12/12 | 12/12 | 1/12 | 1 | 15.4 |
| sbrc_final_r1r2 | abort | honest | full | respond | True | 1 | planejado | 12 | 12 | 12 | 0 | 12/12 | 12/12 | 1/12 | 1 | 15.5 |
| sbrc_final_r1r2 | abort | honest | full | respond | True | 2 | planejado | 12 | 12 | 12 | 0 | 12/12 | 12/12 | 1/12 | 1 | 15.4 |
| sbrc_final_r1r2 | abort | honest | full | respond | True | 3 | planejado | 12 | 12 | 12 | 0 | 0/12 | 0/12 | 0/12 | 12 |  |
| sbrc_final_r1r2 | op | honest | full | monitor | True | 1 | planejado | 12 | 0 | 0 | 0 | - | - | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | monitor | True | 2 | planejado | 12 | 0 | 0 | 0 | - | - | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | monitor | True | 3 | planejado | 12 | 0 | 0 | 0 | - | - | 0/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | respond | False | 1 | planejado | 12 | 0 | 0 | 0 | 0/12 | 0/12 | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | respond | False | 2 | planejado | 12 | 0 | 0 | 0 | 0/12 | 0/12 | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | respond | True | 1 | planejado | 12 | 0 | 0 | 0 | 0/12 | 0/12 | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | respond | True | 2 | planejado | 12 | 0 | 0 | 0 | 0/12 | 0/12 | 1/12 | 0 |  |
| sbrc_final_r1r2 | op | honest | full | respond | True | 3 | planejado | 12 | 0 | 0 | 0 | 0/12 | 0/12 | 0/12 | 1 |  |
| sbrc_final_r1r2_tie | abort | honest | norep | respond | False | 1 | exploratório (D-final-1) | 12 | 12 | 2 | 0 | 2/12 | 2/12 | 0/12 | 0 | 38.7 |
| sbrc_final_r1r2_tie | abort | honest | norep | respond | False | 2 | exploratório (D-final-1) | 12 | 12 | 0 | 0 | 0/12 | 0/12 | 3/12 | 0 |  |
| sbrc_final_r1r2_tie | abort | honest | norep | respond | True | 1 | exploratório (D-final-1) | 12 | 12 | 12 | 10 | 12/12 | 12/12 | 0/12 | 0 | 44.7 |
| sbrc_final_r1r2_tie | abort | honest | norep | respond | True | 2 | exploratório (D-final-1) | 12 | 12 | 8 | 9 | 8/12 | 9/12 | 4/12 | 0 | 49.6 |
| sbrc_final_r1r2_tie | abort | suppress | full | monitor | True | 1 | exploratório (D-final-1) | 12 | 12 | 10 | 9 | - | - | 1/12 | 0 |  |
| sbrc_final_r1r2_tie | abort | suppress | full | monitor | True | 2 | exploratório (D-final-1) | 12 | 12 | 6 | 9 | - | - | 4/12 | 0 |  |
| sbrc_final_r1r2_tie | abort | suppress | full | respond | False | 1 | exploratório (D-final-1) | 12 | 12 | 10 | 0 | 10/12 | 10/12 | 1/12 | 1 | 75.4 |
| sbrc_final_r1r2_tie | abort | suppress | full | respond | False | 2 | exploratório (D-final-1) | 12 | 12 | 6 | 0 | 5/12 | 5/12 | 4/12 | 1 | 102 |
| sbrc_final_r1r2_tie | abort | suppress | full | respond | True | 1 | exploratório (D-final-1) | 12 | 12 | 12 | 10 | 12/12 | 12/12 | 1/12 | 1 | 44.7 |
| sbrc_final_r1r2_tie | abort | suppress | full | respond | True | 2 | exploratório (D-final-1) | 12 | 12 | 8 | 9 | 8/12 | 9/12 | 5/12 | 1 | 49.6 |

## 6. Relatos do atacante sobre a origem-alvo

Fonte: `tables/supressao_relatos.csv`

Janela [t_on, t_off + 60 s). Restrita a [t_on, t_off): 0 sucessos relatados pelo atacante para o alvo em todos os braços; com supressão, só as falhas honestas (282 alta, 254 R1/R2) chegam ao controlador.

| exposure | report_policy | mode | N | relatos_sucesso_atacante_alvo | relatos_falha_atacante_alvo | relatos_suprimidos | acoes |
|---|---|---|---|---|---|---|---|
| diag | honest | monitor | 20 | 470 | 2925 | 0 | 2568 |
| diag | honest | oracle | 3 | 12 | 41 | 0 | 38 |
| diag | honest | respond | 40 | 27 | 760 | 0 | 686 |
| diag | suppress | monitor | 20 | 470 | 357 | 2568 | 2568 |
| diag | suppress | respond | 20 | 12 | 48 | 426 | 426 |
| r1r2 | honest | monitor | 36 | 1164 | 3819 | 0 | 3325 |
| r1r2 | honest | respond | 60 | 537 | 2198 | 0 | 1921 |
| r1r2 | suppress | monitor | 24 | 676 | 331 | 2325 | 2325 |
| r1r2 | suppress | respond | 48 | 703 | 417 | 3072 | 3072 |

## 6. O controlador não conhece o início do ataque

Fonte: `tables/controle_sem_t_on.csv`

| kind | exposure | execucoes | com_alarme | alarme_antes_t_on | alarme_antes_1a_acao |
|---|---|---|---|---|---|
| attack | diag | 280 | 157 | 6 | 6 |
| attack | low | 480 | 146 | 0 | 8 |
| attack | r1r2 | 216 | 161 | 14 | 14 |
| benign | diag | 160 | 93 | 6 |  |
| benign | low | 160 | 30 | 0 |  |
| none | diag | 140 | 8 | 3 |  |
| none | low | 80 | 3 | 0 |  |
| none | r1r2 | 12 | 1 | 1 |  |

## 7. QNT: medição única e formação dos itens

Fonte: `tables/qnt_measurement_once.csv`

| set | runs | designated | measured | two_results_same_basis | parity_items_replayed | items_not_at_later_arrival |
|---|---|---|---|---|---|---|
| calib_b20 | 60 | 7245 | 5837 | 5837 | 5837 | 0 |
| calib_b50 | 60 | 17934 | 14515 | 14515 | 14515 | 0 |
| test_op_diag_monitor | 80 | 9856 | 7541 | 7541 | 1935 | 0 |
| test_op_b50_monitor | 20 | 6028 | 4839 | 4839 | 4839 | 0 |
| test_op_low_monitor | 80 | 9856 | 8152 | 8152 | 2014 | 0 |

## 7. QNT: concordância observada vs. esperada pelo estado entregue

Fonte: `tables/qnt_parity_consistency.csv`

Os quatro níveis de p_f de uma semente reutilizam os mesmos números aleatórios de medida; os conjuntos `test_*` somam esses níveis e não são independentes (por nível, |z| <= 2,4).

| set | basis | sabotaged | n | obs_agree | exp_agree | z |
|---|---|---|---|---|---|---|
| calib_b20 | XX | False | 1944 | 0.769 | 0.778 | -1.04 |
| calib_b20 | YY | False | 1960 | 0.772 | 0.766 | 0.663 |
| calib_b20 | ZZ | False | 1933 | 0.831 | 0.822 | 1.12 |
| calib_b50 | XX | False | 4850 | 0.779 | 0.78 | -0.0793 |
| calib_b50 | YY | False | 4850 | 0.767 | 0.766 | 0.0744 |
| calib_b50 | ZZ | False | 4815 | 0.831 | 0.823 | 1.36 |
| test_op_diag_monitor | XX | False | 2151 | 0.791 | 0.801 | -1.19 |
| test_op_diag_monitor | XX | True | 354 | 0.483 | 0.5 | -0.638 |
| test_op_diag_monitor | YY | False | 2237 | 0.813 | 0.784 | 3.44 |
| test_op_diag_monitor | YY | True | 361 | 0.532 | 0.5 | 1.21 |
| test_op_diag_monitor | ZZ | False | 2075 | 0.802 | 0.832 | -3.77 |
| test_op_diag_monitor | ZZ | True | 363 | 0.512 | 0.5 | 0.617 |
| test_op_b50_monitor | XX | False | 1344 | 0.794 | 0.796 | -0.153 |
| test_op_b50_monitor | XX | True | 248 | 0.48 | 0.5 | -0.635 |
| test_op_b50_monitor | YY | False | 1379 | 0.78 | 0.777 | 0.27 |
| test_op_b50_monitor | YY | True | 244 | 0.516 | 0.5 | 0.512 |
| test_op_b50_monitor | ZZ | False | 1389 | 0.821 | 0.834 | -1.33 |
| test_op_b50_monitor | ZZ | True | 235 | 0.502 | 0.506 | -0.163 |
| test_op_low_monitor | XX | False | 2714 | 0.791 | 0.815 | -3.41 |
| test_op_low_monitor | XX | True | 20 | 0.8 | 0.5 | 2.68 |
| test_op_low_monitor | YY | False | 2761 | 0.796 | 0.796 | 0.0713 |
| test_op_low_monitor | YY | True | 8 | 0 | 0.5 | -2.83 |
| test_op_low_monitor | ZZ | False | 2629 | 0.847 | 0.848 | -0.0892 |
| test_op_low_monitor | ZZ | True | 20 | 0.35 | 0.429 | -0.951 |

## 7. QNT: amostras por episódio (op com alvo, braço sem resposta)

Fonte: `tables/qnt_samples_summary.csv`

| exposure | budget | p_fail | n | through_med | xy_med | xy_sab_med | zz_med | xy_min | xy_max |
|---|---|---|---|---|---|---|---|---|---|
| diag | 0.2 | 0 | 20 | 92 | 11 | 8.5 | 5.5 | 5 | 21 |
| diag | 0.2 | 0.1 | 20 | 92 | 11 | 8.5 | 5.5 | 4 | 21 |
| diag | 0.2 | 0.2 | 20 | 92 | 10 | 8 | 5 | 4 | 21 |
| diag | 0.2 | 0.3 | 20 | 92 | 9.5 | 7.5 | 5 | 3 | 19 |
| diag | 0.5 | 0.1 | 20 | 92 | 29 | 24 | 14.5 | 16 | 57 |
| low | 0.2 | 0 | 20 | 22.5 | 2 | 0 | 1 | 0 | 24 |
| low | 0.2 | 0.1 | 20 | 22.5 | 2 | 0 | 0.5 | 0 | 24 |
| low | 0.2 | 0.2 | 20 | 22.5 | 2 | 0 | 0.5 | 0 | 24 |
| low | 0.2 | 0.3 | 20 | 22.5 | 1 | 0 | 0 | 0 | 24 |
| r1r2 | 0.2 | 0.1 | 36 | 92.5 | 11 | 7 | 5.5 | 3 | 21 |

## 7. QNT: maiores excursões limpas da estatística de paridade (calibração, alta, p_f = 0,1)

Fonte: `tables/qnt_excursions.csv`

`glr_true_ref`: mesma janela com a paridade esperada verdadeira de cada item como referência (só avaliador).

| group | seed | t_s | peak | dur_s | n_ref | ref_agree | lam0_mean | win_agree | top_candidate | kappa_hat | n_window | n_cand_items | n_cand_xy | obs_disagree | ref_expected_disagree | true_expected_disagree | glr_true_ref | routes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b20 | 3038 | 159 | 16.9 | 10 | 31 | 0.968 | 0.902 | 0.625 | ('link', 0, 3) | 0 | 16 | 3 | 3 | 3 | 0.0911 | 0.988 | 2.9 | 7-0-3;8-3-0;8-3-0-7 |
| b20 | 3023 | 270 | 13.3 | 37 | 64 | 0.938 | 0.847 | 0.786 | ('link', 1, 6) | 0 | 28 | 2 | 1 | 2 | 0.0357 | 0.47 | 3.03 | 1-6-9;5-1-6 |
| b20 | 3025 | 211 | 13.2 | 46 | 42 | 0.857 | 0.7 | 0.696 | ('node', 0) | 0 | 23 | 4 | 2 | 4 | 0.46 | 1.1 | 5.01 | 1-0-3;1-0-6;11-0-3-8;9-1-0-6 |
| b20 | 3029 | 172 | 13.1 | 31 | 39 | 0.846 | 0.797 | 0.739 | ('link', 1, 3) | 0 | 23 | 4 | 2 | 4 | 0.446 | 1.08 | 5.53 | 0-1-3;10-3-1-7;3-1-0;5-3-1-7 |
| b20 | 3036 | 217 | 12.1 | 6 | 47 | 0.894 | 0.81 | 0.611 | ('link', 0, 1) | 0 | 18 | 9 | 5 | 5 | 0.958 | 2.75 | 3.72 | 10-1-0-2;2-0-1-5;8-1-0 |
| b20 | 3034 | 223 | 11.8 | 10 | 44 | 0.886 | 0.777 | 0.727 | ('sel', 0, 9) | 0 | 22 | 7 | 6 | 4 | 0.825 | 2.39 | 2.28 | 9-2-0-6 |
| b50 | 3011 | 103 | 68.5 | 50 | 33 | 1 | 0.985 | 0.667 | ('node', 2) | 0.22 | 39 | 28 | 19 | 11 | 0.21 | 7.26 | 3.06 | 0-2-6;0-2-8;0-2-9;10-2-4-11;10-2-5;10-2-9;11-4-2-10;5-2-0;5-2-10;5-2-6;6-2-9;8-2-0;8-2-0-7;8-2-4-11;8-2-5;9-2-6 |
| b50 | 3028 | 151 | 24.3 | 43 | 59 | 0.831 | 0.663 | 0.712 | ('link', 0, 9) | 0 | 59 | 26 | 20 | 14 | 4.59 | 7.17 | 7.24 | 10-9-0-7;11-5-0-9;2-0-9;4-2-0-9;7-0-9;8-0-9-10;9-0-2;9-0-2-4;9-0-3;9-0-5;9-0-5-11;9-0-7;9-0-8 |
| b50 | 3007 | 157 | 19.7 | 49 | 80 | 0.863 | 0.744 | 0.722 | ('node', 5) | 0 | 54 | 13 | 11 | 7 | 1.51 | 3.49 | 5.26 | 10-5-11;11-5-3;11-5-3-2;11-5-8;11-5-9;3-5-8;6-1-3-5-9;8-5-3;9-5-4-0 |
| b50 | 3027 | 94 | 19.5 | 19 | 31 | 0.935 | 0.862 | 0.776 | ('node', 1) | 0 | 58 | 10 | 6 | 6 | 0.632 | 2.84 | 3.95 | 0-1-3;0-1-5-7;4-0-1-8;5-1-0;8-1-0-4;8-1-3 |
| b50 | 3031 | 101 | 17.5 | 3 | 30 | 0.9 | 0.833 | 0.714 | ('link', 5, 6) | 0 | 49 | 11 | 10 | 6 | 0.943 | 3.39 | 3.23 | 10-5-6-9;5-6-9;9-6-5;9-6-5-10 |
| b50 | 3023 | 178 | 17 | 11 | 99 | 0.919 | 0.851 | 0.817 | ('sel', 4, 6) | 0.38 | 60 | 19 | 15 | 6 | 1.44 | 4.87 | 1.83 | 6-4-8 |

## 7. QNT: limiar k=1 e k=4 descartando o início das execuções (contrafactual descritivo)

Fonte: `tables/qnt_threshold_counterfactual.csv`

| group | skip_s | clean_h | k | tau_parity |
|---|---|---|---|---|
| b20 | 0 | 4.99 | 1 | 14 |
| b20 | 0 | 4.99 | 4 | 13.1 |
| b20 | 60 | 4.01 | 1 | 14 |
| b20 | 60 | 4.01 | 4 | 13.1 |
| b20 | 120 | 3.01 | 1 | 14 |
| b20 | 120 | 3.01 | 4 | 13.1 |
| b20 | 180 | 2.01 | 1 | 13.3 |
| b20 | 180 | 2.01 | 4 | 10.8 |
| b50 | 0 | 4.99 | 1 | 51.2 |
| b50 | 0 | 4.99 | 4 | 19.5 |
| b50 | 60 | 4.01 | 1 | 51.2 |
| b50 | 60 | 4.01 | 4 | 19.5 |
| b50 | 120 | 3.01 | 1 | 24.9 |
| b50 | 120 | 3.01 | 4 | 19.5 |
| b50 | 180 | 2.01 | 1 | 12.8 |
| b50 | 180 | 2.01 | 4 | 12.1 |

## Números do manuscrito alterados pela auditoria

Fonte: `tables/numeros_alterados.csv`

| key | antes | depois |
|---|---|---|
| fa/low/alarms | 4 | 3 |
| fa/low/groups | 5 | 4 |
| fa/low/hours | 7,6 | 6,6 |
| fa/low/over | 2 | 1 |
| fa/low/rate | 0,53 | 0,46 |
| lat/alarm_share | 81\,\% | 82\,\% |
| lat/n | 227 | 225 |
| mitmed/diag/abort/T/respond-norep/pf1 | 17 | 18 |
| r1r2/1/abort/respond-norep/mitig_cond_s | 43 | 45 |
| r1r2k/2/abort/respond-norep/mitigated | 9/12 | 8/12 |
| r1r2k/2/abort/respond-supp/mitigated | 9/12 | 8/12 |
