---
name: systematic-debugging
description: >-
  Kök neden analizi kuralları: hata katmanını ayırma, mutasyonsuz hipotez testi ve sözleşme
  sertleştirme. Bir şey çalışmadığında kanonik sıra için hata-ayiklama ile birlikte kullan.
---

# Systematic Debugging & Root-Cause Tracing Skill

## Overview
Never guess at a bug fix, return dummy fallback values, swallow exceptions silently, or delete failing tests. This skill adds root-cause isolation rules (failure-layer distinction, no-mutation hypothesis testing, contract-scoped boundary checks) on top of the canonical debugging sequence in `hata-ayiklama`.

---

## Tamamlayıcı kurallar (kanonik sıra `hata-ayiklama`'dadır)

Bu dosyada ayrı bir sıra tanımlanmaz; kanonik yöntem `hata-ayiklama`
skill'indedir. Aşağıdaki kurallar o yöntemi tamamlar, tekrarlamaz:

- **Katmanı ayırt et:** istemci girdisi, API parametre uyuşmazlığı, sunucu iş
  mantığı ve veritabanı/depolama arızası farklı kök nedenlerdir; hangi katmanda
  olduğunu yaz.
- **Üretim koduna dokunmadan test et:** hipotezi hedefli betik/komutla doğrula.
- **Sınır değerleri** (`0`, negatif, `NaN`, `null`, `undefined`, `""`, geçersiz tip)
  yalnızca işlevin veri sözleşmesi için anlamlıysa test et; her işe körü körüne
  aynı listeyi uygulama.
- **Projenin kendi komutlarıyla doğrula:** test/build komutunu depodan keşfet
  (`package.json`, `Makefile`, README, CI). `npm run build` / `node test.js`
  gibi varsayılan komutları her projede var sayma.
- **Regresyon testini** deponun mevcut test düzenine ekle. `scripts/business_logic_audit.py`
  gibi bir dosya depoda yoksa varmış gibi kullanma — uygun yer yoksa önce plan sun.
