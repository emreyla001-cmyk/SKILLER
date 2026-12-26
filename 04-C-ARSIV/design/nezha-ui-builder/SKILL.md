---
name: nezha-ui-builder
description: >-
  WebView2 HTML/CSS/JS arayüz bileşeni üretimi ve görselleştirme (CALISTIR_HTML.bat). Nezha için
  koyu tema kontrol paneli tasarlarken kullan.
---

# Nezha WebView2 UI Builder & Visualizer

Use this skill when modifying or extending Nezha's frontend user interface launched by `CALISTIR_HTML.bat` (`ui_html.py` + `main.py`).

## Core Architecture
- **Frontend Host**: Python `pywebview` / Windows WebView2 rendering HTML5/CSS3/JS.
- **IPC Bridge**: `window.pywebview.api` exposing Python backend methods directly to JavaScript.
- **Theme**: Dark glassmorphic design system (`#0f172a`, `#1e293b`, cyan/indigo accents).

## Layout & Components
1. **Waveform Visualizer**: HTML5 `<canvas>` element driven by Web Audio API or simulated voice amplitude frames.
2. **Chat Container**: Scrollable log supporting Markdown rendering and status badges (`ONLINE`, `LISTENING`, `THINKING`, `SPEAKING`).
3. **Control Dock**: Microphones toggle button, model switcher dropdown, and clear history triggers.

## IPC Integration Pattern
```javascript
// JavaScript invocation of Nezha backend API
async function sendMessageToNezha(promptText) {
    if (window.pywebview && window.pywebview.api) {
        const response = await window.pywebview.api.send_message(promptText);
        appendChatMessage('nezha', response);
    }
}
```
