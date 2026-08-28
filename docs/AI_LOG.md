# Registro de uso de IA

## Objetivo

A inteligência artificial foi utilizada de forma deliberada durante o desenvolvimento do desafio, tanto como ferramenta de implementação quanto como mecanismo de revisão técnica.

Foram utilizadas duas ferramentas com papéis complementares:

* **ChatGPT:** utilizado principalmente como parceiro de desenvolvimento, apoiando a interpretação da especificação, implementação, debugging, modelagem e construção da camada de exposição.
* **Claude:** utilizado posteriormente como **segunda camada de análise e auditoria independente**, com o objetivo de revisar o trabalho já desenvolvido, questionar decisões, identificar possíveis inconsistências e apontar riscos antes da entrega.

A utilização de mais de uma ferramenta teve como objetivo evitar que toda a solução fosse construída e validada a partir de uma única linha de raciocínio.

---

## 1. Uso do ChatGPT — desenvolvimento e implementação

O ChatGPT foi utilizado de forma contínua durante o desenvolvimento do desafio.

### Especificação e planejamento

* Interpretação do `PLAYBOOK.md` e do `README.md`.
* Identificação das regras obrigatórias do desafio.
* Separação entre requisitos da especificação e decisões que precisavam ser tomadas durante a implementação.
* Discussão da arquitetura de ingestão, modelagem e exposição.
* Planejamento das camadas RAW, STAGING e SERVING.

### Banco de dados e pipeline

* Apoio na definição da tabela `staging.events`.
* Discussão da estratégia de deduplicação por hash SHA-256 da linha original.
* Definição da chave técnica para garantir idempotência.
* Apoio no tratamento dos eventos sem `user_id`.
* Avaliação da recuperação de `user_id` por e-mail quando a associação fosse inequívoca.
* Apoio na normalização dos timestamps.
* Revisão das migrations SQL e dos índices.
* Apoio na implementação e revisão do script `load_raw.py`.

### Score e exposição

* Apoio na implementação do cálculo do score conforme a fórmula definida pelo desafio.
* Apoio na criação da tabela `serving.lead_scores`.
* Apoio na criação da relação entre leads e campanhas.
* Implementação da API `/api/leads`.
* Implementação da tela de ranking em Next.js.
* Implementação e revisão do filtro por campanha.
* Ajustes de apresentação dos dados no frontend.

### Debugging

O ChatGPT também foi utilizado para diagnosticar problemas encontrados durante a execução do projeto, incluindo:

* erros de sintaxe;
* problemas de formatação do `page.tsx`;
* integração entre API e frontend;
* comportamento do filtro;
* alinhamento de elementos da interface;
* problemas de codificação de caracteres na camada de apresentação.

---

## 2. Uso do Claude — revisão e auditoria independente

O Claude foi introduzido como uma **segunda etapa do processo**, depois que uma parte significativa da implementação já estava construída.

O objetivo não foi simplesmente gerar mais código, mas **questionar a solução existente**.

### Auditoria da aderência ao desafio

O Claude foi utilizado para revisar a solução em relação ao contrato estabelecido pelo:

* `PLAYBOOK.md`;
* `README.md`;
* Design System;
* estrutura de migrations;
* documentação de decisões;
* pipeline de ingestão;
* camada de score;
* API e frontend.

A revisão buscou identificar situações em que uma implementação aparentemente funcional pudesse estar em desacordo com alguma exigência do desafio.

### Revisão crítica das decisões

Um dos pontos de maior valor do uso do Claude foi a revisão crítica do `DECISIONS.md`.

Durante o desenvolvimento, havia sido incluída como decisão uma regra que já estava explicitamente determinada pela especificação.

A revisão levou a uma nova análise da diferença entre:

**“o desafio determinou isso”**

e

**“eu precisei escolher isso durante a implementação”.**

Com isso, o registro de decisões foi revisado para representar decisões efetivamente tomadas pela autora, em vez de simplesmente repetir regras do projeto.

### Auditoria do processo

O Claude também foi utilizado para questionar aspectos do processo que poderiam passar despercebidos quando a mesma pessoa está implementando e revisando a própria solução.

A revisão considerou, entre outros pontos:

* aderência às regras de versionamento;
* separação entre schema e código Python;
* idempotência das migrations;
* idempotência da ingestão;
* tratamento de eventos sem identidade;
* coerência entre as camadas;
* responsabilidade do banco versus responsabilidade do frontend;
* utilização correta do Design System;
* qualidade da documentação;
* riscos antes da abertura do Pull Request.

### Papel complementar

O uso do Claude não substituiu as validações executadas no ambiente local.

As observações provenientes da auditoria foram tratadas como **pontos de revisão**, sendo necessário verificar cada uma contra o código, a especificação e o comportamento real da aplicação antes de realizar qualquer alteração.

Dessa forma, o Claude funcionou como uma espécie de **segunda revisão técnica**, enquanto o ChatGPT esteve mais presente no ciclo de implementação.

---

## 3. Onde a IA atrapalhou ou precisou ser corrigida

A utilização de IA também apresentou limitações.

* Em alguns momentos, foram assumidos nomes ou formatos de campos no frontend antes da verificação da resposta real da API.
* Houve erros de formatação e sintaxe durante a transferência de código para o `page.tsx`.
* Algumas sugestões precisaram ser confrontadas novamente com o `PLAYBOOK.md` para garantir que uma preferência técnica não substituísse uma regra obrigatória.
* Inicialmente, uma regra explícita da especificação foi registrada em `DECISIONS.md` como se fosse uma decisão tomada durante a implementação. Esse ponto foi posteriormente identificado e corrigido.
* Algumas recomendações foram descartadas por adicionarem complexidade sem benefício proporcional ao escopo do desafio.

Esses casos reforçaram a necessidade de tratar a IA como ferramenta de apoio e não como autoridade sobre a solução.

---

## 4. Validação humana

Nenhuma sugestão de IA foi considerada válida apenas por ter sido gerada por uma ferramenta.

Antes de aceitar as alterações, foram realizadas validações como:

* execução local do projeto;
* execução do PostgreSQL via Docker;
* execução do pipeline de ingestão;
* execução repetida da carga para verificar idempotência;
* consulta dos dados no banco;
* validação da quantidade de leads;
* conferência dos scores;
* conferência da ordenação;
* teste do filtro por campanha;
* acesso direto à API `/api/leads`;
* revisão das migrations;
* comparação das decisões com o `PLAYBOOK.md`;
* inspeção do comportamento do frontend;
* revisão independente utilizando Claude.

---

## 5. Conclusão

A IA foi utilizada em diferentes etapas do desenvolvimento, mas com funções complementares.

O **ChatGPT atuou principalmente como parceiro de implementação e resolução de problemas**, ajudando a transformar a especificação em código e acompanhando o desenvolvimento da solução.

O **Claude atuou como uma segunda camada de revisão**, analisando criticamente uma solução já construída e procurando inconsistências, riscos e possíveis desvios em relação ao contrato do desafio.

Essa abordagem permitiu utilizar IA não apenas para acelerar a escrita de código, mas também para **aumentar a capacidade de revisão e reduzir o risco de erros passarem despercebidos**.

A responsabilidade pelas decisões técnicas, validações e entrega final permaneceu com a autora do projeto.
