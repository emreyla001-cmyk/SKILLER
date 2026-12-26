---
name: tasarim-sistemi-aaa
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\tasarim-sistemi-aaa\\SKILL.md"
---

# Tasarım Sistemi (AAA standardı)

"Güzel olmuş" bir ölçüt değil. Tasarım **kararlarla** teslim edilir: her renk, her boşluk, her punto bir kurala bağlıdır. Kural yoksa tasarım değil, dekordur.

## 1. Önce brief'i netleştir (30 saniye)

Yazmadan önce şu dördünü belirle. Eksikse varsayım yap ve **varsayımı yaz**:

| Soru | Örnek cevap |
|---|---|
| Nerede görünecek? | Telegram'da 9:16 story, 1080×1920 |
| Kim görecek? | 25-40 yaş teknik ekip |
| Tek mesaj ne? | "Yerel modeller ücretsiz çalışır" |
| Hareket nereye? | Başlık üstte, CTA altta |

## 2. Token'lar (her işte aynı)

Spacing ölçeği — 4'ün katları, başka sayı yok:
`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`

Tipografi ölçeği (oran 1.25):
`12 · 15 · 19 · 24 · 30 · 37 · 47 · 59`

Kural: bir ekranda **en fazla 3 punto boyu** ve **en fazla 2 font ailesi**. Fazlası amatörlük göstergesi.

Renk:
- 1 baskın (%60 alan), 1 ikincil (%30), 1 vurgu (%10). Vurgu rengi sadece tek bir şeye.
- Metin/zemin kontrastı **en az 4.5:1** (gövde), 3:1 (büyük başlık). Ölçmeden "okunur" deme.
- Nötr gri skalası: 5 ton yeter (metin, ikincil metin, kenarlık, yüzey, zemin).

## 3. Kompozisyon

- **Izgara:** 12 kolon, 24 px kenar boşluğu (mobil), 48-64 px (masaüstü). Her öğe ızgaraya oturur.
- **Hizalama:** sol hizalı metin varsayılan. Ortalanmış metin sadece tek satır ve kısa (≤5 kelime).
- **Boşluk:** kenar boşluğu, öğe arası boşluktan büyük olmalı. Sıkışmış tasarım en yaygın hata.
- **Hiyerarşi:** ekranı bulanıklaştırdığında ilk okunan şey başlık olmalı. Değilse ölçek yanlış.
- **Tek odak:** bir ekranda tek baskın öğe. İki eşit güçlü öğe = odak yok.

## 4. Teslim formatları

| İş | Format | Not |
|---|---|---|
| Poster / story | PNG 1080×1920 | yerel SDXL + ü
