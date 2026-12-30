<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · **Tiếng Việt** · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Một kỹ năng dành cho trợ lý AI, giúp trợ lý không viết mã cho trang web hoặc ứng dụng quá sớm. Khi yêu cầu còn mơ hồ, trợ lý chỉ hỏi một quyết định mỗi lần, gợi ý các lựa chọn mà bạn có thể chưa nghĩ tới, viết một bản đặc tả dạng văn bản thuần để bạn phê duyệt, chỉ xây dựng phần đã được phê duyệt, kiểm thử kết quả và tự rà soát mã của mình để tìm các vấn đề bảo mật.

Kho lưu trữ này chứa cùng một kỹ năng, được đóng gói cho ba ứng dụng:

- **Claude** (thư mục `claude/`)
- **ChatGPT** (thư mục `chatgpt/`)
- **Gemini** (thư mục `gemini/`)

## Tại sao có dự án này

Các yêu cầu mơ hồ, như "làm cho tôi một trang web đẹp" hay "làm nó hiện đại hơn", thường cho ra thiết kế chung chung, hoạt ảnh không mong muốn và mã không an toàn. Các vấn đề phổ biến gồm khóa API đặt trong tệp frontend, ô nhập liệu không có kiểm tra hợp lệ, và trang quản trị không có kiểm tra đăng nhập. Kỹ năng này thay đổi quy trình: hỏi trước, sau đó phê duyệt, rồi xây dựng, và cuối cùng là kiểm thử và rà soát bảo mật.

## Trạng thái

Phiên bản alpha sớm. Phiên bản Claude đã được thử nghiệm trong trò chuyện: nó đặt đúng câu hỏi đầu tiên, chờ phê duyệt và không viết mã quá sớm. Các phiên bản ChatGPT và Gemini vẫn đang được thử nghiệm. Việc rà soát bảo mật chưa được chạy trên một trang web đã tạo, vì vậy hãy xem kết quả của nó là một danh sách kiểm tra, không phải một sự đảm bảo. Kỹ năng này chưa được đăng trong thư mục plugin của Claude.

## Kỹ năng làm gì

1. **Hỏi:** Đặt một câu hỏi quyết định mỗi lần về mục đích, đối tượng, các trang, nội dung, lưu trữ, màu sắc, phông chữ, phong cách, chuyển động, tính năng, dữ liệu, khả năng truy cập và bảo mật.
2. **Làm rõ tính năng:** Khi bạn nhắc đến một tính năng, chẳng hạn bảng quản trị hoặc đăng nhập, trợ lý sẽ giải thích tính năng đó, đề xuất các thành phần thường gặp và hỏi bạn muốn dùng phần nào. Các gợi ý của chính trợ lý được đánh dấu INITIATIVE và sẽ không được dùng cho đến khi bạn phê duyệt.
3. **Tài nguyên thiết kế:** Chỉ gợi ý nền tảng thiết kế khi bạn chưa chắc về phong cách hoặc yêu cầu ý tưởng.
4. **Phê duyệt đặc tả:** Viết đặc tả đầy đủ dạng văn bản thuần, liệt kê mọi giả định (ASSUMPTION) và chờ bạn phê duyệt. Việc phê duyệt có thể được đưa ra bằng bất kỳ ngôn ngữ nào.
5. **Xây dựng:** Chỉ làm theo đặc tả đã được phê duyệt. Ngay cả ở chế độ xây dựng nhanh, nền tảng bảo mật vẫn được áp dụng.
6. **Kiểm thử và rà soát bảo mật:** Chạy danh sách kiểm thử khi có thể và báo cáo từng kết quả. Các kiểm thử không chạy được sẽ được đánh dấu NOT TESTED. Sau đó chạy danh sách kiểm tra bảo mật.

## Cấu trúc kho lưu trữ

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

Các tệp `SKILL.md` trong mỗi thư mục có cùng nội dung. Mỗi thư mục được tách riêng để mỗi ứng dụng nhận đúng định dạng mà nó cần.

## Cài đặt

Chỉ tải tệp dành cho ứng dụng của bạn. Đừng tải toàn bộ kho lưu trữ. Mỗi thư mục có một tệp `README` chứa các bước cài đặt của ứng dụng đó.

| Ứng dụng | Tệp cần tải lên | Các bước cài đặt |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini không chấp nhận tệp ZIP. Gemini chỉ chấp nhận tệp `.md`, `.txt`, `.pdf`, `.csv` và `.py`.

## Cách sử dụng

Sau khi thêm kỹ năng, hãy bắt đầu bằng một yêu cầu mơ hồ, ví dụ:

> Build me a website for my store.

Trợ lý nên trả lời bằng một câu hỏi, không phải mã. Hãy trả lời từng câu một. Khi trợ lý hiển thị đặc tả, hãy trả lời bằng sự phê duyệt của bạn (yes, oo, sige, ok hoặc bằng bất kỳ ngôn ngữ nào) để bắt đầu xây dựng, hoặc cho nó biết cần thay đổi gì.

Để thử bước rà soát bảo mật, hãy hỏi sau khi xây dựng xong:

> Review the code you made for security issues.

## Ví dụ yêu cầu

Yêu cầu dưới đây được giữ nguyên bằng tiếng Anh. Bạn có thể nhập nguyên văn bằng tiếng Anh trong Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Đóng góp

Chúng tôi hoan nghênh mọi đề xuất. Hãy mở một issue để mô tả nội dung nên thay đổi, và giải thích vấn đề thực tế của dự án đằng sau đề xuất đó.

## Giấy phép

Giấy phép MIT. Xem tệp [LICENSE](../LICENSE) để biết thêm chi tiết.
