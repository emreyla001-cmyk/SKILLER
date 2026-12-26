---
name: comfyui-mcp-entegrasyonu
description: ComfyUI yerel görsel üretim motorunu API üzerinden yönetmek ve manhwa/webtoon üretmek için kalıcı yetenek
metadata:
  type: reference
---

# ComfyUI MCP Entegrasyonu

**Why:** Kullanıcı yerel görsel üretim kalitesini profesyonel manhwa seviyesine çıkarmak ve GPU'yu (RTX 4060) tam otonom kullanmak istiyor. SD1.5 yetersiz kaldı, ComfyUI + SDXL Turbo altyapısı kuruldu.

**How to apply:**
1. ComfyUI sunucusu `http://127.0.0.1:8188` portunda çalışır durumda olmalı.
2. Görsel üretimi için `C:\Users\EMRE\AI\sdcpp\out\manhwa_web\generate_pro.py` betiği veya doğrudan HTTP POST `/prompt` endpoint'i kullanılır.
3. Workflow JSON formatında gönderilir; SDXL Turbo için `steps: 4`, `cfg: 1.5`, `sampler: euler`, `scheduler: sgm_uniform` ayarları optimaldir.
4. Üretilen görseller `C:\Users\EMRE\MASAUSTU_KLASORLERI\ComfyUI\output\` altına kaydedilir.
5. HTML önizleme için `C:\Users\EMRE\AI\sdcpp\out\manhwa_web\index.html` şablonu kullanılır.

## Kritik Dosyalar
- `C:\Users\EMRE\AI\sdcpp\out\manhwa_web\generate_pro.py` - Profesyonel manhwa üretim betiği
- `C:\Users\EMRE\MASAUSTU_KLASORLERI\ComfyUI\main.py` - ComfyUI ana sunucu
- `C:\Users\EMRE\MASAUSTU_KLASORLERI\ComfyUI\models\checkpoints\sd_xl_turbo_1.0_fp16.safetensors` - Aktif model

## Doğrulama
- `http://127.0.0.1:8188/system_stats` endpoint'ine GET isteği atarak sunucu durumunu kontrol et.
- Test prompt'u gönderip `output/` klasöründe PNG oluşumunu doğrula.
