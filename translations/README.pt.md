<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · **Português** · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Uma habilidade para assistentes de IA que impede que escrevam código de sites ou aplicativos cedo demais. Quando um pedido é vago, o assistente faz uma pergunta de cada vez, sugere opções que você talvez não tenha pensado, escreve uma especificação em texto simples para você aprovar, constrói somente a especificação aprovada, testa o resultado e revisa o próprio código em busca de problemas de segurança.

Este repositório contém a mesma habilidade empacotada para três aplicativos:

- **Claude** (pasta `claude/`)
- **ChatGPT** (pasta `chatgpt/`)
- **Gemini** (pasta `gemini/`)

## Por que isso existe

Pedidos vagos, como "faça um site bonito" ou "deixe mais moderno", costumam produzir designs genéricos, animações indesejadas e código inseguro. Problemas comuns incluem chaves de API colocadas em arquivos do frontend, campos de formulário sem validação e páginas de administração sem verificação de login. Esta habilidade muda o processo: primeiro perguntas, depois aprovação, depois construção, e por fim testes e revisão de segurança.

## Status

Versão alfa inicial. A versão do Claude foi testada no chat: ela faz a primeira pergunta certa, espera a aprovação e não escreve código cedo demais. As versões do ChatGPT e do Gemini ainda estão sendo testadas. A revisão de segurança ainda não foi executada em um site gerado, então trate o resultado dela como uma lista de verificação, não como garantia. Esta habilidade ainda não está publicada no diretório de plugins do Claude.

## O que a habilidade faz

1. **Perguntas:** Faz uma decisão por vez sobre finalidade, público, páginas, conteúdo, hospedagem, cores, fontes, estilo, animações, funcionalidades, dados, acessibilidade e segurança.
2. **Esclarecimento de funcionalidades:** Quando você menciona uma funcionalidade, como um painel de administração ou login, o assistente a explica, recomenda as partes habituais e pergunta quais você quer. As sugestões dele são marcadas como INITIATIVE e não são usadas até você aprovar.
3. **Recursos de design:** Sugere plataformas de design somente quando você não tem certeza sobre o estilo ou pede ideias.
4. **Aprovação da especificação:** Escreve a especificação completa em texto simples, lista todas as suposições (ASSUMPTION) e espera sua aprovação. A aprovação pode ser dada em qualquer idioma.
5. **Construção:** Segue apenas a especificação aprovada. Mesmo no modo de construção rápida, a base de segurança se aplica.
6. **Testes e revisão de segurança:** Executa a lista de testes quando consegue e informa cada resultado. Testes que não podem ser executados são marcados como NOT TESTED. Depois executa a lista de verificação de segurança.

## Estrutura do repositório

    blueprint-web-builder/
    ├── LICENSE
    ├── README.md
    ├── VERSION
    ├── SECURITY.md
    ├── .github/
    │   └── workflows/
    │       └── check.yml
    ├── claude/
    │   ├── .claude-plugin/
    │   │   └── plugin.json
    │   ├── blueprint-web-builder-claude.zip
    │   ├── logo.png
    │   ├── README.md
    │   └── skills/
    │       └── blueprint-web-builder/
    │           └── SKILL.md
    ├── chatgpt/
    │   ├── blueprint-web-builder-chatgpt.zip
    │   ├── plugin.json
    │   ├── README.txt
    │   └── skills/
    │       └── blueprint-web-builder/
    │           └── SKILL.md
    ├── gemini/
    │   ├── README.txt
    │   └── SKILL.md
    ├── release/
    │   └── V0.1.4/
    │       ├── blueprint-web-builder-chatgpt.zip
    │       ├── blueprint-web-builder-claude.zip
    │       ├── gemini-SKILL.md
    │       ├── README.md
    │       └── SHA256SUMS.txt
    ├── scripts/
    │   └── build.py
    └── translations/
        ├── README.es.md
        ├── README.fr.md
        ├── README.it.md
        ├── README.ja.md
        ├── README.ko.md
        ├── README.pt.md
        ├── README.th.md
        ├── README.tl.md
        ├── README.tr.md
        ├── README.vi.md
        ├── README.zh-hant.md
        └── README.zh.md

Os arquivos `SKILL.md` de cada pasta têm o mesmo conteúdo. Cada pasta é separada para que cada aplicativo receba o formato que espera.

## Instalação

Baixe somente o arquivo do seu aplicativo. Não baixe o repositório inteiro. Cada pasta tem um `README` com os passos de instalação daquele aplicativo.

| Aplicativo | Arquivo para enviar | Passos de instalação |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

O Gemini não aceita arquivos ZIP. Ele aceita somente arquivos `.md`, `.txt`, `.pdf`, `.csv` e `.py`.

## Como usar

Depois de adicionar a habilidade, comece com um pedido vago, por exemplo:

> Build me a website for my store.

O assistente deve responder com uma pergunta, não com código. Responda uma pergunta de cada vez. Quando o assistente mostrar a especificação, responda com sua aprovação (yes, oo, sige, ok ou em qualquer idioma) para começar a construção, ou diga o que precisa mudar.

Para testar a revisão de segurança, peça depois da construção:

> Review the code you made for security issues.

## Exemplo de pedido

O pedido abaixo permanece em inglês. Você pode digitá-lo exatamente assim, em inglês, no Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contribuições

Sugestões são bem-vindas. Abra uma issue para descrever o que deveria mudar e explique o problema real do projeto por trás disso.

## Licença

Licença MIT. Veja o arquivo [LICENSE](../LICENSE) para mais detalhes.
