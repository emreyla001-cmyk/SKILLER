---
name: nezha-pwa-mobile-builder
description: >-
  Android PWA üretimi: WebRTC kamera/OCR simülasyonu, Web Speech TTS, manifest.json ve
  service-worker çevrimdışı önbellek. Mobil PWA kurarken kullan.
---

# Nezha PWA Mobile Application & OTA Update Builder

This skill provides step-by-step instructions, templates, and patterns for building Android-installable Progressive Web Applications (PWAs) with standalone manifests, offline service workers, high-resolution PNG icons, and live Over-The-Air (OTA) update capabilities.

## Architecture Blueprint

```
App Folder/
├── index.html           # Main PWA application with WebRTC, TTS, & UI tabs
├── manifest.json        # Android Web App Manifest for Home Screen Installation
├── service-worker.js    # Offline Cache & Live Network Proxy
├── version.json         # Live OTA Version Control file (JSON)
├── icon_192.png         # 192x192 Android Home Screen Icon
├── icon_512.png         # 512x512 Android Splash & Launcher Icon
└── GUNCELLEME_YAYINLA.bat # 1-Click Wireless OTA Publisher Script
```

## Step 1: Generate High-Resolution Android App Icons

Use Python PIL/Pillow to render crisp 512x512 and 192x192 PNG icons with rounded corners and gradient glyphs:

```python
import os
from PIL import Image, ImageDraw

def create_pwa_icon(size, output_path):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    margin = int(size * 0.05)
    radius = int(size * 0.22)
    
    # Gradient/Solid Background
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=radius, fill=(14, 116, 244, 255),
        outline=(56, 189, 248, 255), width=int(size * 0.02)
    )
    
    # Center Glyph
    cx, cy = size // 2, size // 2
    r = int(size * 0.22)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(15, 23, 42, 255), outline=(255, 255, 255, 255), width=int(size * 0.03))
    
    img.save(output_path)
```

## Step 2: Web App Manifest (`manifest.json`)

```json
{
  "name": "Anlık Çeviri",
  "short_name": "Anlık Çeviri",
  "description": "Canlı Kamera & Ekran Türkçe Çeviri",
  "start_url": "./index.html",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#090d16",
  "theme_color": "#0e74f4",
  "icons": [
    { "src": "./icon_192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable" },
    { "src": "./icon_512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }
  ]
}
```

## Step 3: Over-The-Air (OTA) Live Update Protocol

1. **`version.json`**: Store current version metadata.
```json
{
  "version": "1.0.0",
  "build_date": "2026-10-08",
  "update_note": "Initial Release"
}
```

2. **`service-worker.js`**: Always fetch `version.json` directly from the network without caching:
```javascript
self.addEventListener('fetch', (event) => {
  if (event.request.url.includes('version.json')) {
    event.respondWith(fetch(event.request));
    return;
  }
  event.respondWith(
    caches.match(event.request).then((cached) => cached || fetch(event.request))
  );
});
```

3. **In-App Update Detection**:
```javascript
async function checkOtaUpdates() {
  const res = await fetch('./version.json?t=' + Date.now());
  const data = await res.json();
  if (data.version !== CURRENT_VERSION) {
    showOtaBanner("Yeni Güncelleme Mevcut! (v" + data.version + ")");
  }
}
```

## Step 4: Local HTTP Server & BlueStacks Testing

Start a local HTTP server on port 8080 to test on BlueStacks or local WiFi:
```cmd
python -m http.server 8080
```
Open `http://<LOCAL_IP>:8080` in Chrome inside BlueStacks and tap "Add to Home Screen" to install.
