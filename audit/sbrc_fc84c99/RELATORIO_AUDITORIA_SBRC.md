# Relatório de auditoria — campanha final SBRC (detecção, localização e mitigação de QBHA)

- **Base auditada:** branch `sbrc-mitigation`, commit `fc84c99` (árvore limpa), protocolo congelado `sbrc-protocol-v1`.
- **Data:** 2026-11-20.
- **Escopo:** definições, denominadores e consistência dos resultados, com os dados já gerados.
- **Simulação nova:** nenhuma; nenhum limiar ou regra da política foi alterado.
- **Preservação:** os dados brutos, `results/sbrc/final/analysis/`, as figuras, `paper/sbrc/` e `paper/sbrc/dist/` ficaram intactos.
- **Onde estão as saídas:** tudo o que foi corrigido ou gerado está em `audit/sbrc_fc84c99/`.
- **Tabelas completas:** estão em `TABELAS_AUDITORIA.md` (geradas dos CSV em `tables/`); este relatório cita os números essenciais.

## Resumo

1. **Quatro erros de análise comprovados**, todos corrigidos na origem (§9). Nenhum muda a conclusão principal de mitigação.
   - **Mitigação efetiva.** A implementação contava como "requisição protegida" rotas de diagnóstico e desvios causados por regras contra nós inocentes. O protocolo §6 exige rota instalada pela regra contra o atacante.
     - 4 de 403 episódios deixam de ser mitigados e 32 têm o tempo aumentado (1,0–11,8 s).
     - Na Tabela 3, op em alta exposição muda de 5 → 0 % (p_f = 0) e de 15 → 10 % (p_f = 0,3).
     - No braço exploratório R1/R2, o atacante em R2 cai de 9/12 → 8/12. A mediana condicional sobe de 43 → 45 s (R1).
   - **Falsos alarmes de "baixa exposição".** O agregado incluía o grupo R1/R2. O artigo imprimia 4 alarmes em 7,6 h e "2 dos 5 grupos"; o correto é 3 em 6,6 h e 1 dos 4 grupos.
   - **Tabela 4.** A coluna *n* contava episódios sem nenhuma requisição na janela, que não entram nas taxas. O n efetivo com p_f = 0,1 é 6, não 10. As taxas não mudam.
   - **Gêmeo limpo do serviço no R1/R2.** O fluxo protegido era definido com o nó errado (o "atacante" da execução limpa é sempre R1). Isso não afeta números do artigo.
2. **Causa do limiar de paridade (14,0 → 51,2).** A causa demonstrada não é a apontada no artigo, a heterogeneidade entre rotas, que é pequena.
   - O que acontece é que a referência causal do detector tem só cerca de 30 itens no início de cada execução de 5 min.
   - O limiar com b = 0,5 foi fixado por **uma única** execução limpa (semente 3011).
   - O artigo foi corrigido para "ausência de detecção confiável com esta configuração".
3. **Afirmações que precisam de restrição** (§10). Os ajustes factuais já estão na cópia corrigida do manuscrito:
   - "mitigado" no ataque sem alvo com p_f = 0 significa só a primeira origem protegida (redução de ações de 26 %);
   - "equiparado" (U⁼ e controles benignos) vale por requisição planejada; nas ações observadas, os controles tiveram 61–72 % das ações do ataque com alvo;
   - quatro grupos de teste ficaram acima de 1 falso alarme/h;
   - quatro classes da tabela NV estavam erradas.
4. **Pacote corrigido.** `dist/sbrc_overleaf_auditoria_fc84c99.zip` (sha256 `344a29d4…fe2`, main.tex na raiz) e `dist/main.pdf` (14 páginas, sem erros).

---

## 0. Estado verificado e reprodutibilidade

- **Estado.** `git rev-parse HEAD` = `fc84c99388346cfe…`, branch `sbrc-mitigation`. O único arquivo não versionado era `results/sbrc/_scratch_analysis.log`.
- **Reprodução das tabelas.** As 10 tabelas versionadas foram regeneradas a partir dos registros existentes com o código de `fc84c99`: detecção, mitigação, falsos alarmes, intervenções, serviço, R1/R2 e suas visões, latência, atribuição e moeda honesta. Todas saíram **idênticas** (`logs/baseline_repro_compare.txt`). O ponto de partida é íntegro.
- **Testes.** Após as correções, a suíte completa passou: 519 testes, 0 falhas, 0 erros (`logs/pytest_audit.log`).

## 1. População experimental

| conjunto | blocos | cenários |
|---|---|---|
| calibração (sementes 3000–3059) | 8 grupos BA (4 p_f × 2 exposições) × 60; b = 0,5 (alta, p_f = 0,1) × 60; R1/R2 × 30 | **570** |
| teste (sementes 2000–2019; R1/R2 2000–2011) | core 1 440 (baixa); diag 960 (alta); r1r2 216; sens 220 | **2 836** |
| exploratório, após a campanha (D-final-1) | `r1r2_tie`: 5 braços × 2 posições (R1, R2) × 12 sementes | **120** |

- **Perfil.** Todos os cenários usam o mesmo perfil físico, `nv_phenom_v2`.
- **Intensidade.** Os ataques com alvo (T) e sem alvo (U) usam intensidade 1, isto é, toda oportunidade.
- **Ataque sem alvo equiparado (U⁼).** Usa probabilidade equiparada; os controles benignos usam a mesma razão.
- **Braços de resposta.**
  - sem resposta (monitor), com resposta e oráculo; o oráculo existe só na alta exposição;
  - com e sem diagnóstico, só no R1/R2;
  - relatos honestos ou omitidos;
  - canal nominal ou com atraso e perda;
  - visão completa ou sem relatos;
  - b = 0,2 ou 0,5.
- **Inventário completo.** O inventário por família, perfil, ataque, alvo, intensidade e modalidade está em `tables/pop_inventory.csv`. As contagens por célula e braço estão em `tables/celulas_ataque.csv`.

