---
name: dream-review
description: "Gece yenik bak: son 24 saatte tekrarlanan işleri bul, skill taslağı oluştur"
version: 1.0.0
author: Emre via Hermes
tags: [cron, review, automation, memory]
---

# Dream Review — Gece Yenik Bak

Her gece 03:00'da çalışan review scripti:

## İş Akışı

1. Son 24 saatteki konuşmaları/taraf hatalarını tara
2. 3+ kez elle yapılan işleri bul
3. Mükerrer kayıtları tespit et
4. MEMORY.md/USER.md/Obsidian'i güncelle
5. En fazla 4 somut öneri çıkar
6. Tekrar eden iş varsa skill taslağı oluştur
7. Sabah 5 satırlık rapor ver

## Komut

```bash
hermes -z "dream-review: son 24 saati incele"
```

Veya cron ile:
```bash
hermes cron create "0 3 * * *" "dream-review run" --name dream-review
```

## Çıktı

- `C:\Users\EMRE\.hermes\cache\dream\DREAM-YYYY-MM-DD.txt` - Tam rapor
- Gerekirse `C:\Users\EMRE\.hermes\skills\new-skill-name\SKILL.md` - Yeni skill

## Konfigürasyon

`scripts/config.json`:
```json
{
  "hours_back": 24,
  "max_recommendations": 4,
  "memory_files": ["MEMORY.md", "USER.md"],
  "obsidian_path": "C:/Users/EMRE/AI/beyin"
}
```

## Örnek Rapor

```
📅 19 Kasım 2026 - Dream Review

⚠️ 3 kez "youtube scrap et" istendi
💡 Öneri: youtube-scraper skill'ini otomatik çalıştır

🔁 5 kez "test komutunu çalıştır" raporu eksik
💡 Öneri: workflow.py içinde test sonuçlarını otomatik ekle

📝 2 kez aynı hata (DeepAI session-id eksik)
💡 Öneri: deepai-mcp helper scripti oluştur

📊 Kullanım: 42 aktif, 7 uyumsuz, 2 mükerrer
```