# Veredito executivo da auditoria independente (QBHA no SeQUeNCe)

Data: 2026-11-02. Escopo: código em `src/qra`, testes, scripts, configs, dados brutos (26 000 cenários de replicação, 150 de monitoramento, cerca de 19 000 de expansões), relatórios e rascunho do artigo.

**Método:**
- Tudo foi reexecutado ou recomputado a partir dos brutos.
- Três revisões de código foram feitas por agentes sem acesso às conclusões anteriores, porque o código auditado foi escrito por uma sessão anterior do mesmo assistente.
- Os achados de severidade alta foram reconferidos por execução ou pela fonte primária.
- Nenhum resultado anterior foi alterado.

Detalhes nos documentos `01` a `08` desta pasta.

## 1. O que pode ser afirmado cientificamente

1. **O SeQUeNCe 1.3.1 executa um entanglement swapping real.** É uma BSM por circuito sobre a matriz densidade conjunta, com resultado pela regra de Born e correção de Pauli aplicada no destino após o atraso clássico. Evidências:
   - 36 comparações matriciais (A—R—B e A—R1—R2—B, estados mistos arbitrários, as duas ordens de swap) contra uma referência escrita do zero, sem código compartilhado, com erro ≤ 1e-9;
   - teste de regra de Born com probabilidades não uniformes;
   - 16 de 16 mutantes mortos, contando um teste acrescentado (A3).
2. **O QBHA está implementado no protocolo, e não na contabilidade.**
   - Age só em swaps de rotas que atravessam o atacante e cuja origem é alvo. São zero ações fora disso em 720 000 registros.
   - Intensidade 0 é bit a bit o baseline; intensidade 1 atinge só swaps elegíveis.
   - Falhas naturais e induzidas só se distinguem pela verdade de campo (A5).
3. **O efeito agregado do ataque direcionado é pequeno e positivo; o efeito nas requisições atingidas é grande.**

   | nível | T_s (p.p.) | efeito condicional (p.p.) |
   |---|---|---|
   | A_orig | 0,274 [0,236; 0,313] | 17,2 [16,4; 18,1] (flag inexata) |
   | A_swap | 0,263 [0,247; 0,279] | 29,9 [28,8; 30,9] |
   | B_crn | 0,277 [0,244; 0,309] | 30,2 [28,1; 32,3] |
   | C | 0,338 [0,248; 0,427] | 28,5 [23,8; 33,3] |

   - O efeito vem de exposição de cerca de 1 % do tráfego. Os números conferem 45/45 com o relatado, e os ICs de bootstrap acima são novos.
   - Em B_crn, nas requisições atingidas, o sucesso cai de 76,6 % para 46,4 % e os pares desperdiçados sobem de 2,84 para 4,30.
   - Em C, o sucesso cai de 100 % para 71,5 %, os pares desperdiçados sobem de 1,09 para 3,56 e a latência de 78,5 para 86,2 ms (todos conferidos).
4. **No mesmo subconjunto de cenários, o SeQUeNCe ideal e o nível C dão o mesmo T_s:** 0,350 contra 0,338; diferença pareada −0,012 [−0,058; 0,033]. O sinal do efeito se mantém do código original até o nível C.
5. **O desenho não pareado do estudo original basta para produzir sinais erráticos:** 27 % de pontos negativos e 93 % dos ICs cobrindo zero, sobre o próprio modelo original reimplementado.
6. **A tomografia de pares entregues é estruturalmente cega a abort e drop:** o ataque elimina pares em vez de piorá-los.

## 2. O que precisa ser refeito ou qualificado

