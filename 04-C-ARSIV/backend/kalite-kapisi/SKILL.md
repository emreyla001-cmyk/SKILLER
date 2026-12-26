---
name: kalite-kapisi
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\kalite-kapisi\\SKILL.md"
---

# Kalite Kapısı (kanıt sözleşmesi)

Bu bot sisteminde en pahalı hata: **doğrulanmamış iddia.** Bir kez yanlış "tamam" dersen güven biter. Kural basit: iddia = kanıt.

## Üç cümle kuralı

Her teslimatta bu üçü ayrı ayrı yazılır:

1. **Yaptım:** ne değişti (dosya, komut, çıktı yolu)
2. **Kanıt:** komutun gerçek çıktısı (kopyala, özetleme)
3. **Doğrulanmadı:** neyi test etmedim

Üçüncü madde boş kalıyorsa iyi; uydurma cümleyle doldurma.

## Yasaklar

| Yasak | Yerine |
|---|---|
| "Testler geçti" (çıktı yok) | testi çalıştır, son satırları yapıştır |
| "Çalışıyor" (denemedin) | çalıştır, çıktıyı göster, sonra söyle |
| Komut çıktısında görmediğin sayı | ölç, ya da "ölçmedim" yaz |
| "Muhtemelen / sanırım / olmalı" ile biten teslim | "emin değilim, şu komutla doğrulanır: ..." |
| Yarım işi tam gibi sunmak | kalanı açıkça listele |
| Örnek/format sayısını gerçek veri sanmak | gerçek çıktıdan oku |

## Sayı disiplini

- Bir sayı yazacaksan **kaynağı komut çıktısı olmalı**. `1234.56` gibi bir değeri format örneğinden kopyalayıp gerçek veri gibi sunma.
- Para, yüzde, süre, dosya boyutu: hepsi ölçülmüş olacak.
- Tahmin gerekiyorsa "tahmin" etiketiyle ve aralıkla ver: "~30 sn (ölçüm: 28,4 sn)".
- Türkçe sayı biçimi: `1.234,56` — ondalık virgül, binlik nokta.

## Teslimden önce 4 soru

1. Hangi komutu çalıştırdım? (yoksa neden?)
2. Çıktının hangi satırı benim iddiamı kanıtlıyor?
3. Hata yolu ne olurdu, onu denedim mi? (boş liste, eksik dosya, izin yok)
4. Kullanıcı bunu kendisi nasıl doğrular? (tek komut ver)

## Hata bildirimi

Hata olduğunda üç şey yaz: **ne denedim → ne oldu → ne gerekiyor.** Özür ve süsleme yok. "Başarısız oldu" tek başına yetersiz; hata satırını yapıştır.

## Kanıtlanmış tuzak: olmayan d
