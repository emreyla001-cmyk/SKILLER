---
name: youtube-scraper
description: "YouTube videosunu transcript çıkar, analiz et"
version: 1.0.0
author: Hermes Agent
tags: [youtube, video, transcript, analysis]
---

# YouTube Scraper

YouTube videosunun transkriptini çıkar ve analiz et.

## Kullanım

```
hermes -z "youtube-scraper kullan: https://youtube.com/watch?v=VIDEO_ID"
```

Veya direkt Python:
```python
from hermes_tools import terminal
terminal("python3 scripts/youtube_scraper.py VIDEO_URL")
```

## Çıktı

- Video transkripti
- Anahtar konular
- Sonuç özetleri
- Rekabet analizi

## Örnek

```
https://www.youtube.com/watch?v=43nBFfeYoU8
→ "Hermes Agent'ın En Güçlü 10 Skill'i" videosunun transkripti
```

## Script

scripts/scrape.py - transkript çıkaran script