| alegação atual | problema | ação |
|---|---|---|
| tabela de níveis com C 0,338 vs. B_crn 0,277 (`replication_report.md:14-18`, `paper/main.tex:72-76`) | médias de **desenhos diferentes** (ST1) | tabela pareada no subconjunto de C; nunca dizer "C maior que B" |
| "B → C mostra o efeito da física" | C muda física **e** p_swap 0,8 → 1,0 **e** janela 10 ms → 1 s | acrescentar braço B com p_swap = 1, ou C com p_swap = 0,8, antes de atribuir diferenças à física |
| "parâmetros NV realistas", "colapso de qualidade NV", "≈ 60 % de entregas úteis" | T_coh mapeado 2× rápido demais (F2, confirmado na fonte); dephasing por relógio em vez de por tentativa (F3); despolarização ausente; nós com emissores paralelos (F4); combinação nunca demonstrada | renomear para "perfil fenomenológico inspirado em NV"; recalibrar e **refazer** as métricas de qualidade de C. As de disponibilidade (T_s) não dependem disso |
| "a tendência com tamanho e densidade se mantém desde o código original" | o A_orig **inverte** a ordem das topologias (grade e BA m=1 menos afetadas: condicional 7,5 e 11,3 p.p.) (ST2) | afirmar só o sinal e a queda com o tamanho |
| "A_swap = modelo textual" e "replicação" | A_swap é outro modelo (sucesso de base +28 p.p.); o repositório original não tem dados, então não há reprodução de valores | usar "reprodução de comportamento" (A_orig) e "comparabilidade limitada" (A_swap, B, C) |
| efeito condicional do A_orig (17,2 p.p.) e +0,12 p.p. nas não elegíveis | a flag ignora o Bob atacante e usa outra rota (E1) | recalcular com a mecânica do próprio modelo |
| resultados de detecção (P_detect ≤ 27 %, falso alarme ≤ 3 %) | avaliação conhece o início do ataque (L1); tomografia ressorteada sobre os mesmos pares (L2); horizontes desiguais (L3); taxa honesta verdadeira (L4) | refazer antes de citar como evidência; a conclusão qualitativa do item 1.6 permanece |
| "requisições não elegíveis idênticas entre os braços" | verdade só para B_crn e C; falsa para A_orig, A_swap e B (docstring incorreta) | corrigir a redação |
| estabilidade por ponto | poder baixo por ponto: efeito mínimo detectável mediano de 0,28 p.p. (B_crn) e 0,44 (C) contra efeitos de 0,1 a 0,6 | reportar o agregado e o por série; evitar conclusões ponto a ponto |

## 3. Conferido vs. apenas relatado

| item | estado |
|---|---|
| swapping físico (A—R—B e A—R1—R2—B) | **conferido**: execução + referência independente + mutação |
| decoerência e ruído (fórmulas, aplicação no protocolo) | **conferido**; convenção de escala com defeito (F2) |
| unidades, canais e η | **conferido** nos objetos construídos |
| gerador rápido ≡ fotônico no domínio usado | **conferido**: 4 regimes, incluindo o nominal com η = 0,05 |
| integridade do ataque | **conferido**: dados + execução |
| tabela principal (T_p, T_a, T_s, IC, DP, negativos, condicional) | **conferido**, 45/45 |
| custos do ataque (sucesso, desperdício, latência) e fração útil em C | **conferido** |
| estimador não pareado (27 % / 93 % / faixa) | **conferido** |
| reprodutibilidade bit a bit com o código atual | **conferido** em cerca de 500 cenários; 28 arquivos A_orig antigos divergem |
| expansões (fração, posição, intensidade, física) | **apenas relatado**: proveniência não verificada |
| monitoramento | **apenas relatado** e com avaliação viciada (L1–L4) |
| defesa por roteamento | **apenas relatado** |
| comparação com a Fig. 3 do artigo original | **não verificado** (sem dados originais) |
| compilação do artigo | **não verificado** (sem TeX) |

## 4. Limitações

- **Física:**
  - o sucesso do swap é uma moeda de Bernoulli;
  - o estado gerado é um Werner fenomenológico;
  - o protocolo BK do SeQUeNCe gasta cerca de 46 µs por tentativa em sinalização;
  - o ruído de leitura é sorteado por trajetória, enquanto porta e memória são canais médios;
  - o teardown é onisciente;
  - o modo fotônico com decoerência tem defeito (F1, latente; patch validado).
