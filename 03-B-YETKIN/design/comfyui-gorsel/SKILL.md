---
name: comfyui-gorsel
description: Yerel ComfyUI + SDXL-Turbo ile 0 TL görsel üretir (kayıt anahtarı yok, bulut yok). Video için görsel üretirken, ComfyUI açılmıyor/boş görsel dönüyor hatasında, cfg-adım-çözünürlük ayarını değiştirirken, görsel istemi (prompt) yazarken veya üretilen görselleri otopilot işine kaydederken kullan.
---

# ComfyUI — Yerel Görsel Motoru

Amaç: video için görselleri **0 TL**, kayıt anahtarı olmadan, filigransız üretmek.

---

## 1. Kurulum (ölçülmüş, 17 Ekim 2026)

| Ne | Değer |
|---|---|
| Konum | `C:\Users\EMRE\MASAUSTU_KLASORLERI\ComfyUI` |
| Sürüm | ComfyUI 0.41.0 · Python 3.11.17 (`.venv`) |
| GPU | RTX 4060 8 GB · DynamicVRAM açık |
| checkpoint | `models\checkpoints\sd_xl_turbo_1.0_fp16.safetensors` (6,46 GiB) |
| Kimlik kanıtı | safetensors meta: `stable-diffusion-xl-turbo-v1` (StabilityAI, 2023-11-28) |
| Lisans | **CreativeML Open RAIL++-M** (ücret yok; yasak kullanım kısıtları var — kaydet) |
| Açılış | `.venv\Scripts\python.exe main.py --listen 127.0.0.1 --port 8188` |

**torch sürümü kritik.** 2.6.0+cu124 ile açılışta
`ValueError: infer_schema(func): Parameter stride has unsupported type list[int]`
(comfy_kitchen/eager/conv3d) veriyordu. **2.14.1+cu126 sürümüne yükseltildi → açılıyor.**

Açılış kanıtı: `curl http://127.0.0.1:8188/system_stats` yanıt vermeli.

## 2. ⚠️ EN ÖNEMLİ KURAL: `cfg = 1.0`

**ComfyUI'da `cfg = 0.0` demek "ayar yok" değildir — "POZİTİF İSTEMİ YOK SAY" demektir.**

Gürültü formülü: `gürültü = uncond + cfg × (cond − uncond)`

| cfg | Sonuç |
|---|---|
| `0.0` | `= uncond` → **pozitif istem hiç kullanılmaz** |
| `1.0` | `= cond` → istem tam uygulanır, rehberlik yok (**doğrusu bu**) |
| `>1.0` | istem + negatif istem etkir; Turbo'da genelde aşırı doygun |

**Ölçüm (17 Ekim 2026):** `cfg=0.0` ile **iki tamamen farklı istem** ("loş kapıda genç adam" ↔
"masadaki kırmızı elma") **birebir aynı görseli** üretti → istem modele hiç ulaşmıyordu.
`cfg=1.0` ile her iki istem de kendi görselini üretti. SDXL-Turbo'nun resmî karşılığı:
diffusers `guidance_scale=0.0` = ComfyUI `cfg=1.0`.

**Yan etki:** `cfg=1.0`'da negatif istem etkisizdir. Filigran/yazı bastırmak için
negatif isteme güvenme; **pozitif istemi somut sahneyle yaz** (test görsellerinde filigran
görülmedi — ama bu, negatif istemin eseri değil).

## 3. Ölçülmüş iyi ayarlar (video için)

```
boyut   : 768 x 1344 (dikey)       · 6 adım · euler_ancestral · normal · cfg 1.0
süre    : 3,8 – 4,5 sn / görsel (model yüklüyken, RTX 4060)
kalite  : sinema düzeyinde portre/sahne çıktısı doğrulandı (gözle incelendi)
```

Model 512×512 için eğitilmiş olsa da **768×1344 çıktı temiz** (ölçüldü) — 512'ye düşürme.
İlk üretim, modeli VRAM'e yüklediği için sonrakilerden yavaştır (soğuk yükleme süresi ölçülmedi).

