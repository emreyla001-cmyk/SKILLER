---
name: iddia-dogrula
description: Herhangi bir iddiayı bağımsız kaynaklarla kontrol eder ve DOGRULANDI / ÇELİŞKİ / DOĞRULANAMADI / KAPSAM DIŞI sonucundan birini kanıtıyla verir. Kullanıcı "bu doğru mu", "iddia doğru mu", "şu bilgi doğru mu", "kanun numarası şu mu", "bunu doğrula", "bu bilgiyi kontrol et" derse ya da bir cevabı vermeden önce emin olmak istediğinde kullan.
---

# İddia Doğrulama

Bir iddiyı **bağımsız kaynaklarla** kontrol eder ve **üç ayrı sonuçtan birini**
kanıtıyla döndürür.

## Ne yapar, ne yapmaz

| | |
|---|---|
| **Yapar** | Kanun numarası → kanun adı doğrulaması · mevzuat maddesi araması · video transkripti kontrolü · kaynak çelişkisi tespiti |
| **Yapmaz** | Neden-sonuç iddiaları · tahmin · güncel fiyat · kaynağı olmayan her şey |

**En önemli kural:** `DOĞRULANAMADI` ile `ÇELİŞKİ` farklıdır.
- `ÇELİŞKİ` → iddia var, kaynak çürüttü
- `DOĞRULANAMADI` → **bulamadım**. Bu "yanlış" demek değil.

## Kullanım

```powershell
python "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN" "<iddia>"
```

Seçenekler:

| | |
|---|---|
| `--json` | makine-okunur çıktı |
| `--video <ID veya URL>` | transkripti de kontrol et |
| `--kg "a\|b"` | MemPalace KG sonucunu besle (ajan tarafından) |
| `--web "a\|b"` | web sonucunu besle (ajan tarafından) |

## Dört sonucu

| Sonuç | Anlamı |
|---|---|
| `DOGRULANDI` | Kaynak iddiayı destekliyor, çelişki yok |
| `CELISKI` | İddia bir şey diyor, tablo/başka kaynak başka şey diyor |
| `DOGRULANAMADI` | Sorgulandı, bulunamadı — **uydurma** |
| `KAPSAM DISI` | Belgelenebilir değil (hava, tahmin, değer yargısı) |

## Kaynaklar

| Kaynak | Nasıl |
|---|---|
| Yerel mevzuat | **otonom** — 5.860 madde, `_index.json` numara→ad tablosu |
| Video transkript | **otonom** — `youtube-transcript.ai`, ücretsiz |
| MemPalace KG | **ajan tarafından** `--kg` ile beslenir |
| Web | **ajan tarafından** `--web` ile beslenir |

## Örnek çıktı

```
İDDİA: Türk Borçlar Kanunu 5237 sayılıdır
KARAR : CELISKI
  [MEVZUAT·numara] 5237 → TÜRK CEZA KANUNU1
  [ÇELİŞKİ] iddia ['borclar'] diyor, ama 5237 = TÜRK CEZA KANUNU1
```

## Test

```powershell
python "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN"
```

**27 senaryo, bağımsız gerçek tabloyla.** Beklenen cevaplar
`_index.json`'dan **okunmaz** — `mevzuat.gov.tr`'den elle yazılmıştır.
Böylece indeks bozulursa test **kırmızı** olur.

**Kırma testiyle doğrulandı (4 Ekim 2026):**

| Bozma | Yakalandı |
|---|---|
| 5237'nin adı değiştirildi | ✔ 2 senaryo düştü |
| 213 indeksten silindi | ✔ 2 senaryo düştü |
| Geri alındı | ✔ 27/27 |

## Bilinen sınırlar

| Sınır | Sonuç |
|---|---|
| Korpusta olmayan kanun (6567, 1955, 5807) | `DOĞRULANAMADI` — kasıtlı |
| Aynı kanunun iki adı (5846: "Fikrî Haklar" / "FİKİR VE SANAT ESERLERİ") | `AD_ESANLAMASI` ile çözüldü |
| 743 mülga (dosyası iptal hükümleri) | kanıt sayılmıyor |
| Metin argümanı `python -c` üzerinden | **çalışmaz** — dosya yolu kullan |

## Bu araç neden ayrı dosyada test ediliyor

4 Ekim 2026'da kanun dosyalarını "ad = içerik" diye kontrol ettim. Test dosya
adını, dosya kendi başlığını okuyordu — **döngüsel**. "13/13 uyumlu" dedim,
3 kanunun adı yanlıştı. Burada beklenenler **elle yazılı**, dışarıdan gelir.