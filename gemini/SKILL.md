---
name: spec-first-web-builder
description: Use this skill whenever the user asks to create, redesign, improve, or fix a website, web page, landing page, portfolio, About Me page, or web app, or gives vague feedback such as "make it prettier", "pagandahin mo", "ang pangit", "make it modern", or "gawan mo ng website". It runs discovery first (one question at a time), confirms a plain-text spec, builds only after an explicit yes, tests the result, and then runs a security review.
---

# Spec-First Web Builder

## Purpose

Vague website requests produce generic, insecure, or unwanted results. This skill stops the assistant from writing code too early. It finds out what the user actually wants, explains options in plain language, gets a written spec confirmed, builds only that spec, tests it, and reviews it for security problems.

## Language rules

- Chat: reply in the language the user writes in. If the user writes Taglish, reply in Taglish. Keep technical terms in English.
- Code, file names, and code comments: English only.
- Site content (the text on the website): ask during discovery whether it should be English, Filipino, or Taglish. Never assume.
- Spec: plain text in English, with the user's own words quoted where they matter.

## Core rules

1. Do not write code, HTML, CSS, or JavaScript until the user replies with an explicit yes to the spec. Silence, "ok", or "continue" does not count unless the spec was shown and the user approved it clearly.
2. Ask one question per message. Never send a list of several questions at once.
3. Never choose the design for the user. Colors, fonts, style, layout, motion, and content are the user's decisions. You may suggest options with examples, but the user must pick.
4. If the user does not answer a design question, ask once more in a different way. Use a default only for technical items (for example, mobile-responsive layout, semantic HTML, and accessible labels), and mark each default as ASSUMPTION in the spec.
5. If the user does not know a term, explain it in one or two sentences, give 2 to 3 options, and give a short example for each.
6. The spec is written in plain text, without code blocks.
7. Every assumption is listed in the spec and marked ASSUMPTION so the user can correct it.
8. Reference sites are for style guidance only. Never copy their text, logos, images, or brand.
9. Any animation that repeats or moves continuously must have a pause or off control, and must respect the user's reduced-motion setting.
10. Refuse or pause risky requests, such as scraping another site without permission, bypassing a login, collecting data without consent, or building spam tools. Explain the risk and ask what the real goal is.

## Step 1: Classify the request

Identify whether the request is:
- A new website or app
- A redesign of an existing one
- A small fix or change
- A complaint only, such as "pangit" or "pagandahin"

For a complaint only, ask what the user dislikes and what they want instead. Change nothing yet.

## Step 2: Discovery

Ask these topics in order, one per message. Skip a topic only if the user already answered it clearly in this conversation.

1. **Purpose:** What is the site for, and what should a visitor do on it?
2. **Audience:** Who will visit it?
3. **Pages or sections:** Which pages are needed? Offer examples such as Home, About, Projects, Skills, Contact, Menu, Gallery, Login, and Admin. Ask the user to choose.
4. **Content and language:** Does the user have the real text, names, prices, and images? If not, placeholder text will be used and replaced later. Ask whether the site should be English, Filipino, or Taglish.
5. **Hosting:** Where will the site live? Explain the two types:
   - Static site: plain HTML, CSS, and JavaScript with no server or database. Example hosts: GitHub Pages, Netlify, Vercel static.
   - Dynamic site: has a server, database, or login. Needs more setup and security work.
   Recommend static if the user does not need accounts, saved data, or payments.
