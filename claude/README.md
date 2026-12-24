Blueprint Web Builder: Claude Version
=====================================

## What is in this folder

- blueprint-web-builder-claude.zip : the package you upload to Claude
- .claude-plugin/plugin.json : the plugin settings (name, display name, version, author, logo)
- logo.png : the logo for the plugin
- skills/blueprint-web-builder/SKILL.md : the skill file (also inside the ZIP)
- README.md : these install steps

## What to upload

Upload the ZIP file only: blueprint-web-builder-claude.zip

Do not upload SKILL.md or logo.png by themselves.

## How to install

1. In Claude, go to the Plugins page from the left sidebar.
2. Click Add, then choose the option to upload a plugin. It opens the "Upload a plugin" page
   (address: claude.ai/plugins/new/upload).
3. Drag blueprint-web-builder-claude.zip into the "Plugin file" box, or click the box and select the ZIP from this folder.
4. Click Upload. The button stays grayed out until you choose a file.
   If the plugin is already added, uploading this ZIP replaces the old version.
5. Open the plugin. Check that the title is "Blueprint Web Builder" and the version starts with v2.

Only upload plugins you trust, because Anthropic does not control what they do.

## How to test

Start a new chat and send:

> Build me a website for my store.

Claude should ask one question first, not write code.
