# Arquitetura do plano de controle em malha fechada

Código: `src/qra/control/` (canal, verificação, detector, política, plano, campanha). Testes: `tests/test_control_plane.py`. Os contratos abaixo são **proposta deste trabalho**, apoiada em princípios arquiteturais informativos (RFC 9340: plano de controle clássico separado do plano de dados, §7; correções de Pauli comunicadas por bits clássicos, §4.3–4.4; monitoramento de fidelidade exige consumir pares, §6.1). Não descrevem um padrão existente.

## 1. Ciclo

Observação → inferência → atuação → verificação, tudo em tempo simulado do SeQUeNCe:

1. **Observação.** Origens, destinos e repetidores emitem telemetria (tabela 2). Cada mensagem é um evento do *timeline*; o controlador só a "vê" no instante de chegada.
2. **Inferência.** A cada Δ = 1 s, o controlador calcula, só com mensagens chegadas **antes** do instante de decisão, a estatística GLR de cada fluxo de evidência (desfechos, relatos, paridades) na janela W = 60 s, e o conjunto de suspeitos acumulando desde t_alarme − W.
3. **Atuação.** Com localização acionável (um único nó no conjunto de suspeitos de razão de verossimilhança, GLR ≥ limiar do fluxo), envia `ROUTE_RULE(evitar v, escopo)` às origens do escopo. Com 2–3 suspeitos e rota discriminante disponível, envia `ROUTE_DIAG` (diagnóstico por rota) à origem implicada.
4. **Verificação.** A origem instala a regra e responde `RULE_ACK`. A regra é dada como *verificada* quando chega um `PATH_CONFIRMED` de requisição emitida sob a regra, de origem do escopo, cujo caminho confirmado não contém v e cuja rota padrão o continha. A proteção (verdade de referência) só é contabilizada quando uma requisição nova do fluxo protegido usa de fato o desvio (caminho reservado sem o atacante).

## 2. Mensagens

| tipo | emissor → receptor | campos | confiança |
|---|---|---|---|
| `REQ_ISSUED` | origem → C | id da requisição, origem, destino, versão de rota, rota solicitada, instante de emissão, prazo (fim da janela) | extremo |
| `PATH_CONFIRMED` | origem → C | id, aprovada?, caminho confirmado (registro RSVP) | operacional |
| `OUTCOME` | origem → C | id, desfecho (SUCCESS, FAIL_SWAP, TIMEOUT, REJECTED), instante em que a origem soube | extremo |
| `SWAP_REPORT` | repetidor → C | id, nó, sucesso anunciado | **possivelmente comprometido** |
| `MEAS_RESULT` | extremo → C | id do par (= id da requisição), medidor, base, bit, instante da medida | extremo |
| `ROUTE_RULE` | C → origem | id da regra, nó evitado, escopo (origem s ou todas) | controlador |
| `ROUTE_DIAG` | C → origem | id, candidatos (a, b), rotas separadoras por destino, orçamento (requisições, prazo) | controlador |
| `RULE_ACK` | origem → C | id da regra/diagnóstico, versão de rota instalada, instante de instalação | extremo |

Registro de cada mensagem: `t_sent`, `t_arrival`, perda e duplicata (`messages.parquet`); o controlador guarda as recebidas (`received.parquet`), que bastam para refazer offline cada decisão.

**Três caminhos distintos por requisição.** *Solicitado/programado*: o que a origem pediu (`REQ_ISSUED`). *Confirmado*: o registro RSVP devolvido na aprovação (`PATH_CONFIRMED`; informação operacional). *Real*: o caminho em que os swaps de fato ocorreram, conhecido só pela instrumentação (G0); o simulador confere que o reservado é igual ao solicitado (`RouteMismatch`).

## 3. Verificação dos pares (QNT)

- **Seleção:** antes da emissão, a origem decide se o par será de verificação (probabilidade b, orçamento) e em qual base (XX, YY, ZZ uniforme), com gerador próprio (`verify`), independente do atacante e da física; as decisões são sorteadas por índice de requisição, então braços pareados verificam as mesmas requisições. A decisão viaja na sinalização fim a fim autenticada e cifrada; repetidores não a veem (premissa).
- **Medida:** quando os dois extremos têm o par, cada um mede seu qubit uma vez na base designada; o par é consumido e **nunca** conta como entrega à aplicação. O resultado conjunto é amostrado da matriz densidade entregue (leitura do estado do simulador só para amostrar a medida); o controlador recebe só os dois bits.
- **Quadro de Pauli:** o protocolo de swapping do SeQUeNCe aplica as correções X/Z no destino antes de declarar o par; referência |Φ⁺⟩, autovalores esperados ⟨XX⟩ = +1, ⟨YY⟩ = −1, ⟨ZZ⟩ = +1; bit 0 = autovalor +1; paridade = (−1)^(m_origem ⊕ m_destino).
- **Paridade só existe** depois que os dois `MEAS_RESULT` chegaram ao controlador (disponibilidade = a chegada mais tardia). Uma tentativa sem entrega gera só observação de disponibilidade (desfecho).

