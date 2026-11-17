# Protocolo experimental — benchmark de detecção e localização de QBHA seletivo

**Versão 0 (pré-piloto), 2026-11-17.** Branch `ids-benchmark`. Este documento fixa hipóteses, desenho, estimandos, métricas e regras temporais **antes** de abrir qualquer resultado de teste. O piloto (§8) serve só para dimensionar sementes, horizonte, janela e orçamento. A versão 1, congelada antes da campanha final, registra o que o piloto mudou, sem olhar o split de teste. Mudanças posteriores ao congelamento ficam marcadas como **exploratórias** ou são avaliadas em campanha nova.

## 1. Perguntas

- **RQ1 — Detectabilidade.** Quais observações separam sabotagem de swapping (abort, operation_success) de operação normal e de falhas benignas de aparência semelhante?
- **RQ2 — Atraso e orçamento.** Sob o mesmo orçamento de falsos alarmes, em quanto tempo, após quantas requisições e com quantas medidas cada método produz evidência?
- **RQ3 — Localização.** Quando o repetidor é identificável, quando só se identifica um conjunto de suspeitos e qual observação ou rota adicional resolve a ambiguidade?
- **RQ4 — Custo da evidência.** Quantas requisições, tentativas de geração e pares de Bell são consumidos até detectar ou localizar? Qual a cobertura obtida com cada orçamento?

Detecção de anomalia, localização de componente e atribuição maliciosa são tarefas distintas e são avaliadas separadamente.

## 2. Modelo de ameaça e observadores

**Atacante.** Um repetidor com controle clássico total do próprio equipamento, sem ações físicas novas. Ele age só nos swaps de reservas cuja origem é o alvo (seletividade por origem), com intensidade q ∈ {0,5; 1,0}, num episódio [t_on, t_off) sorteado com prior estacionário e desconhecido do detector.
- **abort:** não executa a BSM e relata falha. Os pares são consumidos, a disponibilidade cai e não há amostra quântica.
- **operation_success:** mede Z⊗Z em vez da BSM e relata sucesso. A integridade cai. No SeQUeNCe o par entregue tem ⟨XX⟩ = ⟨YY⟩ = 0 e ZZ = ±1 aleatório: medido numa base sorteada, a paridade é uniforme. Equivale a λ = 0 nos três eixos de Pauli (verificado nos dados do MVP: 155 + 165 entregas atacadas).

**Controles benignos** (mesmo nó e mesmo cronograma do atacante, sem seletividade):
- **benign_avail:** falha intermitente de swap com probabilidade p (mesmo ponto da pilha que o abort).
- **benign_integ:** degradação das portas da BSM, um canal despolarizante de dois qubits com probabilidade p. Com probabilidade p o par entregue fica maximamente misto, ou seja, o mesmo efeito por par do operation_success.
- **Emparelhamento por incidência**, sem ajuste pelo teste: p = q · (swaps planejados de primeira tentativa da origem visada no nó, durante o episódio) / (todos os swaps planejados no nó, durante o episódio). O número esperado de swaps afetados é o mesmo do ataque do cenário pareado, e a única diferença é a seletividade. Sob uma visão agregada, que não condiciona por origem, ataque e controle são, por construção, observacionalmente equivalentes em primeira ordem.

**Observadores e visões** (extremos confiáveis na campanha principal):

| visão | conteúdo | conhece |
|---|---|---|
| `ctrl_full` | G1: emissão, origem, destino, rota declarada, desfecho conhecido pela origem; **relatos de swap por nó** | topologia, rota usada, origem, relatos (que o atacante pode falsificar) |
| `endpoint` | G1 sem os relatos por nó (sensibilidade "sem telemetria do equipamento") | topologia, rota, origem, desfecho |
| `quantum` | G3: paridade de um par entregue por amostra (base XX/YY/ZZ sorteada uma vez; par consumido) + rota do par | rota, origem, resultado de paridade |
| `joint` | `endpoint` + `quantum` | — |
| `joint_full` | `ctrl_full` + `quantum` | — |

