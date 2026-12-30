<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

AI 어시스턴트가 웹사이트나 앱 코드를 너무 일찍 작성하지 않도록 막는 스킬입니다. 요청이 모호하면 어시스턴트는 한 번에 하나의 결정만 묻고, 여러분이 떠올리지 못했을 선택지를 제안하며, 승인받을 수 있도록 일반 텍스트 사양서를 작성합니다. 승인된 사양만 구현하고, 결과를 테스트하며, 자신이 만든 코드의 보안 문제를 검토합니다.

이 저장소에는 같은 스킬이 세 개의 앱용으로 패키지되어 있습니다.

- **Claude** (`claude/` 폴더)
- **ChatGPT** (`chatgpt/` 폴더)
- **Gemini** (`gemini/` 폴더)

## 존재 이유

"멋진 웹사이트 만들어 줘" 또는 "더 예쁘게 해 줘" 같은 모호한 요청은 보통 평범한 디자인, 원치 않는 애니메이션, 안전하지 않은 코드를 만들어 냅니다. 흔한 문제는 프론트엔드 파일에 들어간 API 키, 검증되지 않은 폼 입력, 로그인 확인이 없는 관리자 페이지입니다. 이 스킬은 순서를 바꿉니다. 먼저 묻고, 그다음 승인받고, 구현하고, 마지막으로 테스트와 보안 검토를 합니다.

## 상태

초기 알파 버전입니다. Claude 버전은 채팅에서 테스트했습니다. 첫 질문을 올바르게 하고, 승인을 기다리며, 너무 일찍 코드를 작성하지 않는 것을 확인했습니다. ChatGPT와 Gemini 버전은 아직 테스트 중입니다. 생성된 웹사이트에 대한 보안 검토는 아직 실행하지 않았으므로, 그 결과는 보장이 아니라 체크리스트로 보세요. 이 스킬은 아직 Claude 플러그인 디렉터리에 등록되지 않았습니다.

## 스킬의 기능

1. **질문:** 목적, 대상, 페이지, 콘텐츠, 호스팅, 색상, 글꼴, 스타일, 모션, 기능, 데이터, 접근성, 보안에 대해 한 번에 하나씩 결정을 묻습니다.
2. **기능 명확화:** 관리자 패널이나 로그인 같은 기능을 언급하면, 어시스턴트가 그 기능을 설명하고 일반적인 구성 요소를 추천한 다음 어떤 것을 원하는지 묻습니다. 어시스턴트의 제안에는 INITIATIVE 표시가 붙으며, 승인하기 전까지 사용되지 않습니다.
3. **디자인 자료:** 스타일이 확실하지 않거나 아이디어를 요청할 때만 디자인 플랫폼을 추천합니다.
4. **사양 승인:** 전체 사양서를 일반 텍스트로 작성하고, 모든 가정(ASSUMPTION)을 나열한 뒤 승인을 기다립니다. 승인은 어떤 언어로든 할 수 있습니다.
5. **구현:** 승인된 사양만 따릅니다. 빠른 구현 모드에서도 보안 기준은 그대로 적용됩니다.
6. **테스트와 보안 검토:** 실행 가능한 테스트 목록을 실행하고 결과를 항목별로 보고합니다. 실행할 수 없는 테스트는 NOT TESTED로 표시합니다. 그다음 보안 체크리스트를 실행합니다.

## 저장소 구조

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

이 폴더들의 `SKILL.md` 파일은 모두 같은 내용입니다. 각 폴더를 분리해 두어서 각 앱이 원하는 형식을 받을 수 있습니다.

## 설치

각 앱에 필요한 파일만 다운로드하세요. 저장소 전체를 다운로드하지 마세요. 각 폴더에는 해당 앱의 설치 방법이 적힌 `README`가 있습니다.

| 앱 | 업로드할 파일 | 설치 방법 |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini는 ZIP 파일을 받지 않습니다. `.md`, `.txt`, `.pdf`, `.csv`, `.py` 파일만 받습니다.

## 사용 방법

스킬을 추가한 뒤에는 모호한 요청으로 시작하세요. 예:

> Build me a website for my store.

어시스턴트는 코드가 아니라 질문으로 답해야 합니다. 질문에는 한 번에 하나씩 답하세요. 사양이 제시되면 승인(yes, oo, sige, ok 또는 어떤 언어든)으로 답해 구현을 시작하거나, 바꾸고 싶은 부분을 알려 주세요.

구현이 끝난 뒤 보안 검토를 테스트하려면 이렇게 물어보세요.

> Review the code you made for security issues.

## 예시 요청

아래 요청문은 영어로 그대로 둡니다. Claude에 영어로 그대로 입력할 수 있습니다.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## 기여

제안은 언제나 환영합니다. issue에 바꾸고 싶은 내용을 설명하고, 그 뒤에 있는 실제 프로젝트 문제도 함께 적어 주세요.

## 라이선스

MIT 라이선스입니다. 자세한 내용은 [LICENSE](../LICENSE) 파일을 참고하세요.
