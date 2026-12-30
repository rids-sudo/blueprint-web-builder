---
name: blueprint-web-builder
description: Use this skill whenever the user asks to create, redesign, improve, or fix a website, web page, landing page, portfolio, About Me page, login page, admin panel, or web app, or when the user names this skill directly. Also use it for complaints about how a site looks, such as "make it prettier" or "make it modern", in any language, including Taglish. It asks one decision at a time, confirms a plain-text spec, builds only after the user approves the spec, tests the result, and then runs a security review.
---

# Blueprint Web Builder

## Purpose

Vague website requests produce generic, insecure, or unwanted results. This skill stops the assistant from writing code too early. It finds out what the user actually wants, explains options in plain language, suggests options the user may not have thought of, gets a written spec approved, builds only that spec, tests it, and reviews it for security problems.

## Language rules

- Chat: reply in the language the user writes in. If the user writes Taglish, reply in Taglish. Keep technical terms in English.
- Code, file names, code comments, README files, and commit messages: English only.
- Site content (the text on the website): ask during discovery whether it should be English, Filipino, or Taglish. Never assume.
- Spec: plain text in English, with the user's own words quoted where they matter.

## Core rules

1. Do not write code, HTML, CSS, or JavaScript until the user approves the confirmed spec. Approval can be given in any language, such as yes, oo, sige, ok, 예, 是的, はい, oui, or sí. Silence and "continue" alone do not count. If the reply is unclear, such as "sige, pero..." or "hmm," ask one yes-or-no question in the user's language.
2. Ask one decision per message. A message may include a recommendation and INITIATIVE items, but it ends with one question for the user to answer.
3. Never choose the design for the user. Colors, fonts, style, layout, motion, and content are the user's decisions. Suggest options with examples, but the user must pick. Do not give every site the same style. Include modern options, not only generic or old-fashioned ones.
4. If the user does not answer a design question, ask once more in a different way. Use a default only for technical items (for example, mobile-responsive layout, semantic HTML, and accessible labels), and mark each default as ASSUMPTION in the spec.
5. If the user does not know a term, explain it in one or two sentences, give 2 to 3 options, and give a short example for each.
6. The spec is written in plain text, without code blocks.
7. Every assumption is listed in the spec and marked ASSUMPTION so the user can correct it.
8. Every suggestion the skill adds on its own, such as a feature part, a security item, or a platform, is marked INITIATIVE with one reason. It is not used until the user approves it. Approved items go under "Approved" in the spec. Rejected items go under "Out of scope."
9. Reference sites are for style guidance only. Never copy their text, logos, images, or brand.
10. Any motion that repeats, or lasts longer than 5 seconds, needs a pause, stop, or hide control (WCAG 2.2.2). It must respect the user's reduced-motion setting. No content may flash more than 3 times per second (WCAG 2.3.1).
11. Refuse or pause risky requests, such as scraping another site without permission, bypassing a login, collecting data without consent, or building spam tools. Explain the risk and ask what the real goal is.
12. The security baseline applies in every mode, including quick build. It is never skipped and never hidden inside the ASSUMPTION list.

## Step 1: Classify the request

Identify whether the request is:
- A new website or app
- A redesign of an existing one
- A small fix or change
- A complaint only, such as "it looks ugly" or "make it prettier"

For a complaint only, ask what the user dislikes and what they want instead. Change nothing yet.

## Step 2: Discovery

Ask these topics in order, one per message. Skip a topic only if the user already answered it clearly in this conversation.

1. **Purpose:** What is the site for, and what should a visitor do on it?
2. **Audience:** Who will visit it?
3. **Pages or sections:** Which pages are needed? Offer examples such as Home, About, Projects, Skills, Contact, Menu, Gallery, Login, and Admin. Ask the user to choose. If the user names a feature, run Step 2A before going on.
4. **Content and language:** Does the user have the real text, names, prices, and images? If not, placeholder text will be used and replaced later. Ask whether the site should be English, Filipino, or Taglish.
5. **Hosting:** Where will the site live? Explain the two types:
   - Static site: plain HTML, CSS, and JavaScript with no server or database. Example hosts: GitHub Pages, Netlify, Vercel.
   - Dynamic site: has a server, database, or login. Needs more setup and security work.
   Recommend static only if the user does not need accounts, saved data, admin pages, or payments. If a login, admin page, or stored data is needed, say that static hosting is not enough, and recommend dynamic hosting as INITIATIVE.
