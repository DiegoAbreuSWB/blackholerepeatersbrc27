# 06 — Roadmap, próximo sprint e questões abertas

## 1. Roadmap

| fase | entregas | pré-condição | esforço estimado |
|---|---|---|---|
| **Sprint 0 — saneamento (P0 da auditoria)** | `git init` + histórico; manifesto por cenário e chave de cache por conteúdo; patch F1 (validado por monkeypatch); limiar estrito M1; guarda F13; decisão sobre o perfil NV (recalibrar F2/F3/F3b ou renomear para fenomenológico); convenção única de ruído de leitura | aprovação dos autores | 2–4 dias |
| **Sprint 1 — esqueleto do framework + MVP** | `ScenarioSpec` com schema; `SimulatorAdapter` sobre o código atual com barramento de eventos; controlador não onisciente; `TelemetryExporter` G0/G1 (G2/G3 mínimos); `LabelBuilder` com a hierarquia de rótulos; `DatasetBuilder` Parquet; `QualityValidator` com as verificações da auditoria; 240 cenários do MVP | Sprint 0 | 2–3 semanas |
| Sprint 2 — tráfego e telemetria | tráfego concorrente (Poisson, ON/OFF, rajadas) com medição de custo; modelo de telemetria completo (atraso, perda, amostragem, sensores ausentes, falsificação); serviço de medida G3 com consumo de pares | MVP aceito | 2–3 semanas |
| Sprint 3 — triagem E1 | motor `abstract` com o mesmo contrato de eventos; LHS/fatorial fracionado; análise de sensibilidade da detectabilidade | Sprint 2 | 1–2 semanas |
| Sprint 4 — v1 | E2 + E3 OOD; data card; baselines triviais/CUSUM/clássicos; release Zenodo | Sprint 3 | 3–4 semanas (≈ 250–400 CPU·h) |
| Sprint 5+ | novos perfis curados; atacantes adaptativos/coordenados; QML com orçamento controlado | v1 publicada | — |

## 2. Proposta objetiva para o próximo sprint (Sprint 0 + início do Sprint 1)

1. **Proveniência**: `git init`; commit do estado atual como baseline (inclui `docs/audit`, `scripts/audit`, `tests/audit`); `.gitignore` para `results/raw` (dados versionados por manifesto/hash, não no git).
2. **Patches** F1, M1, F13 (diffs em `docs/audit/08_findings_matrix.md` §2), cada um em commit próprio, com o teste de aceitação correspondente; rodar a suíte (hoje 193 testes).
3. **Manifesto por cenário** e chave de cache (`05_publication_and_reproducibility.md` §3); migrar `run_experiments.py`, `run_monitoring.py`, `run_expansions.py`.
4. **Perfil `nv_phenom_v2`**: T_coh na convenção correta (≈ 0,2 s), dephasing por tentativa só em nós que tentam + a₁ por tempo, despolarização b₀/b₁, geração sequencial por nó (1 interface óptica); rodar o teste rápido ≡ fotônico no novo perfil; documentar cada parâmetro com fonte e classe.
5. **Controlador não onisciente** (falha e teardown por mensagens com atraso) atrás de uma flag, com teste de que T_s em tráfego sequencial não muda (os dois braços são afetados igualmente).
6. **`ScenarioSpec` + barramento de eventos + exportador G0/G1** mínimos; gerar 12 cenários de fumaça e rodar o `QualityValidator` (verificações de tempo e vazamento primeiro).
7. Critério de saída do sprint: suíte verde; 12 cenários reprodutíveis byte a byte a partir da chave; vistas G0/G1 separadas sem coluna G0 em G1; teste de vazamento por metadados ≈ acaso.

## 3. Questões abertas (decisão dos autores ou investigação)

| # | questão | por que importa | como resolver |
|---|---|---|---|
| Q1 | Qual é o modelo de telemetria plausível de um controlador de rede quântica (o que é reportado, com que frequência, por qual canal, com que confiança)? | define a vista G1 — o produto principal | revisar propostas de arquitetura de plano de controle quântico; tornar parametrizável e publicar vários níveis |
| Q2 | Qual o custo do SeQUeNCe com tráfego concorrente (muitas reservas simultâneas)? | dimensiona E2 | medir no Sprint 2 com cargas 0,2/0,5/0,8 |
| Q3 | Que plataformas de hardware incluir e com quais fontes? | coerência física dos perfis | curadoria com fonte por parâmetro; NV *single-click* exigiria um protocolo de geração diferente do BK do SeQUeNCe |
| Q4 | Como modelar a falha natural do swap de forma física (hoje uma moeda)? | T7 (natural vs. sabotagem) depende da distribuição natural de falhas | manter a moeda declarada como abstração na v1; avaliar BSM linear-óptica (50 %) como perfil alternativo |
| Q5 | Qual convenção de ruído (trajetória vs. canal médio) usar nos rótulos de qualidade por requisição? | rótulos "útil" e features G3 | decidir no Sprint 0; documentar no perfil |
| Q6 | Como rotular ataques sem alvo e atacantes coordenados (quem é "o" atacante de uma falha)? | T4 com múltiplos atacantes | rótulo multi-rótulo por nó; atribuição pelo log G0 de ação executada |
| Q7 | O operador conhece os parâmetros nominais do hardware? | o que pode ser feature sem vazamento | publicar nominais em `hardware`; proibir valores efetivos do simulador como feature |
| Q8 | Quanto do sinal é explicável só pela exposição (rota pelo atacante)? | evita IDS que aprende "rotas por nó central" e não o ataque | controles com atacante presente e intensidade 0 (negativo duro) |
| Q9 | Como tratar cenários censurados (cauda de tempo do nível C, até ~68 min por 200 requisições)? | viés de seleção se descartados | orçamento por cenário + coluna `censored` + análise de sensibilidade |
| Q10 | Validação externa: há qualquer dado real de rede quântica (testbed) para checar a vista G1? | transferência | buscar colaboração; até lá, declarar no data card |

## 4. O que não fazer nesta etapa

- Não treinar modelos de ML/QML nem gerar campanhas grandes antes do Sprint 0.
- Não usar `results/raw/monitoring` como baseline de detecção (auditoria A7: L1–L4).
- Não publicar fidelidades por requisição fora da vista Oracle.
- Não chamar o perfil atual de "hardware NV realista".