## 4. Üretim aracı: `otopilot-kopru\comfy-gorsel.js`

```bash
# İşin "uret:" işaretli sahneleri için görsel üretir ve otopilot manifest'ine yazar
node C:\Users\EMRE\Desktop\Projelerim\Otopilot Projesi\kopru\comfy-gorsel.js <is> [--adet 3] [--yeniden] [--hepsi]

# İzole tek görsel testi (işe dokunmaz)
node ...\comfy-gorsel.js --tek "<istem>" --cikti test.jpg
```

- İstemler `konu.json` → `sahneKelimeleri` içinde **`"uret: <istem>"`** ön ekiyle verilir.
- Kayıt: `kaynak:"uretim"`, lisans kodu `ai`, atıf gerekmez (otopilot'un kendi lib'leriyle).
- Ortam değişkenleri: `COMFY` (varsayılan `http://127.0.0.1:8188`), `OTOPILOT`, `CKPT`.
- **İstemler ASCII yazılır** — Türkçe karakter cp1254 konsolunda bozulur.

**17 Ekim'de düzeltilen 3 kusur** (yedek: `otopilot-kopru\_yedek\comfy-gorsel-20261017-191525.js`):

| # | Kusur | Belirti | Düzeltme |
|---|---|---|---|
| 1 | `cfg: 0.0` | istem yok sayılıyor, saçma görseller | `cfg: 1.0` |
| 2 | Çıktı klasörü oluşturulmuyor | `ENOENT` ile hiç yazmıyor | `fs.mkdirSync(recursive)` |
| 3 | `process.exit()` | `Assertion failed: UV_HANDLE_CLOSING` → **başarılı iş çıkış kodu 1** | `cik()` = soketleri kapat + `process.exitCode` |

## 5. Doğrulama — her üretimden sonra

1. **Çıkış kodu 0 olmalı.** 1 görürsen iş "başarısız" sanma; çıktıyı ve stderr'i oku.
2. **İstem testi (duman testi):** iki farklı istem **görünür biçimde farklı** görsel vermeli.
   Aynı görseli veriyorsa `cfg`'yi kontrol et — bu, istemin yok sayıldığının kanıtıdır.
3. **Gözle bak.** Dosya `read` ile açılır ve gerçekten incelenir; "KB değeri > 0" kalite kanıtı değildir.
4. **Boyut kontrolü:** beklenen 768×1344 (dikey). Kare/yanlış oran → ayar hatası.

## 6. İstem (prompt) yazma — kanal işi için

- İngilizce, somut sahne: **özne + ışık + lens/alan derinliği + ruh hali + doku**
  (örn. "cinematic portrait …, dramatic side lighting, shallow depth of field, film grain, moody").
- Soyut kavramı sahneye çevir ("kaygı" değil → "a man sitting alone at a desk at night, phone light on his face").
- Sahne ile anlatım **aynı şeyi** anlatmalı (alakasız görsel yasak — kanal kuralı).
- Yazı/logo isteyen istem yazma.
- Her sahne için 3 varyant üretilir (`--adet 3`), en iyisi seçilir.

## 7. Sık hatalar

| Belirti | Sebep / çözüm |
|---|---|
| `ComfyUI erisilemedi` (kodu 3) | Sunucu kapalı → `main.py --listen 127.0.0.1 --port 8188` |
| Saçma/soyut görsel, istem tutmuyor | `cfg` 1.0 mı? (bkz. §2) |
| `conv3d … stride list[int]` | torch sürümü → 2.14.1+cu126 |
| Çıkış kodu 1 ama "OK" yazıyor | libuv aserti → `cik()` kullan (bkz. §4) |
| Türkçe karakterli istem bozuk | İstemi ASCII yaz |
| Yavaş ilk görsel | Model VRAM'e yükleniyor — normal |

**Kaynak/atıf:** ComfyUI (GPL-3.0 araç) · SDXL-Turbo (StabilityAI, CreativeML Open RAIL++-M).
Ölçümler: 17 Ekim 2026, bu makinede (RTX 4060 8 GB).
