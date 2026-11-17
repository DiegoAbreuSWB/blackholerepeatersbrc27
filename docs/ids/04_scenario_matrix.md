# 04 — Matriz de cenários, amostragem e viabilidade

## 1. Fatores

Separar fatores **de simulação** (exigem rodar o motor) de fatores **de observação** (aplicados pelo `TelemetryExporter` sobre o mesmo log G0, sem ressimular). Essa separação é a principal alavanca de custo.

### 1.1 Fatores de simulação

| fator | níveis candidatos | observação |
|---|---|---|
| família de topologia | grade, BA (m = 1, 3, 5), ER (p = 0,1–0,5), geométrico/Waxman (distâncias reais), topologias públicas de backbone | ER desconexo ⇒ NO_ROUTE (registrar) |
| tamanho | 12–100 (`sequence-fast`); até 500 (`abstract`) | OOD de escala |
| comprimento de enlace | fixo 2 km; uniforme 1–10 km; derivado da geometria | por enlace, não global |
| perfil de hardware | `ideal`; `nv_phenom_v2` (recalibrado, auditoria F2–F4); outros perfis **só após curadoria com fontes** (candidatos: NV *single-click*, íons aprisionados, memórias de terras-raras multiplexadas) | proibido misturar parâmetros de plataformas diferentes |
| tráfego | sequencial (compatibilidade), Poisson, ON/OFF, rajadas (MMPP) | concorrência exige abandonar reseed por requisição |
| carga ρ | 0,2 / 0,5 / 0,8 da capacidade estimada | capacidade estimada por varredura piloto |
| distribuição de pares | uniforme, Zipf, hotspot (classe de origens "críticas") | controla exposição |
| variante | abort, operation(ok), operation(fail), drop, delay, flip, lie, combinações justificadas (abort+lie) | — |
| modo de alvo | origem, destino, origem∨destino, grupo, sem alvo | — |
| intensidade | 0,1–1,0 (contínua em LHS) | 0 = controle negativo |
| colocação | aleatória, grau, betweenness, gargalo (vértice de corte), coordenada (k atacantes cobrindo um corte) | — |
| fração de atacantes | 0, 1 nó, 5–30 % | — |
| cronograma | sem ataque; um episódio com início ~ U(0,1; 0,7)·duração e duração ~ U(0,1; 0,5)·duração; múltiplos episódios | corrige o vazamento de início (auditoria L1) |
| sementes | ≥ 10 réplicas por célula na fase confirmatória | unidade de replicação = cenário |

### 1.2 Fatores de observação (pós-processamento)

| fator | níveis |
|---|---|
| atraso de coleta | 0, 1 ms, 10 ms, 100 ms |
| perda de telemetria | 0, 1 %, 10 % |
| período de amostragem de snapshots | 1 ms, 10 ms, 100 ms |
| sensores ausentes | nenhum; 10 % dos nós sem telemetria local |
| contadores falsificados | nenhum; atacante falsifica `swap_event`/contadores |
| orçamento de medidas G3 | 0, 1 %, 5 %, 25 % dos pares entregues |

## 2. Combinatória e por que não cruzar tudo

Fatorial completo só dos fatores de simulação (6 famílias × 5 tamanhos × 3 comprimentos × 2 perfis × 4 tráfegos × 3 cargas × 3 distribuições × 7 variantes × 5 alvos × 4 intensidades × 5 colocações × 4 frações × 3 cronogramas) ≈ **5·10⁷ células** (sem contar sementes) — inviável e desnecessário. Estratégia em três estágios:

| estágio | motor | desenho | tamanho | objetivo |
|---|---|---|---|---|
| E1 triagem | `abstract` | Latin Hypercube (fatores contínuos) + fatorial fracionado 2^(k−p) resolução IV (categóricos) | ~5 000 cenários × 5 000 requisições | identificar fatores influentes na **detectabilidade** (diferença de taxas por (nó, origem), exposição, sinal por janela) e regiões degeneradas (sem sinal) |
| E2 confirmatório | `sequence-fast` | arranjo ortogonal / LHS estratificado nos fatores influentes; ≥ 10 sementes por célula escolhida | ~1 500 cenários × 5 000 requisições | dataset v1 |
| E3 OOD | `sequence-fast` | células reservadas (§ 4) | ~300 cenários | testes fora da distribuição |

Fatores de observação: todos os níveis são aplicados a todos os cenários de E2/E3 sem ressimular (custo de exportação apenas).

## 3. Custo e armazenamento (base: medições da auditoria)

| motor / perfil | custo medido | por cenário de 5 000 requisições | E2 (1 500 cenários) |
|---|---|---|---|
| `abstract` | ~1,5·10⁻⁴ s/requisição (A_swap) | ~1 s | — (E1 inteiro < 2 CPU·h) |
| `sequence-fast` ideal | mediana 0,07 s/requisição (B_crn: 14 s/200 req.) | ~6 min | ~150 CPU·h |
| `sequence-fast` NV-like | mediana 0,12 s/requisição; p90 1,6 s; máximo 20 s (C: 24 s / 317 s / 4 062 s por 200 req.) | ~10 min (mediana), cauda de horas | ~250 CPU·h + cauda |
| `sequence-photonic` | ~5 s por par elementar com η ≈ 0,05 | inviável | só validação (≤ 50 pares por regime) |

