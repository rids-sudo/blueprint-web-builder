<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Italiano** · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Un'abilità per assistenti IA che impedisce loro di scrivere codice di siti web o app troppo presto. Quando una richiesta è vaga, l'assistente pone una sola decisione alla volta, suggerisce opzioni a cui forse non avevi pensato, scrive una specifica in testo semplice da approvare, costruisce solo la specifica approvata, testa il risultato e controlla il proprio codice alla ricerca di problemi di sicurezza.

Questo repository contiene la stessa abilità, confezionata per tre app:

- **Claude** (cartella `claude/`)
- **ChatGPT** (cartella `chatgpt/`)
- **Gemini** (cartella `gemini/`)

## Perché esiste

Le richieste vaghe, come «fammi un sito carino» o «rendilo più moderno», di solito producono design generici, animazioni non volute e codice insicuro. I problemi più comuni includono chiavi API inserite nei file del frontend, campi di moduli senza validazione e pagine di amministrazione senza controllo di accesso. Questa abilità cambia il processo: prima le domande, poi l'approvazione, poi la costruzione, e infine test e revisione della sicurezza.

## Stato

Versione alpha iniziale. La versione per Claude è stata testata in chat: pone la prima domanda giusta, aspetta l'approvazione e non scrive codice troppo presto. Le versioni per ChatGPT e Gemini sono ancora in fase di test. La revisione di sicurezza non è stata ancora eseguita su un sito web generato, quindi considera il suo risultato una lista di controllo, non una garanzia. Questa abilità non è ancora pubblicata nella directory dei plugin di Claude.

## Cosa fa l'abilità

1. **Domande:** Pone una decisione alla volta su scopo, pubblico, pagine, contenuti, hosting, colori, font, stile, animazioni, funzionalità, dati, accessibilità e sicurezza.
2. **Chiarimento delle funzionalità:** Quando nomini una funzionalità, come un pannello di amministrazione o un accesso, l'assistente la spiega, consiglia le sue parti più comuni e ti chiede quali vuoi. I suoi suggerimenti sono contrassegnati come INITIATIVE e non vengono usati finché non li approvi.
3. **Risorse di design:** Suggerisce piattaforme di design solo quando non sei sicuro dello stile o chiedi idee.
4. **Approvazione della specifica:** Scrive la specifica completa in testo semplice, elenca tutte le ipotesi (ASSUMPTION) e aspetta la tua approvazione. L'approvazione può essere data in qualsiasi lingua.
5. **Costruzione:** Segue solo la specifica approvata. Anche in modalità di costruzione rapida, si applica la base di sicurezza.
6. **Test e revisione di sicurezza:** Esegue la lista dei test quando può e riporta ogni risultato. I test che non possono essere eseguiti sono contrassegnati come NOT TESTED. Poi esegue la lista di controllo della sicurezza.

## Struttura del repository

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

Gli `SKILL.md` di ogni cartella hanno lo stesso contenuto. Ogni cartella è separata, così ogni app riceve il formato che si aspetta.

## Installazione

Scarica solo il file per la tua app. Non scaricare l'intero repository. Ogni cartella contiene un `README` con i passaggi di installazione di quella app.

| App | File da caricare | Passaggi di installazione |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini non accetta file ZIP. Accetta solo file `.md`, `.txt`, `.pdf`, `.csv` e `.py`.

## Come usarla

Dopo aver aggiunto l'abilità, inizia con una richiesta vaga, per esempio:

> Build me a website for my store.

L'assistente dovrebbe rispondere con una domanda, non con codice. Rispondi a una domanda alla volta. Quando l'assistente mostra la specifica, rispondi con la tua approvazione (yes, oo, sige, ok o in qualsiasi lingua) per avviare la costruzione, oppure dille cosa cambiare.

Per testare la revisione di sicurezza, chiedila dopo la costruzione:

> Review the code you made for security issues.

## Esempio di richiesta

La richiesta seguente resta in inglese. Puoi digitarla così com'è, in inglese, in Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contributi

I suggerimenti sono benvenuti. Apri una issue per descrivere cosa dovrebbe cambiare e spiega il problema reale del progetto che c'è dietro.

## Licenza

Licenza MIT. Consulta il file [LICENSE](../LICENSE) per i dettagli.
