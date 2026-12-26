---
name: kalite-esigi
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\kalite-esigi\\SKILL.md"
---

# Kalite Eşiği (Emre standardı)

Emre'nin en çok umursadığı şey kalite. Bu yetenek "iyi olsun" demiyor — **sayı** veriyor. Sayı tutmuyorsa teslimat reddedilir.

## Altın kural

> Metin + düzgün renk = **reddedilir**. Konuyla ilgili görsel, tasarım, hareket ve içerik zenginliği olmadan hiçbir teslimat kabul edilmez.

"Basit kaçmak", teslim etmekten daha büyük hatadır. Eksik teslim et, süslü ama boş teslim etme.

## SİTE / LANDING PAGE — asgari çıta

| Ölçüt | Asgari | Nasıl doğrulanır |
|---|---|---|
| Bölüm sayısı | ≥ 6, her biri görsel olarak farklı | HTML'de `<section>` say |
| Üretilmiş görsel | ≥ 3 (hero + 2 destek) | `gorsel-uretim` çıktısı, dosya var |
| Sürekli animasyon | ≥ 2 (hover değil) | `@keyframes` say |
| Scroll-reveal | blokların ≥ %80'i | `IntersectionObserver` var mı |
| Tipografi | özel ölçek, ≥ 2 aile veya değişken font | varsayılan `h1..h6` yasak |
| Renk | token'lı sistem + ≥ 1 gradyan/mesh/doku | düz `background: color` tek başına yetmez |
| Etkileşim | ≥ 1 (parallax, imleç, sayaç, sekme, marquee) | |
| Ardışık sadece-metin blok | en fazla 1 | 2 tane varsa reddedilir |
| Hero metin alanı | ≤ %55 viewport | görsele yer kalsın |
| Kırılım noktası | ≥ 3 (mobil/tablet/masaüstü) | |
| Lorem / placeholder | 0 | |

**Reddetme tetikleyicileri** (biri varsa teslim etme):
- Sayfanın çoğu paragraf
- Tarayıcı varsayılan fontları
- Görsel yok veya sadece emoji/ikon
- Hareket yok
- Palet değiştirilmiş hazır şablon hissi
- Konuyla bağlantısız stok görsel

## GÖRSEL — asgari çıta

- Konuyla **doğrudan** ilgili. Genel "teknoloji" görseli değil, o işin görseli.
- Kompozisyon kararı yazılı: özne nerede, boşluk nerede, ışık yönü.
- Tek varyantla teslim yok: **≥ 3
