# Registro de Decisões

<!-- Copie este arquivo para docs/DECISIONS.md e preencha.
     Uma entrada por decisão. Numeração sequencial, sem reaproveitar número. -->

## D-001 — Criação da camada Trusted em db/init

**Contexto:** a arquitetura em camadas tem sido muito utilizada atualmente em banco de dados, devido ao aumento da complexidade dos bancos, criações de automações, facilitar a manutenção e melhorar a segurança. A primeira camada, aqui chamada *landing* é onde estão os dados brutos, sem nenhum tratamento. Em seguida, em outro arquivo, foi criada a camada *trusted* que é onde temos o tratamento desses dados de acordo com as necessidades, sem alterar diretamente a fonte original dos dados brutos.

**Opções consideradas:** seria possível atuar diretamente na camada *landing*, mas caso ocorresse algum erro ou mudança, haveria um gasto de tempo e atenção muito grande para fazer essas alterações.

**Decisão:** diante das opções consideradas no momento, a criação da camada *landing* se mostrou a ideal.

**Justificativa:** com a camada *landing*, não importa quantas vezes foi alterado o tratamento dos dados, sempre será possível comparar a camada *raw* com a camada *landing*, para validar se o tratamento está correto, ou se está havendo erro em alguma etapa. Esse histórico seria praticamente impossível de existir alterando diretamente a camada *raw*.

**Trade-off aceito:** em praticamente qualquer sistema e tecnologia, se aumenta a complexidade, diminui a velocidade. A criação da camada *trusted* trás benefícios descritos anteriormente, porém aumenta a complexidade com a criação dessa etapa a mais. Mas os benefícios compensam essa perda de velocidade.

---

## D-002 — <título curto e afirmativo>

**Contexto:**

**Opções consideradas:**

**Decisão:**

**Justificativa:**

**Trade-off aceito:**
