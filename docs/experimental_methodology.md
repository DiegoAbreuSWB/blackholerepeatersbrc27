# Metodologia experimental

## 1. Níveis de modelagem

| nível | o que é | física | sucesso de swap | ataque |
|---|---|---|---|---|
| **A-orig** | reimplementação fiel do código original ([`original_code_audit.md`](original_code_audit.md)) | nenhuma | produto de 3 fatores por nó (0.8) × termo de fidelidade | o atacante usa 0.4 no seu fator quando a origem é seu alvo |
| **A-swap** | semântica *textual* do artigo | nenhuma | 0.8 por operação de swap | sabotagem com prob. 0.5 em swaps elegíveis (0.8 → 0.4) |
| **B** | SeQUeNCe, pilha completa, cenário ideal | BSM explícita, geração BK fotônica sem perdas, sem ruído | moeda 0.8 do SeQUeNCe | QBHA-abort (intensidade 0.5) em `QraSwappingA` |
| **C** | SeQUeNCe, cenário físico NV ([`physical_parameters.md`](physical_parameters.md)) | perdas, eficiências, decoerência, cutoff, ruído de porta/medida, atrasos | 1 (BSM determinística por portas) | idem B |

Em todos os níveis: `⌊0.2n⌋` atacantes uniformes, um alvo honesto por atacante, alvo casado com a origem da requisição, 100 requisições por execução, orçamento de 2 falhas de swap por requisição (as "2 tentativas" do original) e rotas de menor número de saltos.

## 2. Cenário e pareamento
Um cenário é (topologia, parâmetro, n, semente). Com `numpy.random.SeedSequence([semente, n, código da topologia, 10·parâmetro]).spawn(4)` obtêm-se fluxos **independentes** para (i) grafo, (ii) atacantes e alvos, (iii) tráfego e (iv) eventos. Todos os níveis e ambos os braços (sem/com ataque) de um cenário usam **o mesmo grafo, os mesmos atacantes e alvos e a mesma lista de requisições**. Os braços compartilham o fluxo de eventos (números aleatórios comuns).
- A-orig/A-swap: dois modelos independentes com a mesma semente de eventos.
- B/C: uma única simulação com as 100 requisições do braço sem ataque seguidas das mesmas 100 requisições com as políticas maliciosas ativas (`attack_from_request = 100`). Como as requisições são sequenciais e o estado é liberado entre elas, os braços são comparáveis e só uma topologia é construída.
- **Dois desenhos de pareamento no SeQUeNCe:**
  - **B (fracamente pareado):** mesmo grafo, atacantes e requisições, mas os geradores aleatórios dos nós seguem seu curso. No braço de ataque, cada requisição vê números aleatórios diferentes dos do braço sem ataque. Em 1 cenário de teste, 26 % das requisições tiveram desfecho diferente entre os braços, mesmo sem nenhuma elegível.
  - **B_crn e C (números aleatórios comuns por requisição):** antes de cada requisição, o gerador de **todos** os nós (roteadores e estações BSM) é reiniciado com semente função de (cenário, índice da requisição mod 100). A mesma requisição vê a mesma aleatoriedade física nos dois braços, e só requisições elegíveis podem diferir (verificado: 100 % de desfechos idênticos fora das elegíveis). As decisões do atacante usam um gerador próprio. A redução de variância não introduz viés: cada requisição continua com a mesma distribuição marginal.
  - Manter os dois desenhos é deliberado: o B reproduz o efeito do desenho não pareado do artigo sobre o ruído de T_s; o B_crn mede o efeito com precisão.

Tráfego (igual ao original): origem uniforme entre nós **não maliciosos**; destino uniforme entre os demais nós (pode ser malicioso).

## 3. Desfechos de requisição (mutuamente exclusivos)
`SUCCESS` (par entregue com confirmação mútua e estado lido), `FAIL_SWAP` (orçamento de falhas esgotado; causas `n_fail_natural` / `n_fail_malicious` vindas do ground truth), `TIMEOUT`, `REJECTED` (falta de memória no RSVP), `NO_ROUTE` (grafo ER desconexo); no A-orig, `IMPOSSIBLE` (sem rota ou sem EPR). Todos entram no denominador.

