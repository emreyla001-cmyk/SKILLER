---
name: gorsel-prompt-muhendisligi
description: >-
  Yüksek kaliteli AI görseli üretmek için istem (prompt) mühendisliği: sahne ayrıştırma, ışık/lens/
  kadraj/palet/doku/stil çapası, negatifler, dikey metin güvenliği, varyant üretip ölçme, düzenleme
  ile yineleme ve lisans/provenans kaydı. Video sahnesi için görsel üretirken, kapak/afiş/poster
  tasarlarken veya "neden görsellerim düz görünüyor" sorusunu çözerken kullan.
kaynak: >-
  Otopilot Projesi (uretim/*/Visuals prompt kalıpları + gorsel-uret.js provenans akışı, 2026-11-10)
  ve sağlayıcı davranışlarına dair yerel ölçümler.
dogrulama: >-
  Kalıplar bu depoda üretilmiş 21 görselin istem kaydından çıkarıldı; hak/provenans kuralı
  kalite kapısının 'haklar' denetimiyle çapraz doğrulandı.
---

# Görsel Prompt Mühendisliği

## 0. Tek cümlelik istem = ortalama görsel

İyi görsel üreten yaklaşımın farkı sihirli kelime değil, **yapı**: her istek bir *sahne
spesifikasyonu* gibi yazılır. Kötü: "procrastination hakkında görsel". İyi: aşağıdaki 8 blok.

## 1. İstem şablonu (8 blok)

```
[1 KONU]      tek bir özne, kim/ne (yaş, kıyafet, jest)
[2 EYLEM]     tam olarak ne yapıyor (bakıyor / yazıyor / yürüyor)
[3 ORTAM]     yer + zaman + hava (loş oda, gece, sabah ışığı)
[4 IŞIK]      yön + kalite + kaynak (yandan pencere ışığı, sert kenar, rim light)
[5 LENS/KADRAJ] odak uzunluğu + ölçek + açı (50 mm, bel plan, hafif alttan)
[6 PALET/DOKU] renk sıcaklığı + malzeme (soğuk gölge, sıcak vurgu, hafif grain)
[7 STİL ÇAPASI] kesin tür (cinematic photo | scientific illustration | flat vector)
[8 NEGATİF]   istemediğin şey (metin/yazı, filigran, fazla parmak, kalabalık arka plan)
```

Bu depoda **çalıştığı ölçülmüş** iki kalıp:

- Fotoğraf: `cinematic photo of <özne> <eylem>, <durum>, moody lighting, shallow depth of field`
- İllüstrasyon: `<konu>, dark studio background, dramatic rim light, detailed scientific illustration`

## 1.5 Derinleştirme: 6 katmanlı sahne mimarisi

8 blok "neyi yazacağını" söyler; **her bloğun içine hangi teknik kararın gireceğini** ayrı belge
verir: `references/sahne-kurgu-6-katman.md` (çekim ölçeği, açı, lens/DoF, hareketin
başlangıç→eylem→bitiş yazımı, ışık fiziği ve Kelvin kontrastı, malzeme fiziği, üç katmanlı
derinlik, süreklilik çapası). Doldurulabilir kopya: `sablonlar/sahne-brief.md`.

Sıra: önce 8 blokla iskeleti kur, sonra 6 katmanla kararları derinleştir. Katman eklemek istemi
uzatır; **her katman bir karar** getiriyorsa yaz, süs cümlesi yazma.

## 2. Görselde YAZI istemeyin

Yazı görselin içine gömülürse okunaksız/yanlış çıkar ve düzeltilemez. Metin **ayrı katmandır**
(bkz. `video-motion-engineering`): görsel yalnız zemin/atmosfer üretir; yazıyı render motoru basar.

## 3. Dikey (9:16) güvenliği

- İstemde **"lower third karanlık/boş"** isteyin: metin oraya gelecek.
- Önemli öğe merkezde olsun; üst 288 px ve alt 672 px'te kritik detay olmasın.
- Kare içinde tek odak: iki özne = telefonda okunmayan görsel.

## 4. Yineleme protokolü (ilk çıktıyı kabul etme)

1. Aynı istemden **3-4 varyant** üret (tohum/seed değiştirerek).
2. Her varyantı şu 4 ölçütle puanla: konu uyumu · metin alanının boşluğu · dikey kırpma güvenliği · istemdeki negatiflerin yokluğu.
3. Kazananı **düzenleme** ile iyileştir (yeniden üretmek yerine: "aynı sahne, ışığı yumuşat").
4. Sadece 1 öğeyi değiştir; iki değişkeni birlikte değiştirirsen hangisinin işe yaradığını bilemezsin.

## 5. Tutarlılık (aynı karakter/aynı dünya)

- Aynı işin görselleri için **stil çapasını birebir tekrarla** (aynı palet/ışık cümlesi).
- Karakter tutarlılığı için referans görsel + aynı tanım cümlesi; her karede kimliği yeniden tarif etme.
- Sahne değişince yalnız **ortam ve eylem** değişir; ışık/palet sabit kalır = aynı film hissi.

## 6. Kalite/ölçüm

- Üretim sonrası **teknik kontrol**: boyut, keskinlik, dikey kırpma sonrası öznenin kafası kesik mi?
- Mümkünse kareyi **gözle** doğrula (çıkar, bak); "prompt güzeldi" kanıt değildir.
- Üretilen dosyayı manifeste yaz: istem, sağlayıcı, model, tohum/tarih. Sonradan "bu görsel neydi"
  sorusu ancak böyle cevaplanır.

## 7. Haklar / provenans (sert kural)

| Üretim yolu | Kanıt |
|---|---|
| Yerel model (SD/ComfyUI) | model adı + **ağırlık SHA-256** → ticari kullanım kanıtlanabilir |
| API sağlayıcı | ağırlık dosyası **yok** → sağlayıcı **kullanım şartları** (URL + madde + tarih) kaydı |
| Lisanslı stok | lisans kodu (CC0/PD/BY) + atıf metni |

- API ile üretilen görselde "ağırlık hash'i var" demek **yanlış**; kapı bunu ister ama
  karşılanamaz → o iş **taslak** kalır ya da yerel modele geçilir.
- **CC BY-SA** görsel videoda türev eser tartışması doğurur; ya atıf+aynı lisans, ya değiştir.
- Stok görselde **konu uyumunu ölç**: "person sitting alone by window" araması 19. yy el yazması
  getirebilir (ölçüldü). Uyumsuz stok, AI görselden daha kötüdür.

## 8. Tetikler

- "Sahne için görsel üret", "kapak/afiş/poster", "Etsy baskı tasarımı"
- "Görsellerim düz/ucuz görünüyor" (→ §1 yapısı + §3 kompozisyon + §4 yineleme)
- "Bu görseli ticari kullanabilir miyim?" (→ §7)