Nenhuma visão contém G0, estados reais, sementes, parâmetros escondidos, início do ataque ou rotas futuras. Cada registro só é usado depois do seu `t_available_ps` (atraso de coleta de 10 ms; a troca de resultados de paridade chega ao controlador com o mesmo atraso).

## 3. Verdade de referência (G0, nunca usada pelos detectores)

`g0_episode` guarda, por cenário:
- tipo (none/attack/benign), mecanismo, nó, alvo;
- t_on e t_off;
- **primeira oportunidade**: primeiro swap no nó em que o ataque ou a falha poderia agir;
- **primeira ação executada**;
- contagens de oportunidades, ações, requisições afetadas e requisições expostas planejadas.

Episódios sem ação ficam no denominador da análise operacional. A análise condicionada a pelo menos uma ação é reportada à parte.

## 4. Desenho

| família | conteúdo | uso |
|---|---|---|
| principal | grade 3×4 e BA(12, 2); colocação aleatória do atacante; alvo aleatório; roteamento por menor número de saltos | RQ1, RQ2, RQ4 |
| ambiguidade | topologia `r1r2` (`src/qra/framework/topologies.py`); atacante fixo em R1 ou R2; alvo S; roteamento `shortest` ou `diverse` (fração 0,3 de rotas alternativas de até +2 saltos, pela interface normal de reserva, com verificação da rota executada) | RQ3 |
| fora de distribuição | topologia reservada (grade 4×6), só teste | robustez |

- **Perfis**, todos com a mesma demanda (Poisson 2 req/s, janela de reserva 1 s, sinalização causal):
  - `ideal` (p_swap 0,8): falhas naturais;
  - `nv_phenom_v2` determinístico (p_swap 1): controle;
  - `nv_phenom_v2` com p_swap 0,9: sensibilidade fenomenológica.
- **Condições:** none, benign_avail, benign_integ, abort, operation_success.
- **Exposição:** fração do tráfego emitida pela origem visada ∈ {1/12 (uniforme), 1/3 (diagnóstico)}. Vale também nos cenários limpos e benignos pareados.
- **Orçamento de medida:** fração de pares entregues medidos ∈ {0; 0,05; 0,2; 1,0}. É um *replay* com subamostragem sobre a mesma simulação; o custo é o número de pares consumidos.
- **Sementes e splits:** por semente, no ciclo train/test/train/val/train (`runner.assign_split`). Cenários da mesma semente (gêmeos de condição) ficam sempre no mesmo split. Janelas de um cenário nunca são réplicas independentes.

## 5. Métodos

Todo método produz uma série de escores s(t) em instantes de decisão a cada Δ = 5 s, usando só registros com `t_available_ps ≤ t`. Alarme = cruzamento ascendente de um limiar τ.

1. **Baselines:**
   - constante;
   - limiar de taxa de falha agregada;
   - CUSUM e EWMA de falha por origem (endpoint) e por nó × origem (ctrl_full);
   - teste sequencial de paridade por origem (quantum);
   - anomalia de paridade por rota (localização por interseção).
2. **QNT** (`src/qra/benchmark/`):
   - **Modelo direto:** os autovalores de Pauli multiplicam-se ao longo da rota, ⟨σσ⟩ = s_σ Π_c λ_{c,σ}, com s = (+1, −1, +1). O ataque ou falha num nó multiplica por κ os pares das requisições que o têm como nó interior (de uma origem s, ou de todas). A disponibilidade segue p_falha = p0(h) + (1 − p0(h))·δ.
   - **Inversão:** varredura de razão de verossimilhança generalizada (GLR) sobre hipóteses (nó, origem), (nó, ∗) e (enlace, ∗) numa janela móvel.
   - **Conjunto de suspeitos:** hipóteses a até χ²₁(0,95)/2 do máximo da log-verossimilhança. Há abstenção quando o conjunto excede k = 3 nós ou o máximo não supera o limiar.
3. **Aprendizado de máquina:** regressão logística, árvore de decisão, k-NN e Naive Bayes sobre atributos de janela compatíveis com cada visão. Pré-processamento e hiperparâmetros só em treino/validação.