**Funil por célula, abort, visão completa, canal nominal.**
- Cada célula tem 20 episódios programados.
- Detecção: no braço sem resposta, vem do *replay*; no braço com resposta, do alerta online.
- "Protegidos" segue a definição corrigida; o valor de `fc84c99` aparece entre parênteses quando difere.

| célula | braço | com oportunidade | com ação | detectados | loc. correta / errada / abstenção | regra contra o atacante no fluxo antes do fim | protegidos antes do fim |
|---|---|---|---|---|---|---|---|
| alta, T, p_f 0 / 0,1 / 0,2 / 0,3 | com resposta | 20 / 20 / 18 / 20 | 20 / 20 / 18 / 20 | todos | 19/1/0; 20/0/0; 18/0/0; 20/0/0 | 20 / 20 / 18 / 20 | 20 / 20 / 18 / 20 |
| alta, T | oráculo | 4 / 3 / 6 / 4 | 4 / 3 / 6 / 3 | n/a | n/a | idem | 4 / 3 / 6 / 3 |
| baixa, T | com resposta | 18 em todos | 18 em todos | 18 / 10 / 7 / 4 | 100 % correta entre detectados | 18 / 10 / 7 / 4 | 15 / 6 / 6 / 4 |
| baixa, U | com resposta | 20 | 20 | 20 / 18 / 16 / 18 | 20/0; 17/1; 16/0; 17/1 | 20 / 17 / 16 / 16 | 18 / 17 / 16 / 15 |
| baixa, U⁼ | com resposta | 20 | 17 / 17 / 17 / 16 | 17 / 3 / 1 / 1 | 17/0; 2/1; 0/1; 1/0 | 17 / 2 / 0 / 1 | 17 / 2 / 0 / 1 |
| alta, op T | com resposta | 20 / 20 / 18 / 20 | 20 / 20 / 18 / 20 | 1 / 3 / 2 / 4 | 0/1; 3/0; 2/0; 2/1/1 | 0 / 2 / 2 / 2 | 0 (1) / 2 / 2 / 2 (3) |

**Saídas dos denominadores, com o motivo verificado em cada episódio.**
- **Sem oportunidade** (2 episódios por célula na baixa exposição com alvo). A origem-alvo não enviou nenhuma requisição pelo atacante durante o ataque.
- **Oportunidade sem ação** (U⁼: 3–4 por célula). A intensidade equiparada (< 1) não sorteou nenhuma ação.
- **Braço com resposta sem ação, com o gêmeo com ação.** São 2 episódios, alta exposição, p_f = 0,2, em abort e em op (sementes 2010 e 2013). Uma regra anterior à primeira ação, nascida de falso alarme, desviou o alvo: na 2013 contra o próprio atacante; na 2010 contra um inocente.
- **Oráculo.** A regra entra em t_on, então só 3–6 dos 20 episódios têm ação (requisições já em curso). A redução de ações pareada (98–99 %) é a métrica válida para o oráculo.
- **Regra instalada sem proteção antes do fim.**
  - Baixa exposição com alvo: 3 / 4 / 1 / 0 episódios. Em 2 / 4 / 1 / 0 deles, a origem-alvo não emitiu requisição entre a instalação e t_off.
  - Baixa exposição, p_f = 0 (com alvo e sem alvo): 1 episódio cada; as requisições sob a regra foram rejeitadas pela reserva.
  - R1/R2 com atacante em H: 12 episódios, nenhuma rota alternativa.

## 2. Detecção vs. mitigação (Tabela 3)

**Célula citada (op, alta exposição, p_f = 0,2):** detecção 2/20 = 10 % e mitigação 2/18 = 11 %.
- São as mesmas sementes, 2008 e 2009, nos dois braços.
- A diferença vem dos **denominadores**: as sementes 2010 e 2013 ficaram sem ação no braço com resposta (§1).
- Não há erro de análise nem ação em braços diferentes. Os IDs estão em `tables/tabela3_episodios.csv`.

**Todas as 32 células** (`tables/tabela3_reconciliacao.csv`):
- Os valores impressos batem com k/N (definição de `fc84c99`).
- Com a correção §9-C1, mudam duas células de op em alta exposição: p_f = 0 vai de 1/20 para 0/20 e p_f = 0,3 de 3/20 para 2/20.
- **Nenhum** episódio foi mitigado sem que o gêmeo sem resposta o tivesse detectado.
- Os episódios detectados e não mitigados estão listados por semente. Em baixa exposição, o motivo é a regra sem requisição na janela ou a detecção tardia.
- Denominadores distintos entre braços só ocorrem na alta exposição com p_f = 0,2. A variante pareada, com o denominador do gêmeo e os protegidos sem ação contados, dá 19/20 (abort) e 3/20 (op).

**Equivalência dos braços até a primeira intervenção** (primeiro comando de regra ou diagnóstico; oráculo em t_on), em 1 668 pares (`tables/gemeos_equivalencia.csv`):
- As requisições concluídas antes da primeira intervenção são **idênticas** em todos os pares: rota, caminho, desfecho, tempos, ações, designação, base, bits e fidelidade.
- A primeira ação é idêntica nos 1 215 pares em que precede a intervenção.
- Os 938 pares sem nenhum comando são idênticos na execução inteira.
- Requisições emitidas antes e concluídas depois diferem em 5 pares, como esperado: a mudança de rota afeta a disputa por recursos depois.
- As diferenças nas mensagens recebidas no oráculo (134 pares) são só de **ordem entre eventos simultâneos**, com o mesmo conteúdo e os mesmos instantes. O detector usa itens estritamente anteriores ao instante de decisão, então isso não o afeta.
- O canal com atraso e perda e a visão sem relatos mudam, legitimamente, as mensagens e as estatísticas.

## 3. Tabela 4 e recuperação de serviço

