<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Une compétence pour les assistants IA qui les empêche d'écrire du code de site web ou d'application trop tôt. Lorsqu'une demande est vague, l'assistant pose une seule décision à la fois, propose des options auxquelles vous n'auriez peut-être pas pensé, rédige une spécification en texte brut que vous pouvez approuver, ne construit que la spécification approuvée, teste le résultat et examine son propre code à la recherche de problèmes de sécurité.

Ce dépôt contient la même compétence, empaquetée pour trois applications :

- **Claude** (dossier `claude/`)
- **ChatGPT** (dossier `chatgpt/`)
- **Gemini** (dossier `gemini/`)

## Pourquoi ce projet existe

Les demandes vagues, comme « créez-moi un beau site » ou « rendez-le plus moderne », produisent souvent des designs génériques, des animations indésirables et du code peu sûr. Les problèmes courants comprennent des clés d'API placées dans les fichiers frontend, des champs de formulaire sans validation et des pages d'administration sans contrôle de connexion. Cette compétence change le processus : d'abord les questions, ensuite l'approbation, puis la construction, et enfin les tests et la revue de sécurité.

## Statut

Version alpha précoce. La version Claude a été testée dans le chat : elle pose la bonne première question, attend l'approbation et n'écrit pas de code trop tôt. Les versions ChatGPT et Gemini sont encore en cours de test. La revue de sécurité n'a pas encore été exécutée sur un site web généré. Traitez donc son résultat comme une liste de contrôle, et non comme une garantie. Cette compétence n'est pas encore publiée dans le répertoire de plugins de Claude.

## Ce que fait la compétence

1. **Questions :** Pose une décision à la fois sur l'objectif, le public, les pages, le contenu, l'hébergement, les couleurs, les polices, le style, les animations, les fonctionnalités, les données, l'accessibilité et la sécurité.
2. **Clarification des fonctionnalités :** Lorsque vous mentionnez une fonctionnalité, comme un panneau d'administration ou une connexion, l'assistant l'explique, recommande ses éléments habituels et vous demande lesquels vous voulez. Ses propres suggestions sont marquées INITIATIVE et ne sont pas utilisées tant que vous ne les avez pas approuvées.
3. **Ressources de design :** Ne propose des plateformes de design que lorsque vous hésitez sur le style ou demandez des idées.
4. **Approbation de la spécification :** Rédige la spécification complète en texte brut, liste toutes les hypothèses (ASSUMPTION) et attend votre approbation. L'approbation peut être donnée dans n'importe quelle langue.
5. **Construction :** Ne suit que la spécification approuvée. Même en mode de construction rapide, la base de sécurité s'applique.
6. **Tests et revue de sécurité :** Exécute la liste de tests lorsque c'est possible et signale chaque résultat. Les tests qui ne peuvent pas être exécutés sont marqués NOT TESTED. Puis il exécute la liste de contrôle de sécurité.

## Structure du dépôt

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

Les `SKILL.md` de chaque dossier ont le même contenu. Chaque dossier est séparé pour que chaque application reçoive le format qu'elle attend.

## Installation

Téléchargez uniquement le fichier de votre application. Ne téléchargez pas tout le dépôt. Chaque dossier contient un `README` avec les étapes d'installation de cette application.

| Application | Fichier à téléverser | Étapes d'installation |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini n'accepte pas les fichiers ZIP. Il accepte seulement les fichiers `.md`, `.txt`, `.pdf`, `.csv` et `.py`.

## Utilisation

Une fois la compétence ajoutée, commencez par une demande vague, par exemple :

> Build me a website for my store.

L'assistant devrait répondre par une question, et non par du code. Répondez à une question à la fois. Lorsque l'assistant affiche la spécification, répondez par votre approbation (yes, oo, sige, ok, ou dans n'importe quelle langue) pour lancer la construction, ou indiquez-lui ce qu'il faut modifier.

Pour tester la revue de sécurité, demandez-la après la construction :

> Review the code you made for security issues.

## Exemple de demande

La demande suivante reste en anglais. Vous pouvez la saisir telle quelle, en anglais, dans Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contributions

Les suggestions sont les bienvenues. Ouvrez une issue pour décrire ce qui devrait changer, et expliquez le problème réel du projet qui se cache derrière.

## Licence

Licence MIT. Consultez le fichier [LICENSE](../LICENSE) pour plus de détails.