- **Observabilidade:**
  - os dados brutos misturam verdade de campo (G0) e telemetria (G1/G2) nos mesmos arquivos;
  - não há timestamp de recepção;
  - FAIL_SWAP é conhecido no instante do swap;
  - o índice da requisição revela a época de ataque no monitoramento;
  - o rótulo de fidelidade do ResourceManager não mede qualidade.
- **Estatística:**
  - o nível C cobre 240 cenários, e toda a evidência condicional são 81 requisições;
  - cerca de 59 % dos cenários de B_crn não têm nenhuma requisição elegível;
  - o tráfego é sequencial; os números aleatórios comuns por requisição seriam inválidos com tráfego concorrente.
- **Proveniência:**
  - sem git;
  - manifestos sobrescritos ou ausentes;
  - cache indexado só pelo caminho.

## 5. Mudanças priorizadas

**P0, antes de gerar qualquer dataset:**
1. `git init`, com commits pequenos e uma tag por campanha.
2. Manifesto imutável por cenário (código, config resolvida, semente, versões) e chave de cache por hash (P2, P3).
3. Aplicar o patch de F1 (08 § 2.1) e o limiar estrito (M1, 08 § 2.2).
4. Camada de observação com timestamps de evento e de recepção, e falha relatada por mensagem (não onisciente).
5. Início do ataque sorteado; IDs aleatorizados entre cenários.

**P1, antes de revisar ou publicar o artigo:**
1. Tabela pareada no subconjunto de C, com o braço p_swap = 1.
2. Recalibrar o perfil NV (T, dephasing por tentativa, despolarização) e refazer as métricas de qualidade, ou renomear o perfil.
3. Refazer a avaliação de monitoramento sem L1–L4.
4. Recalcular a elegibilidade do A_orig.
5. Substituir os 28 arquivos antigos, com autorização.
6. Gerar as tabelas do artigo por script.
7. Qualificar as alegações de topologia e de "replicação".

**P2, desejável:**
1. Digitalizar a Fig. 3 original e compará-la estatisticamente.
2. Regenerar expansões e monitoramento com manifesto.
3. Testes de valores de canal.
4. Convenção única de ruído (trajetória vs. canal).

## 6. Critérios bloqueantes do framework de dataset

| critério | situação |
|---|---|
| swapping sem evidência adequada | **não bloqueia**: evidência forte (A3) |
| rótulos de desfechos futuros sem distinção da tarefa | **bloqueia a geração**, não o desenho: o monitoramento atual usa o início conhecido; resolvido no desenho (`docs/ids/03`) |
| métricas usando flags de ataque como observáveis | os detectores não usam flags, mas usam o início conhecido e a taxa verdadeira (L1, L4). **Bloqueia** reutilizar a avaliação atual |
| integridade de timestamps, logs e causas | **bloqueia a geração G1**: falta timestamp de recepção; teardown onisciente |
| reprodutibilidade, proveniência e versões | **bloqueia a geração** até P0-1 e P0-2 |
| divergência do gerador rápido no domínio usado | **não bloqueia**: nenhuma divergência; F1 restringe o modo fotônico com ruído até o patch |
| erro silencioso de métrica ou vazamento treino–teste | M1 e L1–L4 identificados; corrigir no P0 |

## 7. Decisão

**CONDITIONAL GO** para iniciar o framework de datasets de IDS.

- **Autorizado agora:** a arquitetura, o schema e o MVP pequeno descritos em `docs/ids/`.
- **Antes de qualquer campanha de dados:** os itens P0-1 a P0-5.
- **Não usar:**
  - os resultados de monitoramento existentes como baseline;
  - o perfil "NV" como hardware realista;
  - as fidelidades por requisição como features.