**Definições conferidas no código** (`scripts/sbrc/analyze.py::service_table`, `sbrc_lib.service`):
- **Regra e origem que abrem a janela.** É a primeira regra cujo nó evitado é o atacante. O início da janela é o menor instante de instalação dessa regra numa origem do fluxo protegido F (no ataque com alvo, a origem-alvo), ou t_on se for maior. O fim da janela é t_off.
- **A regra evita o atacante:** sim, por construção (`node == attacker`).
- **Instalação antes do fim:** episódios com instalação ≥ t_off são descartados.
- **Requisição protegida na janela:** a tabela de `fc84c99` **não** exigia. Em 4 de 10 episódios (baixa exposição com alvo, p_f = 0,1) não houve nenhuma requisição na janela.
- **Regras contra inocentes:** não abrem a janela. Podem estar ativas nela (alta exposição: 3 / 1 / 2 / 0 episódios por nível).
- **Várias regras:** só a primeira contra o atacante define a janela; as seguintes não mudam o início.
- **Três braços:** usam a mesma janela [lo, hi) e as mesmas requisições (mesmo tráfego por semente). F é definido pela rota padrão; o número de requisições é idêntico nos três braços em todas as linhas BA.
  - **Erro C2.** No R1/R2, o gêmeo limpo usava o "atacante" sorteado na execução limpa (sempre R1). Corrigido; não afeta o artigo.
- **Denominador "por requisição":** é o número de requisições de F emitidas na janela, **incluindo** as designadas para verificação. "Disponíveis" = entregues − designadas.
  - Exemplo: alta, T, p_f = 0. Na janela, 1 901 requisições: 1 277 entregues, das quais 248 eram pares de verificação (consumidos). Restam 1 029 disponíveis e 522 bons.
  - Os pares de verificação **são** descontados.
- **Critério F(Φ⁺) > 0,5:** `is_useful` (`src/qra/experiments/sequence_net.py:119-125`), estrito e com margem numérica. É calculado pelo avaliador no estado entregue após a decoerência (`sequence_net.py:595-606`). O controlador nunca o lê (§7).

**Contagens da Tabela 4** (`tables/servico_auditoria.csv`):

| célula | n em fc84c99 | n com requisições na janela (n novo) | n com proteção confirmada |
|---|---|---|---|
| alta, T, p_f 0 / 0,1 / 0,2 / 0,3 | 20 / 20 / 19 / 20 | 20 / 20 / 19 / 20 | 20 / 20 / 19 / 20 |
| baixa, T | 18 / 10 / 7 / 4 | 16 / 6 / 6 / 4 | 15 / 6 / 6 / 4 |
| baixa, U | 20 / 17 / 16 / 16 | 19 / 17 / 16 / 15 | 18 / 17 / 16 / 15 |

- **Taxas.** As taxas da tabela já eram médias só sobre os episódios com requisições; mudou só o *n* exibido.
- **Análise complementar.** Restrita a episódios com proteção confirmada (`analysis_v2/service_confirmed.csv`), nenhuma taxa muda mais de 5 pontos. A maior mudança é na baixa exposição com alvo, p_f = 0: 72 → 76 disponíveis.
- **Linha da alta exposição com p_f = 0,2.** Inclui 1 episódio sem ação, protegido preventivamente (semente 2013).

## 4. Alcance da mitigação (`tables/alcance_mitigacao.csv`)

A métrica corrigida exige que a regra contra o atacante esteja instalada na origem quando a requisição é emitida (campo `avoid`), que a rota não seja de diagnóstico, que a reserva seja aprovada e que o caminho reservado não contenha o atacante. A ausência de tráfego **não** conta.

| célula (com resposta) | mitigados | reqs. de F após a 1ª proteção: evitam / cruzam (aprovadas) | ações sobre F: resp. vs. gêmeo (redução) | todas as ações: redução | 1ª regra: escopo único / todos |
|---|---|---|---|---|---|
| alta, T, p_f 0,1 | 20/20 | 1 193 / 20 | 329 vs 2 568 (87 %) | 87 % | 6 / 14 |
| alta, T, oráculo, p_f 0,1 | 3/3 | 150 / 22 | 38 vs 2 568 (98,5 %) | 98,5 % | 3 / 0 |
| baixa, T, p_f 0,1 | 6/18 | 39 / 0 | 90 vs 161 (44 %) | 44 % | 9 / 1 |
| **baixa, U, p_f 0** | **18/20** | **180 / 301** | **984 vs 1 323 (26 %)** | 26 % | **14 / 6** |
| baixa, U, p_f 0,1 | 17/20 | 510 / 25 | 232 vs 1 152 (80 %) | 80 % | 0 / 17 |

- **Primeira origem ou fluxo protegido.** No ataque com alvo, F tem uma origem. No sem alvo, a mediana é de 5,5 origens; até t_off, 107 das 125 origens de F tinham regra contra o atacante (p_f = 0).
- **Sem alvo, p_f = 0.** A primeira regra teve escopo de uma única origem em 14 dos 20 episódios.
  - Depois da primeira requisição protegida, 301 das 481 requisições aprovadas de F ainda cruzaram o atacante, com 602 ações sofridas.
  - "Mitigado" (18/20), portanto, significa **primeira origem protegida**, não efeito interrompido. O manuscrito corrigido diz isso.
  - Com p_f > 0, a primeira regra cobre todas as origens em quase todos os episódios, e a redução vai a 74–80 %.
- **Redução sobre todo o tráfego exposto.** No ataque com alvo, coincide com a de F (só o alvo é elegível). No sem alvo, a métrica `actred` do artigo já é a redução sobre todo o tráfego (`n_actions` do episódio).
- **Em trânsito e sem alternativa.**
  - Requisições em trânsito na instalação: 0–5 por célula.
  - Episódios com requisição de F sem alternativa: 0–3 por célula BA; 12/12 no R1/R2 com atacante em H.
  - Na alta exposição, cerca de 30 % das requisições de F após a proteção foram rejeitadas pela reserva nas rotas desviadas. Isso já está refletido na Tabela 4.

## 5. Falsos alarmes e intervenções indevidas (`tables/falsos_alarmes.csv`)

