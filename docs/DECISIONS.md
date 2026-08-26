# Registro de Decisões

## D-001 — Separar dados brutos e dados tratados

**Contexto:** A especificação fornece apenas a tabela `raw.events_raw` como camada de aterrissagem. Todo o schema a jusante é responsabilidade da solução.

**Opções consideradas:** Manter os dados tratados na própria `raw.events_raw` ou criar uma camada separada para os dados tratados.

**Decisão:** Criar a camada `staging`, com a tabela `staging.events`.

**Justificativa:** A separação mantém o dado bruto preservado na fronteira com a fonte e concentra os dados tipados e tratados em uma camada própria, facilitando rastreabilidade e evolução do modelo.

**Trade-off aceito:** A solução passa a ter mais uma camada e mais objetos de banco, aumentando um pouco a complexidade estrutural em troca de melhor separação de responsabilidades.

---

## D-002 — Usar hash da linha original como chave de idempotência

**Contexto:** A especificação exige deduplicação por hash da linha completa e carga idempotente.

**Opções consideradas:** Usar `event_id` como chave, controlar duplicidade somente em Python ou gerar um hash da linha completa.

**Decisão:** Gerar um hash SHA-256 da linha original do JSONL e armazená-lo em `staging.events.event_hash`, definido como `PRIMARY KEY`.

**Justificativa:** O hash representa o conteúdo original recebido da fonte e permite identificar duplicidades mesmo quando os demais campos não possuem uma chave natural confiável. A `PRIMARY KEY` transfere a garantia de unicidade para o schema.

**Trade-off aceito:** O hash é uma chave técnica, não uma chave de negócio, e adiciona uma coluna ao modelo. Em contrapartida, oferece uma garantia explícita de unicidade e idempotência.

---

## D-003 — Recuperar user_id por e-mail quando houver correspondência inequívoca

**Contexto:** Foram identificados 195 eventos sem `user_id`. A especificação exige tratamento explícito para esses casos.

**Opções consideradas:** Manter todos os `user_id` ausentes como `NULL`, criar um identificador artificial ou tentar recuperar o usuário por outro atributo disponível.

**Decisão:** Quando `user_id` estiver ausente, utilizar o e-mail para procurar um `user_id` conhecido. A recuperação somente ocorre quando existe uma associação inequívoca.

**Justificativa:** Dos 195 eventos sem `user_id`, 194 puderam ser relacionados a um usuário existente pelo e-mail. Também foi validado que nenhum e-mail estava associado a múltiplos `user_id`, reduzindo o risco de associação ambígua.

**Trade-off aceito:** A regra depende da qualidade e estabilidade do e-mail. Eventos sem correspondência não são forçados a uma identidade artificial.

---

## D-004 — Manter na RAW o evento sem identidade e excluí-lo da camada analítica

**Contexto:** Um único evento não possui `user_id`, e-mail ou outro dado de contato que permita identificar o lead com segurança.

**Opções consideradas:** Criar um `user_id` fictício, utilizar o próprio e-mail como identificador, criar uma tabela de quarentena ou manter o registro somente na RAW.

**Decisão:** O evento não será carregado na `staging.events` e permanecerá preservado em `raw.events_raw`.

**Justificativa:** Não há evidência suficiente para atribuir o evento a um lead. Criar uma identidade artificial poderia agrupar incorretamente o evento e distorcer o score. Foi considerada a criação de uma tabela de quarentena, mas a opção foi descartada por representar complexidade adicional para um único registro e por estar fora do escopo explícito do desafio.

**Trade-off aceito:** Um evento real deixa de participar da camada analítica e, consequentemente, do score por lead. Em contrapartida, não criamos uma associação incorreta e mantemos o registro original disponível para auditoria na RAW.

---

## D-005 — Assumir UTC para timestamps de origem sem timezone

**Contexto:** `occurred_at` chega em formatos heterogêneos e alguns valores não informam timezone. A camada tratada utiliza `TIMESTAMPTZ`.

**Opções consideradas:** Manter esses valores como texto, rejeitar registros sem timezone ou assumir um fuso padrão.

**Decisão:** Normalizar os timestamps para ISO 8601 e, quando a origem não informar timezone, assumir UTC.

**Justificativa:** A camada tratada exige tipagem temporal real. O uso de UTC evita associar silenciosamente o evento a um fuso local não informado pela fonte e mantém uma convenção única para armazenamento.

**Trade-off aceito:** O instante real desses registros pode ter sido originalmente observado em outro fuso, e essa informação não pode ser recuperada sem metadados adicionais. A decisão privilegia consistência e evita inventar um fuso local.

---

## D-006 — Não utilizar page_view no score

**Contexto:** A fórmula de score especificada pelo desafio considera somente `email_open`, `email_click` e `form_submit`.

**Opções consideradas:** Incluir `page_view` no cálculo ou seguir estritamente a fórmula fornecida.

**Decisão:** Seguir a fórmula especificada e não atribuir pontos a `page_view`.

**Justificativa:** A especificação é o contrato do desafio e determina explicitamente que `page_view` não entra no cálculo.

**Trade-off aceito:** Comportamentos de navegação não contribuem para a priorização comercial, mesmo que possam representar algum nível de interesse em outros contextos.