**Calibração:** τ é escolhido na validação para um orçamento comum de **1 falso alarme por hora de operação limpa** (alvo primário). Reporta-se o falso alarme obtido no teste.

## 6. Métricas e regras

- **Tempo limpo:** cenários `none` inteiros, mais o intervalo antes de t_on e depois de t_off + 60 s nos demais. Todo alarme em tempo limpo é falso alarme.
- **Detecção do episódio:** primeiro alarme em [t_first_action, t_off + 60 s).
  - Alarme em [t_on, t_first_action) é **pré-ação**: conta como falso alarme, não como detecção.
  - Episódio sem alarme é **atraso censurado** e fica no denominador.
- **Atraso:** medido desde t_on e desde a primeira ação, em segundos, requisições emitidas e pares medidos. Reporta-se a curva cumulativa com censura, nunca só a mediana dos detectados.
- **Ataque vs. benigno:**
  - alarme num episódio benigno = alarme de anomalia correto, mas **atribuição maliciosa errada**, se o método atribui ataque;
  - a atribuição usa a razão GLR seletiva/não seletiva.
- **Localização**, no alarme (condicional) e no fim do episódio (ponta a ponta, denominador = todos os episódios elegíveis):
  - top-1 e top-3;
  - cobertura e tamanho do conjunto de suspeitos;
  - abstenção;
  - acusação de inocente: top-1 errado sem abstenção.
- **Custo até o alarme:** requisições, pares de aplicação consumidos por medida, tentativas BK do gerador rápido (unidade "tentativa agregada", **não** pulsos), pares elementares gerados e desperdiçados.
- **Incerteza:** bootstrap por grupo de sementes (2 000 réplicas), preservando o pareamento.

## 7. Hipóteses pré-registradas

- **H1:** sem relatos por nó, operation_success não é detectável em visões clássicas, porque os desfechos não mudam. Com G3 é detectável, e o atraso cai com o orçamento de medida e com a exposição.
- **H2:** sob visão agregada, os controles benignos emparelhados produzem as mesmas taxas que o ataque. O condicionamento por origem separa ataque de controle.
- **H3:** no caso `r1r2` com roteamento `shortest`, as hipóteses (R1, S) e (R2, S) têm verossimilhanças idênticas em toda visão fim a fim (não identificáveis). Com `diverse`, a localização correta torna-se possível; o custo extra é medido.
- **H4:** com p_swap = 1 (NV determinístico), o relato de falha por nó identifica abort trivialmente. Isso é um sinal físico legítimo, não vazamento. Com p_swap = 0,9 a vantagem diminui.

## 8. Piloto e orçamento de execução

- **Configurações:** `configs/benchmark/pilot_main.yaml` e `configs/benchmark/pilot_r1r2.yaml`, com 2 sementes cada.
- **O piloto serve só para fixar:**
  - número de requisições (horizonte);
  - sementes por célula, pela contagem de episódios com ação e pela precisão dos intervalos;
  - largura da janela móvel;
  - viabilidade de custo.
- **Orçamento da campanha final:** até ~40 CPU·h, em etapas com retomada por chave.

## Registro de desvios antes do congelamento

- **2026-11-17, piloto principal 1** (`bench_pilot_main`, tag `bench-pilot-2026-11-17`): com colocação aleatória e alvo uniforme, as 4 colocações sorteadas (sementes 1000 e 1001, grade e BA) puseram o atacante em nós que nenhuma rota do alvo atravessa. A exposição planejada foi 0 e o casamento benigno deu p = 0: nenhum ataque executou ação. Isso não é baixa exposição, é ausência de ameaça. **Mudança:** `placement: relay` (atacante uniforme entre os nós que retransmitem alguma rota) e `target_choice: relayed` (alvo uniforme entre as origens que o atacante retransmite para algum destino). Um atacante seletivo escolhe uma vítima que consegue afetar; a exposição continua variando com o número de destinos cobertos e com a fração de tráfego. O piloto principal foi refeito (`bench_pilot_main2`). Decidido só com a tabela de episódios (G0) do piloto; nenhum resultado de detecção foi aberto.