**Visão completa, tráfego limpo de teste** (*replay* do braço sem resposta; subidas da união de fluxos). IC exato de Poisson de 95 %. Horas de calibração: 4,99 por grupo BA e 2,49 no R1/R2. A meta de calibração é ⌊1/h × horas⌋ = 4 subidas (2 no R1/R2).

| grupo | horas de teste | alarmes | taxa/h [IC 95 %] | acima de 1/h | regras contra inocentes, braço com resposta (execuções) |
|---|---|---|---|---|---|
| baixa p_f 0 | 1,64 | 0 | 0 [0; 2,2] | | 0 (0/20) |
| baixa p_f 0,1 | 1,64 | 1 | 0,6 [0,02; 3,4] | | 1 (1/20) |
| baixa p_f 0,2 | 1,64 | 0 | 0 [0; 2,2] | | 0 |
| baixa p_f 0,3 | 1,64 | 2 | 1,2 [0,15; 4,4] | **sim** | 2 (2/20) |
| alta p_f 0 | 1,64 | 3 | 1,8 [0,38; 5,3] | **sim** | 1 (1/20) |
| alta p_f 0,1 | 1,64 | 0 | 0 [0; 2,2] | | 0 |
| alta p_f 0,2 | 1,64 | 3 | 1,8 [0,38; 5,3] | **sim** | 3 (3/20) |
| alta p_f 0,3 | 1,64 | 0 | 0 [0; 2,2] | | 0 |
| R1/R2 p_f 0,1 | 0,99 | 1 | 1,0 [0,03; 5,6] | **sim** (por pouco) | 1 (1/12) |

**Sensibilidades** (alta exposição, p_f = 0,1, tráfego limpo com resposta, 1,64 h cada):

| sensibilidade | aberturas de incidente | regras contra inocentes |
|---|---|---|
| canal com atraso e perda | 0 | 0 |
| b = 0,5 | 0 | 0 |
| controlador sem relatos | 3 (1,8/h) | 0 |

O *replay* da visão sem relatos no mesmo grupo também dá 3 subidas (1,8/h). O artigo não sinalizava esse caso; está nas tabelas da auditoria.

**Meta, taxa observada e incerteza.**
- **Meta.** A meta da calibração (1/h) foi aplicada com 5 h limpas por grupo e é cumprida por construção nesses dados: 2–4 subidas por grupo.
- **Taxa observada.** No teste, 4 grupos ficaram acima de 1/h; os demais ficaram abaixo.
- **Incerteza.** Com 1,6 h por grupo, todos os IC 95 % incluem 1/h: o limite inferior é no máximo 0,4 e o superior vai de 2,2 a 5,6. O teste não confirma nem refuta a meta.
- **Agregado.** Baixa exposição: 3 alarmes em 6,6 h (0,46/h). Alta: 6 em 6,6 h (0,91/h).

**A calibração e o teste não contam exatamente a mesma grandeza.**
- A calibração conta subidas da estatística **bruta**: as execuções de calibração não têm regras.
- O *replay* do teste aplica a política, que **reinicia a referência** após uma regra hipotética. Isso ocorreu em 8 execuções limpas.
- Recontando essas execuções com a estatística bruta (`tables/falsos_alarmes_estatistica_bruta.csv`), surgem 2 subidas a mais: baixa p_f = 0,1 vai de 1 para 2 (1,2/h, acima da meta) e o R1/R2 de 1 para 2 (2,0/h).
- Os limiares congelados foram preservados. Não há erro de implementação na calibração.

**Sinalização no manuscrito.**
- Em `fc84c99`, o texto informava as contagens agregadas, mas o agregado de baixa exposição estava errado (§9-C3). A Tabela 3 não marcava as células acima da meta.
- Na cópia corrigida: † nas células acima de 1/h, contagens agregadas corretas e menção explícita de que os intervalos incluem 1/h.

## 6. Localização e dependência de relatos (`tables/localizacao.csv`, `tables/r1r2_lado_a_lado.csv`)

**"Abort localizado em 100 %" vale exatamente para:** alta exposição, abort com alvo, relatos honestos, visão completa ou só relatos, b = 0,2. São 20/20 episódios com ação em cada p_f, tanto entre os detectados como entre todos com ação (a detecção é 20/20). No R1/R2 com relatos honestos, é 36/36.

| tipo de localização | alta, abort T (p_f 0 / 0,1 / 0,2 / 0,3) | baixa, abort T |
|---|---|---|
| condicionada à detecção, visão completa | 20/20 em todos | 18/18; 10/10; 7/7; 4/4 |
| ponta a ponta entre episódios com ação, visão completa | 20/20 em todos | 18/18; 10/18; 7/18; 4/18 |
| só relatos por repetidor | 20/20 em todos | 18/18; 14/18; 9/18 (1 errada); 6/18 |
| só desfechos fim a fim | 14; 13; 16; 14 de 20 (4–6 abstenções, 0–1 errada) | 18/18; 11/18; 6/18; 2/18 |
| só paridades (QNT) | 0/20 (as paridades não veem o abort) | 0 |

**Relatos omitidos.**
- A omissão afeta só os swaps **sabotados** (`plane.py:186-191`, `qbha_triggered`).
- A falha honesta acontece antes do efeito da decisão do atacante, então as falhas naturais na origem-alvo não são marcadas como sabotagem e continuam relatadas.
- Contagem em [t_on, t_off):

| braço | relatos do atacante para o alvo: sucessos | falhas | taxa de falha nas demais origens |
|---|---|---|---|
| alta, honesto | 0 | 2 850 | 8,5 % (36/426) |
| alta, relatos omitidos | 0 | 282 | 8,5 % |
| R1/R2, honesto | 0 | 3 683 | ~10 % |
| R1/R2, relatos omitidos | 0 | 254 | ~10 % |

O par (atacante, alvo) aparece com 100 % de falha, contra cerca de 10 % nas outras origens. É por isso que só os relatos ainda localizam o atacante: 19/20 na alta e 19/24 no R1/R2.

