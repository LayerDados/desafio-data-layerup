# Design System — Layer Up

Este é o padrão visual da Layer Up. **Ele não é uma sugestão.**

Identidade: fundo escuro quase-preto com gradiente **magenta → roxo → azul electron**.
É um idioma de classes CSS, não uma biblioteca de componentes — não há bundle para
instalar.

## Por que ele existe neste desafio

Design não faz parte da sua nota. Não avaliamos gosto, e não queremos que você gaste
tempo escolhendo cor, fonte ou espaçamento — esse tempo é melhor gasto no banco e no
pipeline.

O design system remove essa variável. Todo mundo entrega parecido, e a avaliação recai
sobre o que interessa: modelagem, corretude e processo. Na operação real vale o mesmo:
quando três clientes pedem coisas diferentes no mesmo dia, ninguém tem tempo de
redecidir qual roxo usar.

## Os dois arquivos

| Arquivo | O que é |
|---|---|
| `styles.css` | **O design system oficial.** Cópia fiel de `report_layer.ds`. Slides, capas, títulos, cards, listas, pílulas de status, rodapé. |
| `app-primitives.css` | **Extensão para console.** Tabela, campos de formulário, botões e estado vazio — que o DS oficial não cobre, porque foi escrito para relatórios e decks. |

A extensão usa **exclusivamente** as cores de `:root` do `styles.css`, Montserrat em
rótulos e Poppins no corpo. Nenhuma cor nova foi criada.

## Como usar

Importe os dois no layout raiz, nesta ordem:

```tsx
// app/layout.tsx
import "../design-system/styles.css";
import "../design-system/app-primitives.css";
```

Monte a tela do Bloco 3 com as classes de aplicação:

```tsx
<main className="lu-app">
  <div className="lu-app__head">
    <div className="lu-kicker">LEADS QUALIFICADOS</div>
    <h1 className="lu-app__title">Ranking de interesse</h1>
  </div>

  <div className="lu-toolbar">
    <label className="lu-field">
      <span className="lu-label">Campanha</span>
      <select className="lu-select">…</select>
    </label>
    <button className="lu-btn lu-btn--primary">Aplicar filtro</button>
  </div>

  <div className="lu-table-wrap">
    <table className="lu-table">
      <thead>
        <tr><th>Lead</th><th className="lu-cell-num">Score</th></tr>
      </thead>
      <tbody>
        <tr><td>lead_00104</td><td className="lu-cell-num lu-cell-num--lead">87</td></tr>
      </tbody>
    </table>
  </div>
</main>
```

Abra `preview.html` no navegador para ver tudo renderizado. Ele é autocontido — funciona
solto, sem servidor.

> **Mantenedores:** o preview embute uma cópia do CSS. Se `styles.css` ou
> `app-primitives.css` mudarem, rode `python3 scripts/build_preview.py`.

## Regras

1. **Não edite `styles.css`.** É a fonte de verdade da marca e não muda dentro de um
   projeto.
2. **Nenhuma cor fora dos tokens.** Para variações, use `rgba()` das cores existentes —
   como `rgba(255,255,255,0.03)` para superfície. Se você digitou um `#hex` novo, está
   fora do padrão.
3. **O gradiente é sempre `90deg`, sempre pink → purple → blue.** Nunca inverter, nunca
   trocar as paradas.
4. **Montserrat só em títulos e rótulos. Poppins nunca em título.** Não inverta o par.
5. **Máximo de duas cores de fundo** no documento inteiro (`--bg`, `--bg-2`).
6. **Não traga biblioteca de UI** (Tailwind, MUI, shadcn, Chakra). O scaffold é CSS puro
   de propósito.
7. **Ação primária com gradiente: uma por tela**, no máximo. Acento em tudo é acento em
   nada.
8. **Cuidado com `.lu-num`.** No DS oficial ele é o índice numerado em gradiente dentro
   do card — não é célula de tabela. Coluna numérica usa `.lu-cell-num`.

## O que fazer se discordar

O mesmo que vale para o resto do desafio: **use o padrão e registre a objeção** em
`docs/DECISIONS.md`. Não altere por conta própria.

## Referência

### Tokens

| Token | Valor | Uso |
|---|---|---|
| `--bg` | `#05070e` | fundo da página |
| `--bg-2` | `#080c18` | fundo de slide/seção |
| `--pink` | `#ef107e` | parada 1 do gradiente |
| `--purple` | `#7900e5` | parada 2 do gradiente |
| `--blue` | `#1671ff` | parada 3 do gradiente |
| `--grad` | `linear-gradient(90deg, …)` | acentos, texto em gradiente, divisores |
| `--amber` | `#f9c214` | atenção / em andamento |
| `--green` | `#00c88a` | sucesso / concluído |
| `--white` | `#ffffff` | títulos |
| `--gray-light` | `#cccccc` | corpo de texto |
| `--gray` | `#888888` | texto secundário |
| `--line` | `rgba(122,162,255,0.14)` | bordas hairline |

### Classes do DS oficial (`styles.css`)

| Classe | O que é |
|---|---|
| `.lu-slide` / `.lu-cover` | wrapper de slide full-height / variante capa |
| `.lu-kicker` / `.lu-kicker--grad` | eyebrow uppercase acima do título |
| `.lu-title` + `<span class="lu-grad">` | título grande, com trecho em gradiente |
| `.lu-lede` | parágrafo de abertura |
| `.lu-grid` + `.lu-card` + `.lu-num` | grid de cards com índice em gradiente |
| `.lu-status-pill` + `.ok` / `.progress` / `.blocked` | badge de status |
| `ul.lu-plain` | lista com marcador de gradiente |
| `.lu-divider` | régua curta de gradiente |
| `.lu-two-col` | grid de duas colunas |
| `.lu-logo-corner` / `.lu-footer` / `.lu-slide-index` | lockup e rodapé de slide |

### Classes de aplicação (`app-primitives.css`)

| Classe | O que é |
|---|---|
| `.lu-app` / `.lu-app__head` / `.lu-app__title` | casca do console |
| `.lu-toolbar` / `.lu-field` / `.lu-label` | barra de filtros |
| `.lu-input` / `.lu-select` | campos |
| `.lu-btn--primary` / `.lu-btn--ghost` | ação |
| `.lu-table-wrap` / `.lu-table` | tabela de dados |
| `.lu-cell-num` / `.lu-cell-num--lead` | célula numérica / métrica de destaque |
| `.lu-empty` | estado vazio |

## Logo

`assets/logo-layerup.svg` é a única marca aprovada e **nunca deve ser recolorida** — ela
já carrega o gradiente. O console deste desafio não exige o lockup; se você usar, use o
arquivo como está.
