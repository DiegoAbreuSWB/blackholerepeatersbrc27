# Fase 1 — Auditoria funcional e física do SeQUeNCe

- **Versão auditada:** `sequence==1.3.1` (PyPI), Python 3.12.14, ambiente isolado `.venv` criado com `uv` (ver `pyproject.toml`). Todas as afirmações abaixo vêm da leitura do código instalado em `.venv/Lib/site-packages/sequence/`. A documentação online não foi usada como fonte de verdade.
- Os caminhos são relativos ao pacote `sequence/`.

## 1. Resumo executivo

| mecanismo | explícito (estado quântico) | probabilístico / fenomenológico |
|---|---|---|
| Swapping, formalismos ket e matriz densidade (`swapping_circuit.py`) | **BSM por circuito** (CNOT(R1→R2), H(R1), medida Z de ambos) executada na matriz densidade conjunta; resultado sorteado pela regra de Born; correção de Pauli Z^m0 X^m1 aplicada ao qubit do nó direito | o sucesso da BSM é uma moeda `random() < success_prob` sorteada **antes** do circuito; o rótulo de fidelidade da memória é heurístico, `f1·f2·degradation` (padrão 0.95), e **não é derivado do estado** |
| Swapping, formalismo BDS (`swapping_bds.py`) | — | transição **analítica** dos 4 coeficientes de Bell (com gate_fid e meas_fid); sem BSM, sem resultados de medida, sem correções |
| Geração Barrett–Kok (`barret_kok.py`, `components/bsm.py: SingleAtomBSM`) | preparação de \|+⟩, emissão do fóton (chave do estado = qubit da memória), medida dos qubits fotônicos, correções X/Z por round | o estado anunciado é **escrito diretamente** como Ψ± (ket: sorteio de um estado de Bell com prob. F; matriz densidade: mistura de Werner com fidelidade `raw_fidelity`); a perda é uma moeda por fóton (`random() > photon.loss`) |
| Perda em fibra (`optical_channel.py`) | — | `loss = 1 − 10^(−αL/10)`, com α em dB/m; fótons de BK são `is_null` e acumulam perda até o detector |
| Detectores (`detector.py`) | — | eficiência, dark count (Hz), resolução temporal e taxa de contagem |
| Decoerência de memória | **apenas no formalismo BDS** (`Memory.bds_decohere`, canal de Pauli com taxas 1/T·[x,y,z]) | nos formalismos ket e matriz densidade, `coherence_time` **só** agenda uma expiração rígida (cutoff); o estado não decai |
| Expiração | evento `Memory.expire` → `reset()` (descarta o qubit do estado conjunto e escreve \|0⟩) | — |
| Sinalização clássica | atrasos de canal (`ClassicalChannel.delay`, ps) para RSVP, regras e mensagens de swap | — |

## 2. Componentes

### Timeline, Node, QuantumRouter, BSMNode
- `kernel/timeline.py`: simulador de eventos discretos em picossegundos; o formalismo do `QuantumManager` é escolhido no construtor (`formalism=`).
- `topology/node.py:QuantumRouter`: `MemoryArray` + `ResourceManager` + `NetworkManager` (pilha RSVP/encaminhamento/roteamento). `swapping_success_prob` e `swapping_degradation` vêm do template `EntanglementSwapping`. O construtor aceita `gate_fid`/`meas_fid`, mas `RouterNetTopo` **não os repassa** (sempre 1); eles só são usados pelo swapping BDS.
- `BSMNode` contém um `SingleAtomBSM` (padrão) e o protocolo `EntanglementGenerationB`.
- `QuantumRouter.set_down(True)` descarta mensagens recebidas e enviadas (útil para falhas de nó e de controle).

### QuantumChannel / ClassicalChannel
- `RouterNetTopo` cria, para cada `qconnection` do tipo `meet_in_the_middle`, um nó BSM no ponto médio, dois canais quânticos de comprimento L/2 e canais clássicos roteador↔BSM com atraso igual à média dos atrasos clássicos node1↔node2 dividida por 2.
- O roteamento estático gerado pela topologia é **Dijkstra por distância de fibra**. Para usar saltos (como o artigo), as tabelas foram sobrescritas por árvores BFS por destino (`src/qra/routing/hops.py`).