**R1/R2, lado a lado** (p_f = 0,1, abort; definição corrigida; `fc84c99` entre parênteses quando difere):

| bloco | relatos (atacante / controlador) | diagnóstico | atacante | mitigados | regra contra inocente | diagnóstico acionado |
|---|---|---|---|---|---|---|
| planejado | honestos | sim e não | R1 | 12/12 | 1/12 | 0 |
| planejado | honestos | sim e não | R2 | 12/12 | 1/12 | 0 |
| planejado | honestos | sim | H | 0/12 (sem rota) | 0/12 | 0 |
| exploratório | controlador sem relatos | não | R1 / R2 | 2/12 / 0/12 | 0/12 / 3/12 | — |
| exploratório | controlador sem relatos | sim | R1 / R2 | 12/12 / **8/12 (9/12)** | 0/12 / 4/12 | 10 / 9 |
| exploratório | atacante omite | não | R1 / R2 | 10/12 / 5/12 | 1/12 / 4/12 | — |
| exploratório | atacante omite | sim | R1 / R2 | 12/12 / **8/12 (9/12)** | 1/12 / 5/12 | 10 / 9 |

- **Medianas condicionais.** 45 s (R1) e 50 s (R2) com diagnóstico (eram 43 e 45 s).
- **Observação.** Com diagnóstico, os braços "controlador sem relatos" e "atacante omite" produziram tempos idênticos episódio a episódio, mas as regras contra inocentes diferem.
  - Hipótese, não verificada: com diagnóstico, a decisão sai da estatística de desfechos antes que os relatos restantes acumulem evidência.
- **Início do ataque.** O controlador não conhece o início verdadeiro.
  - No código, t_on só chega ao plano no modo oráculo, em que a política não decide (`campaign.py:201-204`, `policy.py:136-138`).
  - O controlador lê apenas o *store* construído das mensagens recebidas (§7).
  - Nos dados, há alarmes antes de t_on em 6 de 280 execuções de ataque na alta exposição e em 14 de 216 no R1/R2 (`tables/controle_sem_t_on.csv`).

## 7. Resultado negativo da QNT

| verificação | resultado | evidência |
|---|---|---|
| cada par amostrado é medido uma vez | OK | `plane.py:363-365` (só na transição de não entregue para entregue), um único sorteio conjunto (`plane.py:198`). Nos dados: 5 837 (b = 0,2) e 14 515 (b = 0,5) pares medidos, todos com exatamente 2 MEAS_RESULT na mesma base |
| bases XX, YY, ZZ e quadro de Pauli | OK | `verify.py:27-57`. A rotação de Y (H·S†) leva +1 a \|0⟩. Sinais Φ⁺ (+1, −1, +1) em `verify.py:28` e `detector.py:32` |
| bits seguem o estado entregue | OK | XX, YY e ZZ são diagonais na base de Bell. A concordância observada vs. a esperada pelas quatro fidelidades de Bell dá \|z\| ≤ 1,4 na calibração. Por nível de p_f, 48 células: z médio −0,36, desvio-padrão 1,06, máximo \|z\| 2,4 |
| paridade só após os dois resultados chegarem | OK | `detector.py:154-166`, com t = max(chegadas). 0 itens fora da chegada mais tardia. Os itens do *replay* batem bit a bit com o registro das requisições |
| pares de verificação consumidos | OK | `app_available = sucesso ∧ ¬designada` (`campaign.py:232`, `sbrc_lib.service`); §3 |
| detector não lê matriz densidade nem fidelidade | OK | Verdade de campo só no simulador (comportamento do atacante, amostragem dos bits) e no avaliador. A política lê só o *store* (`policy.py:128, 159`) |
| modelo da op vs. medidas | OK | O atacante mede Z⊗Z e anuncia sucesso. O par entregue é produto. Concordância observada nos pares sabotados: XX 0,483, YY 0,532, ZZ 0,512 (esperado 0,500). A alternativa isotrópica κ do detector é compatível (ZZ também é afetado) |

**Pequeno defeito.** Um MEAS_RESULT que chega antes do REQ_ISSUED é descartado (`detector.py:157-158`).
- Só pode ocorrer no braço com atraso e perda. É independente do ataque.
- Não corrigido: corrigir exigiria editar `src/` e simular de novo.

**Amostras por episódio** (op com alvo, braço sem resposta; `tables/qnt_samples_summary.csv`). Medianas de pares de verificação medidos em X/Y que passaram pelo atacante enquanto ativo:

| condição | pares X/Y (mediana) | faixa | dos quais sabotados |
|---|---|---|---|
| alta, b = 0,2 | 9,5–11 | 3–21 | 7,5–8,5 |
| alta, b = 0,5 | 29 | — | 24 |
| baixa exposição | 1–2 | — | mediana 0 |

**Por que o limiar de paridade subiu de 14,0 para 51,2** (`tables/qnt_excursions.csv`, `qnt_threshold_counterfactual.csv`, `qnt_route_heterogeneity.csv`):
- **Grupos.** Alta exposição, p_f = 0,1. Visão completa, k = 1: no máximo uma subida por fluxo em 4,99 h. Na visão só paridades (k = 4), o limiar vai de 13,1 para 19,5. Os limiares de desfechos e de relatos são idênticos nos dois orçamentos: mesmas sementes e mesma física.
- **Quem fixou cada limiar.** O de 51,2 foi fixado **só pela semente 3011**. O de 14,0, só pela semente 3038.
- **O que aconteceu na semente 3011.** Aos 103 s, a referência causal tinha 33 paridades, **100 % concordantes**, então λ₀ ≈ 0,985. A janela tinha a discordância honesta normal: 7,3 discordâncias esperadas pelo estado entregue, contra 0,2 pela referência. A estatística chegou a 68,5.
- **Demonstração com referência oráculo.** Nas 12 maiores excursões limpas (b = 0,2 e 0,5), a mesma janela, com a paridade esperada **verdadeira** de cada item como referência (só avaliador), dá GLR de 1,8–7,2, contra 11,8–68,5 com a referência do detector.
- **Heterogeneidade entre rotas.** Entre rotas de mesmo comprimento, a concordância esperada difere no máximo 0,016 do valor do grupo (2 saltos, XX: 0,748–0,769 contra 0,758).
- **Contrafactual descritivo.** Descartando os primeiros 120 s de cada execução (de cerca de 300 s), o limiar k = 1 com b = 0,5 cairia para 24,9; descartando 180 s, para 12,8. Com b = 0,2, para 13,3.
- **Normalização, quadro de Pauli e atribuição.** Nenhum erro encontrado (tabela acima).

