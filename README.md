# Spec-First Web Builder

A Claude skill that stops the AI from writing website or app code too early. When a request is vague, it asks one question at a time about design, content, features, and security. It then writes a plain-text spec for you to confirm, builds only after you approve, and reviews the generated code for security problems.

## Why this exists

Vague requests such as "make a nice website" often produce generic designs, unwanted animations, and insecure code, such as API keys in frontend files or admin pages with no login check. This skill changes the process: discovery first, then confirmation, then build, then security review.

## What the skill does

1. **Discovery:** Asks one question at a time about purpose, audience, pages, content, colors, fonts, style, layout, animation, functionality, data, and security.
2. **Explains options:** If you do not know a design term, the skill explains it with examples.
3. **Confirms the spec:** Writes the full spec in plain text, marks every assumption, and waits for your approval.
4. **Builds:** Follows the confirmed spec only. New features need your approval first.
5. **Security review:** Checks for exposed API keys, unvalidated inputs, unprotected admin pages, unsafe script injection, and unnecessary dependencies, then reports each finding and its fix.

## Repository structure

```
spec-first-web-builder/
├── README.md
└── skills/
    └── spec-first-web-builder/
        └── SKILL.md
```

| File | Purpose |
|---|---|
| `skills/spec-first-web-builder/SKILL.md` | The skill instructions that the AI follows |
| `README.md` | This guide |

## Installation

### Claude (web, desktop, or mobile app)

1. Open `skills/spec-first-web-builder/SKILL.md` in this repository and save the raw file to your device.
2. In Claude, go to **Settings**, then **Capabilities**, then **Skills**.
3. Tap **Add** and select `SKILL.md`.
4. Confirm that the skill shows as **Added**.

### ChatGPT (plugins page)

ChatGPT needs a ZIP file where `README.md` and `skills/` are at the top level, not inside another folder.

**On a phone with Termux:**

```bash
cd ~/Agent-47/GitHub/spec-first-web-builder
zip -r ../spec-first-web-builder.zip README.md skills
cp ../spec-first-web-builder.zip ~/storage/downloads/
```

**On a laptop or PC:**

1. Clone the repository, or download the ZIP from GitHub.
2. Open the folder `spec-first-web-builder`.
3. Select `README.md` and the `skills` folder, then compress them into one ZIP file named `spec-first-web-builder.zip`.

Then:

1. Open **chatgpt.com/plugins**.
2. Tap **Add**, then **Choose file**, and select `spec-first-web-builder.zip`.
3. Tap **Add plugin**.

### Gemini

Gemini does not accept plugin ZIP files. To use this skill in Gemini:

1. Open **gemini.google.com**, go to **Explore Gems**, then **New Gem**.
2. Open `skills/spec-first-web-builder/SKILL.md` in this repository and copy everything below the second `---` line.
3. Paste it into the Gem's **Instructions** field, then save the Gem.

### Phone with Termux

```bash
pkg install git
mkdir -p ~/Agent-47/Claude
cd ~/Agent-47/Claude
git clone https://github.com/rids-sudo/spec-first-web-builder.git
```

### Phone with Kali NetHunter

```bash
sudo apt update && sudo apt install -y git zip
mkdir -p ~/Agent-47/Claude
cd ~/Agent-47/Claude
git clone https://github.com/rids-sudo/spec-first-web-builder.git
```

### Laptop or PC

Using Git:

```bash
git clone https://github.com/rids-sudo/spec-first-web-builder.git
```

Without Git: on the GitHub page, click **Code**, then **Download ZIP**, and extract it.

### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r spec-first-web-builder/skills/spec-first-web-builder ~/.claude/skills/
```

## How to use

After the skill is added, start with a vague request, for example:

> Build a website for my store.

The AI should reply with a question, not code. Answer one question at a time. When the spec is shown, reply **yes** to start the build, or tell it what to change.

To test the security review, ask after the build:

> Review the code you made for security issues.

## Example of a complete request

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contributing

Suggestions are welcome. Open an issue to describe what should change and the real project problem behind it.

## License

MIT License. See the [LICENSE](LICENSE) file.
