# PLAYBOOK — Protocolo de trabalho

Este documento é obrigatório. Não seguir o que está aqui custa mais pontos do que
qualquer bug de implementação.

Na Layer Up, a área de dados atende múltiplos clientes com demandas concorrentes. O que
mantém isso sustentável não é, de forma isolada, o talento individual, mas sim o protocolo
de trabalho.
Este desafio avalia a sua capacidade de operar dentro de um, que é exatamente o que a vaga exige.

---

## 1. A regra do contrato

**A especificação é um contrato. Você a cumpre.**

Se durante o desafio você concluir que algo especificado está errado, incompleto ou
subótimo, o comportamento esperado é:

1. **Entregar o que foi especificado.** Funcionando.
2. **Registrar a divergência** em `docs/DECISIONS.md`, com o raciocínio.
3. **Opcionalmente**, entregar sua alternativa **ao lado** da versão especificada — nunca
   no lugar dela. Coluna adicional, view separada, flag de configuração, segundo
   endpoint. O que for rastreável.

### O que isso significa na prática

| Comportamento | Como é lido |
|---|---|
| Cumpriu a spec e não percebeu nada | Executa, mas não pensa |
| **Alterou a spec silenciosamente** | **Quebrou o contrato. Penalidade severa, mesmo se a alteração estiver tecnicamente certa** |
| Cumpriu a spec e registrou a objeção | Bom |
| Cumpriu a spec, registrou a objeção e entregou a alternativa de forma rastreável | Excelente |

O que separa o "excelente" do "quebrou o contrato" **não é a mudança**. É quem fica com
a decisão no fim. Você tem autoridade para propor. Não tem que decidir
sozinho e sim avisar.

Se você tem uma alternativa melhor, ótimo — queremos ver. Só não queremos descobrir
por acidente, três semanas depois, que o número no dashboard do cliente não é o número
que o cliente pediu.

---

## 2. Registro de decisões

Todo `docs/DECISIONS.md` segue este formato. Use o template em
`docs/DECISIONS.template.md`.

```markdown
## D-001 — Título curto e afirmativo

**Contexto:** o que te levou a essa encruzilhada.
**Opções consideradas:** o que estava na mesa.
**Decisão:** o que você fez.
**Justificativa:** por quê.
**Trade-off aceito:** o que você perdeu ao escolher isso.
```

Registre no mínimo:

- Toda ambiguidade da especificação que você resolveu por conta própria.
- Toda divergência sua em relação ao que foi pedido.
- Toda escolha estrutural relevante (modelagem, estratégia de idempotência, onde o
  cálculo mora).

Decisão sem trade-off declarado é decisão não examinada. Se você não consegue nomear o
que perdeu, provavelmente não avaliou a alternativa.

---

## 3. Git

**Branch:** `desafio/<seu-nome>` — ex.: `desafio/ana-ribeiro`.

**Commits:** [Conventional Commits](https://www.conventionalcommits.org/pt-br/).


**Regras:**

- Commits **incrementais e atômicos**. Um commit por unidade de trabalho coerente.
- Um único commit gigante no fim é penalizado, mesmo que o código esteja perfeito. O
  histórico é o registro do seu raciocínio, e nós o lemos.
- **Não faça `force-push` reescrevendo o histórico depois de abrir o PR.** Se precisar
  corrigir, adicione um commit.
- Não commite segredo, credencial, `node_modules`, `.env` ou o dataset gerado.
- Nada de commits com mensagem `wip`, `.`, `teste`, `ajustes`.

---

## 4. Banco de dados

O schema é código. Trate como código.

- **Toda alteração de schema é uma migração SQL numerada** em `db/init/`, sequencial,
  no padrão `002_staging.sql`, `003_score.sql`. Nunca renumere nem edite uma migração
  já commitada — adicione a próxima.
- **Toda migração é idempotente.** `CREATE TABLE IF NOT EXISTS`, `CREATE INDEX IF NOT
  EXISTS`. Subir o ambiente do zero duas vezes não pode falhar.
- **DDL não mora no Python.** O script de ingestão consome um schema que já existe; não
  o cria.
- Não altere `001_landing.sql`. Se precisar de algo diferente dele, crie a camada a
  jusante.
- Commit de schema é separado de commit de lógica. Migração e código que a consome
  podem vir no mesmo PR, mas não no mesmo commit.

## 5. Design system

O padrão visual está em `design-system/` e é obrigatório. As regras completas estão no
`design-system/README.md`; o resumo é:

- Importe `styles.css` e `app-primitives.css` no layout raiz e use as classes `lu-*`.
- **Não edite `styles.css`.** É a marca, não muda dentro de um projeto.
- Nenhuma cor fora dos tokens de `:root`. Variações só via `rgba()` das cores existentes.
- Gradiente sempre `90deg`, pink → purple → blue. Montserrat em títulos, Poppins no corpo.
- Não traga biblioteca de UI. O scaffold é CSS puro de propósito.
- Discordou de alguma coisa? Use o padrão e registre em `docs/DECISIONS.md`.

Repetindo o que está no README do desafio: **design não entra na sua nota.** O design
system existe para você não gastar tempo com decisão visual, não para ser avaliado.

## 6. Pull Request

O PR é a peça de comunicação da entrega. Um PR bem escrito é o que permite que outra
pessoa revise seu trabalho sem te chamar no Discord.

O template em `.github/PULL_REQUEST_TEMPLATE.md` é preenchido **por inteiro**. PR sem
descrição é entrega incompleta.

Abra o PR quando terminar. Não abra rascunho no início e vá empurrando.

---

## 7. Uso de IA

Esperamos que você use. Não é só permitido, é o modo como trabalhamos.

O que avaliamos não é *se* você usou, e sim **como**. Registre em `docs/AI_LOG.md`:

- Onde a IA te ajudou de fato.
- Onde ela te atrapalhou, alucinou ou gerou algo que você descartou.
- O que você validou antes de aceitar.

Não precisa colar transcrição inteira. Precisa ser honesto e específico.

**Aviso direto:** na call de apresentação, vamos apontar trechos do seu código e pedir
que você explique. Se você não souber explicar o que entregou, o desafio termina ali —
independentemente de funcionar. Código que você não entende é passivo, não ativo.

---

## 8. Checklist antes de abrir o PR

- [ ] `docker compose up -d` + os comandos do README sobem o projeto do zero
- [ ] Subir o ambiente do zero duas vezes seguidas não quebra nenhuma migração
- [ ] Schema versionado em `db/init/`, nenhum DDL dentro do Python
- [ ] O script de ingestão roda duas vezes seguidas sem duplicar dados
- [ ] A tela carrega e o filtro funciona
- [ ] Design system importado; nenhum `#hex` novo, nenhuma fonte fora do par Montserrat/Poppins
- [ ] `docs/DECISIONS.md` preenchido
- [ ] `docs/AI_LOG.md` preenchido
- [ ] Histórico de commits limpo, incremental, com mensagens legíveis
- [ ] Template do PR preenchido por completo
- [ ] Nenhum segredo ou artefato gerado versionado
