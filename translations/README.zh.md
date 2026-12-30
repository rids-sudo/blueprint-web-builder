<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · **简体中文** · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

一个 AI 助手技能，可防止助手过早编写网站或应用代码。当请求模糊时，助手每次只问一个决定，提出你可能没想到的选项，写出纯文本规格供你批准，只构建已批准的规格，测试结果，并审查自己代码中的安全问题。

本仓库将同一技能打包给三个应用：

- **Claude**（`claude/` 文件夹）
- **ChatGPT**（`chatgpt/` 文件夹）
- **Gemini**（`gemini/` 文件夹）

## 为什么需要它

像"做一个好看的网站"或"让它更漂亮"这样模糊的请求，通常会得到千篇一律的设计、不需要的动画和不安全的代码。常见问题包括：API 密钥放在前端文件里、表单输入没有验证、管理页面没有登录检查。本技能改变了流程：先确认需求，再批准，然后构建，最后测试并进行安全审查。

## 状态

早期 alpha 版本。Claude 版本已在聊天中测试：它会先问出正确的第一个问题，等待批准，并且不会过早写代码。ChatGPT 和 Gemini 版本仍在测试中。尚未对生成的网站运行安全审查，因此请把其输出当作检查清单，而不是保证。本技能尚未收录在 Claude 插件目录中。

## 技能功能

1. **确认：** 每次只询问一个关于用途、受众、页面、内容、托管、颜色、字体、风格、动效、功能、数据、无障碍和安全的决定。
2. **功能澄清：** 当你提到某个功能（例如管理面板或登录）时，助手会解释该功能，推荐其常见组成部分，并询问你需要哪些。助手自己的建议会标记为 INITIATIVE，在你批准之前不会使用。
3. **设计资源：** 只有在你不确定风格或请求灵感时，才会推荐设计平台。
4. **规格批准：** 用纯文本写出完整规格，列出所有假设（ASSUMPTION），并等待你的批准。批准可以用任何语言给出。
5. **构建：** 只遵循已批准的规格。即使在快速构建模式下，安全基线也同样适用。
6. **测试和安全审查：** 能运行时执行测试清单，并逐项报告结果。无法运行的测试标记为 NOT TESTED。然后执行安全检查清单。

## 仓库结构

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

所有 `SKILL.md` 文件内容相同。每个文件夹分开存放，让每个应用都能获得它需要的格式。

## 安装

只下载你的应用所需的文件，不要下载整个仓库。每个文件夹都有一个 `README`，其中包含该应用的安装步骤。

| 应用 | 要上传的文件 | 安装步骤 |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini 不接受 ZIP 文件，只接受 `.md`、`.txt`、`.pdf`、`.csv` 和 `.py` 文件。

## 使用方法

添加技能后，先从一个模糊的请求开始，例如：

> Build me a website for my store.

助手应该回复一个问题，而不是代码。每次只回答一个问题。当助手展示规格后，用批准（yes、oo、sige、ok，或任何语言）回复即可开始构建，或者告诉它需要修改什么。

构建完成后，要测试安全审查，可以这样问：

> Review the code you made for security issues.

## 示例请求

下面的提示保持英文，因为你可以直接用英文输入给 Claude。

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## 贡献

欢迎提出建议。请在 issue 中描述需要改动的内容，并说明背后真实的项目问题。

## 许可证

MIT 许可证。详见 [LICENSE](../LICENSE) 文件。