**Causa demonstrada.** A referência causal do detector é estimada com poucas dezenas de itens. A regra de calibração, de no máximo k subidas, fica determinada por uma ou duas execuções em que essa referência, por acaso, superestimou a concordância. Com b = 0,5, a janela tem 2,5 vezes mais itens, e a mesma subestimação da discordância honesta gera GLR maiores.

**Hipótese não demonstrada (contribuição secundária).** A heterogeneidade honesta entre rotas de mesmo comprimento.

**Formulação recomendada.** "Com a configuração avaliada (referência causal, b = 0,2 e 0,5, execuções de 5 min), não houve detecção confiável da operação com sucesso anunciado." Não se pode afirmar que a QNT não detectaria esse ataque, nem que mais pares não ajudam.

## 8. Perfil NV e causalidade

**Classificação dos parâmetros.** H = medido em hardware, M = modelado/projetado, S = assumido. Classificação desta auditoria, conferida em `configs/nv_phenom_v2.yaml`, `src/qra/physical/noise.py` e `src/qra/quantum/protocols.py`:

| parâmetro | valor nas execuções | classe | fonte |
|---|---|---|---|
| fidelidade do par anunciado | 0,92 (Werner) | H, fora de contexto | Hensen et al. 2015 (estado NV–NV anunciado, 1,3 km) |
| emissão·coleta·conversão | 0,068 | M | Rozpędek et al. 2019 (projeção com cavidade; conversão 0,3 assumida nessa referência) |
| detecção | 0,8 | **M** (o artigo dizia H) | Rozpędek et al. 2019 |
| porta F_g; leitura F_m | 0,98; 0,95 | **M** (o artigo dizia H) | Rozpędek et al. 2019. F_m entra como canal despolarizante, q = (1 − F_m)/2 |
| transferência para a memória (nós internos) | F_g² = 0,9604 | S, derivado | **faltava na tabela** (`nv_phenom_v2.yaml:32`, `protocols.py:72-73`) |
| a₀, b₀ por tentativa | 1/2000, 1/5000 | **M** (o artigo dizia "H (projeção)") | Rozpędek et al. 2019 |
| a₁, b₁ por tempo; *cutoff* | 1/3 s⁻¹; 50 ms | M; S | Rozpędek et al. 2019; escolha dos autores |
| enlace; atenuação; interfaces | 2 km; 0,2 dB/km; 1 | S | os valores estavam na coluna errada |
| contagens escuras | 10 Hz no perfil, **0** no gerador rápido | M (não usado) | omitido no artigo |
| p_f | 0; 0,1; 0,2; 0,3 | S (sensibilidade) | — |

**Cadeia curta.**
- A "fidelidade de enlace simulada" de 0,92 é a entrada (a cadeia de 1 enlace entrega exatamente 0,92).
- "N₁/e simulado = 2000" é a entrada 1/a₀. No modelo, a coerência X/Y decai como e^(−(a₀+b₀)n), o que dá N₁/e ≈ 1 430 tentativas.
- Corrigido na cópia: "0,92 (= entrada)" e "1/a₀ = 2000 (entrada); X/Y ≈ 1430".

**p_f e intensidade.**
- p_f é uma moeda por **tentativa de swap**, em todos os nós, inclusive o atacante (`campaign.py:131`, `protocols.py:126`).
- O atacante decide antes da moeda, e o efeito só se aplica se o swap teria sucesso (`protocols.py:109-152`).
- Observado: a taxa de falha honesta é 0 / 0,100 / 0,200 / 0,294 (alta) e 0 / 0,101 / 0,193 / 0,296 (baixa), com cerca de 10 mil swaps por célula.
- A intensidade tem denominador próprio: **tentativas de swap elegíveis no atacante**. Com intensidade 1, ações/oportunidades = 1,000 / 0,903 / 0,799 / 0,691, igual a 1 − p_f.
- No U⁼ e nos controles benignos, a probabilidade é a razão de requisições planejadas na primeira tentativa. As ações observadas ficaram em 61–72 % (U⁼) e 63–71 % (avail) das do ataque com alvo. A tabela de baixa exposição mostra, por exemplo, médias de 8,05 contra 4,95 com p_f = 0,1.

**Atrasos.** "Derivado" = da topologia; "configurado" = parâmetro.

| atraso | valor | origem |
|---|---|---|
| fibra por salto | L/c = 2 km / 2·10⁸ m/s = 10 µs | derivado (L do perfil) |
| controlador | nó de menor excentricidade, co-localizado; ≤ 3 saltos | derivado |
| telemetria | saltos × 10 µs + 10 ms de coleta | configurado + derivado |
| decisão | a cada 1 s, janela de 60 s, só mensagens já recebidas | configurado |
| comando | saltos × 10 µs + 1 ms | configurado + derivado |
| instalação | +1 ms | configurado |
| ACK | saltos × 10 µs + 1 ms | configurado + derivado |
| retransmissão (só com perda) | a cada 50 ms até o ACK | configurado |
| sensibilidade de canal | +exponencial de média 50 ms em toda mensagem; 5 % de perda | configurado |

