"""Render the audit tables (CSV) as one Markdown file, so that no number of the audit is transcribed by hand.

    python scripts/sbrc/audit_render.py --tables audit/sbrc_fc84c99/tables --out audit/sbrc_fc84c99/TABELAS_AUDITORIA.md
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def md(df: pd.DataFrame) -> str:
    def cell(v):
        if v is None or (isinstance(v, float) and np.isnan(v)):
            return ""
        if isinstance(v, (float, np.floating)):
            return f"{v:.3g}" if abs(v) < 1000 else f"{v:.0f}"
        return str(v).replace("|", "/")
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    out += ["| " + " | ".join(cell(v) for v in r) + " |" for r in df.itertuples(index=False)]
    return "\n".join(out)


SECTIONS = [
    ("1. População", "pop_totals.csv", None, None),
    ("1. Inventário de cenários (calibração, teste, exploratório)", "pop_inventory.csv", None, None),
    ("1. Células de ataque: contagens por braço (todas as células)", "celulas_ataque.csv", None,
     "Detecção no braço `monitor` = replay da visão completa; nos braços com resposta = alerta online. Localização = "
     "primeira localização a partir do alerta, entre os episódios com ação. `regra_atacante_F_antes_fim` = regra contra o "
     "atacante instalada numa origem do fluxo protegido antes de t_off. `protegidos_v2` = definição do protocolo §6 "
     "(corrigida); `protegidos_v1` = fc84c99. `sem_acao_gemeo_com_acao` = episódios com resposta sem ação cujo gêmeo sem "
     "resposta teve ação (intervenção anterior à primeira ação)."),
    ("2. Tabela 3: reconciliação detecção / mitigação (k/N)", "tabela3_reconciliacao.csv", None,
     "`mitigacao_pareada_itt`: denominador = episódios cujo gêmeo sem resposta teve ação (protegidos sem ação contam)."),
    ("2. Equivalência dos braços pareados até a primeira intervenção", "gemeos_equivalencia.csv", None,
     "Diferenças em mensagens recebidas no oráculo: só a ordem de eventos no mesmo instante (conteúdo e instantes "
     "idênticos). Jitter e visão `norep` mudam legitimamente mensagens/estatísticas."),
    ("3. Serviço (Tabela 4): auditoria dos denominadores", "servico_auditoria.csv", None, None),
    ("4. Alcance da mitigação (abort; braço com resposta e oráculo)", "alcance_mitigacao.csv", None, None),
    ("5. Falsos alarmes e intervenções indevidas", "falsos_alarmes.csv", None,
     "IC: intervalo exato de Poisson (Garwood) de 95 %. Calibração: meta = floor(1/h × horas) subidas da união."),
    ("5. Falsos alarmes recontados como na calibração (estatística bruta)", "falsos_alarmes_estatistica_bruta.csv", None,
     None),
    ("6. Localização por visão (replay, braço sem resposta)", "localizacao.csv", None, None),
    ("6. R1/R2: campanha planejada e braço exploratório lado a lado", "r1r2_lado_a_lado.csv", None, None),
    ("6. Relatos do atacante sobre a origem-alvo", "supressao_relatos.csv", None,
     "Janela [t_on, t_off + 60 s). Restrita a [t_on, t_off): 0 sucessos relatados pelo atacante para o alvo em todos os "
     "braços; com supressão, só as falhas honestas (282 alta, 254 R1/R2) chegam ao controlador."),
    ("6. O controlador não conhece o início do ataque", "controle_sem_t_on.csv", None, None),
    ("7. QNT: medição única e formação dos itens", "qnt_measurement_once.csv", None, None),
    ("7. QNT: concordância observada vs. esperada pelo estado entregue", "qnt_parity_consistency.csv", None,
     "Os quatro níveis de p_f de uma semente reutilizam os mesmos números aleatórios de medida; os conjuntos `test_*` "
     "somam esses níveis e não são independentes (por nível, |z| <= 2,4)."),
    ("7. QNT: amostras por episódio (op com alvo, braço sem resposta)", "qnt_samples_summary.csv", None, None),
    ("7. QNT: maiores excursões limpas da estatística de paridade (calibração, alta, p_f = 0,1)", "qnt_excursions.csv",
     None, "`glr_true_ref`: mesma janela com a paridade esperada verdadeira de cada item como referência (só avaliador)."),
    ("7. QNT: limiar k=1 e k=4 descartando o início das execuções (contrafactual descritivo)",
     "qnt_threshold_counterfactual.csv", None, None),
    ("Números do manuscrito alterados pela auditoria", "numeros_alterados.csv", None, None),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tb = Path(a.tables)
    parts = ["# Tabelas da auditoria SBRC (base fc84c99, análise corrigida `analysis_v2`)", "",
             "Geradas por `scripts/sbrc/audit_render.py` a partir dos CSV em `tables/` (nenhum número transcrito à mão).",
             ""]
    for title, f, _, note in SECTIONS:
        p = tb / f
        if not p.exists():
            continue
        df = pd.read_csv(p)
        parts += [f"## {title}", "", f"Fonte: `tables/{f}`", ""]
        if note:
            parts += [note, ""]
        parts += [md(df), ""]
    Path(a.out).write_text("\n".join(parts), encoding="utf-8")
    print("written", a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
