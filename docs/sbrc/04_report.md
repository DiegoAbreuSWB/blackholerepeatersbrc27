# Relatório curto — detecção, localização e mitigação de QBHA em malha fechada (SBRC)

Branch `sbrc-mitigation`; protocolo congelado na tag `sbrc-protocol-v1`. Números gerados de
`results/sbrc/final/analysis/` por `scripts/sbrc/paper_numbers.py` (as mesmas chaves do artigo); `n` = episódios com
pelo menos uma ação maliciosa por célula (15–20 no BA, 12 no R1/R2); intervalos por *bootstrap* de sementes no artefato.

## O que foi feito

- **Plano de controle** em `src/qra/control/` (eventos do SeQUeNCe): telemetria com atraso (saltos × L/c + 10 ms de coleta),
  pares de verificação (sorteio independente do atacante, base X/Y/Z, quadro de Pauli explícito, par consumido e nunca
  entregue), GLR por fluxo com referência causal, localização com conjunto de suspeitos e abstenção, diagnóstico por rota,
  regras de rota com instalação, ACK, retransmissão e verificação no caminho normal de reserva, re-referência após cada
  regra. Modo `monitor` reproduz o gerador legado bit a bit (147/147 cenários da regressão). Suíte completa após a
  campanha: 519 testes aprovados, 0 falhas (`results/sbrc/final/pytest_final.log`).
- **Campanha final**: 3 406 cenários (570 de calibração + 2 836 de teste), 0 erros, mais 120 do braço adicional R1/R2 sem
  relatos (desvio D-final-1). Inventários SHA-256 em `results/sbrc/final/<bloco>/inventory.csv` (0 divergências).
- **Artigo** em `paper/sbrc/` (modelo SBC, português, Abstract e Resumo), PDF compilado com TeX Live 2026 (WSL) e ZIP para
  o Overleaf em `paper/sbrc/dist/`.

## Respostas

**Q1 — detecção.** Abort com alvo em baixa exposição: 100 % com p_f = 0; 56 %, 39 % e 22 % com p_f = 0,1/0,2/0,3. Sem alvo
(mesma intensidade): 90/80/90 %. Sem alvo com ações equiparadas: 18/6/6 %, no nível da falha benigna de mesma magnitude
(25/25/7 %) — o ganho do sem alvo vem do número de ações. Alta exposição: abort 100 % em todos os níveis (atraso mediano
de 1 a 25 s). Operation_success: não se separa do ruído com b = 0,2 (alta: 5–20 %, igual ao despolarizante benigno e à
linha de base de paridade por rota; baixa: 0–6 %); um episódio típico de alta exposição tem só 10 paridades X/Y pelo
atacante. Falso alarme no teste (visão completa): 3 em 6,6 h (baixa) e 6 em 6,6 h (alta); 1 + 2 dos 8 grupos acima de
1/h (≈1,6 h por grupo: estimativa grosseira).

**Q2 — localização.** Com relatos, o abort é localizado no nó certo sempre que detectado (alta: 100 %, errada 0 %). Só com
desfechos: 65 % (rotas compartilham nós). No R1/R2 com relatos honestos o empate não se forma (o atacante se denuncia
pelos relatos; conjunto de suspeitos unitário) e o diagnóstico por rota nunca é acionado; no *replay* sem relatos,
R1 e R2 empatam em 92 % (atacante em R1) e 83 % (em R2) dos episódios. No braço adicional (sem relatos, online), o
diagnóstico por rota foi acionado em 10/12 (R1) e 9/12 (R2) episódios, com ~2 requisições de diagnóstico, e elevou a
mitigação de 2/12 para 12/12 (R1) e de 0/12 para 9/12 (R2), em 43 s medianos; com o atacante omitindo relatos: 10/12 →
12/12 (R1) e 5/12 → 9/12 (R2). Custo: regra contra inocente em 4/12 episódios com o atacante em R2 (3/12 sem
diagnóstico). Com o atacante em H, o abort é detectado e localizado em 12/12, mas 0/12 mitigados (sem rota alternativa).

