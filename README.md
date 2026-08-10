# Desafio Técnico — Analista de Dados | Layer Up

Bem-vindo(a). Este repositório contém o desafio técnico da área de Data Intelligence.

Antes de escrever qualquer linha de código, **leia o [`PLAYBOOK.md`](./PLAYBOOK.md) por
inteiro**. Ele define o protocolo de trabalho, e o protocolo faz parte da avaliação.

---

## Como você será avaliado

Este não é um teste de memorização de sintaxe. Você pode e deve usar IA, documentação,
Stack Overflow e qualquer ferramenta que use no dia a dia.

> **Tão ou mais importante que o código entregue são as boas práticas de
> desenvolvimento e o controle de processo.**

Na prática, isso significa que o histórico de commits, a descrição do Pull Request, o
registro das suas decisões e a rastreabilidade do que você fez pesam mais na nota final
do que a elegância da implementação. Uma solução simples, bem versionada e bem
justificada vence uma solução sofisticada entregue em um commit único sem explicação.

**O modelo de dados que você construir no Postgres é avaliado com o mesmo rigor.** Não
é encanamento para chegar na tela — é o produto. Um banco bem tipado, com constraints
que sustentam as garantias que você prometeu, vale mais do que qualquer coisa que
aconteça no front.

**Não medimos quantas horas você levou** e não pedimos que você declare isso. Não há
prêmio por rapidez nem por esforço. O prazo de entrega é informado na call de kickoff.

---

## O contexto

Clientes da Layer Up usam plataformas de automação de marketing. Essas plataformas
resolvem o problema delas — disparar e-mail — e, como efeito colateral, produzem uma
tonelada de evento bruto que ninguém interpretou.

Nosso trabalho começa aí: pegar esse volume, tratar, modelar e **expor com significado**.
A entrega não é "existem 30 requisições". A entrega é "estas 30 requisições vieram de
leads que clicaram 3 vezes, e por isso valem a atenção do time comercial primeiro".

Você recebeu um export bruto de uma dessas plataformas. Ele está sujo, como todo export
real.

---

## O que você vai construir

Uma esteira mínima e completa: **ingestão → modelagem → exposição**.

### Bloco 0 — Modelo de dados (Postgres)

Entregamos apenas `raw.events_raw`, a tabela de aterrissagem. Ela é a fronteira entre a
fonte externa e o que é seu: tudo é `TEXT`, sem constraint, sem garantia nenhuma.

**Todo o schema a jusante dela é seu, e é avaliado.** Esperamos:

- **Camadas explícitas.** Dado bruto, dado tratado e dado servido não moram no mesmo
  lugar. A separação é sua, o critério também — mas ela precisa existir e estar
  justificada.
- **Tipagem real.** `TEXT` na landing é aceitável porque é a fronteira. A jusante, não.
- **Constraints que sustentam o que você prometeu.** Se você afirma que a carga é
  idempotente, a garantia disso precisa estar **no schema**, não apenas na lógica do
  script Python. Qual é a chave que garante isso é decisão sua — e é uma das decisões
  mais importantes deste desafio.
- **Índices onde a consulta justifica**, e não em toda coluna.
- **Nomenclatura consistente.** Escolha uma convenção e não a abandone no meio.

**Regra de processo:** o schema é versionado como migrações SQL numeradas em `db/init/`.
Tabela criada inline pelo script de ingestão, via `CREATE TABLE IF NOT EXISTS` no meio do
código Python, conta como schema não versionado — e é penalizado.

Registre em `docs/DECISIONS.md` o porquê do desenho: por que essas camadas, por que essa
chave, o que você deixou de fora.

### Bloco 1 — Ingestão (Python)

Ler `data/events_raw.jsonl`, normalizar e carregar no Postgres.

**Objetivo declarado:** *cada evento real deve aparecer exatamente uma vez na tabela
final.*

**Requisitos:**

- A carga precisa ser **idempotente**: rodar o script duas vezes não pode duplicar dados.
- Normalize `occurred_at` para ISO 8601.
- Deduplique os eventos **por hash da linha completa**.
- Eventos sem `user_id` precisam de tratamento explícito — a especificação não define
  qual. A escolha é sua; o registro dela não é opcional.

### Bloco 2 — Score de lead (SQL)

Calcular, por lead, um score de interesse.

**Objetivo declarado:** *o score deve ordenar os leads do mais interessado ao menos
interessado, para que o time comercial ataque o topo da lista primeiro.*

**Fórmula especificada:**

```
score = (email_open × 5) + (email_click × 3) + (form_submit × 2)
```

`page_view` não entra no cálculo.

### Bloco 3 — Exposição (Next.js)

Uma tela que consome uma API route deste mesmo projeto e apresenta os leads ordenados
por score, com pelo menos um filtro funcional (campanha ou faixa de score).

**Use o design system em `design-system/`.** Ele é o padrão visual da Layer Up e já vem
pronto: `styles.css` com a identidade da marca, `app-primitives.css` com tabela,
formulário e botão, e um `preview.html` com tudo renderizado. Importe os dois no layout
raiz e monte a tela com as classes que já existem.

**Design não é avaliado.** Não escolha cor, não escolha fonte, não gaste tempo com
espaçamento — está tudo decidido. O tempo que você economiza aqui é tempo que sobra para
o banco. Avaliamos se o dado chega correto na tela e se a camada de exposição não faz
trabalho que deveria estar no banco.

### Bloco 4 — Registro

- `docs/DECISIONS.md` — todas as suas decisões, no formato do playbook.
- `docs/AI_LOG.md` — como você usou IA neste desafio.

---

## Setup

```bash
docker compose up -d          # sobe o Postgres
python scripts/generate_seed.py   # gera data/events_raw.jsonl
npm install && npm run dev    # sobe o Next.js
```

O gerador é determinístico: todos os candidatos recebem exatamente o mesmo dataset.

---

## Entrega

1. **Fork** deste repositório.
2. Trabalhe em uma branch, com commits incrementais.
3. Abra um **Pull Request** do seu fork para o repositório original.
4. Preencha o template do PR por completo.

O PR é o entregável. Não enviamos arquivo por e-mail, não aceitamos `.zip`.

Depois da entrega, você apresenta a solução em uma call. Vamos pedir que você explique
escolhas específicas do seu código e fazer uma revisão ao vivo.

---

## Uma orientação final

A especificação acima foi escrita por alguém. Pessoas escrevem especificações
imperfeitas — clientes nossos acabam fazendo isso toda semana. O playbook diz o que
fazer quando você discordar de algo que foi pedido. **Leia essa parte com atenção.**
