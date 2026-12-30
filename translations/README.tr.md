<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · **Türkçe** · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Yapay zeka asistanlarının web sitesi veya uygulama kodunu çok erken yazmasını engelleyen bir beceri. Bir istek belirsiz olduğunda asistan her seferinde yalnızca bir karar sorar, aklınıza gelmemiş olabilecek seçenekler önerir, onaylamanız için düz metin bir spesifikasyon yazar, yalnızca onaylanan spesifikasyonu oluşturur, sonucu test eder ve kendi kodunu güvenlik sorunları açısından gözden geçirir.

Bu depo, aynı beceriyi üç uygulama için paketlenmiş olarak içerir:

- **Claude** (`claude/` klasörü)
- **ChatGPT** (`chatgpt/` klasörü)
- **Gemini** (`gemini/` klasörü)

## Neden var

"Güzel bir web sitesi yap" veya "daha modern yap" gibi belirsiz istekler genellikle sıradan tasarımlar, istenmeyen animasyonlar ve güvensiz kod üretir. Yaygın sorunlar arasında ön uç dosyalarına konan API anahtarları, doğrulaması yapılmamış form girişleri ve giriş kontrolü olmayan yönetici sayfaları bulunur. Bu beceri süreci değiştirir: önce sorular, sonra onay, ardından geliştirme, ve son olarak test ve güvenlik incelemesi.

## Durum

Erken alfa sürümü. Claude sürümü sohbette test edildi: doğru ilk soruyu soruyor, onay bekliyor ve kodu çok erken yazmıyor. ChatGPT ve Gemini sürümleri hâlâ test ediliyor. Güvenlik incelemesi henüz oluşturulmuş bir web sitesinde çalıştırılmadı, bu yüzden çıktısını bir garanti değil, bir kontrol listesi olarak düşünün. Bu beceri henüz Claude eklenti dizininde yayımlanmadı.

## Becerinin yaptıkları

1. **Sorular:** Amaç, hedef kitle, sayfalar, içerik, barındırma, renkler, yazı tipleri, stil, hareket, özellikler, veriler, erişilebilirlik ve güvenlik hakkında her seferinde bir karar sorar.
2. **Özellik açıklaması:** Yönetici paneli veya oturum açma gibi bir özellikten söz ettiğinizde asistan bunu açıklar, o özelliğin olağan parçalarını önerir ve hangilerini istediğinizi sorar. Asistanın kendi önerileri INITIATIVE olarak işaretlenir ve siz onaylamadan kullanılmaz.
3. **Tasarım kaynakları:** Yalnızca stilden emin olmadığınızda veya fikir istediğinizde tasarım platformlarını önerir.
4. **Spesifikasyon onayı:** Tam spesifikasyonu düz metin olarak yazar, tüm varsayımları (ASSUMPTION) listeler ve onayınızı bekler. Onay herhangi bir dilde verilebilir.
5. **Geliştirme:** Yalnızca onaylanmış spesifikasyonu izler. Hızlı geliştirme modunda bile güvenlik taban çizgisi geçerlidir.
6. **Test ve güvenlik incelemesi:** Mümkün olduğunda test listesini çalıştırır ve her sonucu bildirir. Çalıştırılamayan testler NOT TESTED olarak işaretlenir. Ardından güvenlik kontrol listesini çalıştırır.

## Depo yapısı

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

Her klasördeki `SKILL.md` dosyaları aynı içeriğe sahiptir. Her klasör ayrı tutulur, böylece her uygulama beklediği biçimi alır.

## Kurulum

Yalnızca uygulamanız için olan dosyayı indirin. Tüm depoyu indirmeyin. Her klasörde, o uygulamanın kurulum adımlarını içeren bir `README` bulunur.

| Uygulama | Yüklenecek dosya | Kurulum adımları |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini ZIP dosyalarını kabul etmez. Yalnızca `.md`, `.txt`, `.pdf`, `.csv` ve `.py` dosyalarını kabul eder.

## Nasıl kullanılır

Beceriyi ekledikten sonra belirsiz bir istekle başlayın, örneğin:

> Build me a website for my store.

Asistan kod yerine bir soruyla yanıt vermelidir. Soruları birer birer yanıtlayın. Asistan spesifikasyonu gösterdiğinde, geliştirmeyi başlatmak için onayınızla yanıt verin (yes, oo, sige, ok veya herhangi bir dilde) ya da neyi değiştirmesi gerektiğini söyleyin.

Güvenlik incelemesini test etmek için geliştirmeden sonra sorun:

> Review the code you made for security issues.

## Örnek istek

Aşağıdaki istek İngilizce olarak kalır. Claude'a bu haliyle, İngilizce olarak yazabilirsiniz.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Katkılar

Öneriler memnuniyetle karşılanır. Neyin değişmesi gerektiğini açıklamak için bir issue açın ve arkasındaki gerçek proje sorununu anlatın.

## Lisans

MIT Lisansı. Ayrıntılar için [LICENSE](../LICENSE) dosyasına bakın.