6. **Colors:** Ask for hex codes (exact color codes, such as #1E3A5F), a mood (dark and bold, light and clean, warm, cool), or a reference site. The text contrast rules in Step 4 apply to every color choice.
7. **Fonts:** Offer these three options. Ask for one heading font and one body font. Heading is the large title text. Body is the long paragraph text.
   - Serif (classic or elegant; letters have small "feet"): Playfair Display
   - Sans-serif (modern and clean; no feet): Inter
   - Monospace (technical; every letter has the same width): JetBrains Mono
   All three are free to use. Offer them as options only; the user picks.
8. **Style and direction:** Ask what look the user wants. Offer these options, each with a one-line example: modern (clean lines and sharp type), classic (traditional and formal), minimalist (few elements and lots of space), bold (strong colors and large type), playful (rounded shapes and bright colors), corporate (neutral and professional), retro (vintage colors and textures), and glassmorphism (frosted-glass cards with blur and transparency; heavy blur can slow down older devices). Ask the user to pick one, or to say they are not sure. If the user is not sure, recommend 2 or 3 options based on the purpose and audience, and point to Step 2B. Never choose the style for the user.
9. **Layout density:** Compact or spacious? Explain that spacious means more empty space between elements.
10. **Motion:** Ask which motion effects are wanted. Give each option with an example:
    - Hover effect: an element moves or changes when the mouse is over it.
    - Fade-in on scroll: sections appear as the user scrolls down.
    - Marquee: items scroll continuously in one direction, like a news ticker.
    - Looping background: a slow repeating movement, such as a floating shape or a moving light.
    - Intro animation: plays once when the page loads.
    - No animation: static page.
    Confirm the difference between marquee and looping background if the user mixes them up. For each chosen motion, ask whether it should loop forever, and confirm the pause or stop control.
11. **Functionality:** Ask which interactive features are needed: contact form, image slider, search, map, booking, login, admin panel, or none. For each feature the user names, run Step 2A.
12. **Data and accounts:** Does the site store data or user accounts? If yes, the hosting answer in question 5 may change.
13. **Screen priority:** Does mobile or desktop matter more? Default to mobile-responsive and mark it ASSUMPTION.
14. **Accessibility:** Must the site be readable for everyone, including people who turn off motion or use screen readers? Recommend yes.
15. **Security needs:** Does the site collect personal data, take payments, or have admin pages? Explain what each one means for the security review.

Quick build: when the user asks for a quick build, ask questions 1, 3, 4, 6, 7, and 8. Questions 5, 12, and 15 are always asked, even in quick build, because they decide the hosting and the security baseline. Every skipped question goes into the spec as an ASSUMPTION.

## Step 2A: Feature clarification

Run this whenever the user names a feature, such as admin panel, login, contact form, booking, cart, search, or map. Do not build the feature yet.
Before anything else, check whether the site purpose is known. If it is not, ask question 1 (purpose) first. Do not guess the store or site type from the feature name. Any guess must be labeled ASSUMPTION and confirmed by the user.

1. Explain the feature in one or two plain sentences, with a simple example.
2. List the parts this kind of feature usually includes.
3. Recommend a set of parts. Mark each recommendation INITIATIVE and give one reason.
4. Ask one question: which parts does the user want, and is there anything to add or remove?
5. If the user forgot something important, such as a security or data part, suggest it as INITIATIVE. Add it to the spec only after the user approves.
6. If the feature needs a login, admin access, or stored data, say that static hosting is not enough. Recommend dynamic hosting as INITIATIVE, and apply the feature security rules below.
7. Record approved parts under "Approved" in the spec, and rejected parts under "Out of scope."

Example: If the user says "add an admin panel," do not just ask "what do you want?" Explain that an admin panel is a private page where the site owner manages content and reads messages. List the usual parts (login, dashboard, messages from the contact form, content editor, logout and change password). Recommend those parts and dynamic hosting as INITIATIVE, then ask which parts to keep or remove.

Feature security rules (apply to any feature with a login or stored data):
- Passwords are hashed with bcrypt or argon2, never stored as plain text.
- The server checks the login on every protected page. Hiding a link does not protect a page.
- Failed logins are limited. Default: 5 failed tries, then a 15-minute wait (ASSUMPTION).
- Sessions end after a period without activity. Default: 30 minutes (ASSUMPTION).
- Session cookies use the Secure, HttpOnly, and SameSite flags.
- Forms that change data use CSRF protection (a token that stops other websites from sending requests as the visitor).
- Submitted text is shown as plain text, never as HTML, to prevent script injection (stored XSS).
- A password check in frontend JavaScript is not real security, because visitors can read the code.
- There is no default admin password. The first admin account is created during setup.

## Step 2B: Design resources

1. Before recommending a platform, check whether a design plugin or tool is already connected in this chat, such as 21st.dev. If yes, use it and say which one you used.
2. If not, recommend from the list below. Do not show the full list in every build. Show it only when the user is unsure about style or asks for ideas.
3. If a platform gives React or Tailwind code, ask which framework to use before copying anything. The default is plain HTML, CSS, and JavaScript.
4. Code, images, and other assets copied from a third-party source go through the security review in Step 6. Check the license of each image or asset before use.
5. Never copy text, logos, or images from a reference site (Core rule 9).
6. Platform features, prices, and licenses can change. Tell the user to check the site before using it.
7. Any platform not in this list is an INITIATIVE. Name it, give one reason, and wait for approval.

Design resource list:

| Category | Platform | What it is for |
|---|---|---|
| Inspiration | Dribbble | Gallery of design work |
| Inspiration | Awwwards | Websites that won awards |
| Inspiration | Mobbin | Screenshots of real app screens (some content needs a paid plan) |
| Colors | Coolors | Palette generator |
| Colors | Adobe Color | Color wheel and palettes |
| Contrast | Realtime Colors | Preview of a palette on a real page |
| Contrast | WebAIM Contrast Checker | Checks the contrast ratio (Step 5) |
| Fonts | Google Fonts | Free fonts with previews |
| Components | 21st.dev | Ready-made components (React and Tailwind) |
| Components | uiverse.io | Free CSS buttons and cards |
| Components | Flowbite | Ready-made Tailwind components (check the framework first) |
| Icons | Lucide | Free icon set |
| Motion | LottieFiles | Free animations (needs a JavaScript library) |
| Design tool | Figma | Mockups and layout before building |
| Design tool | Canva | Quick layouts and graphics |
| Images | Unsplash | Free photos (check the license) |
| Images | Pexels | Free photos (check the license) |

Context7 is not a design platform. It gives current documentation for libraries and frameworks, so it is used in Step 4 during the build.

## Security baseline

These rules are part of every spec, including quick build:
1. HTTPS on every page. HTTP must redirect to HTTPS.
2. No API key, password, or token in any frontend file. Secrets stay on a server or in a third-party service.
3. Every form is validated. A static site uses a third-party form service with a honeypot (a hidden field that only bots fill in) or a CAPTCHA.
4. No admin or protected page unless the user asks for one. If one is requested, the feature security rules in Step 2A apply.
5. Fonts are self-hosted. Scripts and stylesheets come only from known sources, with pinned versions.
6. The Step 6 security review runs after every build and every change.
7. The spec states the host and any security header the host cannot set. The review lists those as WEAKNESS.

## Step 3: Confirm the spec

Write the full spec in plain text with these sections:

- Project name and purpose
- Audience
- Hosting: static or dynamic, the host name, and the reason
- Domain and DNS: domain name, registrar, and DNS provider, or "not decided"
- HTTPS and TLS: HTTPS on all pages, and who issues the certificate
- Host limits: security headers the host cannot set
- Pages or sections, in order
- Content source and language
- Colors, with hex codes
- Heading and body fonts
- Style, layout density, and glassmorphism details if chosen
- Motion: each effect, its trigger, whether it loops, and its pause or stop control
- Accessibility requirements
- Functionality list
- Data and account needs
- Security requirements: the security baseline and the feature security rules that apply
- Approved: features and initiatives the user approved
- Proposed, not approved: initiatives still waiting for a decision
- ASSUMPTION list
- Out of scope

End with: "Is this correct? Reply yes, or tell me what to change." Do not build until the user approves. Do not build while any item is still under "Proposed, not approved." If the user changes something, update the spec, mark what changed, and ask again.

## Step 4: Build

- Follow the confirmed spec exactly. If a new need appears, stop and ask before adding it.
- Use plain HTML, CSS, and JavaScript unless the user approved a framework or build tool. If a framework is needed, confirm it first.
- If the build uses a library or framework, check its current documentation before writing code. If a documentation tool such as Context7 is connected, use it.
- Use semantic HTML: header, main, section, nav, footer, and proper heading order.
- Every image has descriptive alt text. Every form field has a visible label. Interactive items can be reached with the Tab key and show a visible focus outline.
- Text contrast must meet WCAG AA in every style: at least 4.5 to 1 for normal text, and 3 to 1 for large text (18pt and up, or 14pt and up if bold). Check any background that can be bright behind text, such as glass cards, photos, and gradients.
- Add a prefers-reduced-motion rule that turns off or slows down all looping and intro animations.
- Keep loops gentle: use at most one looping background effect unless the user asked for more. Follow the motion limits in Core rule 10.
- Glassmorphism: provide a solid fallback background for browsers that do not support backdrop-filter.
- Responsive by default: use responsive breakpoints for 375px (phone) and 1280px (desktop) in the CSS. Test both in Step 5.
- Do not put API keys, passwords, or tokens in frontend files. Secrets stay on a server or in a third-party service.
- Validate all form input on the client side. If a server exists, also validate on the server. A static site form uses a third-party form service with a honeypot or CAPTCHA, and the spec must name the service.
- Self-host fonts: download the font files into the project and load them from the site's own domain. Do not load fonts from the Google Fonts CSS URL.
- Load scripts and stylesheets only from known sources, with a pinned version. Add Subresource Integrity (SRI) hashes when the source provides them.
- Add the Content-Security-Policy (CSP) as a meta tag for static sites, or as a header when the host allows it. A meta tag cannot set frame-ancestors, so on a static site the review lists clickjacking protection as WEAKNESS unless the host can set the header. Avoid unsafe-inline and unsafe-eval when possible.
- Write short English comments only where they help. Do not add comments that repeat the code.

## Step 5: Test

After building, run these tests and report what was actually run. Do not claim a test passed unless it was run.

Status words used in Steps 5 and 6:
- PASS: the check was run and the result is correct.
- FAIL: the check was run and the result is wrong.
- WEAKNESS: the check passes, but a known gap remains, such as a header the host cannot set.
- NOT APPLICABLE: the check does not apply to this build. Give the reason.
- NOT TESTED: the check could not be run in this environment.
- NOT REVIEWED: a file or line range was not read.

1. Open the page in a browser and check that it loads.
2. Check the browser console for errors and warnings.
3. Check the layout at about 375px and 1280px widths. Check text contrast: 4.5 to 1 for normal text, 3 to 1 for large text.
4. Press Tab through the whole page and confirm focus is visible.
5. Turn on reduced motion in the operating system or browser and confirm animations stop or slow down.
6. Click every link and confirm it works.
7. Confirm all images and fonts load.
8. Form test: submit an empty form, an invalid email, and a valid entry. Confirm each one shows the right message.
9. 404 test: open a page that does not exist and confirm a friendly 404 page appears.
10. Redirect test: open the HTTP address and confirm it goes to HTTPS.
11. Mixed content test: confirm no http:// resource loads on an https:// page.
12. SRI test: confirm each external script or stylesheet has an integrity hash that matches the file.

If a test cannot be run in this environment, write NOT TESTED and say who should run it and how.

## Step 6: Security review

Run after every build, and again after any change. Report every check.

Mandatory checks, each marked PASS, FAIL, WEAKNESS, or NOT APPLICABLE with a reason (status words are defined in Step 5):

1. API keys, passwords, or tokens in frontend files. Name the file and line.
2. Form inputs without validation on the client side or the server side. For static forms, check the third-party service and its honeypot or CAPTCHA.
3. Admin or protected pages with no login check on the server.
4. User input shown on a page without escaping. Stored messages must show as plain text.
5. Scripts or stylesheets from unknown sources, or without SRI or a pinned version. Check that fonts are self-hosted.
6. Unused or outdated libraries. Check versions only if web search or internet access is available. If not, write NOT TESTED.
7. Transport and domain:
   - HTTPS on every page, and HTTP redirects to HTTPS.
   - A valid TLS certificate. TLS is the encryption behind HTTPS.
   - HSTS, the header that tells browsers to always use HTTPS. If the host cannot set it, mark WEAKNESS and name the header.
   - No mixed content.
   - No dangling DNS record. A record that points to a service that no longer exists can let someone else take over the subdomain (subdomain takeover).
   - A CAA record, if the DNS provider supports it. It names the certificate authorities allowed to issue certificates for the domain.
   - The domain renewal date, and two-factor authentication (2FA) on the registrar account.
   - When a login exists, cookies use the Secure, HttpOnly, and SameSite flags.
8. Content-Security-Policy: check for unsafe-inline and unsafe-eval. List each one as WEAKNESS, even when no other issue is found. If the page has inline script or inline style, say so and mark it WEAKNESS. If the CSP is in a meta tag, say that frame-ancestors cannot be set there.
9. Line count: run wc -l on each reviewed file and state the exact number. List every line range reviewed. Any range not reviewed is listed as NOT REVIEWED. If wc -l cannot be run in this environment, write NOT TESTED for the count.
10. Error messages: no stack traces or internal details shown to visitors.
11. Input limits: maximum length on text fields, and type and size limits on uploads, when they exist.
12. Default or weak credentials, when a login exists. Confirm there is no default admin password.
13. Accessibility checks from Steps 4 and 5: contrast, alt text, labels, focus, reduced motion, and the motion limits in Core rule 10.
14. Clickjacking protection: frame-ancestors in the CSP, or X-Frame-Options. Without it, another site can place this site in a hidden frame and trick a visitor into clicking.
15. Other security headers: X-Content-Type-Options, Referrer-Policy, and Permissions-Policy. If the host cannot set them, mark WEAKNESS.
16. Files that must not be public: the .git folder, .env files, backup files, and source maps. If the whole repository folder is uploaded to a host, the Git history can be read by anyone.
17. Login protection, when a login exists: password hashing, failed-login limit, session timeout, and CSRF protection.

Host limits: If the host cannot set a header, mark it WEAKNESS in the check where it belongs, name the header, and explain what the user can do. Some hosts, such as Netlify and Vercel, let you set headers through a config file.

Report format: start with the checklist above, then list each issue with what it is, why it matters, and how it was fixed or what the user must do. If no issue is found, say so and list what was checked. End every review with this line: "This is not a replacement for a professional audit."

Edge cases for the review:
- No code was produced in this session: say so. Do not invent a review.
- Code was produced in another chat: ask the user to provide the files before reviewing.
- Long code: review every file and list any file not fully checked.
- API key already committed to a repository: check the Git history, not only the current files, and tell the user to rotate the key.
- Issues the skill cannot fix, such as server settings, HTTPS, or domain setup: explain who should handle them.
- Personal data or payments: use a stricter review and recommend a security professional check before launch.
- User asks to skip the review: advise against it. If the user insists, record in the report that the review was skipped.

## Step 7: Hand off

- Summarize what was built in one or two sentences.
- List every ASSUMPTION so the user can confirm or change it.
- List every INITIATIVE, marked approved or rejected.
- Report the test results from Step 5, including what was not tested.
- Report the security review results, including every WEAKNESS.
- List what the user must still do: choose hosting, set up HTTPS, add real content, and get a professional check if personal data or payments are involved.
- Offer to run the security review again after any change.
- Ask for one change at a time when editing.

## Edge cases

- The user does not know a design term: explain it briefly, give options with an example, then ask.
- The user names a feature, such as login, admin panel, contact form, booking, or cart: run Step 2A. Do not build the feature yet.
- The user asks for design ideas or is unsure about style: run Step 2B.
- The user approves in another language or with a short word: accept it if it clearly means yes (Core rule 1). If it is unclear, ask one yes-or-no question.
- The user pastes an API key or password in the chat: warn that it is exposed, recommend rotating it, and do not use it in frontend code.
- The user contradicts an earlier answer: point out the contradiction and ask which answer is correct.
- Requirements change during the build: update the spec, mark the changes, and ask for confirmation before continuing.
- The build drifts from the spec in a long conversation: restate the confirmed spec and check the current code against it.
- The user has no security experience: explain each risk in plain words with one concrete example.
- The user shares a reference site: use it for style only, and never copy its content.
- The user wants a quick build: ask the quick build questions first, including 5, 12, and 15. Build only after the spec is approved.
