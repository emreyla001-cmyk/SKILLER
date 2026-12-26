---
name: ses-miksaj
description: Video sesinin son karışımını yönetir — müzik seviyesi, konuşma altına indirme (ducking), loudness hedefi (LUFS), tepe sınırı, SFX kuralları ve teslim öncesi ölçüm. Videoya müzik/ses efekti eklerken, "müzik konuşmayı bastırıyor" dendiğinde, ses seviyesini ayarlarken veya yayın öncesi ses teslim kontrolü yaparken kullan.
---

# Ses Miksajı — Son Karışım ve Teslim

Amaç: konuşma **net**, müzik **hissedilir ama bastırmaz**, dosya platform standardında.

---

## 1. ÖNCE BUNU BİL: otopilot karışımı ZATEN yapıyor

Paralel bir miksaj yolu açma. Videoyu otopilot üretiyorsa karışım `lib/render-muzik.js`'te
kuruludur — manivelalar `konu.json` ve paneldedir:

| Manivela | Ne yapar | Kaynak |
|---|---|---|
| `muzikSeviyesi` | müzik seviyesi; **0,40 varsayılan referans**, 0,20 → 6 dB daha kısık | `render-muzik.js#L138` |
| `muzikDucking` | konuşurken müziği indirir (varsayılan açık) | `#L151` |
| `muzikDosyasi` | kendi telifsiz müziğin; boşsa **sentetik döngü** üretilir | `#L120-L123` |
| `muzikRuhu` | sentetik döngünün ruh hali | `RUHLAR` |

Ölçülmüş davranış:

- Döngü önce **−18 LUFS**'a sabit kazançla getirilir (döngü içinde seviye oynamasın) — `#L37`, `#L93`.
- Konuşma varken müzik **~12 dB altına** iner: taban 3 dB alt + ducking ~9 dB daha — `#L137-L138`.
- **Intro/outro'da (konuşma yokken) müzik +3,5 dB yükselir**, geçişler 2 sn rampa — `#L141`.
- Ducking filtresi birebir: `sidechaincompress=threshold=0.06:ratio=4:attack=30:release=500:makeup=1` — `#L151`.
- Final karışım: **`loudnorm I=-16 TP=-1.5 LRA=11` iki geçişli** (önce ölçer, sonra `linear` uygular) + 48 kHz — `#L162`, `#L177-L182`.

Yani "müzik konuşmayı bastırıyor" sorununda **önce `muzikSeviyesi`'ni düşür** — yeni filtre yazma.

## 2. Otopilot dışında karışım gerekiyorsa (ölçülmüş reçete)

```bash
ffmpeg -y -i muzik.mp3 -i ses.mp3 -filter_complex \
"[0:a][1:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=400[duck];\
[duck]asplit=2[d1][d2];[1:a][d1]amix=inputs=2:weights=1 0.28:duration=longest[out]" \
-map "[d2]" duck.mp3 -map "[out]" miks.mp3
```

- **`asplit` zorunlu.** Bir filtre çıkışı iki yere verilemez; vermeye çalışırsan ffmpeg
  `Output with label 'duck' does not exist in any defined filter graph` der ve **dosya üretmez**
  (17 Ekim 2026'da birebir bu hatayla ölçüldü).
- Ölçülen etki (aynı testte): müzik −22,0 LUFS → ducked −28,9 LUFS (**−6,9 dB indirme**) → miks −24,3 LUFS.
- `weights=1 0.28`: müzik, konuşmanın ~0,28 katına yerleşir (≈ −11 dB). Taban seviyeyi
  ducking'den ÖNCE değil, **dinleyerek/ölçerek** ayarla.

## 3. Teslim hedefleri

| Ölçüm | Hedef | Not |
|---|---|---|
| Integrated loudness | **≈ −14 LUFS** (sosyal video) | otopilot −16 üretir; platform yukarı normalize eder — **kusur değil**, bilinçli seçim |
| True peak | **≤ −1,5 dBTP** | otopilot değeri; yayın için güvenli |
| Konuşma | müzikten ~12 dB yüksek | ölç: ayrı ayrı `loudnorm` ile bak |

Değiştirmek istersen tek yer: `render-muzik.js#L162` ve `#L179-L182` içindeki `I=-16` → `-14`.

## 4. Ölçüm komutları (kanıtlı)

```bash
# Integrated + true peak (analiz modu, dosyaya dokunmaz)
ffmpeg -hide_banner -i dosya.mp4 -af loudnorm=I=-14:TP=-1.5:print_format=summary -f null -

# Kayan pencereli tarama (sahne sahne nerede yükseliyor)
ffmpeg -i dosya.mp4 -filter_complex ebur128=peak=true -f null -
```

Kurallar:

1. **Teslim edilen (encode edilmiş) dosyada ölç.** WAV ara çıktıda ölçmek, yayına giden sayıyı göstermez.
2. **Stereo kaynakta stereo ölç** — tek kanalı ölçmek ≈ 3 dB düşük okur.
3. Ölçüm **dosyaya yazmaz**; güvenle çalıştırılır (ölçüm aracı dosya yazmaz kuralı).

## 5. SFX (ses efekti) kuralları

- Ses efekti **görünen eyleme** gelir; her kurgu noktasına süs olarak konmaz.
- Ucuz "lazer/plop/whoosh" yasak; aynı dosya videoda tekrar tekrar kullanılmaz.
- Efekti duyulur ama konuşmayı bastırmayacak seviyede tut (konuşma her zaman en üstte).
- Tüm ses varlıkları **telifsiz** olmalı; lisansı `atif`/`lisans` alanına yaz (kanal kuralı).

## 6. Ses çalmadan önce (sabit kural)

Herhangi bir ses dosyası dinletilecekse **önce haber ver** ("N ses dinleyeceksin, hazır ol"),
onay gelince çal. Doğrulama dinlemesi de bu kurala dahildir (AGENTS 6.28).

**Kaynak:** otopilot `lib/render-muzik.js` (kendi kodumuz, satır numaraları 17 Ekim 2026'da
okunarak doğrulandı) · ducking reçetesi bu makinede çalıştırılıp ölçüldü · hedefler
`nateherkai/herk-edit-kit` (MIT) `docs/EDITING-PLAYBOOK.md` ölçümleriyle karşılaştırıldı.
