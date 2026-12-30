<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · **繁體中文** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

一個 AI 助手技能，可防止助手過早撰寫網站或應用程式的程式碼。當請求模糊時，助手每次只詢問一個決定，提出你可能沒想到的選項，撰寫一份純文字規格供你核准，只建置已核准的規格，測試結果，並檢查自己程式碼中的安全問題。

本儲存庫將同一個技能打包給三個應用程式：

- **Claude**（`claude/` 資料夾）
- **ChatGPT**（`chatgpt/` 資料夾）
- **Gemini**（`gemini/` 資料夾）

## 為什麼需要它

像「做一個好看的網站」或「讓它更漂亮」這類模糊的請求，通常會得到千篇一律的設計、不必要的動畫，以及不安全的程式碼。常見問題包括：API 金鑰放在前端檔案裡、表單輸入沒有驗證、管理頁面沒有登入檢查。本技能改變了流程：先釐清需求，再核准，接著建置，最後測試並進行安全審查。

## 狀態

早期 alpha 版本。Claude 版本已在聊天中測試：它會問出正確的第一個問題，等待核准，並且不會過早寫程式碼。ChatGPT 和 Gemini 版本仍在測試中。尚未對產生的網站執行安全審查，因此請把其輸出當作檢查清單，而不是保證。本技能尚未收錄於 Claude 外掛目錄。

## 技能功能

1. **釐清：** 每次只詢問一個關於用途、受眾、頁面、內容、託管、顏色、字型、風格、動態效果、功能、資料、無障礙和安全的決定。
2. **功能澄清：** 當你提到某個功能（例如管理面板或登入）時，助手會解釋該功能，推薦其常見組成部分，並詢問你需要哪些。助手自己的建議會標記為 INITIATIVE，在你核准之前不會使用。
3. **設計資源：** 只有在你不確定風格或要求靈感時，才會推薦設計平台。
4. **規格核准：** 用純文字寫出完整規格，列出所有假設（ASSUMPTION），並等待你的核准。核准可以用任何語言給出。
5. **建置：** 只遵循已核准的規格。即使在快速建置模式下，安全基準也同樣適用。
6. **測試與安全審查：** 能執行時就執行測試清單，並逐項回報結果。無法執行的測試標記為 NOT TESTED。接著執行安全檢查清單。

## 儲存庫結構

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

所有 `SKILL.md` 檔案內容相同。每個資料夾分開存放，讓每個應用程式都能取得它需要的格式。

## 安裝

只下載你的應用程式所需的檔案，不要下載整個儲存庫。每個資料夾都有一個 `README`，其中包含該應用程式的安裝步驟。

| 應用程式 | 要上傳的檔案 | 安裝步驟 |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini 不接受 ZIP 檔案，只接受 `.md`、`.txt`、`.pdf`、`.csv` 和 `.py` 檔案。

## 使用方式

加入技能後，先從一個模糊的請求開始，例如：

> Build me a website for my store.

助手應該回覆一個問題，而不是程式碼。每次只回答一個問題。當助手展示規格後，用核准（yes、oo、sige、ok，或任何語言）回覆即可開始建置，或告訴它需要修改什麼。

建置完成後，要測試安全審查，可以這樣問：

> Review the code you made for security issues.

## 範例請求

下面的提示保持英文，因為你可以直接用英文輸入給 Claude。

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## 貢獻

歡迎提出建議。請在 issue 中描述需要改動的內容，並說明背後真實的專案問題。

## 授權

MIT 授權。詳見 [LICENSE](../LICENSE) 檔案。
