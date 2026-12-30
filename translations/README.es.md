<h3 align="center">AI Skills</h3>

<p align="center">
  <img src="../claude/logo.png" width="160" alt="Blueprint Web Builder logo">
</p>

<h1 align="center">Blueprint Web Builder</h1>

<p align="center">

[English](../README.md) · [日本語](README.ja.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-hant.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Italiano](README.it.md) · [Tiếng Việt](README.vi.md) · [Português](README.pt.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Tagalog](README.tl.md)

</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20alpha-orange" alt="Status: early alpha">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT">
  <img src="https://img.shields.io/badge/apps-Claude%20%7C%20ChatGPT%20%7C%20Gemini-lightgrey" alt="Works with Claude, ChatGPT, and Gemini">
</p>

Una habilidad para asistentes de IA que evita que escriban código de sitios web o de aplicaciones demasiado pronto. Cuando una petición es vaga, el asistente hace una pregunta a la vez, sugiere opciones que quizá no hayas pensado, escribe una especificación en texto plano para que la apruebes, construye solo la especificación aprobada, prueba el resultado y revisa su propio código en busca de problemas de seguridad.

Este repositorio contiene la misma habilidad empaquetada para tres apps:

- **Claude** (carpeta `claude/`)
- **ChatGPT** (carpeta `chatgpt/`)
- **Gemini** (carpeta `gemini/`)

## Por qué existe

Las peticiones vagas, como "haz un sitio bonito" o "hazlo más moderno", suelen producir diseños genéricos, animaciones no deseadas y código inseguro. Los problemas comunes incluyen claves de API en archivos del frontend, campos de formulario sin validación y páginas de administración sin comprobación de inicio de sesión. Esta habilidad cambia el proceso: primero pregunta, después pide aprobación, luego construye y por último prueba y revisa la seguridad.

## Estado

Versión alfa temprana. La versión de Claude se probó en el chat: hace la primera pregunta correcta, espera la aprobación y no escribe código demasiado pronto. Las versiones de ChatGPT y Gemini todavía se están probando. Aún no se ha ejecutado la revisión de seguridad sobre un sitio web generado, así que trata su resultado como una lista de verificación y no como una garantía. Esta habilidad todavía no está publicada en el directorio de plugins de Claude.

## Qué hace la habilidad

1. **Preguntas:** Pregunta una decisión a la vez sobre el propósito, la audiencia, las páginas, el contenido, el alojamiento, los colores, las fuentes, el estilo, el movimiento, las funciones, los datos, la accesibilidad y la seguridad.
2. **Aclaración de funciones:** Cuando mencionas una función, como un panel de administración o un inicio de sesión, el asistente la explica, recomienda sus partes habituales y pregunta cuáles quieres. Sus propias sugerencias se marcan como INITIATIVE y no se usan hasta que las apruebes.
3. **Recursos de diseño:** Sugiere plataformas de diseño solo cuando no estás seguro del estilo o pides ideas.
4. **Aprobación de la especificación:** Escribe la especificación completa en texto plano, enumera todas las suposiciones (ASSUMPTION) y espera tu aprobación. La aprobación puede darse en cualquier idioma.
5. **Construcción:** Sigue solo la especificación aprobada. Incluso en el modo de construcción rápida, se aplica la base de seguridad.
6. **Pruebas y revisión de seguridad:** Ejecuta la lista de pruebas cuando puede y reporta cada resultado. Las pruebas que no se pueden ejecutar se marcan como NOT TESTED. Después ejecuta la lista de seguridad.

## Estructura del repositorio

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

Todos los archivos `SKILL.md` tienen el mismo contenido. Cada carpeta está separada para que cada app reciba el formato que espera.

## Instalación

Descarga solo el archivo de tu app. No descargues todo el repositorio. Cada carpeta tiene un `README` con los pasos de instalación de esa app.

| App | Archivo que subir | Pasos de instalación |
|---|---|---|
| Claude | `claude/blueprint-web-builder-claude.zip` | [claude/README.md](../claude/README.md) |
| ChatGPT | `chatgpt/blueprint-web-builder-chatgpt.zip` | [chatgpt/README.txt](../chatgpt/README.txt) |
| Gemini | `gemini/SKILL.md` | [gemini/README.txt](../gemini/README.txt) |

Gemini no acepta archivos ZIP. Solo acepta archivos `.md`, `.txt`, `.pdf`, `.csv` y `.py`.

## Cómo usarla

Después de añadir la habilidad, empieza con una petición vaga, por ejemplo:

> Build me a website for my store.

El asistente debería responder con una pregunta, no con código. Responde una pregunta a la vez. Cuando el asistente muestre la especificación, responde con tu aprobación (yes, oo, sige, ok o en cualquier idioma) para empezar la construcción, o dile qué quieres cambiar.

Para probar la revisión de seguridad, pregunta después de la construcción:

> Review the code you made for security issues.

## Ejemplo de petición

La siguiente petición se mantiene en inglés. Puedes escribirla tal cual en inglés en Claude.

> Build a one-page website for a milk tea shop called "Sago Lab" in Cebu. Audience: students and millennials. Sections: hero, menu (classic, fruit, seasonal), location, and contact form. Colors: #2B1B17 background and #F4C542 accent. Fonts: Playfair Display for headings, Inter for body text. Style: modern and bold with plenty of whitespace. Responsive on mobile. No API keys in frontend code. Validate the contact form before submitting. Before writing code, list your plan and assumptions.

## Contribuciones

Las sugerencias son bienvenidas. Abre un issue para describir qué debería cambiar y explica el problema real del proyecto que hay detrás.

## Licencia

Licencia MIT. Consulta el archivo [LICENSE](../LICENSE) para más detalles.
