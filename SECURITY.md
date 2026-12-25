# Security Policy

## Supported versions

Only the latest version on the `main` branch is supported. Older ZIP files and older plugin versions may not get fixes.

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Report it privately from the Security tab of this repository, using the private reporting option. Only the maintainer can read the report.

Include:
- What the problem is, and which file it affects (for example, SKILL.md or a ZIP file).
- Steps to reproduce it, or the prompt and reply that show the problem.
- What a user or visitor could lose or expose because of it.

Do not include real passwords, API keys, or personal data in the report.

## What counts here

This repository contains instructions for AI assistants, not a running website. Examples of issues to report:
- Instructions that make the assistant write code that exposes secrets, skips input validation, or leaves admin pages unprotected.
- Secrets, personal data, or private files committed to this repository.
- A ZIP file whose contents do not match the files in this repository.

## Response

This is a small project. The maintainer will read reports as soon as possible, but there is no guaranteed response time.

## Not a replacement for a professional audit

The security checklist in the skill is a guide. It does not replace a review by a qualified security professional, especially for sites that handle personal data or payments.
