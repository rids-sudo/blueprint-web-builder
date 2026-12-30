# Blueprint Web Builder V0.1.4

## Files in this release

- blueprint-web-builder-claude.zip: Claude plugin. In Claude, open the plugin, click the three dots, then choose "Upload new version."
- blueprint-web-builder-chatgpt.zip: ChatGPT plugin. Uploading needs a workspace owner or admin with upload permission. Not yet tested on a Free account.
- gemini-SKILL.md: Gemini skill text. Copy it into the Gemini skill instructions. Not yet tested.
- SHA256SUMS.txt: fingerprints of the files above.

## Check the files

Run this in this folder: sha256sum -c SHA256SUMS.txt

Every line should say OK.

## What changed in V0.1.4

- Version set to 0.1.4 in VERSION and in both plugin manifests.
- Build check added (scripts/build.py) and run by GitHub Actions.
- Skill rules unchanged from 2.0.3.