**Q3 — mitigação.** Alta exposição, abort com alvo: 20/20, 20/20, 18/18 e 20/20 episódios protegidos antes do fim, em
2, 15, 19 e 27 s medianos desde a primeira ação; o alerta é 81 % desse tempo; comando→instalação 2,0 ms, ACK 1,0 ms,
instalação→1ª requisição protegida 2,9 s. A resposta evitou 96/87/87/79 % das ações do atacante sobre o fluxo
protegido (oráculo: 98–99 %). Baixa exposição: abort com alvo 15/18 com p_f = 0, mas 6/18, 6/18 e 4/18 com falha honesta;
sem alvo 15–18/20. Operation_success: quase nunca mitigado. Intervenções em nós inocentes: 3 regras em 6,6 h limpas
(baixa) e 4 em 6,6 h (alta); 4 % e 7 % das execuções com ataque tiveram ao menos uma regra contra inocente.
**Serviço**: o efeito do ataque desaparece (pares disponíveis do fluxo-alvo: 0 % sem resposta, 51 % com resposta, 60 % no
gêmeo limpo, alta, p_f = 0,1), mas a qualidade não volta: pares bons (F > 0,5) 28 % contra 50 % no limpo, porque as rotas
desviadas têm 3,1 saltos contra 2,4. O oráculo tem o mesmo serviço após o desvio: a perda vem da rota, não do atraso.

**Sensibilidades** (alta, p_f = 0,1, abort com alvo): relatos suprimidos — detecção 100 %, localização correta 75 %,
20/20 mitigados (19 s); controlador sem relatos — 20/20 (17 s), 10 % com regra contra inocente; canal com atraso de 50 ms e
5 % de perda — 20/20 (17 s), 0/20 execuções limpas com regra indevida. b = 0,5 contra operation_success: 29 paridades X/Y
por episódio, mas 0/20 mitigados, porque o limiar calibrado de paridade subiu de 14,0 para 51,2.

## Resultados negativos e divergências em relação às hipóteses

- H1 falha para operation_success com b = 0,2 (e b = 0,5): a referência de paridade por (saltos, base) não captura a
  heterogeneidade honesta entre rotas de mesmo comprimento; mais pares inflam a estatística sob tráfego limpo.
- H2: o empate R1/R2 só existe sem relatos; com relatos honestos o diagnóstico por rota é desnecessário.
- H3 confirmada em alta exposição; em baixa, o abort com alvo raramente é mitigado com falha honesta, mas o sem alvo é.
- H5 em parte: a sabotagem desaparece, a qualidade não volta (rotas mais longas).
- Com p_f = 0 e ataque sem alvo, a primeira falha basta para agir e o escopo seletivo da primeira regra cobre só uma origem
  (redução de ações de 26 % contra 74–80 % com falha honesta).
- Com p_f = 0, o limiar de relatos calibrado é 0 (qualquer falha anunciada é anômala): resultado do perfil determinístico,
  não da política.

## Desvios (docs/sbrc/02_protocol.md, "Registro de desvios")

D-final-0: calibração vetorizada antes de abrir o teste; hibernação por bateria (10:58–14:18) sem efeito nos resultados.
D-final-1: braço adicional R1/R2 sem relatos, após abrir o teste. D-final-2: reaproveitamento de análises por chave de
conteúdo; tabela de intervenções separada por política de relatos.

## Pendências

- Autoria, afiliações e agradecimentos (o manuscrito está com autoria omitida); confirmar no edital do SBRC 2027 a política
  de anonimato e de uso de IA generativa.
- Publicação dos artefatos (o texto os descreve como "preparados para disponibilização"; não há endereço público).
- O `sbc-template.sty` oficial (2017) é incompatível com o `hyperref` atual; o artigo não usa links.
- O pacote `inventory.csv` registra os SHA-256; as saídas brutas por cenário (~1,2 GB) ficam fora do git e são regeneráveis
  pela chave de conteúdo.

## Reprodução

Comandos em `docs/sbrc/README.md`.
