---
name: gorsel-uretim
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\gorsel-uretim\\SKILL.md"
---

# Görsel Üretim (yerel SDXL)

Bu makinede çalışan, doğrulanmış yerel görsel üretimi. Bulut API'si yok, limit yok, 1024×1024 ≈ **25-30 saniye**.

## Komut

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\EMRE\AI\sdcpp\gorsel-uret.ps1 `
  -Prompt "english prompt here" -Preset poster -Size 9:16
```

Çıktı tek satır JSON: `{"ok":true,"path":"...png","seconds":23.2,"seed":777,"size":"704x1216",...}`

Parametreler:
- `-Prompt` : **İngilizce yaz.** SDXL Türkçe promptta belirgin şekilde zayıf. Türkçe istenen konuyu önce İngilizceye çevir, sonra üret.
- `-Preset` : `photo` `poster` `thumbnail` `portrait` `product` `icon` `concept` `none`
- `-Size`   : `1024x1024` `16:9` `9:16` `4:3` `3:4` veya `WxH` (64'ün katına yuvarlanır)
- `-Negative` : ek negatif (preset negatifiyle birleşir)
- `-Seed`   : 0 = rastgele. Beğenilen görselin seed'ini sakla, varyantta aynı seed'i kullan.
- `-Steps`  : 0 = preset varsayılanı (22-28). **20'nin altına inme.**
- `-Out`    : tam dosya yolu (yoksa `out\uretim\` altına zaman damgalı yazar)

## Preset seçimi

| İhtiyaç | Preset | Not |
|---|---|---|
| Kapak/thumbnail, sağda özne solda boşluk | `thumbnail` | 16:9 kullan |
| Afiş, düz vektör görünüm | `poster` | 9:16 veya 3:4 |
| Gerçekçi sahne/nesne | `photo` | negatif listesi güçlü |
| Kişi portresi | `portrait` | cfg 5.5, yumuşak ışık |
| Ürün sunumu | `product` | temiz zemin |
| Uygulama ikonu | `icon` | 1024x1024, ortalanmış |
| Kavramsal illüstrasyon | `concept` | matte painting |

## Prompt formülü

`[özne + eylem] , [sahne/ortam] , [ışık] , [lens/çerçeve] , [stil] , [kalite]`

Örnek:
```
a lone astronomer on a cliff, night sky with visible milky way, cool moonlight rim light,
wide 24mm, cinematic still, ultra detailed,
