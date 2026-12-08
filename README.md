# Arsenal do Lojista

**Um arsenal de skills de IA para quem vende online — do produto ao anúncio.**

Coleção curada e testada de habilidades de inteligência artificial, organizada por frente de trabalho do e-commerce. Cada skill é uma peça pronta: você abre, preenche o que é seu, e a IA entrega. Sem prompt genérico, sem achismo — cada uma foi lapidada pra um trabalho específico da operação.

> Feito para quem já vende: lojista com tráfego ativo que quer transformar mais do que já entra na loja em resultado.

## Comece aqui

**Diga “Quero melhorar minha loja”.** O Arsenal pergunta uma coisa por vez, usa o que você já contou e te leva para a ferramenta certa. Se você já sabe o que quer, pode pedir diretamente, como “quero melhorar a descrição deste produto”.

- **Para instalar no Claude**, carregue o ZIP da skill em **Personalizar → Skills**. No Claude Code, você também pode descompactar o ZIP e copiar a pasta `arsenal-comece-aqui` para `.claude/skills/`. Uma instalação dá acesso às ferramentas do Arsenal. [Instruções da skill](arsenal-comece-aqui/SKILL.md)
- **Para usar em uma conversa**, copie o [prompt Comece aqui](arsenal-comece-aqui/prompt.md) e cole na sua IA. Depois, diga o que quer melhorar ou comece com “Quero melhorar minha loja”.

[Veja exemplos de conversa](arsenal-comece-aqui/exemplo.md).

---

## Como está organizado

O Arsenal é dividido em **8 frentes**. Cada frente é uma pasta; cada skill dentro dela é uma pasta própria com tudo que você precisa.

| Frente | O que resolve |
|--------|---------------|
| [`01-produto`](01-produto/) | Descrição, título, bullets e ficha do produto |
| [`02-imagem`](02-imagem/) | Prompts para foto de produto, banner e cena |
| [`03-social`](03-social/) | Post, legenda, roteiro de Reels e calendário |
| [`04-email`](04-email/) | HTML de e-mail, boas-vindas, recuperação e pós-compra |
| [`05-google-ads`](05-google-ads/) | Títulos, descrições, PMax e estrutura de campanha |
| [`06-meta-ads`](06-meta-ads/) | Ângulos, copy por público e roteiro de criativo |
| [`07-cro`](07-cro/) | Auditoria de página, prova social e checkout |
| [`08-atendimento-analise`](08-atendimento-analise/) | Atendimento, objeções, concorrência e precificação |

---

## Como usar

Cada skill vem em **dois formatos** — use o que combina com a sua ferramenta.

**1. Em qualquer IA (ChatGPT, Gemini, Claude no navegador) — o jeito mais simples**

1. Na tabela acima, clique na frente (ex.: `08-atendimento-analise`) e depois na skill (ex.: `precificacao`).
2. Clique no arquivo `prompt.md`.
3. Copie o texto que está **entre as duas linhas** — no canto do arquivo há um botão de copiar.
4. Cole na sua IA e troque o que está entre `[colchetes]` pelos seus dados (custo, imposto, produto...).
5. Mande. A partir daí, converse normalmente: peça ajustes ou mande o próximo caso.

Se a IA puder executar código (ChatGPT e Claude costumam poder), as contas saem conferidas. Se faltar um dado importante, ela vai perguntar ou deixar a pendência separada — em vez de inventar.

**2. No Claude como skill (Claude Code, Claude Desktop com skills)**
Instale a pasta da skill no Claude. O `SKILL.md` é reconhecido e o Claude passa a usar a skill sozinho quando o assunto aparecer — sem precisar colar nada.

Todas trazem também um `exemplo.md` — exemplos ilustrativos de entrada e saída, pra você ver o tipo de resultado antes de rodar.

---

## Estrutura de cada skill

```
nome-da-skill/
├── SKILL.md      → a skill no formato Claude (invocável)
├── prompt.md     → o mesmo poder em prompt copia-e-cola (qualquer IA)
└── exemplo.md    → exemplos ilustrativos: entrada → saída
```

O molde padrão que toda skill segue está em [`_template/`](_template/).

Para gerar o ZIP instalável do Comece aqui a partir deste repositório, rode `python3 scripts/empacotar-comece-aqui.py arsenal-comece-aqui.zip` na raiz. O pacote reúne as versões atuais das instruções. [Guia de instalação do Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

---

Feito por **[Performa.AI](https://performa.ai)** — tecnologia de performance digital para e-commerce.
A Performa trabalha o tráfego que já entra na sua loja: mais conversão, mais ticket, mais previsibilidade.
