---
name: video-motion-engineering
description: >-
  Kod ile video/animasyon üretiminin mühendislik tarafı: kare-güdümlü animasyon, interpolate/easing,
  güvenli alan, okuma hızı, cila katmanları, kare çıkarıp gözle ölçme halkası, determinizm ve kalite
  kapıları. Bir metni/sahneyi hareketli videoya çevirirken, mevcut bir videoyu "tasarlanmış" hâle
  getirirken veya render çıktısını kanıtla doğrularken kullan. Remotion, ffmpeg, HyperFrames, CSS/GSAP
  dahil her motorda geçerlidir.
kaynak: >-
  Otopilot Projesi (animasyon/ deneyi, 2026-11-10 ölçümleri) + Remotion resmî dokümanı
  (remotion.dev/docs/animating-properties, /docs/interpolate)
dogrulama: >-
  Sayılar aynı makinede ffprobe/ffmpeg ile ölçüldü; kural eşikleri deponun arac/kurallar.js
  denetimiyle (ihlal 0) doğrulandı.
---

# Video & Motion Engineering (kod ile animasyon)

## 0. Zihniyet: animasyon = zamanın fonksiyonu

İyi modelin yaptığı tek şey bu: **durumu değil, kareyi** hesaplar. Her görsel özellik
`f(frame)` olarak yazılır; `useState`, `setTimeout`, CSS `transition/animation` **kullanılmaz**.
Remotion dokümanı bunu açıkça uyarır: `useCurrentFrame()` ile sürülmeyen animasyon render
sırasında **titreme (flicker)** üretir.

```tsx
const frame = useCurrentFrame();
const { fps, durationInFrames } = useVideoConfig();
const opacity = interpolate(frame, [0, 2 * fps], [0, 1], {
  easing: Easing.bezier(0.42, 0, 0.58, 1),
  extrapolateLeft: "clamp", extrapolateRight: "clamp",
});
```

Kurallar:
- **Sınırları daima `clamp`**: aksi hâlde son karede değer taşar.
- **Süre hep `fps` ile çarpılarak** yazılır (saniye = `n * fps`), kare sayısı elle yazılmaz.
- **Kademeli hareket** gerekiyorsa `posterize: 3` (her 3 karede bir günceller) — retro/step hissi.
- **Yay/fizik** gerekiyorsa `spring({frame, fps, config})`; doğrusal interpolate yerine doğal his.
- **Tüm sabit değerler tek dosyada** (`design.ts`): renk, punto, güvenli alan, hız. Sahne kodunda
  sihirli sayı yoksa tasarım tutarlı kalır.

## 1. Kompozisyon iskeleti (dikey short)

| Öğe | Ölçü (1080×1920) | Neden |
|---|---|---|
| Güvenli alan | üst 288 · alt 672 · sol 96 · sağ 192 px | TikTok/Reels/Shorts arayüz kesişimi |
| Alt metin bandı | alt 570–672 px boşluk | platform yazı/buton bandı ~450 px |
| Kart başına fikir | 1 | tek ekranda ~14 kelimeyi geçme |
| Punto | 84–150 px | telefonda 3 sn'de okunur |

## 2. Metin = tasarım (en çok kalite farkı buradan gelir)

- **Okuma hızı kuralı:** kart süresi ≥ `max(0.3 sn × kelime sayısı, karakter sayısı / 17)`.
  Kaynak: Remotion shorts beceri README'si + BBC/Netflix altyazı kılavuzu. Kısa kalan kartı
  **komşusuyla birleştir**; anlatım sesine dokunma.
- **Kanca (ilk kart):** ≤10 kelime ve **kare 0'da tamamen görünür** — kare 0 aynı zamanda
  ızgara kapak resmidir.
- **Satır dengesi:** 2–3 satır; son satırda tek kelime bırakma (duruma göre satır sayısını artır).
- **Vurgu:** 1–2 anahtar kelime renk/nabız ile; hepsini vurgulamak = hiçbirini vurgulamamak.

## 3. Cila katmanları — ölçülmüş tarifler