## 4. Métricas e denominadores

| métrica | definição | denominador |
|---|---|---|
| T (taxa de sucesso) | 100 × #SUCCESS / #requisições | todas as requisições do braço (100) |
| **T_s** | T_baseline − T_ataque, **por cenário** (pareado), em p.p. | — |
| T_s condicionado ao alvo (`Ts_elig`) | diferença de sucesso entre requisições **elegíveis**: a rota tem um nó interior atacante cujo alvo é a origem | requisições elegíveis do cenário |
| T_s não elegível | idem para as demais requisições (deve ser ≈ 0: o ataque não as sabota) | requisições não elegíveis |
| U (sucesso útil, B/C) | 100 × #(SUCCESS com F(Φ⁺) ≥ 0.5) / #requisições | todas as requisições |
| F entregue | média de F(Φ⁺) do **estado verdadeiro** dos pares entregues | requisições SUCCESS (condicional à entrega) |
| pares gerados / desperdiçados | pares elementares anunciados; desperdício = gerados − (saltos × entregue) | por requisição |
| swaps tentados / ok / falhos (naturais, maliciosos) | contadores do controlador (ground truth separado) | por requisição |
| latência | t_entrega − t_início da reserva | requisições SUCCESS |

"Elegível" usa o ground truth (posição dos atacantes); serve só para análise, nunca para detecção.

## 5. Estatística
- Unidade de replicação: o cenário. Por ponto (série, n): **30 sementes** no B; **200** no A-orig/A-swap; **20** no C (subconjunto, ver §6).
- Para T_s pareado: média, IC 95 % t de Student, desvio-padrão, mediana, fração de cenários com T_s < 0 e teste de Wilcoxon de postos sinalizados.
- **Estimador do artigo (não pareado)**, reproduzido no A-orig: média de 100 execuções sem ataque (sementes 0–99) menos a média de 100 **outras** execuções com ataque (sementes 100–199), com erro-padrão das duas médias independentes. Serve para mostrar quanto do sinal/ruído da Fig. 3 vem do desenho.
- Nenhuma execução é descartada; erros de execução ficam registrados nos logs (`results/raw/replication/batch_shard*.log`).

## 6. Escopo computacional (limitação declarada)
- O SeQUeNCe em Python puro executa ~1.3–3·10³ eventos/s. A geração BK fotônica com eficiências NV (~750 tentativas por par) é inviável em escala; por isso o nível C usa a **geração BK rápida calibrada** (validada contra a fotônica, ver Gate 3). Swapping, decoerência, cutoff, sinalização e ataque continuam explícitos.
- Mesmo assim, uma execução C em rotas longas leva até ~8 min (re-tentativas de pareamento do gerenciador de recursos durante dezenas de ms simulados). O nível C foi executado em **grade, BA m=3 e ER p=0.3 com n ∈ {12, 24, 36, 48} e 20 sementes**. As demais séries e tamanhos ficam cobertos por A e B.
- Otimizações sem efeito semântico: instanciar só os enlaces/canais usados pelas rotas (requisições sequenciais) e não formatar strings de log desativado.

## 7. Reprodução
```
.venv/Scripts/python.exe -m pytest                       # gates 1-4 + nível A
.venv/Scripts/python.exe scripts/validate_swapping.py    # evidências Gate 1
.venv/Scripts/python.exe scripts/validate_multihop.py    # evidências Gate 2
.venv/Scripts/python.exe scripts/run_experiments.py --workers 6   # Gate 5 (retomável)
.venv/Scripts/python.exe scripts/analyze_replication.py
.venv/Scripts/python.exe scripts/run_monitoring.py run && .venv/Scripts/python.exe scripts/run_monitoring.py analyze
.venv/Scripts/python.exe scripts/run_expansions.py run && .venv/Scripts/python.exe scripts/run_expansions.py analyze
```
Cada script grava um manifesto JSON com versões (Python, SeQUeNCe, NumPy, SciPy, NetworkX, pandas), plataforma, argumentos e hash SHA-256 de `src/`.
