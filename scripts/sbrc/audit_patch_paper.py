"""Factual adjustments of the SBRC manuscript found by the audit of 2026-11-20, applied to a COPY of paper/sbrc
(the original manuscript is preserved). Every replacement is exact and asserted; numbers come from \\res{} keys.

    python scripts/sbrc/audit_patch_paper.py --paper audit/sbrc_fc84c99/paper
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

PATCHES = {
    # ------------------------------------------------------------------ results
    "sections/results.tex": [
        # false alarms: flag the cells above the calibration target and state the uncertainty
        ("ficaram acima de 1 por hora (Figura~\\ref{fig:det}, à direita). Comparações de poder nesses grupos são inconclusivas.",
         "ficaram acima de 1 por hora, a meta da calibração (Figura~\\ref{fig:det}, à direita; $\\dagger$ na "
         "Tabela~\\ref{tab:main}), mas os intervalos de 95\\,\\% por grupo (até \\res{fa/diag/ci_hi_max}/h) incluem 1/h. "
         "Comparações de poder nesses grupos são inconclusivas."),
        # Table 3 caption: denominators, dagger, meaning of "mitigated" for the untargeted attack
        ("episódios mitigados antes do fim do ataque com resposta (\\%), por nível de falha honesta $p_f$; falsos alarmes e "
         "regras contra nós inocentes por hora limpa de teste.}",
         "episódios mitigados antes do fim do ataque com resposta (\\%), por nível de falha honesta $p_f$; falsos alarmes e "
         "regras contra nós inocentes por hora limpa de teste ($\\dagger$: acima de 1/h).}"),
        # denominators of Table 3 (in the text, not in the float)
        ("\\res{mitk/diag/abort/T/respond/pf3} com $p_f=0{,}3$).",
         "\\res{mitk/diag/abort/T/respond/pf3} com $p_f=0{,}3$). Os denominadores são os episódios com ação em cada braço: "
         "com $p_f=0{,}2$, \\res{t3/diag/pf2/pre} episódios com resposta ficaram sem ação porque uma regra anterior à "
         "primeira ação desviou o alvo."),
        # U=: matching is per planned request, not in observed actions
        ("Com ações esperadas equiparadas (U$^=$), a detecção do ataque sem alvo",
         "Com intensidade equiparada (U$^=$; na média, \\res{match/low/ueq/min}--\\res{match/low/ueq/max} das ações do "
         "ataque com alvo, como o controle benigno), a detecção do ataque sem alvo"),
        # reach of the first rule against the untargeted attack (p_f = 0)
        ("A primeira regra costuma valer só para a origem que apareceu primeiro, e a redução cai para "
         "\\res{actred/low/abort/U/respond/pf0}.",
         "A primeira regra costuma valer só para a origem que apareceu primeiro (\\res{reach/low/U/pf0/single} de "
         "\\res{reach/low/U/pf0/n}), e a redução cai para \\res{actred/low/abort/U/respond/pf0}: depois da proteção, "
         "\\res{reach/low/U/pf0/cross} de \\res{reach/low/U/pf0/approved} requisições do tráfego afetado ainda cruzaram o "
         "atacante. Sem alvo, ``mitigado'' na Tabela~\\ref{tab:main} indica só a primeira origem protegida."),
        # Table 4 caption: denominators of the service rates
        ("\\caption{Serviço do fluxo protegido entre a instalação da regra e o fim do ataque (episódios com regra instalada): "
         "pares disponíveis à aplicação e pares bons ($F(\\Phi^+)>0{,}5$, auditado) por requisição, em \\%, sem resposta "
         "(gêmeo pareado), com resposta e no gêmeo limpo, mesma janela.}",
         "\\caption{Serviço do fluxo protegido entre a instalação da regra contra o atacante e o fim do ataque: pares "
         "disponíveis à aplicação e pares bons ($F(\\Phi^+)>0{,}5$, auditado) por requisição do fluxo emitida na janela "
         "(inclui as de verificação, cujos pares não contam), em \\%, sem resposta, com resposta e no gêmeo limpo, mesmas "
         "requisições. $n$: episódios com regra antes do fim e requisições na janela; só com proteção confirmada, as taxas "
         "mudam até \\res{srv/confirmed/maxdiff} pontos.}"),
        # b = 0.5: demonstrated cause of the threshold growth (audit), not the route heterogeneity
        ("A causa provável é a referência do detector, que agrupa as paridades só por número de saltos e base. Diferenças "
         "honestas entre rotas de mesmo comprimento passam a parecer evidência quando há mais amostras. Ganhar poder contra "
         "esse ataque exige uma referência por rota ou verificação concentrada nas rotas suspeitas, não só mais pares.",
         "Esse limiar veio de uma única execução limpa de calibração (semente \\res{qnta/b50/seed}): aos "
         "\\res{qnta/b50/t}~s, a referência causal tinha só \\res{qnta/b50/nref} paridades, \\res{qnta/b50/refagree} "
         "concordantes, e a janela, com a discordância honesta (\\res{qnta/b50/truedis} discordâncias esperadas pelo estado "
         "entregue, \\res{qnta/b50/refdis} pela referência), chegou a \\res{qnta/b50/peak}. Com a paridade verdadeira como "
         "referência (só no simulador), as maiores excursões limpas ficam entre \\res{qnta/glrtrue/min} e "
         "\\res{qnta/glrtrue/max}, e rotas de mesmo comprimento diferem até \\res{qnta/het/maxdev}. O limite está na "
         "referência curta do detector, não só no número de pares: com esta configuração, não houve detecção confiável."),
    ],
    # ------------------------------------------------------------------ discussion and conclusion
    "sections/discussion.tex": [
        ("O ataque sem alvo se expõe pelo volume de ações e foi mitigado na maioria dos episódios.",
         "O ataque sem alvo se expõe pelo volume de ações e teve a primeira origem protegida na maioria dos episódios."),
        ("com a referência por número de saltos, não aumentou o poder (Seção~\\ref{sec:sens}). As alternativas naturais são "
         "uma referência por rota e a verificação adaptativa,",
         "com a referência causal curta do detector, não aumentou o poder (Seção~\\ref{sec:sens}). As alternativas naturais "
         "são uma referência estimada com mais itens e a verificação adaptativa,"),
        ("e nem 20 nem 50\\,\\% de verificação bastaram para vê-la.",
         "e nem 20 nem 50\\,\\% de verificação bastaram para detectá-la de forma confiável com o detector avaliado."),
    ],
    # ------------------------------------------------------------------ method: definition as implemented after the audit
    "sections/method.tex": [
        ("que usa a rota instalada e cujo caminho reservado não contém o atacante.",
         "que usa a rota instalada por uma regra contra o atacante (não por diagnóstico) e cujo caminho reservado não "
         "contém o atacante."),
        ("Os denominadores incluem todos os episódios com pelo menos uma ação.",
         "Os denominadores incluem todos os episódios com pelo menos uma ação, em cada braço."),
    ],
    # ------------------------------------------------------------------ control: configured delays read back
    "sections/control.tex": [
        ("Atrasos medidos na campanha: \\res{lat/summary}.",
         "Atrasos observados na campanha, decorrentes dos atrasos configurados: \\res{lat/summary}."),
    ],
    # ------------------------------------------------------------------ threat model and NV table
    "sections/threat.tex": [
        ("O número esperado de swaps afetados coincide com o do ataque com alvo; só a seletividade muda. A mesma razão "
         "define o ataque \\emph{sem alvo equiparado} (U$^=$), com ações esperadas iguais às do ataque com alvo.",
         "A probabilidade iguala os swaps afetados esperados na primeira tentativa de cada requisição planejada; "
         "observadas, as ações dos controles foram \\res{match/low/bavail/min}--\\res{match/low/bavail/max} das do "
         "ataque com alvo. A mesma razão define o ataque \\emph{sem alvo equiparado} (U$^=$; "
         "\\res{match/low/ueq/min}--\\res{match/low/ueq/max})."),
        ("emissão$\\cdot$coleta$\\cdot$conversão; detecção & 0,068; 0,8 & \\cite{rozpedek2019nearterm} / M; H \\\\",
         "emissão$\\cdot$coleta$\\cdot$conversão; detecção & 0,068; 0,8 & \\cite{rozpedek2019nearterm} / M \\\\"),
        ("porta de 2 qubits $F_g$; leitura $F_m$ & 0,98; 0,95 & \\cite{rozpedek2019nearterm} / H \\\\",
         "porta $F_g$; leitura $F_m$; transferência (nós internos) & 0,98; 0,95; $F_g^2$ & "
         "\\cite{rozpedek2019nearterm} / M; M; S \\\\"),
        ("ruído da memória por tentativa $a_0$, $b_0$ & 1/2000, 1/5000 & \\cite{rozpedek2019nearterm} / H (projeção) \\\\",
         "ruído da memória por tentativa $a_0$, $b_0$ & 1/2000, 1/5000 & \\cite{rozpedek2019nearterm} / M \\\\"),
        ("ruído por tempo $a_1$, $b_1$; \\emph{cutoff} & 1/3~s$^{-1}$; 50~ms & \\cite{rozpedek2019nearterm} / H; S \\\\",
         "ruído por tempo $a_1$, $b_1$; \\emph{cutoff} & 1/3~s$^{-1}$; 50~ms & \\cite{rozpedek2019nearterm} / M; S \\\\"),
        ("enlace 2~km, 0,2~dB/km; 1 interface óptica/nó & --- & S \\\\",
         "enlace; atenuação; interfaces ópticas/nó & 2~km; 0,2~dB/km; 1 & S \\\\"),
        ("fidelidade de enlace & \\res{nv/link_F} &", "fidelidade de enlace & \\res{nv/link_F} (= entrada) &"),
        ("memória: $N_{1/e}$ (tentativas) & 2000 &",
         "memória: $N_{1/e}$ (tentativas) & $1/a_0=2000$ (entrada); $X/Y$: $\\approx$1430 &"),
    ],
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", required=True)
    args = ap.parse_args()
    root = Path(args.paper)
    if root.resolve() == (Path(__file__).resolve().parents[2] / "paper" / "sbrc").resolve():
        raise SystemExit("refusing to patch the original manuscript; pass a copy")
    n = 0
    for rel, subs in PATCHES.items():
        p = root / rel
        s = p.read_text(encoding="utf-8")
        for old, new in subs:
            if s.count(old) != 1:
                raise SystemExit(f"{rel}: expected exactly one occurrence of: {old[:90]}...")
            s = s.replace(old, new)
            n += 1
        p.write_text(s, encoding="utf-8")
    print(f"{n} replacements applied under {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
