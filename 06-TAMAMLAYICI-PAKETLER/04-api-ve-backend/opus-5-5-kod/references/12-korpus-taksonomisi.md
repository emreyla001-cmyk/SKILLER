# 12 — Korpustan turetilmis istem taksonomisi (VERIYE DAYALI)

Kaynak: `yihui-dev/awesome-opus5-5-videos` · arac: `scripts/korpus-taksonomi.js`
**Bu referans onceki 15 "elle secilmis" desenin yerine gecer**; buradaki taksonomi
**korpusun icinden cikarildi**.

## 0. Kaynak ve kapsam
- `data/videos.json`: **703 kayit** · `prompt` alani dolu: **703 (%100)** ·
  `prompt_partial` dolu: **207** · `has_remake`: **418/418** kayitli (%59 canli remake)
- `.md` dosya: **704**
- **KRITIK DUZELTME:** 704 md dosyanin **202'si** su cumleyi iceriyor:
  *"The author didn't publish the full prompt."* → yani **202 dosya gercek istem TUMU
  degil, yalniz yazarin paylastigi kisim** ("Below is the text of their original post").
  `prompt_partial` sayisi (207) bunu birebir dogruluyor.
  → **Etkin tam istem korpusu ≈ 496** (703 - 207). Tum yuzdeler **N=1407 metin**
  uzerinden; istem sayisi **%100 degil, ~%49** (496/1008 tam istem).

## 1. Kategori dagilimi (703)
| Kategori | Adet | % |
|---|---|---|
| motion | 369 | %52 |
| 3d | 117 | %17 |
| explainer | 116 | %17 |
| interactive | 101 | %14 |

`tech_tags` (ilk 15): canvas 267 · svg 183 · threejs 131 · shader 92 · gsap 86 · css 57 ·
audio 39 · playable 22 · particles 17 · pixel 15 · webgl 9 · physics 9 · ai-image 6
→ Korpusun **ağırlığı görsel/animasyon** üretiminde; bizim projede (Node/panel) bu
kategori **yok** — dolayısıyla korpustan cikan **format kurallari** (tek dosya, 60 fps)
bize dogrudan degil, **ilke** olarak tasinir.

## 2. KISIT TAKSONOMISI (N=1407 istem metni) — en onemli tablo
| Aile | Istem sayisi | % |
|---|---|---|
| **YASAK (negatif)** | 397 | **%28** |
| SES | 329 | %23 |
| RESIM/ARAYUZ | 242 | %17 |
| DOGRULAMA (works/opens/runs) | 237 | %17 |
| YAYIN/DAGITIM | 217 | %15 |
| GORSEL | 205 | %15 |
| ZORUNLU (must/should/ensure) | 194 | %14 |
| PERFORMANS | 196 | %14 |
| ETKILESIM | 116 | %8 |
| CIHAZ/UYUMLULUK | 76 | %5 |
| TEST/DOGRULAMA ARACI | 43 | %3 |
| KONSOL/HATA | 36 | %3 |
| SEED/BELIRLENIMLILIK | 34 | %2 |
| TEK DOSYA/BAGIMSIZLIK | 32 | %2 |

**Ana bulgu:** En yaygin aile **YASAK** (%28) — Opus tarzi istemler once ne **olmayacak**
diyerek baslar. Ikinci dalga: dogrulama (%17) + performans (%14) + zorunluluk (%14).
Yani istem anatomisi: **yasak listesi → davranis → cikti bicimi → dogrulama olcumu**.

## 3. En sik tekrarlanan cumle kaliplari (normalize) — istem anatomisi
| Tekrar | Cümle | Slot |
|---|---|---|
| 202 | "The author didn't publish the full prompt." | (metadata, istem degil) |
| 18 | "One shape, never cut: every state is the same element morphing its size, radius and color while its content swaps with a short blur." | **degismez form** |
| 18 | "A cursor drives every change with real clicks and drags." | **etkilesim dogrulamasi** |
| 18 | "Springs everywhere, a tiny overshoot at most." | yasak/olcu |
| 18 | "The camera zooms so each state fills the frame." | davranis |
| 18 | "The last frame is the first frame, so it loops." | **kabul olcutu** |
| 16 | "Banned: bouncy easing, particle bursts, glows, gradients on UI chrome, mismatched icon strokes, dead time, anything that looks like a template." | **yasak listesi** |
| 16 | "One HTML file, square 1440x1440." | **cikti bicimi** |
| 16 | "Render with Playwright: 4 subframes per frame, blended with ffmpeg tmix for motion blur at 60fps." | **dogrulama komutu** |
| 14 | "Every style is computed from time inside seek(t): no CSS transitions, no timers, no state carried between frames." | **teknik kisit** |
| 14 | "A value that changes target many times is the sum of one spring per change, so it stays a pure function of time." | **degismez form** |

## 4. Turetilen 6 YUVALI ISTEM ISKELETI
Korpustan cikan bu kaliplar, `templates/istem-sablonu.md` ve `scripts/istem-uretici.js`
ile skill'e girdi:
1. **YASAK** (once yazilir) — "Banned: …" kalibi
2. **CIKTI BICIMI** — "One HTML file, 1440x1440" kalibi
3. **DEGISMEZ FORM / KABUL** — "the last frame is the first frame, so it loops" kalibi
4. **TEKNIK KISIT** — "no timers, no state carried between frames" kalibi
5. **ETKILESIM DOGRULAMASI** — "a cursor drives every change with real clicks" kalibi
6. **DOGRULAMA KOMUTU** — "Render with Playwright … at 60fps" kalibi

## 5. Istem uzunlugu
N=1407: medyan **598** · p90 **1.391** · p99 **8.136** · max **63.233** karakter.
Kisa isler 500-1.500; derin isler 3.000-8.000; 63k isteler tam sahne tarifleri.

## 6. Durustluk notlari
- Yuzdeler **N=1407 metin** uzerinden; bunun **%51'i kismi istem** (post metni) →
  "saf istem" istatistigi degil, **mevcut metinlerin** istatistigi.
- Kategori/etiket dagilimi yalniz `videos.json`dan (703 kayit, %100 dolu prompt alani).
- Tekrar sayimi **normalize metin** uzerinden; **yakin-tekrar** (anlam ayni, kelime farkli)
  sayilmadi → gercek tekrar orani **bilinmiyor**.