| Katman | Tarif | Şiddet |
|---|---|---|
| Halation/bloom | fotoğrafın blur+parlak kopyası, `mix-blend-mode: screen` | `blur(46px) brightness(1.24)`, **%11** |
| Film grain | 3 karelik döngü (her 2 karede değişir ≈15 fps), `soft-light` | **%10** |
| Vinyet | radyal gradyan, merkez temiz | %42 → %62 siyah |
| Metin halesi | gölge değil ışıma; vurguda vurgu rengi | 22–68 px yayılım |

**Ölçülmüş tuzak:** ilk denemeler (halation %34, grain `overlay` %17) görüntüyü **yıkadı** —
fotoğraf sütlü, grain lekeli. Üçüncü turda (%11 / soft-light %10) atmosfer korunurken ışıma
görünür kaldı. **Cila her zaman ölçülerek dozlanır, "daha çok" daha iyi değildir.**

## 4. Ölçme halkası — asıl sır

Model "yaptım" demez, **kareyi çıkarıp bakar**:

```bash
npx remotion render src/Root.tsx <Kompozisyon> out/sessiz.mp4
ffmpeg -y -ss 0  -i out/sessiz.mp4 -frames:v 1 kare0.jpg      # kanca kuralı
ffmpeg -y -ss 20 -i out/sessiz.mp4 -frames:v 1 kare20.jpg     # tipografi/cila
ffprobe -v error -show_entries format=duration -show_entries stream=width,height -of default=nw=1 out/sessiz.mp4
```

Sonra: **bak → tek bir şeyi düzelt → yeniden render et.** 3 turdan sonra hâlâ kötüyse
sorun mikro-detay değil, kompozisyon/kurgu kararıdır; geri dön.

## 5. Determinizm (tekrarlanabilirlik)

- Rastgelelik varsa **sabit tohum** (`Math.random()` veya `Date.now()` yasak).
- Prosedürel doku (grain) için SVG `feTurbulence` + sabit `seed` → harici dosya yok, her koşuda aynı.
- Harici varlık bağımlılığını minimumda tut: `.gitignore` bir dosyayı dışlıyorsa render temiz klonda
  **bozulur**. Varlık gerekiyorsa **üretici betiği** de depoya koy.

## 6. Kapılar (bitmiş sayılmanın şartı)

| Ölçüt | Komut/kanıt |
|---|---|
| Süre | `ffprobe` → hedef aralıkta (ör. short ≤ 59 sn) |
| Çözünürlük/kare | `ffprobe` → 1080×1920, hedef fps |
| Ses | `ffprobe -select_streams a:0` → ses akışı var |
| Kural denetimi | okuma hızı/güvenli alan/kanca → ihlal **0** |
| Kanıt tutarlılığı | render manifesti (süre/boyut) **gerçek dosyayla** eşleşmeli; sapma → KALDI |
| Ses şiddeti | −16 LUFS ±1 |

Son satır kritik: manifest ile dosya ayrışırsa rapor yalan söyler. Kapıya **bayat kanıt**
kontrolü koy (`boyutBayt` farkı > %1 → reddet).

## 7. Maliyet/performans

- 1.499 kare (49,97 sn, 1080×1920) CPU'da **~2,5 dk**; 51 sn'lik 10 paragraf videosu ffmpeg
  kurgusuyla **~26 sn**. Yani pahalı olan render değil, **kaç tur attığın**.
- Uzun render'ı tekrar etmemek için: sessiz render'ı koru, sadece ses/kurgu değiştiyse `-c:v copy`
  ile yeniden mux'la.

## 8. Yasal (ölçülmüş)

Remotion **Free License** (4.0.542, `node_modules/remotion/LICENSE.md`): birey, ≤3 çalışanlı şirket,
kâr amacı gütmeyen kuruluş → **ticari kullanım serbest**. Yasak olan: Remotion kodunu **satmak,
kiralamak, yeniden lisanslamak**. Script ile kendi videonu render etmek bu yasağa girmez.
(4+ çalışan → Company License.)

## 9. Bu beceriyi kullanma tetikleri

- "Videoyu tasarlanmış/profesyonel görünümlü yap", "kinetik tipografi", "hook kartı", "altyazı yerine kart"
- Mevcut bir mp4'ün "neden amatör göründüğünü" bulma
- Render çıktısını kanıtla doğrulama (süre/çözünürlük/kural/kanıt tutarlılığı)
