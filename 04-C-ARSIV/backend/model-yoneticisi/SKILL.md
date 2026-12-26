---
name: model-yoneticisi
description: 9router ve FCC proxy üzerinden oturum içinden model geçişlerini yönetme altyapısı
metadata:
  type: reference
---

**Why:** Görevin türüne göre (hızlı kod, derin analiz, görsel prompt) uygun modeli seçmek ve FCC proxy (`127.0.0.1:8082`) üzerinden dinamik model yönetimi sağlamak.
**How to apply:**
1. `http://127.0.0.1:8082/v1/models` endpoint'inden aktif modelleri sorgula.
2. `.fcc/.env` veya proxy ayarları üzerinden model tercihini yapılandır.
