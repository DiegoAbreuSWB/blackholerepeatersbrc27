"""Per-cell tables of the SBRC audit (audit 2026-11-20), from the corrected analysis and the per-episode audit records
of :mod:`audit_cells` (``_episode_audit.pkl``, ``_twins.pkl``). Every rate is written as k/N with its denominator.

    python scripts/sbrc/audit_tables.py --analysis audit/sbrc_fc84c99/analysis_v2 --tables audit/sbrc_fc84c99/tables
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbrc_lib as L  # noqa: E402

PS = L.PS
CELL = ["campaign", "exposure", "variant", "target", "p_fail", "budget", "report_policy", "channel", "view",
        "diagnose", "mode"]


def kn(k, n) -> str:
    return f"{int(k)}/{int(n)}"


def garwood(k: int, h: float, alpha: float = 0.05):
    lo = stats.chi2.ppf(alpha / 2, 2 * k) / 2 / h if k > 0 else 0.0
    hi = stats.chi2.ppf(1 - alpha / 2, 2 * k + 2) / 2 / h
    return float(lo), float(hi)


def load(an: Path, tb: Path):
    ix = pd.read_pickle(an / "scenarios.pkl")
    lp = pd.read_pickle(an / "closed_loop.pkl")
    ve = pd.read_pickle(an / "view_episodes.pkl")
    ea = pd.read_pickle(tb / "_episode_audit.pkl")
    tw = pd.read_pickle(tb / "_twins.pkl")
    return ix, lp, ve, ea, tw


# ---------------------------------------------------------------------------------------------
def episodes(ix, lp, ve, ea) -> pd.DataFrame:
    """One row per attack scenario with the outcome of every stage of the loop (evaluator definitions)."""
    a = ix[ix.kind == "attack"].drop(columns=["scenario"]).merge(lp, on="sid").merge(ea, on="sid", how="left")
    full = ve[ve.view == "full"][["sid", "t_detect", "loc_node", "loc_correct", "set_size"]]
    a = a.merge(full, on="sid", how="left")
    a["act"] = a.n_actions > 0
    a["opp"] = a.n_opportunities > 0
    mon = a["mode"] == "monitor"
    # detection: monitor arm = offline replay of the view full (same code as online); response arms = online alarm
    a["det"] = np.where(mon, a.t_detect.notna(), a.t_alarm_ep.notna()) & a.act
    # oracle arm: the policy takes no decision (detection not applicable; reported as NaN in the cell table)
    loc_node = np.where(mon, a.loc_node, a.online_loc_node)
    a["loc_node_ep"] = loc_node
    a["loc_ok"] = a.det.fillna(False).astype(bool) & (pd.Series(loc_node) == a.attacker).to_numpy()
    a["loc_wrong"] = a.det.fillna(False).astype(bool) & pd.notna(loc_node) & ~a.loc_ok
    a["abstain"] = a.det.fillna(False).astype(bool) & pd.isna(loc_node)
    a["rule_any"] = a.t_good_install_any < a.t_off                       # rule against the attacker installed
    a["rule_F"] = a.t_good_install_F < a.t_off                           # ... at a source of the protected flow
    a["cmd_hyp"] = mon & a.t_rule_cmd.notna() & (a.t_rule_cmd < a.t_off)  # monitor: would-be rule (not sent)
    a["prot_v2"] = a.t_protected.notna() & (a.t_protected < a.t_off)
    a["prot_v1"] = a.t_protected_v1.notna() & (a.t_protected_v1 < a.t_off)
    a["innocent"] = a.n_rules_innocent > 0
    # paired monitor twin's action status (pre-treatment denominator)
    m = a[mon].set_index("twin")
    a["twin_act"] = a.twin.map(m.act) if len(m) else np.nan
    return a


def cells_table(a: pd.DataFrame) -> pd.DataFrame:
    rows = []
    by = CELL + ["attacker_pos"]
    a = a.assign(attacker_pos=np.where(a.exposure == "r1r2", a.attacker.astype(str), "-"))
    for key, g in a.groupby(by, dropna=False):
        r = dict(zip(by, key))
        act = g[g.act]
        mon = r["mode"] == "monitor"
        r.update(programados=len(g), com_oportunidade=int(g.opp.sum()), com_acao=len(act),
                 detectados=int(act.det.sum()) if r["mode"] != "oracle" else np.nan,
                 loc_correta=int(act.loc_ok.sum()), loc_errada=int(act.loc_wrong.sum()), abstencao=int(act.abstain.sum()),
                 regra_hipotetica_antes_fim=int(act.cmd_hyp.sum()) if mon else np.nan,
                 regra_atacante_antes_fim=np.nan if mon else int(act.rule_any.sum()),
                 regra_atacante_F_antes_fim=np.nan if mon else int(act.rule_F.sum()),
                 protegidos_v2=np.nan if mon else int(act.prot_v2.sum()),
                 protegidos_v1=np.nan if mon else int(act.prot_v1.sum()),
                 com_regra_inocente=np.nan if mon else int(act.innocent.sum()),
                 sem_acao_gemeo_com_acao=np.nan if mon else int(((~g.act) & (g.twin_act == True)).sum()),  # noqa: E712
                 sem_acao_gemeo_com_acao_protegidos=np.nan if mon else int(((~g.act) & (g.twin_act == True)  # noqa: E712
                                                                            & g.prot_v2).sum()),
                 # reasons for leaving the denominators
                 saida_sem_oportunidade=int((~g.opp).sum()), saida_oportunidade_sem_acao=int((g.opp & ~g.act).sum()),
                 saida_nao_detectado=int((act.det == False).sum()) if r["mode"] != "oracle" else np.nan,  # noqa: E712
                 saida_regra_sem_protecao=np.nan if mon else int((act.rule_F & ~act.prot_v2).sum()),
                 saida_regra_sem_req_na_janela=np.nan if mon else int((act.rule_F & ~act.prot_v2 & (act.F_win_n == 0)).sum()))
        rows.append(r)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------
def table3(a: pd.DataFrame, out: Path) -> pd.DataFrame:
    base = a[(a.view == "full") & (a.budget == 0.2) & (a.report_policy == "honest") & (a.channel == "nominal")
             & a.diagnose & a.exposure.isin(["low", "diag"])]
    rows, ids = [], []
    for (e, v, t, pf), g in base.groupby(["exposure", "variant", "target", "p_fail"]):
        mon = g[g["mode"] == "monitor"].set_index("seed")
        rsp = g[g["mode"] == "respond"].set_index("seed")
        if not len(rsp):
            continue
        ma, ra = mon[mon.act], rsp[rsp.act]
        det_seeds = set(ma[ma.det == True].index)  # noqa: E712
        mit_seeds = set(ra[ra.prot_v2].index)
        pre = rsp[~rsp.act & rsp.index.isin(ma.index)]
        rows.append(dict(
            exposure=e, variant=v, target=t, p_fail=pf, deteccao=kn(len(det_seeds), len(ma)),
            mitigacao=kn(len(mit_seeds), len(ra)), mitigacao_fc84c99=kn(int(ra.prot_v1.sum()), len(ra)),
            N_mon_com_acao=len(ma), N_resp_com_acao=len(ra), resp_sem_acao_gemeo_com_acao=len(pre),
            pre_regra_contra_atacante=int((pre.t_good_cmd_first < pre.t_off).sum()),
            pre_regra_inocente=int((pre.n_rules_innocent > 0).sum()),
            mitigado_sem_deteccao_no_gemeo=",".join(map(str, sorted(mit_seeds - det_seeds))),
            detectado_nao_mitigado=",".join(map(str, sorted(det_seeds - mit_seeds))),
            mitigacao_pareada_itt=kn(len(mit_seeds | set(pre[pre.prot_v2].index)), len(ma))))
        for s in sorted(set(mon.index) | set(rsp.index)):
            x, y = (mon.loc[s] if s in mon.index else None), (rsp.loc[s] if s in rsp.index else None)
            ids.append(dict(exposure=e, variant=v, target=t, p_fail=pf, seed=s,
                            sid_monitor=x.sid if x is not None else None, sid_respond=y.sid if y is not None else None,
                            acoes_monitor=int(x.n_actions) if x is not None else None,
                            acoes_respond=int(y.n_actions) if y is not None else None,
                            detectado_monitor=bool(x.det) if x is not None and x.act else None,
                            alarme_respond=bool(y.det) if y is not None and y.act else None,
                            protegido_respond=bool(y.prot_v2) if y is not None else None,
                            protegido_fc84c99=bool(y.prot_v1) if y is not None else None,
                            regras_inocentes_respond=int(y.n_rules_innocent) if y is not None else None))
    t3 = pd.DataFrame(rows)
    t3.to_csv(out / "tabela3_reconciliacao.csv", index=False)
    pd.DataFrame(ids).to_csv(out / "tabela3_episodios.csv", index=False)
    return t3


# ---------------------------------------------------------------------------------------------
def twins_summary(tw: pd.DataFrame, ix: pd.DataFrame, out: Path) -> pd.DataFrame:
    t = tw.merge(ix[["sid", "campaign", "mode", "kind", "channel", "view", "report_policy"]], on="sid")
    rows = []
    for key, g in t.groupby(["campaign", "mode", "channel", "view", "report_policy"]):
        fa = g[g.first_action_before_int]
        rows.append(dict(zip(["campaign", "mode", "channel", "view", "report_policy"], key), pares=len(g),
                         sem_comando=int((~np.isfinite(g.t_int)).sum()),
                         req_concluidas_antes_diferem=int(g.done_differ.sum()),
                         req_emitidas_antes_diferem=int(g.issued_differ.sum()),
                         mensagens_recebidas_antes_diferem=int(g.received_differ.sum()),
                         estatisticas_antes_diferem=int(g.epochs_differ.fillna(False).sum()),
                         primeira_acao_antes_intervencao=len(fa), primeira_acao_igual=int(fa.first_action_equal.sum())))
    s = pd.DataFrame(rows)
    s.to_csv(out / "gemeos_equivalencia.csv", index=False)
    return s


# ---------------------------------------------------------------------------------------------
def service_audit(an: Path, a: pd.DataFrame, out: Path) -> pd.DataFrame:
    sp = pd.read_csv(an / "service_pairs.csv")
    sp = sp.merge(a[["sid", "act", "prot_v2", "F_win_n", "F_win_protected", "F_win_no_alt", "F_win_rejected",
                     "F_win_under_rule", "n_rules_innocent", "n_good_rules", "t_good_install_F", "t_on", "t_off",
                     "rule_scope"]], on="sid", how="left")
    rows = []
    sel = sp[(sp["mode"] == "respond") & (sp.view == "full") & (sp.channel == "nominal") & sp.diagnose
             & (sp.report_policy == "honest") & (sp.budget == 0.2)]
    for (e, v, t, pf), g in sel.groupby(["exposure", "variant", "target", "p_fail"]):
        rows.append(dict(exposure=e, variant=v, target=t, p_fail=pf, n_tabela=len(g),
                         n_com_requisicoes=int((g.resp_n > 0).sum()), n_protecao_confirmada=int(g.confirmed.sum()),
                         regra_sem_requisicao_na_janela=int((g.resp_n == 0).sum()),
                         requisicoes_sem_protecao=int(((g.resp_n > 0) & ~g.confirmed).sum()),
                         sem_acao=int((~g.has_action).sum()), com_regra_inocente=int((g.n_rules_innocent > 0).sum()),
                         com_mais_de_uma_regra_contra_atacante=int((g.n_good_rules > 1).sum()),
                         janela_inicia_antes_t_on=int((g.t_good_install_F < g.t_on).sum()),
                         req_janela=int(g.resp_n.sum()), req_designadas_verificacao=int(g.resp_audit_consumed.sum()),
                         entregues_resp=int(g.resp_delivered.sum()), disponiveis_resp=int(g.resp_available.sum()),
                         bons_resp=int(g.resp_good.sum()), disponiveis_mon=int(g.mon_available.sum()),
                         disponiveis_limpo=int(g.clean_available.sum()), req_limpo=int(g.clean_n.sum()),
                         req_mon=int(g.mon_n.sum())))
    s = pd.DataFrame(rows)
    s.to_csv(out / "servico_auditoria.csv", index=False)
    return s


# ---------------------------------------------------------------------------------------------
def reach(a: pd.DataFrame, out: Path) -> pd.DataFrame:
    base = a[(a.view == "full") & (a.budget == 0.2) & (a.report_policy == "honest") & (a.channel == "nominal")
             & a.diagnose & (a.variant == "abort")]
    mon = base[base["mode"] == "monitor"].set_index("twin")
    rows = []
    for (e, t, pf, mode), g in base[base["mode"].isin(["respond", "oracle"])].groupby(
            ["exposure", "target", "p_fail", "mode"]):
        g = g[g.twin.isin(mon.index)]
        act = g[g.act]
        p = act[act.prot_v2]
        tw = mon.loc[g.twin]
        rows.append(dict(
            exposure=e, target=t, p_fail=pf, mode=mode, N_com_acao=len(act), mitigados=kn(len(p), len(act)),
            origens_F_mediana=float(act.n_srcF.median()) if len(act) else np.nan,
            origens_F_cobertas_antes_fim=kn(int(act.n_srcF_covered.sum()), int(act.n_srcF.sum())),
            req_F_apos_protecao=int(p.post_n.sum()), req_F_apos_protecao_evitam=int(p.post_avoid.sum()),
            req_F_apos_protecao_atravessam=int(p.post_cross.sum()),
            acoes_F_apos_protecao=int(p.post_actions.sum()),
            acoes_F_resp=int(g.act_F.sum()), acoes_F_gemeo=int(tw.act_F.sum()),
            reducao_F=1 - g.act_F.sum() / tw.act_F.sum() if tw.act_F.sum() else np.nan,
            acoes_todas_resp=int(g.act_all.sum()), acoes_todas_gemeo=int(tw.act_all.sum()),
            reducao_todas=1 - g.act_all.sum() / tw.act_all.sum() if tw.act_all.sum() else np.nan,
            reducao_n_actions_artigo=1 - g.n_actions.sum() / tw.n_actions.sum() if tw.n_actions.sum() else np.nan,
            exposto_ativo_gemeo=int(tw.exposed_all_on.sum()), exposto_ativo_resp_evitou=int(g.exposed_all_on_avoid.sum()),
            em_transito_na_instalacao=int(g.F_in_transit.sum()), episodios_sem_alternativa=int((g.n_F_no_alternative > 0).sum()),
            primeira_regra_escopo_unico=int((act.rule_scope.notna() & (act.rule_scope != "all")).sum()),
            primeira_regra_escopo_todos=int((act.rule_scope == "all").sum())))
    s = pd.DataFrame(rows)
    s.to_csv(out / "alcance_mitigacao.csv", index=False)
    return s


# ---------------------------------------------------------------------------------------------
def false_alarms(an: Path, ix, lp, out: Path) -> pd.DataFrame:
    thr = json.loads((ROOT / "results/sbrc/final/thresholds.json").read_text(encoding="utf-8"))
    meta = thr["_meta"]["groups"]
    fa = pd.read_csv(an / "fa.csv")
    rows = []
    for x in fa.itertuples():
        if x.view == "route":
            continue
        m = meta.get(f"{x.group}|{x.view}", {})
        lo, hi = garwood(int(x.alarms), float(x.clean_h))
        rows.append(dict(fonte="replay monitor (subidas da união)", group=x.group, view=x.view,
                         calib_h=m.get("clean_h"), calib_meta_alarmes=m.get("budget"), calib_alarmes=m.get("union_alarms"),
                         calib_taxa=m.get("fa_per_h"), teste_h=x.clean_h, teste_alarmes=int(x.alarms),
                         teste_taxa=x.alarms / x.clean_h, ic95_lo=lo, ic95_hi=hi, acima_1_por_h=bool(x.alarms / x.clean_h > 1),
                         ic_exclui_1=bool(lo > 1)))
    # response arms on clean traffic: incident openings (online) and rules against innocent nodes
    c = ix[(ix.condition == "none") & (ix["mode"] == "respond")].drop(columns=["scenario"]).merge(lp, on="sid")
    for key, g in c.groupby(["exposure", "p_fail", "budget", "channel", "view"]):
        h = float((g.horizon / PS).sum() / 3600)
        k = int(g.n_alarms.sum())
        lo, hi = garwood(k, h)
        rows.append(dict(fonte="braço com resposta (aberturas de incidente)",
                         group=f"{key[0]}|pf{key[1]:.1f}|b{key[2]:.1f}|{key[3]}", view=key[4], teste_h=h,
                         teste_alarmes=k, teste_taxa=k / h, ic95_lo=lo, ic95_hi=hi, acima_1_por_h=bool(k / h > 1),
                         ic_exclui_1=bool(lo > 1), regras_inocentes=int(g.n_rules_innocent.sum()),
                         execucoes=len(g), execucoes_com_regra_inocente=int((g.n_rules_innocent > 0).sum())))
    # monitor clean runs: would-be rules (the policy re-baselines after them, unlike the calibration statistic)
    mc = ix[(ix.condition == "none") & (ix["mode"] == "monitor")].drop(columns=["scenario"]).merge(lp, on="sid")
    for key, g in mc.groupby(["exposure", "p_fail"]):
        rows.append(dict(fonte="monitor limpo: regras hipotéticas (reinício da referência)",
                         group=f"{key[0]}|pf{key[1]:.1f}", view="full", execucoes=len(g),
                         execucoes_com_regra_inocente=int((g.n_rules > 0).sum()), regras_inocentes=int(g.n_rules.sum())))
    s = pd.DataFrame(rows)
    s.to_csv(out / "falsos_alarmes.csv", index=False)
    return s


# ---------------------------------------------------------------------------------------------
def localization(ve: pd.DataFrame, out: Path) -> pd.DataFrame:
    v = ve[(ve.kind == "attack")]
    rows = []
    for key, g in v.groupby(["exposure", "variant", "target", "p_fail", "budget", "report_policy", "view"]):
        act = g[g.has_action]
        d = act[act.detected]
        rows.append(dict(zip(["exposure", "variant", "target", "p_fail", "budget", "report_policy", "view"], key),
                         N_com_acao=len(act), detectados=len(d),
                         loc_correta=kn(int(act.loc_ok.sum()), len(act)),
                         loc_correta_dado_deteccao=kn(int(d.loc_ok.sum()), len(d)),
                         loc_errada=int(act.loc_wrong.sum()), abstencao=int(d.abstain.sum()),
                         conjunto_unitario=int((d.set_size == 1).sum())))
    s = pd.DataFrame(rows)
    s.to_csv(out / "localizacao.csv", index=False)
    return s


def r1r2(a: pd.DataFrame, out: Path) -> pd.DataFrame:
    r = a[a.exposure == "r1r2"]
    rows = []
    for key, g in r.groupby(["campaign", "variant", "report_policy", "view", "mode", "diagnose", "attacker"]):
        act = g[g.act]
        rows.append(dict(zip(["campaign", "variant", "report_policy", "view", "mode", "diagnose", "attacker"], key),
                         bloco="planejado" if key[0] == "sbrc_final_r1r2" else "exploratório (D-final-1)",
                         N_com_acao=len(act), detectados=int(act.det.sum()) if key[4] != "oracle" else None,
                         loc_correta=int(act.loc_ok.sum()), diagnostico=int((act.n_diag > 0).sum()),
                         mitigados=kn(int(act.prot_v2.sum()), len(act)) if key[4] != "monitor" else "-",
                         mitigados_fc84c99=kn(int(act.prot_v1.sum()), len(act)) if key[4] != "monitor" else "-",
                         regra_inocente=kn(int(act.innocent.sum()), len(act)),
                         sem_rota=int((act.n_F_no_alternative > 0).sum()),
                         mediana_condicional_s=float(((act.t_protected - act.t_first_action) / PS)[act.prot_v2].median())
                         if act.prot_v2.any() else np.nan))
    s = pd.DataFrame(rows)
    s.to_csv(out / "r1r2_lado_a_lado.csv", index=False)
    return s


def suppression(a: pd.DataFrame, out: Path) -> pd.DataFrame:
    s = a[a.att_rep_tgt_ok.notna() & (a.variant == "abort") & a.exposure.isin(["diag", "r1r2"]) & (a.p_fail == 0.1)
          & (a.view == "full")]
    rows = []
    for key, g in s.groupby(["exposure", "report_policy", "mode"]):
        act = g[g.act]
        rows.append(dict(zip(["exposure", "report_policy", "mode"], key), N=len(act),
                         relatos_sucesso_atacante_alvo=int(act.att_rep_tgt_ok.sum()),
                         relatos_falha_atacante_alvo=int(act.att_rep_tgt_fail.sum()),
                         relatos_suprimidos=int(act.n_suppressed.sum()), acoes=int(act.n_actions.sum())))
    d = pd.DataFrame(rows)
    d.to_csv(out / "supressao_relatos.csv", index=False)
    return d


def onset_blind(a: pd.DataFrame, ix, lp, out: Path) -> pd.DataFrame:
    """The controller is not keyed to the true onset: alarms and rules before t_on / before the first action."""
    r = ix[ix["mode"] == "respond"].drop(columns=["scenario"]).merge(lp, on="sid")
    rows = []
    for key, g in r.groupby(["kind", "exposure"]):
        rows.append(dict(kind=key[0], exposure=key[1], execucoes=len(g),
                         com_alarme=int((g.n_alarms > 0).sum()),
                         alarme_antes_t_on=int((g.t_alarm_first < g.t_on).sum()),
                         alarme_antes_1a_acao=int((g.n_alarms_pre_action > 0).sum()) if key[0] == "attack" else None))
    d = pd.DataFrame(rows)
    d.to_csv(out / "controle_sem_t_on.csv", index=False)
    return d


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--tables", required=True)
    args = ap.parse_args()
    an, tb = Path(args.analysis), Path(args.tables)
    ix, lp, ve, ea, tw = load(an, tb)
    a = episodes(ix, lp, ve, ea)
    a.drop(columns=["dir"], errors="ignore").to_pickle(tb / "_episodes_joined.pkl")
    cells_table(a).to_csv(tb / "celulas_ataque.csv", index=False)
    table3(a, tb)
    twins_summary(tw, ix, tb)
    service_audit(an, a, tb)
    reach(a, tb)
    false_alarms(an, ix, lp, tb)
    localization(ve, tb)
    r1r2(a, tb)
    suppression(a, tb)
    onset_blind(a, ix, lp, tb)
    print("tables written to", tb)
    return 0


if __name__ == "__main__":
    sys.exit(main())
