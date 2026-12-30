<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · **日本語** · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

AIアシスタントが、ウェブサイトやアプリのコードを早すぎる段階で書いてしまうのを防ぐスキルです。依頼があいまいなとき、アシスタントは一度に一つの判断だけを尋ね、あなたが思いつかなかったかもしれない選択肢を提案し、承認してもらうためのプレーンテキストの仕様書を書きます。承認された仕様だけを作成し、結果をテストし、自分のコードのセキュリティ上の問題をレビューします。

このリポジトリには、同じスキルが3つのアプリ向けにパッケージされています。

- **Claude**（`claude/` フォルダ）
- **ChatGPT**（`chatgpt/` フォルダ）
- **Gemini**（`gemini/` フォルダ）

## 存在する理由

「素敵なウェブサイトを作って」や「もっと見栄えを良くして」のようなあいまいな依頼は、たいてい、ありきたりなデザイン、不要なアニメーション、安全でないコードを生みます。よくある問題には、フロントエンドのファイルに置かれたAPIキー、検証のないフォーム入力、ログインチェックのない管理ページなどがあります。このスキルは作業の順番を変えます。まず確認し、次に承認し、それから作成し、最後にテストとセキュリティレビューを行います。

## ステータス

早期アルファ版です。Claude版はチャットでテスト済みです。最初の正しい質問をし、承認を待ち、早すぎるタイミングでコードを書かないことを確認しました。ChatGPT版とGemini版はまだテスト中です。生成されたウェブサイトに対するセキュリティレビューはまだ実行していないため、その出力は保証ではなくチェックリストとして扱ってください。このスキルはまだClaudeプラグインディレクトリに掲載されていません。

## スキルの機能

1. **確認:** 目的、利用者、ページ、コンテンツ、ホスティング、色、フォント、スタイル、動き、機能、データ、アクセシビリティ、セキュリティについて、一度に一つずつ判断を尋ねます。
2. **機能の明確化:** 管理パネルやログインなどの機能を挙げると、アシスタントはその機能を説明し、一般的な構成要素を提案して、どれが必要かを尋ねます。アシスタント自身の提案にはINITIATIVEと印が付き、あなたが承認するまで使われません。
3. **デザインのリソース:** スタイルに迷っているとき、またはアイデアを求めたときだけ、デザインプラットフォームを提案します。
4. **仕様の承認:** 完全な仕様書をプレーンテキストで書き、すべての前提（ASSUMPTION）を一覧にして、あなたの承認を待ちます。承認はどの言語でも構いません。
5. **作成:** 承認された仕様だけに従います。クイックビルドのモードでも、セキュリティの基準は適用されます。
6. **テストとセキュリティレビュー:** 可能な場合はテストの一覧を実行し、結果を一つずつ報告します。実行できないテストはNOT TESTEDと印を付けます。その後、セキュリティのチェックリストを実行します。

## リポジトリの構成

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

このフォルダの `SKILL.md` ファイルはすべて同じ内容です。各フォルダは分けて置いてあるので、それぞれのアプリが期待する形式を受け取れます。

## インストール

各アプリに必要なファイルだけをダウンロードしてください。リポジトリ全体はダウンロードしないでください。各フォルダには、そのアプリのインストール手順を書いた `README` があります。

| アプリ | アップロードするファイル | インストール手順 |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini は ZIP ファイルを受け付けません。受け付けるのは `.md`、`.txt`、`.pdf`、`.csv`、`.py` ファイルだけです。

## 使い方

スキルを追加したら、あいまいな依頼から始めてください。例：

> Build me a website for my store.

アシスタントはコードではなく、質問で返すはずです。質問には一度に一つずつ答えてください。仕様を示されたら、承認（yes、oo、sige、ok、またはどの言語でも）で返信すると作成が始まります。変更したい点があれば、そのまま伝えてください。

作成後にセキュリティレビューを試すには、次のように尋ねてください。

> Review the code you made for security issues.

## 例：依頼文

以下の依頼文は英語のままにしています。Claude にはそのまま英語で入力できます。

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## 貢献

提案は歓迎します。変更したい点を issue で説明し、その背景にある実際のプロジェクトの問題も書いてください。

## ライセンス

MIT ライセンスです。詳しくは [LICENSE](../LICENSE) ファイルを参照してください。