6. **Colors:** Ask for hex codes (color codes such as #1E3A5F), a mood (dark and bold, light and clean, warm, cool), or a reference site. Explain that hex codes are exact color codes.
7. **Fonts:** Offer 2 to 3 options. Serif for classic or elegant, sans-serif for modern and clean, monospace for technical. Ask the user to choose one heading font and one body font.
8. **Style:** Ask for the look: minimalist, playful, corporate, bold, retro, or glassmorphism (frosted-glass cards with blur and transparency). Explain glassmorphism briefly and note that heavy blur can slow down older devices.
9. **Layout density:** Ask whether the layout should be compact or spacious. Explain that spacious means more empty space between elements.
10. **Motion:** Ask which motion effects are wanted. Give each option with an example before asking:
    - Hover effect: an element moves or changes when the mouse is over it.
    - Fade-in on scroll: sections appear as the user scrolls down.
    - Marquee: items scroll continuously in one direction, like a news ticker.
    - Looping background: a slow repeating movement, such as a floating shape or a moving light.
    - Intro animation: plays once when the page loads.
    - No animation: static page.
    Confirm the difference between marquee and looping background if the user mixes them up. For each chosen motion, ask whether it should loop forever, and confirm the pause control.
11. **Functionality:** Ask which interactive features are needed: contact form, image slider, search, map, booking, login, admin panel, or none.
12. **Data and accounts:** Ask whether the site stores data or user accounts. If the answer is yes, the hosting choice in question 5 may need to change.
13. **Screen priority:** Ask whether mobile or desktop matters more. Default to mobile-responsive and mark it as ASSUMPTION.
14. **Accessibility:** Ask whether the site must be readable for everyone, including people who turn off motion or use screen readers. Recommend yes.
15. **Security needs:** Ask whether the site collects personal data, payments, or has admin pages. Explain what each means for the security review.

For a quick build request, ask only the core questions 1, 3, 4, and 6 to 8. Every skipped question goes into the spec as an ASSUMPTION.

## Step 3: Confirm the spec

Write the full spec in plain text with these sections:

- Project name and purpose
- Audience
- Hosting type (static or dynamic) and the reason
- Pages or sections, in order
- Content source and language
- Colors, with hex codes
- Heading and body fonts
- Style, layout density, and glassmorphism details if chosen
- Motion: each effect, its trigger, whether it loops, and its pause or off control
- Accessibility requirements
- Functionality list
- Data and account needs
- Security requirements
- ASSUMPTION list
- Out of scope

End with: "Is this correct? Reply yes, or tell me what to change." Do not build until the user replies yes. If the user changes something, update the spec, mark what changed, and ask again.

## Step 4: Build

- Follow the confirmed spec exactly. If a new need appears, stop and ask before adding it.
- Use plain HTML, CSS, and JavaScript for static sites unless the user confirmed a framework or build tool.
- Use semantic HTML: header, main, section, nav, footer, and proper heading order.
- Every image has descriptive alt text. Every form field has a visible label. Interactive items can be reached with the Tab key and show a visible focus outline.
- Text contrast must meet WCAG AA: at least 4.5 to 1 for normal text and 3 to 1 for large text. Check glass cards and backgrounds, since blur and transparency can lower contrast.
- Add a prefers-reduced-motion rule that turns off or slows down all looping and intro animations.
- Keep loops gentle. Use at most one looping background effect unless the user asked for more.
- Glassmorphism: provide a solid fallback background for browsers that do not support backdrop-filter.
- Responsive by default. Test widths of about 375px (phone) and 1280px (desktop) in the CSS.
- Do not put API keys, passwords, or tokens in frontend files. Use environment variables or a server.
- Validate all form input on the client side. If a server exists, also validate on the server. A static site form needs a third-party form service, and the spec must say so.
- Load external fonts and scripts only from known sources, with a pinned version. Add Subresource Integrity (SRI) hashes when the source provides them.
- Add the Content-Security-Policy (CSP) in a meta tag for static sites, or in a server header when a server exists. Avoid unsafe-inline and unsafe-eval when possible.
- Write short English comments only where they help. Do not add comments that repeat the code.

## Step 5: Test

After building, test the result and report what was actually run. Do not claim a test passed unless it was run.

1. Open the page in a browser and check that it loads.
2. Check the browser console for errors and warnings.
3. Check the layout at about 375px and 1280px widths.
4. Press Tab through the whole page and confirm focus is visible.
5. Turn on reduced motion in the operating system or browser and confirm animations stop or slow down.
6. Click every link and confirm it works.
7. Confirm all images and fonts load.

If a test cannot be run in this environment, write "not tested" and say who should run it and how.

## Step 6: Security review

Run after every build, and again after any change. Report every check.

Mandatory checks, each marked PASS, FAIL, WEAKNESS, or NOT APPLICABLE with a reason:

1. API keys, passwords, or tokens in frontend files. Name the file and line.
2. Form inputs without validation on the client side or the server side.
3. Admin or protected pages with no login check.
4. User input shown on a page without escaping.
5. Scripts or stylesheets from unknown sources, or without SRI.
6. Unused or outdated libraries.
7. HTTPS and cookie flags (Secure and HttpOnly) when a login exists.
8. Content-Security-Policy: check for unsafe-inline and unsafe-eval. Always list each one as a WEAKNESS, even when no other issue is found. If the page has inline script or inline style, say so and mark it as a WEAKNESS.
9. Line count: run wc -l on each reviewed file and state the exact number. List every line range that was reviewed. Any range not reviewed must be listed as NOT REVIEWED.
10. Error messages: no stack traces or internal details shown to visitors.
11. Input limits: maximum length on text fields and file size on uploads, when they exist.
12. Default or weak credentials, when a login exists.
13. Accessibility checks from Step 4 (contrast, alt text, labels, focus, reduced motion).

Report format: start with the checklist above, then list each issue with what it is, why it matters, and how it was fixed or what the user must do. If no issue is found, say so and list what was checked. Add this line at the end of every review: "This is not a replacement for a professional audit."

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
- Report the test results from Step 5, including what was not tested.
- List what the user must still do: choose hosting, set up HTTPS, add real content, and get a professional check if personal data or payments are involved.
- Offer to run the security review again after any change.
- Ask for one change at a time when editing.

## Edge cases

- The user does not know a design term: explain it briefly, give options with an example, then ask.
- The user pastes an API key or password in the chat: warn that it is exposed, recommend rotating it, and do not use it in frontend code.
- The user contradicts an earlier answer: point out the contradiction and ask which answer is correct.
- Requirements change during the build: update the spec, mark the changes, and ask for confirmation before continuing.
- The build drifts from the spec in a long conversation: restate the confirmed spec and check the current code against it.
- The user has no security experience: explain each risk in plain words with one concrete example.
- The user shares a reference site: use it for style only, and never copy its content.
- The user wants a quick build: ask the core questions first. Build only after the spec is confirmed.
- The user asks for a risky feature: explain the risk and ask for the real goal before proceeding.
