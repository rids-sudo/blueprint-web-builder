<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · **Tagalog**

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Isang skill para sa mga AI assistant na pumipigil sa kanila na magsulat ng code ng website o app nang masyadong maaga. Kapag malabo ang request, nagtatanong ang assistant ng isang desisyon sa isang pagkakataon, nagmumungkahi ng mga opsyon na baka hindi mo pa naisip, sumusulat ng plain-text na spec para ma-approve mo, gumagawa lang ng approved na spec, nagte-test ng resulta, at nire-review ang sarili nitong code para sa mga security problem.

Ang repository na ito ay naglalaman ng parehong skill, naka-package para sa tatlong app:

- **Claude** (folder na `claude/`)
- **ChatGPT** (folder na `chatgpt/`)
- **Gemini** (folder na `gemini/`)

## Bakit ito umiiral

Ang mga malabong request tulad ng "gawan mo ako ng magandang website" o "gawin mong mas modern" ay kadalasang nagreresulta sa generic na design, animation na hindi kailangan, at code na hindi ligtas. Kabilang sa mga karaniwang problema ang API key na nakalagay sa frontend files, form input na walang validation, at admin page na walang login check. Binabago ng skill na ito ang proseso: tanong muna, saka approval, saka build, at panghuli ang testing at security review.

## Status

Early alpha. Nasubukan na sa chat ang bersyon ng Claude: tama ang unang tanong nito, naghihintay ng approval, at hindi agad nagko-code. Ginagawa pa ang pagsubok sa bersyon ng ChatGPT at Gemini. Hindi pa napapatakbo ang security review sa isang nagawang website, kaya ituring ang output nito bilang checklist at hindi garantiya. Hindi pa ito nakalista sa Claude plugin directory.

## Ginagawa ng skill

1. **Tanong:** Nagtatanong ng isang desisyon sa isang pagkakataon tungkol sa layunin, audience, pages, content, hosting, kulay, font, style, motion, features, data, accessibility, at security.
2. **Paglilinaw ng feature:** Kapag binanggit mo ang isang feature, gaya ng admin panel o login, ipapaliwanag ito ng assistant, irerekomenda ang mga karaniwang bahagi nito, at tatanungin kung alin ang gusto mo. Ang sariling mungkahi ng assistant ay may markang INITIATIVE at hindi gagamitin hangga't hindi mo ito inaaprubahan.
3. **Design resources:** Magmumungkahi lang ng design platform kapag hindi ka sigurado sa style o humingi ka ng ideas.
4. **Spec approval:** Susulat ng kumpletong spec sa plain text, ilalista ang lahat ng assumption (ASSUMPTION), at maghihintay ng approval mo. Puwedeng ibigay ang approval sa kahit anong wika.
5. **Build:** Susundin lang ang approved na spec. Kahit sa mabilisang build mode, nalalapat pa rin ang security baseline.
6. **Test at security review:** Tatakbo ang listahan ng test kapag kaya, at iuulat ang bawat resulta. Ang mga test na hindi mapapatakbo ay mamarkahang NOT TESTED. Susunod ang security checklist.

## Istruktura ng repository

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

Pareho ang laman ng `SKILL.md` sa bawat folder. Hiwalay ang mga folder para makuha ng bawat app ang format na kailangan nito.

## Installation

I-download lang ang file para sa app mo. Huwag i-download ang buong repository. Ang bawat folder ay may `README` na may install steps para sa app na iyon.

| App | File na i-upload | Install steps |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Hindi tumatanggap ng ZIP ang Gemini. `.md`, `.txt`, `.pdf`, `.csv`, at `.py` lang ang tinatanggap nito.

## Paano gamitin

Pagkatapos maidagdag ang skill, magsimula sa malabong request, halimbawa:

> Build me a website for my store.

Dapat tanong ang isagot ng assistant, hindi code. Sagutin ang isang tanong sa isang pagkakataon. Kapag ipinakita na ang spec, sumagot ng approval (yes, oo, sige, ok, o kahit anong wika) para simulan ang build, o sabihin kung ano ang babaguhin.

Para subukan ang security review, itanong ito pagkatapos ng build:

> Review the code you made for security issues.

## Halimbawang request

Mananatiling English ang request sa ibaba. Puwede mo itong i-type nang ganito sa Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Mga kontribusyon

Tinatanggap ang mga mungkahi. Magbukas ng issue para ilarawan kung ano ang dapat baguhin, at ipaliwanag ang totoong problema ng proyekto sa likod nito.

## Lisensya

MIT License. Tingnan ang [LICENSE](../LICENSE) para sa detalye.
