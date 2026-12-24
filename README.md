# Blueprint Web Builder

A skill for AI assistants that stops them from writing website or app code too early. When a request is vague, the assistant asks one decision at a time, suggests options you may not have thought of, writes a plain-text spec for you to approve, builds only the approved spec, tests the result, and reviews its own code for security problems.

This repository contains the same skill packaged for three apps:

- **Claude** (`claude/` folder)
- **ChatGPT** (`chatgpt/` folder)
- **Gemini** (`gemini/` folder)

## Why this exists

Vague requests such as "make a nice website" or "make it prettier" usually produce generic designs, unwanted animations, and insecure code. Common problems include API keys placed in frontend files, form inputs with no validation, and admin pages with no login check. This skill changes the process: discovery first, then approval, then build, then testing and security review.

## What the skill does

1. **Discovery:** Asks one decision per message about purpose, audience, pages, content, hosting, colors, fonts, style, motion, features, data, accessibility, and security.
2. **Feature clarification:** When you name a feature, such as an admin panel or a login, the assistant explains it, recommends its usual parts, and asks which parts you want. Its own suggestions are marked INITIATIVE and are not used until you approve them.
3. **Design resources:** Suggests design platforms only when you are unsure about the style or ask for ideas.
4. **Spec approval:** Writes the full spec in plain text, lists every assumption, and waits for your approval. Approval can be given in any language.
5. **Build:** Follows the approved spec only. The security baseline applies even in quick build mode.
6. **Test and security review:** Runs the test list when it can and reports each result. Any test that cannot be run is marked NOT TESTED. Then it runs the security checklist.

## Repository structure

    spec-first-web-builder/
    ├── LICENSE
    ├── README.md
    ├── claude/
    │   ├── .claude-plugin/
    │   │   └── plugin.json
    │   ├── blueprint-web-builder-claude.zip
    │   ├── logo.png
    │   ├── README.txt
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
    └── gemini/
        ├── README.txt
        └── SKILL.md

The `SKILL.md` files have the same content. Each folder is separate so each app gets the format it expects.

## Installation

Download only the file for your app. Do not download the whole repository. Each folder has a `README.txt` with the install steps for that app.

| App | File to upload | Install steps |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.txt](claude/README.txt) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](gemini/README.txt) |

Gemini does not accept ZIP files. It only accepts `.md`, `.txt`, `.pdf`, `.csv`, and `.py` files.

## How to use

After the skill is added, start with a vague request, for example:

> Build me a website for my store.

The assistant should reply with a question, not code. Answer one question at a time. When the assistant shows the spec, reply with your approval (yes, oo, sige, ok, or any language) to start the build, or tell it what to change.

To test the security review, ask after the build:

> Review the code you made for security issues.

## Example request

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contributing

Suggestions are welcome. Open an issue to describe what should change, and explain the real project problem behind it.

## License

MIT License. See the [LICENSE](LICENSE) file for details.