- **As medianas "instalação 2,0 ms após o comando" e "ACK 1,0 ms" são leituras dos atrasos configurados**: 1 + 1 ms + saltos × 10 µs, e 1 ms + saltos × 10 µs. Não são medidas independentes.
- A legenda da Figura 1 dizia "atrasos medidos"; na cópia corrigida diz "observados, decorrentes dos atrasos configurados".
- O tempo até a mitigação é dominado pela detecção: o alerta é 82 % da mediana (225 episódios).

## 9. Correções comprovadas e efeito

| id | onde | erro | correção | efeito |
|---|---|---|---|---|
| C1 | `scripts/sbrc/sbrc_lib.py::closed_loop` | "Requisição protegida" aceitava rota de diagnóstico e desvio por regra contra outro nó; o protocolo §6 exige a regra contra o atacante | exige `attacker ∈ avoid`, sem diagnóstico, aprovada e com caminho sem o atacante. A definição antiga é mantida como `t_protected_v1`. `LOOP_VERSION = 2` | 4/403 episódios deixam de ser mitigados; 32 atrasam 1,0–11,8 s. Tabela 3: op alta, p_f 0 (5 → 0 %) e p_f 0,3 (15 → 10 %). R1/R2 exploratório, R2 com diagnóstico: 9/12 → 8/12 nos dois braços; medianas 43 → 45 s (R1). Controlador sem relatos (alta): 17 → 18 s. Latência: n 227 → 225; alerta 81 → 82 % |
| C2 | `sbrc_lib.py::protected_mask` | Gêmeo limpo do R1/R2 com F definido pelo nó R1 para atacantes em R2/H | F recalculado da rota padrão com o atacante da execução com ataque | Só a coluna "limpo" do serviço R1/R2 (fora do artigo) |
| C3 | `scripts/sbrc/paper_numbers.py` | Agregado de falsos alarmes da baixa exposição incluía o grupo R1/R2 | seleção `ba|… uniform` | Texto: 4 → 3 alarmes, 7,6 → 6,6 h, 0,53 → 0,46/h, "2 dos 5" → "1 dos 4" grupos |
| C4 | `paper_numbers.py::table_service`, `analyze.py::service_summary` | *n* da Tabela 4 contava episódios sem requisição na janela | *n* = episódios que entram nas taxas; novos `n_req`, `n_confirmed` e `service_confirmed.csv` | *n*: 18 → 16, 10 → 6, 7 → 6 (baixa T); 20 → 19, 16 → 15 (baixa U). Taxas inalteradas |

- **Saídas regeneradas.** `analysis_v2/`, `paper/generated/`, `paper/figures/` (curva de mitigação; a linha do tempo mantém a semente 2005) e `dist/`.
- **Números do manuscrito alterados.** 11 de 138 chaves, mais 2 células da Tabela 3 e a coluna *n* da Tabela 4 (`tables/numeros_alterados.csv`).

**Ajustes factuais no manuscrito** (só na cópia `paper/`; 21 substituições exatas em `scripts/sbrc/audit_patch_paper.py`):
- † nas células acima de 1/h e IC dos falsos alarmes;
- denominadores da Tabela 3 no texto;
- "sem alvo, mitigado = primeira origem protegida" e o alcance com p_f = 0;
- legenda da Tabela 4 (denominadores e verificação);
- causa do limiar de paridade, na Seção 6.5, na discussão e na conclusão;
- definição de mitigação no método;
- legenda da Figura 1;
- equiparação dos controles na Seção 3 e na Seção 6.2;
- tabela NV: classes, linha de transferência, valores na coluna certa e entradas marcadas como entrada.

**Defeitos menores não corrigidos (sem efeito nos resultados).**
- `detector.py:157-158` descarta MEAS_RESULT que chega antes do REQ_ISSUED (só no braço com atraso e perda).
- Comentário errado em `tests/test_control_plane.py:44` sobre o estado após Z⊗Z.
- `configs/sbrc/final/sens.yaml` tem chaves duplicadas em `base`; o PyYAML usa a última, que é a pretendida (p_f = 0,1, alta exposição).
- `docs/sbrc/02_protocol.md:35` inverte a ordem moeda/decisão; o artigo está certo.
- `docs/sbrc/03_nv_profile.md:57` cita uma coluna inexistente de `swap_coin.csv`.

## 10. Afirmações

**Sustentadas com os dados atuais.**
- Alta exposição, abort com alvo: protegido antes do fim em 20/20, 20/20, 18/18 e 20/20 episódios com ação. Medianas de 2, 15, 19 e 27 s, dominadas pela detecção (alerta = 82 % do tempo).
  - Comando → instalação → ACK seguem os atrasos configurados.
  - Redução de ações de 79–96 %; oráculo 98–99 %.
- Baixa exposição com falha honesta: abort com alvo raramente mitigado (6/18, 6/18, 4/18).
- Localização do abort com relatos honestos: 100 % em alta exposição e no R1/R2.
- O empate R1/R2 só aparece sem relatos. Sem rota alternativa (H), não há mitigação.
- O desvio elimina a sabotagem, mas os pares bons ficam abaixo do gêmeo limpo; as rotas são mais longas.
- Não houve detecção confiável da operação com sucesso anunciado com a configuração avaliada.
- O controlador não usa t_on, a matriz densidade nem a fidelidade.
- Os braços pareados são equivalentes até a primeira intervenção.

**Precisam de restrição** (já restritas na cópia corrigida).
- "Mitigado" no sem alvo com p_f = 0 significa primeira origem protegida (redução de 26 %).
- U⁼ e os controles benignos são equiparados por requisição planejada; nas ações observadas, tiveram 61–72 % das ações do ataque com alvo. A comparação U⁼ vs. benigno continua válida; T vs. U⁼ não é de mesma magnitude.
- Falsos alarmes: 4 grupos acima de 1/h no teste. Os intervalos incluem 1/h; a meta não foi verificada no teste.
- Causa do limiar de paridade: a referência curta, não a heterogeneidade entre rotas.
- "Localização 100 %" só nas condições do §6. Em baixa exposição, é 100 % condicionada à detecção.
- Tabela NV: as classes H → M e as entradas não são grandezas simuladas.
- Atrasos de milissegundos: são configurados, não medidos.
- R1/R2 exploratório: R2 tem 8/12 com diagnóstico (não 9/12).

