# BRIF.md — Yönetmen Brifi Şablonu

Her yeni animasyonun ilk mesajı. Köşeli parantezleri doldur; doldurmak
zor gelirse konuyu + hedef cümlesini yaz, brifi ajan doldursun, sen
düzelt. **Boş sayfaya yazmak zordur, hazır taslağı düzeltmek kolaydır.**

## 7 parça

1. **Rol:** Hangi gözle bakacak (motion tasarımcı / bilgi tasarımcısı /
   animasyon yönetmeni).
2. **Tek cümlelik hedef:** İzleyici videodan çıkınca neyi hatırlayacak?
3. **Format:** süre, çözünürlük, fps, ses (yok / sentez / dosya).
4. **Sahne listesi:** efekt listesi değil, fikir sırası + süreler.
5. **Sanat yönü:** STIL.md referansı + bu işe özel notlar.
6. **Hareket dili:** hareketin anlamı (izleyici fark etmez, hisseder).
7. **Yasaklar:** KURALLAR.md + bu işe özel.

## Şablon

```text
Rolün: [rol].

HEDEF: İzleyici videodan çıktığında şunu hatırlamalı: [tek cümle].
FORMAT: [süre] sn, [1920x1080 / 1080x1920], [30/60] fps, ses: [yok/sentez/dosya].

SAHNELER:
0–[x] sn: [kanca]
[x]–[y] sn: [sorun / soru]
[y]–[z] sn: [dönüşüm / açıklama]
[z]–son: [sonuç ve kapanış]

SANAT YÖNÜ: STIL.md + [bu işe özel].
HAREKET DİLİ: sağa = ilerleme, büyüme = önem, dönme = durum değişikliği;
[bu işe özel kural].
YASAKLAR: KURALLAR.md'deki her şey + [bu işe özel].

Önce kod yazma. Sahne listesini, her sahnenin süresini ve geçişlerin
hangi nesne üzerinden olacağını göster. Onayımdan sonra kodla.
```

## İki altın kural

- **Kodu hemen isteme.** Önce sahne listesi onaylanır; kod sonra gelir.
- **Düzeltmeyi kare ile ver:** "logoyu 12 kare geciktir", "son kareyi
  30 kare uzat", "2. sahnedeki zıplamayı 8 kare kısalt".
  60 fps'te 60 kare = 1 saniye; 30 fps'te 30 kare = 1 saniye.

## Keşif vs üretim

- **Keşif modu** (tarz ararken): kısa yaz, sürprize açık bırak.
- **Üretim modu** (tarz oturunca): uzun yaz, sürprizi kapat.
Kısa prompt sürpriz üretir, uzun prompt kontrol üretir; ikisi birden olmaz.
