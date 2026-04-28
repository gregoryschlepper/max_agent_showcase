---
name: browser
description: Navigate websites, extract content, and capture screenshots. Use when the user asks to visit a URL, read a webpage, take a screenshot, or extract text from a website.
---

# Browser Skill

## Zweck

Webseiten navigieren, Inhalte extrahieren, Screenshots erstellen.

## Verfügbare Befehle

| Befehl | Beschreibung |
|--------|-------------|
| `navigate <url>` | URL öffnen und Seite laden |
| `screenshot` | Screenshot der aktuellen Seite erstellen |
| `extract` | Lesbaren Textinhalt extrahieren |
| `click <selector>` | Element auf der Seite anklicken |

## Bewusst NICHT unterstützt

- **Kein `fill`** — Keine Formulare ausfüllen
- **Kein `js`** — Kein JavaScript ausführen
- **Kein `login`** — Keine Authentifizierungsabläufe

## Sicherheitsgrenzen

- **Ausgabeverzeichnis**: Alle Browser-Artefakte werden in `<WORKSPACE>/artifacts/browser/` gespeichert
- **Fehlerbehandlung**: Fehler geben sauberes JSON zurück: `{"ok": false, "error": "..."}` mit Exit-Code ungleich 0, keine Tracebacks
- **Keine Secrets**: Dieser Skill öffnet, ändert oder gibt keine `.env`-Dateien, API-Keys oder Credentials aus
- **Keine Runtime-Dateien**: `cron/jobs.json` wird nicht gelesen, geändert oder committet
- **Read-only**: Nur `navigate`, `screenshot`, `extract`, `click` sind erlaubt

## Erzeugte Dateien

- Screenshots: `<WORKSPACE>/artifacts/browser/screenshot_*.png`
- Extrahierter Text: `<WORKSPACE>/artifacts/browser/extract_*.md`
- Seitenzustand: `<WORKSPACE>/artifacts/browser/state.json`

## Abhängigkeiten

- Browser-Skill-Script: `scripts/browser.py`
- Playwright oder ähnlicher Browser-Treiber (muss separat installiert sein)