### Memory / MemoryArray (`components/memory.py`)
- O estado é o spin de um átomo único; `raw_fidelity` é a fidelidade do par anunciado; `efficiency` entra como perda do fóton emitido.
- `update_state()` agenda a expiração em `cutoff_ratio × coherence_time` quando `coherence_time > 0`.
- **Peculiaridade encontrada:** `update_expire_time(t)` numa memória **sem** evento de expiração agenda um evento, mas não o grava em `expiration_event`; `get_expire_time()` continua retornando ∞ (teste `test_update_expire_time_quirk_documented`).

### Geração (`generation/barret_kok.py`)
1. Round 1: memória em \|+⟩; `excite()` cria um fóton cuja chave quântica é a própria memória (emaranhamento spin-fóton implícito).
2. `SingleAtomBSM.get()`: quando chegam dois fótons, mede ambos. Se `meas0 ⊕ meas1`, **escreve** o par de memórias como Ψ⁻/Ψ⁺ (estágio 1) e depois Ψ± com fidelidade `raw_fidelity` (estágio 2, `_set_state_with_fidelity`). Em seguida, uma moeda de perda decide se um detector dispara.
3. Round 3: o primário aplica X; o secundário aplica Z se os dois resultados de BSM diferem ⇒ par final Φ⁺. Durante o intervalo entre as duas correções, o par está em outro estado de Bell (observado no rastreamento: F(Φ⁺)=0 no primeiro nó a concluir, 1 depois do segundo).
4. **Conclusão:** a geração é **semi-fenomenológica**. A projeção física de dois fótons num divisor de feixes não é simulada; o resultado é imposto com as estatísticas do protocolo (sucesso ½ por tentativa sem perdas, η² com perdas).

### Swapping (`swapping/swapping_circuit.py`) — o ponto central
```
if rng.random() < success_prob:                          # moeda de sucesso (não física)
    fidelity = f1 * f2 * degradation                     # RÓTULO heurístico
    meas = qm.run_circuit(CNOT(0,1); H(0); M(0); M(1), [left, right], rng.random())   # BSM explícita
    msg_l: meas_res = []      msg_r: meas_res = meas      # só o nó da direita corrige
else:
    falha: fidelity = 0 nas duas mensagens (nenhuma operação quântica)
memórias do meio → RAW (reset: traço parcial + |0⟩)
```
- `EntanglementSwappingB_Circuit.received_message`: se `fidelity > 0` e `now < expire_time`, aplica Z ([1,0]), X ([0,1]) ou X e depois Z ([1,1]), reescreve `entangled_memory` para o nó remoto e marca ENTANGLED. Caso contrário, RAW.
- `QuantumManagerDensity.run_circuit` aplica U ρ U† e mede com probabilidades de Born (`_measure`). O estado pós-medida fica acessível pela chave das memórias. **Logo, o SeQUeNCe expõe o estado pós-medida e permite validar fisicamente o swapping**, o que foi feito em `test_swapping_physics.py`.
- **Limitações:** (i) "falha" é uma moeda sem conteúdo físico, equivalente ao modelo do artigo; (ii) o rótulo de fidelidade das mensagens e memórias é heurístico, e as regras (`es_rule_condition_*`) e o `RequestApp` usam **esse rótulo** para decidir swaps e entregas; (iii) não há ruído de porta nem de medida no swapping por circuito; (iv) não há decoerência.

### Swapping BDS (`swapping/swapping_bds.py`)
Atualização analítica dos coeficientes diagonais com `gate_fid` (despolarizante) e `meas_fid` (troca de bits). É uma abstração **calibrada**, não uma BSM. Foi usada aqui apenas como **referência cruzada** para o modelo de ruído explícito (`test_memory_decoherence.py`).