## 4. Atrasos

| atraso | valor no cenário principal | natureza |
|---|---|---|
| propagação clássica entre nós a e b | saltos(a, b) × L / c, L = 2 km, c = 2·10⁸ m/s (10 µs por salto) | **derivado** da topologia simulada (mesmo atraso dos canais clássicos do SeQUeNCe) |
| coleta de telemetria | 10 ms por mensagem | **configurado** (igual às visões G1/G3 do benchmark) |
| processamento de comando / ACK | 1 ms | **configurado** |
| instalação da regra na origem | 1 ms | **configurado** |
| desfecho conhecido na origem | instante físico + propagação até a origem (sinalização causal) | **medido** na simulação |
| disponibilidade das duas medidas | max(chegada da origem, chegada do destino) | **medido** |
| instante de decisão | múltiplos de Δ = 1 s | **configurado** |
| retransmissão de comando sem ACK | 50 ms | **configurado** (só com perda) |

Sensibilidade: atraso exponencial adicional (média configurável), perda e duplicação de mensagens (`ChannelConfig`); o cenário principal não tem atraso variável nem perda.

## 5. Confiança e autenticação

- Mensagens autenticadas identificam o **emissor**. Isso impede que um nó se passe por outro, mas **não** impede que um repetidor comprometido minta sobre o próprio swap: `SWAP_REPORT` é marcado como possivelmente comprometido. No abort o atacante anuncia falha (o relato é verdadeiro); no operation_success anuncia sucesso (falso). Sensibilidade `report_policy: suppress`: o atacante omite os relatos dos swaps que sabotou.
- Extremos (origem e destino) são confiáveis; seus desfechos e medidas não são forjados.
- O registro RSVP do caminho é suposto autenticado salto a salto (premissa); um nó comprometido no caminho não consegue se remover do registro sem quebrar a reserva.
- O que depende de relatos do próprio nó comprometido: só o fluxo `report`. A visão `norep` (desfechos + paridades) é a comparação explícita sem esses relatos.
- O controlador não recebe estados, rótulos, início real do ataque, rotas futuras nem verdade oculta (`tests/test_control_plane.py`: decisão no instante t não muda quando chegam mensagens posteriores; replay offline = decisões online).

## 6. Política

Ver docstring de `src/qra/control/policy.py`. Pontos normativos:

- **Alarme:** união dos fluxos da visão, cada um com limiar próprio; limiares calibrados juntos para ≤ 1 alarme por hora limpa na união (`scripts/sbrc/calibrate.py`).
- **Localização acionável:** conjunto de suspeitos unitário (χ²₁(0,95) da máxima GLR) e GLR ≥ limiar do fluxo; havendo vários fluxos acionáveis, vence o maior GLR/limiar.
- **Escopo:** seletivo (só a origem s) quando GLR(v, s) − GLR(v, ∗) ≥ 3,84; senão, todas as origens.
- **Diagnóstico por rota:** com 2–3 suspeitos e hipótese seletiva, a origem implicada usa rotas que contêm exatamente um dos dois líderes, alternando, por até 30 requisições ou 120 s (sem tráfego extra de sonda; esticamento ≤ 2 saltos).
- **Rota com regra:** caminho mínimo que evita todos os nós evitados; requisições já reservadas mantêm o caminho (*em trânsito*); sem caminho viável, a requisição segue a rota padrão e é marcada `no_alternative` (o fluxo continua exposto e isso é contabilizado).
- **Sem evidência suficiente:** o incidente continua aberto e o motivo é registrado (`below_threshold`, `set_too_large`, `ambiguous_*`, `link_only`); após 240 s sem localização acionável, fecha com `no_actionable_localization` e o alarme é rearmado.
- **Após a regra:** as estatísticas e localizações passam a usar só evidência posterior à regra (*re-baselining*), e um fluxo só volta a dar evidência quando houver ≥ 30 itens de referência pós-regra antes da janela (acomodação); o incidente fica 120 s em verificação e fecha; outra regra só vem de um novo incidente (no máximo 3 regras por execução). Regras não expiram dentro da execução (rollback fica para trabalho futuro).

## 7. Modos

`monitor` (decide e registra o que faria, sem enviar), `respond` (envia comandos), `oracle` (regra contra o atacante instalada no início do ataque, sem atraso; referência rotulada como oráculo). Os modos com a mesma semente são idênticos até a primeira mudança de rota.
