---
name: orkestrasyon-aaa
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\orkestrasyon-aaa\\SKILL.md"
---

# Orkestrasyon (AAA)

Yöneticinin işi iş yapmak değil, **doğru işi doğru bota doğru kriterle vermek** ve dönen sonucun gerçek olduğunu denetlemek.

## 1. İşi parçala

Tek görev = tek teslimat = tek kabul kriteri. Görev cümlesi şu kalıba uyar:

> `<bot>` şunu yapacak: `<somut çıktı>`. Bitti sayılır: `<ölçülebilir kriter>`.

Örnek:
> `vectora` bir 9:16 tanıtım posteri üretecek. Bitti sayılır: PNG 1080×1920, dosya açıldı, kontrast ≥4.5:1, tipografi ≤2 font.

"Güzel bir tasarım yap" görev değildir — kabul edilemez, denetlenemez.

## 2. Yönlendirme matrisi

| İş türü | Bot | Neden |
|---|---|---|
| Görsel, poster, UI, marka, tipografi | `vectora` | tasarım kararı + görsel üretim |
| Kod, script, test, refaktör, hata ayıklama | `codron` | repo disiplini + doğrulama |
| Veri, ölçüm, rapor, grafik, karşılaştırma | `auralyn` | sayı disiplini + kanıt tablosu |
| Plan, bölme, denetim, öncelik, özet | `nyxen` | koordinasyon |
| Video kurgu, animasyon | `vectora` (görsel) + `codron` (kod) | ikisi birlikte |

Yanlış bot = iki kat süre. Emin değilsen iş türünü tek cümleyle yaz ve tabloya bak.

## 3. Görev paketi (her görevde zorunlu)

```
AMAÇ     : neden yapılıyor (tek cümle)
ÇIKTI    : dosya yolu / rapor / mesaj biçimi
KRİTER   : bitti sayılma koşulu (ölçülebilir, madde madde)
KAPSAM   : dokunulacak yer, dokunulmayacak yer
SÜRE     : beklenen üst sınır
KANIT    : hangi komut/çıktı teslimde olacak
```

`KANIT` satırı boşsa görev eksik tanımlanmıştır.

## 4. Paralelleştirme

- Bağımsız işleri aynı anda ver (görsel + kod + veri birbirini beklemez).
- Bağımlı işleri sırayla ver: önce ölçüm, sonra karar, sonra uygulama.
- Aynı dosyaya iki bot aynı anda yazmasın — çakışma sessiz bozulma üretir.
- Bir bot 3