### ResourceManager / NetworkManager / RSVP
- `RSVPProtocol.schedule`: nós finais reservam `memory_size` memórias e nós intermediários `2·memory_size` (timecards). Uma falta de memória gera REJECT (indisponibilidade de recursos, distinta de falha de swap).
- `ReservationRuleGenerator`: regras EG, EP e ES. O swapping segue um **esquema aninhado** (`_get_swapping_neighbors`): nós de índice ímpar fazem swap primeiro e o caminho é reduzido recursivamente. Não é a cadeia sequencial da Fig. 1 de [L].
- A purificação só dispara com ≥ 2 memórias ligadas ao mesmo vizinho e rótulo < alvo. Com `memory_size = 1` nunca dispara (coerente com o artigo, que não purifica).
- `ResourceManager.expire_rules_by_reservation` remove regras e devolve memórias a RAW.
- `RequestApp.get_memory` conta entrega pelo **rótulo** `info.fidelity ≥ alvo`. Não foi usado: a aplicação deste projeto (`DeliveryApp`) só conta entrega quando os dois extremos se apontam mutuamente e então **lê o estado verdadeiro**.

### QuantumManager
- Ket, matriz densidade, BDS, Fock e estabilizador (stim, com ruído) estão registrados. Os protocolos de swapping existem só para ket/matriz densidade (circuito) e BDS.
- O registro global de formalismo de swapping não é ajustado pelo `Timeline`. Com matriz densidade, o padrão (`ket_vector` → classe de circuito) é usado.

## 3. Respostas às perguntas da Fase 1

1. **O que é explícito?** BSM do swapping, correções de Pauli, consumo e reset de memórias, atrasos clássicos, causalidade de eventos e estado conjunto (ket/matriz densidade).
2. **O que é probabilístico/aproximado?** Sucesso do swapping (moeda), anúncio do par de BK (estado imposto + moeda de perda), perdas, detecção e rótulo de fidelidade.
3. **Objetos de estado:** chaves no `QuantumManagerDensity` (`DensityState(keys, rho)`), `Memory.entangled_memory` e `MemoryInfo.state` (RAW / OCCUPIED / ENTANGLED / PURIFIED).
4. **Geração, swapping e correções:** ver §2.
5. **Consumo:** no swapping, as memórias do meio vão para RAW (com reset) logo após a operação. Em falha, os extremos também vão para RAW ao receber `fidelity = 0`. Na expiração, `reset()`.
6. **Fidelidade, ruído, perda, tempo e falha:** perda e tempo são explícitos; fidelidade só no estado (ket/densidade) ou analítica (BDS); decoerência só no BDS; falha de swap é uma moeda.
7. **Os valores reportados vêm do estado?** Os rótulos `memory.fidelity` / `MemoryInfo.fidelity` **não**. As métricas deste projeto vêm do estado lido no `QuantumManager`.

## 4. Extensões implementadas neste projeto (e por quê)

| extensão | arquivo | justificativa | validação |
|---|---|---|---|
| Decoerência de Pauli nas memórias, aplicada de forma preguiçosa à matriz densidade | `src/qra/physical/noise.py` | o SeQUeNCe não decai estados em ket/densidade (H3 exige decoerência) | contra a fórmula fechada e contra o `bds_decohere` do próprio SeQUeNCe |
| Ruído de porta (despolarizante 2q) e de medida (troca de bits) na BSM | `noise.py`, `protocols.py` | o swapping por circuito ignora gate/meas_fid | contra o `swapping_res` BDS do SeQUeNCe e o oráculo NumPy |
| Subclasses `QraBarretKokA`, `QraSwappingA/B` | `src/qra/quantum/protocols.py` | ganchos de ruído, contabilidade por requisição e ataque | com ganchos desativados: mesma sequência aleatória e mesmos estados do SeQUeNCe original (`test_qra_classes_equivalent_to_sequence`) |
| Roteamento por saltos | `src/qra/routing/hops.py` | o artigo usa saltos; o SeQUeNCe, distância | — |
| Entrega baseada no estado verdadeiro | `src/qra/experiments/sequence_net.py` | o `RequestApp` conta pelo rótulo heurístico | testes de entrega e negativos |