- **Cauda pesada (C):** limitar cada cenário por orçamento de tempo de simulação e de parede; registrar censura (`censored=true`, motivo) em vez de descartar silenciosamente.
- **Concorrência:** o custo com tráfego concorrente no SeQUeNCe **não foi medido** (questão aberta, § 06); medir no MVP antes de dimensionar E2.
- **Armazenamento:** ~5–10 MB por cenário de 5 000 requisições (todas as vistas, tentativas agregadas) ⇒ v1 ≈ 10–20 GB; Controller-Observable ≈ 2–4 GB.

## 4. Splits e testes fora da distribuição

- Unidade de split = **cenário** (nunca linhas, janelas ou requisições soltas). Grupos: mesma instância de topologia e mesma semente de tráfego ficam no mesmo split.
- Splits in-distribution: train / val / test estratificados por (família, perfil, variante, presença de ataque).
- Conjuntos OOD reservados (nunca vistos no treino nem na seleção de modelo):

| OOD | o que é retido |
|---|---|
| `ood_topology` | uma família inteira (ex.: geométrico/Waxman) |
| `ood_scale` | n > máximo do treino |
| `ood_intensity` | faixas de intensidade não vistas (ex.: treino {0,25; 0,5; 1,0}, teste {0,1; 0,75}) |
| `ood_hardware` | perfil de hardware não visto |
| `ood_load` | carga não vista |
| `ood_variant` | uma variante inteira (ex.: `lie` ou `flip`) |

## 5. Prevalência: realista vs. enriquecida

- Exposição natural observada: ~1 % das requisições, ~0,4 % com ação executada; ~50–60 % dos cenários sem nenhuma requisição elegível (auditoria A6 §2, A7 §4).
- **Campanha realista** (prevalência operacional): para estimar falso alarme por hora e precisão com taxa-base real.
- **Campanha enriquecida**: colocação central, tráfego hotspot sobre origens alvo, mais atacantes, episódios mais longos ⇒ mais positivos por CPU·h.
- Toda linha carrega `sampling_weight` = π_operacional(estrato) / π_campanha(estrato), com estratos definidos por (variante, colocação, distribuição de pares). Métricas reportadas: (i) na prevalência da campanha, (ii) reponderadas para a prevalência operacional declarada.

## 6. Baselines previstos (sem treinar nesta etapa)

| tipo | baseline | observação |
|---|---|---|
| trivial | classe majoritária; limiar fixo de taxa de falha por (nó, origem) | piso de desempenho |
| sequencial | CUSUM / SPRT por (nó, origem), taxa honesta **estimada** | T6 online |
| clássico | regressão logística, random forest, gradient boosting sobre janelas causais | mesmos splits, mesma prevalência |
| QML | só em etapa posterior, com orçamento explícito de dados e qubits e comparação contra clássicos de mesmo orçamento | evitar comparações desiguais |

## 7. MVP (primeira geração de dados, após os pré-requisitos P0)

| item | escolha |
|---|---|
| topologias | grade 3×4 e BA(12, m = 2); 1 instância por semente |
| perfis | `ideal` (p_swap 0,8) e `nv_phenom_v2` (recalibrado, rotulado como fenomenológico) |
| tráfego | Poisson, 1 000 requisições por cenário, carga média de 2 reservas simultâneas (taxa × janela): `ideal` 200 req/s com janela de 10 ms; `nv_phenom_v2` 2 req/s com janela de 1 s (um par elementar leva ~31–39 ms nesse perfil). Por isso o MVP fica em dois arquivos, `configs/framework/mvp_ideal.yaml` e `mvp_nv.yaml`, com as mesmas sementes |
| ataques | sem ataque; abort e operation_success; 1 atacante central; alvo = origem (QBHA direcionado); intensidade **1,0** (decisão de 2026-11-16: com 0,5 a maioria dos cenários atacados não executava nenhuma ação); episódio com prior estacionário |
| sementes | 20 por célula ⇒ 2 topologias × 2 perfis × 3 condições × 20 = **240 cenários** |
| observação | atraso 0 e 10 ms; perda 0 e 1 %; orçamento G3 0 e 5 % |
| custo estimado | ideal ~70 s, NV-like ~120 s por cenário ⇒ ~6–8 CPU·h (≈ 1–2 h em 6 núcleos). **Medido (2026-11-16):** ideal 0,048–0,067 s por requisição (fumaça) ⇒ ~50–65 s por cenário, de acordo; `nv_phenom_v2` (célula BA / abort / semente 0, 1 000 requisições) 7,9 s por cenário, ~15× abaixo da estimativa, porque ~81 % das requisições terminam em TIMEOUT (só 7 SWAP no cenário) ⇒ ~2–3 CPU·h no total |
| exposição ao ataque (medida) | com alvo = origem e intensidade 0,5, a fumaça (200 requisições) teve 0–3 swaps elegíveis por cenário e 6 de 8 cenários atacados sem nenhuma ação executada; na célula `nv_phenom_v2` acima, 0 ações decididas. Resolvido antes do MVP: intensidade 1,0 com alvo = origem e janela/carga próprias do perfil NV (linhas acima); `framework_generate.py` lista os cenários atacados sem ação executada |
| saídas | quatro vistas, rótulos T1/T2/T4/T6, relatório do `QualityValidator`, baselines triviais + CUSUM + regressão logística |
| critério de aceite | todas as verificações do `QualityValidator` passam; teste de vazamento por metadados ≈ acaso; rápido ≡ fotônico na amostra; recall máximo teórico por janela publicado |
