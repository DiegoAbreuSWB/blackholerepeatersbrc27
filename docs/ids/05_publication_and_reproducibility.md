# 05 — Publicação aberta e reprodutibilidade

## 1. Artefatos de cada release

| artefato | formato | conteúdo |
|---|---|---|
| dados | Parquet (zstd) particionado (`02_dataset_schema_proposal.md` §1) | quatro vistas; Oracle publicado em pacote separado, com aviso de uso |
| amostra | CSV (≤ 50 MB) | 2–3 cenários completos de cada vista, para inspeção sem ferramentas |
| schema | `schema.json` (JSON Schema + Arrow), versão semântica `MAJOR.MINOR.PATCH` | colunas, tipos, unidades, classe de observabilidade, descrição |
| data card / datasheet | Markdown (modelo "Datasheets for Datasets") | motivação, composição, processo de coleta (= simulação), pré-processamento, usos recomendados e **não recomendados**, distribuição, manutenção, limitações de realismo |
| perfis de hardware | YAML + tabela com fonte (DOI) por parâmetro, classe (experimental/derivado/hipotético/aspiracional), convenções (ex.: T_coh) | um arquivo por perfil@versão |
| especificações de cenário | `ScenarioSpec` resolvida por cenário | permite regenerar qualquer cenário |
| manifestos | `manifest.json` por cenário + `MANIFEST.sha256` global | hash de código, versões, semente, spec, custo, motor, status (ok/censurado/erro) |
| checksums | SHA-256 de todo arquivo | verificação de integridade |
| código | repositório com tag da release; ambiente travado (`uv.lock`), Dockerfile opcional | gerador + validador + baselines |
| relatório de qualidade | saída do `QualityValidator` | todas as verificações e seus resultados |
| baselines | notebooks/scripts + resultados | triviais, CUSUM, clássicos |

## 2. Licenças e citação

- Dados: **CC BY 4.0**. Código: **Apache-2.0** ou MIT (decisão dos autores).
- DOI por release via Zenodo (versão "concept DOI" + DOI por versão); `CITATION.cff` no repositório.
- Atribuição a SeQUeNCe (licença do simulador respeitada; versão fixada) e às fontes dos parâmetros.

## 3. Reprodutibilidade

1. **Controle de versão obrigatório** (pré-requisito P0 da auditoria): todo cenário publicado referencia um commit.
2. **Chave de conteúdo** do `ExperimentRegistry`:
   ```
   key = sha256( canonical_json(spec_resolvida) || source_hash(src/) || versões(python, sequence, numpy, networkx, pandas) )
   ```
   cache válido só se `manifest.key == key`; nunca sobrescrever um manifesto; regeneração gera nova linha.
3. **Determinismo**: mesma chave ⇒ arquivos idênticos byte a byte (verificado em CI com 1 % dos cenários por release, como na auditoria A1 §3).
4. **Ambiente**: lockfile, imagem de contêiner, registro de SO/CPU (o determinismo do SeQUeNCe foi verificado só em Windows 11 / CPython 3.12 nesta auditoria; CI em Linux recomendado).
5. **Script único de reprodução** por release: `make reproduce RELEASE=v1 SAMPLE=0.01` (amostra) e `SAMPLE=1` (completo), com estimativa de CPU·h.

## 4. Política de correção de bugs

- Errata versionada (`ERRATA.md`) com: defeito, cenários afetados (lista de chaves), impacto medido, versão corrigida.
- PATCH: correção sem mudança de schema nem de distribuição (ex.: metadado). MINOR: colunas novas, cenários novos. MAJOR: mudança de semântica, física ou rótulo — exige regeneração e novo DOI.
- Defeito que afeta rótulos ou física ⇒ release afetada marcada como "superseded" no Zenodo, com ponteiro para a nova.
- Exemplo concreto vindo desta auditoria: F1 (timestamp fotônico), F2 (escala de T_coh), M1 (limiar de utilidade) seriam correções MAJOR se descobertas após publicação.

## 5. Publicação incremental

| release | conteúdo | critério de saída |
|---|---|---|
| **pilot** (v0.1) | MVP (`04_scenario_matrix.md` §7): 240 cenários, 2 topologias, 2 perfis, 2 variantes | QualityValidator verde; revisão interna; baselines triviais |
| **v1** | E2 confirmatório + E3 OOD (~1 800 cenários), todas as variantes, quatro vistas | relatório de qualidade; data card completo; baselines clássicos |
| **v1.x** | novos perfis de hardware curados, novas topologias públicas, tráfego mais rico | sem quebrar schema |
| **v2** | atacantes adaptativos/coordenados, mentira na telemetria com testemunhas, QNT de enlace | — |

## 6. Ética, privacidade e limites

- O dataset é **sintético**: não há dados pessoais, endereços reais, segredos ou credenciais; nenhum identificador de pessoas ou organizações nos dados. Nomes de topologias públicas são citados como fonte, não como alvos.
- **Limitações de realismo e transferência** (obrigatórias no data card): sucesso de swap exógeno; estados gerados fenomenológicos (Werner); protocolo BK do SeQUeNCe com sobrecarga de sinalização; perfis de hardware que não correspondem a dispositivos demonstrados; modelo de telemetria hipotético; ausência de atacantes adaptativos na v1. Resultados de IDS obtidos neste dataset **não** devem ser apresentados como desempenho em redes quânticas reais.
- Uso dual: o dataset descreve ataques a nível de protocolo em simulação; não contém código de exploração de equipamentos reais.
