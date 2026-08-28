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

## D-002 — Criação do script de ingestão de dados

**Contexto:** foi criado um script de ingestão de daos em Python, para automação dessa etapa do pipeline.

**Opções consideradas:** seria possível fazer ingestão manual desses dados, mas devido ao grande volume, se tornaria inviável.

**Decisão:** optei pela automação via script em Python pela simplicidade de manutenção e bibliotecas desenvlolvidas especialmente para manipulação de dados.

**Justificativa:** a criação do script em pPython foi feito pela afinidade da linguagem para automações de dados, o que envolve facilidade de uso e bibliotecas desenvolvidas e mantidas para tais fins. E a criação de um script em sí é para segregação de funções, onde em db/init temos as camadas de dados no banco, e aqui em scripts temos os scripts que manipulam esses dados, facilitando eventuais manutenções e melhorias.

**Trade-off aceito:** ingestões manuais podem ser utilizadas em situações onde lidamos com muitos dados sigilosos, sensíveis e ou que precisam de muitas validações de humanos, para evitar erros e vazamentos. Para esse nosso contexto, a solução mais rápida foi a da automação, por não estarmos lidando com dados sensíveis ou sigilosos.

## D-003 — Criação da consulta SQL para filtrar os leads

**Contexto:** após termos os dados tratados, chegamos a etapa da filtragem desses dados, de acordo com os leads indo do maior para o menor, para que o time comercial foque nos leads com maior potencial de sucesso primeiro.

**Opções consideradas:** Filtragem via SQ e também seria possível criar um script em Python para esse filtro.

**Decisão:** foi escolhido a filtragem via SQL.

**Justificativa:** apesar da filtragem via Python ser uma solução mais robusta, ela também é mais lenta. E como essa consulta não exige uma solução tão robusta, optei pelo SQL. A solução ideal é aquela que equilibra velocidade e resultado, nesse caso, a solução com SQL.

**Trade-off aceito:** o SQL é a solução mais rápida para esse caso. Mas uma solução em Python permitiria algumas automações, que no momento não se mostram necessárias.

## D-003 — <título curto e afirmativo>

**Contexto:**

**Opções consideradas:**

**Decisão:**

**Justificativa:**

**Trade-off aceito:**