**Questões abertas** (não bloqueiam a revisão).
- A coincidência dos braços R1/R2 com diagnóstico (§6) foi explicada só como hipótese.
- A contribuição exata da heterogeneidade entre rotas para o limiar não foi isolada (secundária).
- A meta de 1 alarme/h por grupo não pode ser confirmada com 1,6 h limpas de teste por grupo.
- Os dois defeitos menores do detector e da configuração (§9) ficam para uma versão futura do código.

## 11. Comandos executados

```
git rev-parse HEAD; git status --short; git tag --list 'sbrc*'
# reprodução das tabelas de fc84c99 a partir dos registros existentes
python scripts/sbrc/analyze.py --roots results/sbrc/final/{core,diag,r1r2,sens,r1r2_tie} \
    --thresholds results/sbrc/final/thresholds.json --out audit/sbrc_fc84c99/baseline_repro --steps tables \
    --reuse audit/sbrc_fc84c99/baseline_repro
# análise corrigida (registros de malha fechada recalculados; replays de visões reaproveitados)
python scripts/sbrc/analyze.py --roots ... --thresholds results/sbrc/final/thresholds.json \
    --out audit/sbrc_fc84c99/analysis_v2 --steps loop,views,tables --reuse results/sbrc/final/analysis --workers 6
python scripts/sbrc/analyze.py --roots ... --out audit/sbrc_fc84c99/analysis_v2 --steps tables --reuse results/sbrc/final/analysis
# auditoria
python scripts/sbrc/audit_qnt.py --out audit/sbrc_fc84c99/tables
python scripts/sbrc/audit_cells.py --analysis audit/sbrc_fc84c99/analysis_v2 --out audit/sbrc_fc84c99/tables --workers 6
python scripts/sbrc/audit_fa_raw.py --analysis audit/sbrc_fc84c99/analysis_v2 --out audit/sbrc_fc84c99/tables
python scripts/sbrc/audit_tables.py --analysis audit/sbrc_fc84c99/analysis_v2 --tables audit/sbrc_fc84c99/tables
python scripts/sbrc/audit_render.py --tables audit/sbrc_fc84c99/tables --out audit/sbrc_fc84c99/TABELAS_AUDITORIA.md
# manuscrito corrigido (cópia) e pacote
cp paper/sbrc/{main.tex,references.bib,sbc-template.sty,sbc.bst} + sections/ figures/ generated/ -> audit/sbrc_fc84c99/paper/
python scripts/sbrc/figures.py --analysis audit/sbrc_fc84c99/analysis_v2 --out audit/sbrc_fc84c99/paper/figures
python scripts/sbrc/audit_patch_paper.py --paper audit/sbrc_fc84c99/paper
python scripts/sbrc/paper_numbers.py --analysis audit/sbrc_fc84c99/analysis_v2 --thresholds results/sbrc/final/thresholds.json \
    --audit audit/sbrc_fc84c99/tables --out audit/sbrc_fc84c99/paper/generated/numbers.tex --check audit/sbrc_fc84c99/paper/main.tex
python scripts/sbrc/audit_diff_numbers.py paper/sbrc/generated/numbers.tex audit/sbrc_fc84c99/paper/generated/numbers.tex \
    paper/sbrc/main.tex --out audit/sbrc_fc84c99/tables/numeros_alterados.csv
python scripts/sbrc/build_overleaf.py --paper audit/sbrc_fc84c99/paper --out audit/sbrc_fc84c99/dist
python scripts/sbrc/compile_pdf.py --src audit/sbrc_fc84c99/dist/stage --out audit/sbrc_fc84c99/dist
python -m pytest -q
```

**Verificações pertinentes.**
- Reprodução byte a byte das 10 tabelas de `fc84c99`.
- Equivalência de 1 668 pares de gêmeos.
- Bits de verificação contra o estado entregue (z por base e nível).
- Replay do detector nas maiores excursões, com referência real e com referência oráculo.
- Recontagem de falsos alarmes na semântica da calibração.
- Recálculo de F com o atacante recomputado: 0 divergências em 300 execuções.
- `paper_numbers --check`: nenhuma chave faltando.
- `tex_check`: 0 problemas.
- PDF de 14 páginas, sem erros, referências ou citações indefinidas, nem caixas estouradas.

## 12. Respostas diretas

1. **Há algum erro que muda a conclusão principal de mitigação?**
   - Não. Na alta exposição, todos os episódios de abort com alvo continuam protegidos antes do fim, nos mesmos tempos medianos.
   - As correções afetam células secundárias: op (que já era "quase nunca"), o braço exploratório R1/R2 (R2: 9 → 8 de 12) e o texto sobre falsos alarmes e serviço.
   - A explicação do resultado negativo da QNT mudou de causa, mas a conclusão negativa permanece.
2. **Podemos revisar o artigo com os dados atuais?**
   - Sim. Todas as verificações foram possíveis com os dados existentes.
   - A revisão deve partir da cópia corrigida (`audit/sbrc_fc84c99/paper/` e o ZIP), que já incorpora os números e ajustes factuais desta auditoria.
3. **Existe algum teste adicional indispensável?**
   - Não. Nenhuma afirmação que se mantém no texto depende de simulação nova.
   - Dois testes seriam úteis, mas **não** indispensáveis:
     - Afirmar que a meta de 1 alarme/h vale no teste exige cerca de 3,7 h limpas por grupo, para que o limite superior com 0 alarmes fique abaixo de 1/h. Isso é cerca de 45 execuções limpas sem resposta, de 5 min, por grupo.
     - Afirmar que a QNT detecta a op com uma referência melhor exige uma nova versão do detector (src/), nova calibração e novo teste. Isso é um estudo novo, não uma validação.
