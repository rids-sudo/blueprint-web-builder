<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · **ไทย** · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

ทักษะสำหรับผู้ช่วย AI ที่ช่วยป้องกันไม่ให้เขียนโค้ดเว็บไซต์หรือแอปเร็วเกินไป เมื่อคำขอคลุมเครือ ผู้ช่วยจะถามทีละหนึ่งการตัดสินใจ เสนอทางเลือกที่คุณอาจยังไม่ได้คิดถึง เขียนสเปกแบบข้อความธรรมดาให้คุณอนุมัติ สร้างเฉพาะสเปกที่อนุมัติแล้ว ทดสอบผลลัพธ์ และตรวจสอบโค้ดของตัวเองว่ามีปัญหาด้านความปลอดภัยหรือไม่

ที่เก็บนี้มีทักษะเดียวกันที่แพ็กเกจไว้สำหรับแอปสามตัว:

- **Claude** (โฟลเดอร์ `claude/`)
- **ChatGPT** (โฟลเดอร์ `chatgpt/`)
- **Gemini** (โฟลเดอร์ `gemini/`)

## ทำไมจึงมีโปรเจกต์นี้

คำขอที่คลุมเครือ เช่น "ทำเว็บไซต์สวยๆ ให้หน่อย" หรือ "ทำให้ดูทันสมัยขึ้น" มักได้ดีไซน์ทั่วไป แอนิเมชันที่ไม่ต้องการ และโค้ดที่ไม่ปลอดภัย ปัญหาที่พบบ่อย ได้แก่ คีย์ API ที่วางไว้ในไฟล์ฝั่งหน้าบ้าน ช่องกรอกฟอร์มที่ไม่มีการตรวจสอบ และหน้าผู้ดูแลระบบที่ไม่มีการตรวจสอบการเข้าสู่ระบบ ทักษะนี้เปลี่ยนลำดับของงาน: ถามก่อน จากนั้นขออนุมัติ แล้วจึงสร้าง และสุดท้ายทดสอบและตรวจสอบความปลอดภัย

## สถานะ

เวอร์ชันอัลฟ่าระยะแรก เวอร์ชัน Claude ได้รับการทดสอบในแชทแล้ว โดยถามคำถามแรกที่ถูกต้อง รอการอนุมัติ และไม่เขียนโค้ดเร็วเกินไป เวอร์ชัน ChatGPT และ Gemini ยังอยู่ระหว่างการทดสอบ ยังไม่ได้รันการตรวจสอบความปลอดภัยกับเว็บไซต์ที่สร้างขึ้น ดังนั้นให้ถือผลลัพธ์เป็นรายการตรวจสอบ ไม่ใช่การรับประกัน ทักษะนี้ยังไม่ได้ถูกเผยแพร่ในไดเรกทอรีปลั๊กอินของ Claude

## ทักษะนี้ทำอะไรบ้าง

1. **ถามคำถาม:** ถามทีละหนึ่งการตัดสินใจเกี่ยวกับวัตถุประสงค์ ผู้ชม หน้า เนื้อหา โฮสติ้ง สี ฟอนต์ สไตล์ แอนิเมชัน ฟังก์ชัน ข้อมูล การเข้าถึง และความปลอดภัย
2. **อธิบายฟีเจอร์:** เมื่อคุณพูดถึงฟีเจอร์ เช่น แผงผู้ดูแลระบบหรือการเข้าสู่ระบบ ผู้ช่วยจะอธิบายฟีเจอร์นั้น แนะนำส่วนประกอบที่ใช้กันทั่วไป และถามว่าคุณต้องการส่วนใด ข้อเสนอแนะของผู้ช่วยจะมีเครื่องหมาย INITIATIVE และจะไม่ถูกนำไปใช้จนกว่าคุณจะอนุมัติ
3. **ทรัพยากรด้านดีไซน์:** แนะนำแพลตฟอร์มดีไซน์เฉพาะเมื่อคุณไม่แน่ใจเรื่องสไตล์หรือขอแนวคิด
4. **อนุมัติสเปก:** เขียนสเปกฉบับเต็มเป็นข้อความธรรมดา ระบุสมมติฐานทั้งหมด (ASSUMPTION) และรอการอนุมัติจากคุณ การอนุมัติให้ทำได้ด้วยภาษาใดก็ได้
5. **สร้าง:** ทำตามสเปกที่อนุมัติแล้วเท่านั้น แม้ในโหมดสร้างอย่างรวดเร็ว พื้นฐานด้านความปลอดภัยก็ยังคงใช้อยู่
6. **ทดสอบและตรวจสอบความปลอดภัย:** รันรายการทดสอบเมื่อทำได้ และรายงานผลทุกรายการ การทดสอบที่รันไม่ได้จะถูกทำเครื่องหมายเป็น NOT TESTED จากนั้นรันรายการตรวจสอบความปลอดภัย

## โครงสร้างที่เก็บ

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

ไฟล์ `SKILL.md` ในแต่ละโฟลเดอร์มีเนื้อหาเหมือนกัน แต่แยกโฟลเดอร์ไว้เพื่อให้แต่ละแอปได้รับรูปแบบที่ต้องการ

## การติดตั้ง

ดาวน์โหลดเฉพาะไฟล์สำหรับแอปของคุณ อย่าดาวน์โหลดทั้งที่เก็บ แต่ละโฟลเดอร์มี `README` ที่บอกขั้นตอนการติดตั้งของแอปนั้น

| แอป | ไฟล์ที่อัปโหลด | ขั้นตอนการติดตั้ง |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini ไม่รับไฟล์ ZIP รับเฉพาะไฟล์ `.md`, `.txt`, `.pdf`, `.csv` และ `.py`

## วิธีใช้

หลังจากเพิ่มทักษะแล้ว ให้เริ่มด้วยคำขอที่คลุมเครือ เช่น:

> Build me a website for my store.

ผู้ช่วยควรตอบกลับด้วยคำถาม ไม่ใช่โค้ด ตอบทีละคำถาม เมื่อผู้ช่วยแสดงสเปก ให้ตอบด้วยการอนุมัติของคุณ (yes, oo, sige, ok หรือภาษาใดก็ได้) เพื่อเริ่มการสร้าง หรือบอกว่าต้องการให้แก้ตรงไหน

หากต้องการทดสอบการตรวจสอบความปลอดภัย ให้ถามหลังจากสร้างเสร็จ:

> Review the code you made for security issues.

## ตัวอย่างคำขอ

คำขอด้านล่างคงเป็นภาษาอังกฤษ คุณสามารถพิมพ์ตามนี้ใน Claude ได้เลย

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## การมีส่วนร่วม

ยินดีรับข้อเสนอแนะ เปิด issue เพื่ออธิบายสิ่งที่ควรเปลี่ยน และบอกปัญหาจริงของโปรเจกต์ที่อยู่เบื้องหลังด้วย

## สัญญาอนุญาต

สัญญาอนุญาต MIT ดูรายละเอียดในไฟล์ [LICENSE](../LICENSE)
