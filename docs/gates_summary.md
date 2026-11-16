# Resumo dos gates (PASS/FAIL com justificativa)

Testes automatizados: **145/145** (`results/validation/pytest_final.txt`, executado após todas as alterações de código). Todos os experimentos têm manifesto JSON com versões, argumentos e hash SHA-256 de `src/`.

| gate | critério do plano | evidência | veredito |
|---|---|---|---|
| **0** — auditorias | artigo, código original e SeQUeNCe auditados; tabela de parâmetros com origem e lacunas; hipóteses H1–H5 | `original_paper_audit.md`, `original_code_audit.md`, `sequence_physical_audit.md` | **PASS** |
| **1** — swapping A—R—B | sem EPR remoto antes do swap; estado remoto coerente após correção; sem falso sucesso nos negativos; consumo de memórias; concordância com oráculo independente; evidências salvas | 69 testes; 710/710 tentativas em `results/validation/swapping_validation.csv`; matriz SeQUeNCe = oráculo com erro 1.1·10⁻¹⁶ | **PASS** |
| **2** — multi-hop | pares gerados/consumidos; ordem; estado final; fidelidade; tempo; falhas de repetidor; expiração; falta de recursos; 3–5 enlaces | 19 testes; 360/360 requisições; `multihop_timeline.png` | **PASS** |
| **3** — física | parâmetros com fonte e faixa; sanidade (distância, coerência, causalidade, conservação, probabilidades); efeitos explicados pelo modelo | 40 testes; decoerência e ruído iguais aos modelos BDS do SeQUeNCe (10⁻¹²); BK rápido validado contra o fotônico | **PASS** |
| **4** — QBHA | ataque num repetidor da rota; sem manipular métricas; ground truth separado; fora do alvo não sabotado; falhas naturais não rotuladas como ataque | 11 testes; requisições fora do alvo idênticas bit a bit à execução sem ataque | **PASS** |
| **5** — reprodução | 3 níveis (A, B, C) alinhados, pareamento, ≥ 30 sementes, IC 95 %, métricas obrigatórias, pergunta decisiva respondida | `replication_report.md`; A: 200 sementes × 56 pontos; B e B-crn: 30 × 56; C: 20 × 12 pontos | **PASS com limitação declarada:** C restrito a 3 séries e n ≤ 48 por custo computacional (até 7 min por cenário) |
| **6** — expansões e monitoramento | fração, posição, intensidade, física, roteamento, desperdício, escalabilidade; QST/QNT testadas com observáveis | `replication_report.md` §§ 3, 4a, 4b, 5; `routing_defense_summary.csv`; `monitoring_*.csv` | **PASS com limitações declaradas:** QNT de enlace não implementada; monitoramento só no nível B; telemetria falsificada pelo atacante não modelada |
| **7** — artigo | LaTeX com gráficos dos experimentos validados, fatos do original separados de decisões e resultados novos, referências verificáveis | `paper/main.tex`, `paper/references.bib`, `paper/figures/` | **Rascunho completo; não compilado** (nenhuma distribuição TeX instalada nesta máquina). Checagem estática: sem citações ou referências indefinidas, ambientes balanceados. Autoria a confirmar. |

## Hipóteses

| hipótese | resultado |
|---|---|
| H1 — QBHA seletivo reduz o sucesso de rotas que atravessam o atacante | **Confirmada:** −30 p.p. (B-crn), −28.5 p.p. (C) nas requisições elegíveis |
| H2 — impacto depende de posição, topologia, nº de swaps e memória | **Confirmada para posição** (×3 com atacantes centrais; ×7 em BA m=1), **topologia** (maior em grades e BA esparsas) e **fração/intensidade**. **Sem efeito da memória** com requisições sequenciais. |
| H3 — perdas, decoerência e sinalização mudam os resultados quantitativos | **Parcial:** o T_s agregado não muda de forma relevante. Mudam o nível de sucesso, a latência e o desperdício. A qualidade passa a dominar (≈60 % de entregas úteis), e falhas físicas mascaram o ataque. |
| H4 — métricas agregadas ocultam degradação seletiva | **Confirmada:** ~0.3 p.p. no agregado vs ~30 p.p. condicionado; só ~1 % do tráfego é atingido |
| H5 — detectabilidade depende de ameaça, amostragem, telemetria e método | **Confirmada:** QST de pares entregues é estruturalmente cega a abort/drop; variantes de integridade são detectáveis em princípio, mas raramente com 300 requisições; telemetria condicionada (nó × origem) é a melhor, ainda fraca (≤ 27 %) |
