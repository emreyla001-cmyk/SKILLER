# 00 — Olcumler (kanitli)

Tum rakamlar 19.10.2026'da bu makinede olculdu. REA kanitlarinin kimlikleri
`evidence_id` ve konu `sha256` ile verilmistir; tekrarlanabilirligin anahtari budur.

## 1. REA kanitlari

`npx -y rea-agents@6.5.0 analyze-javascript-application <yol> --json` (REA JS analyzer v1).
Kanit dosyalari 161 MB (Opus) ve 179 MB (Otopilot) — ozet `scripts/rea-ozet.js` ile alinir.

| Alan | Opus 5.5 demo (`riba2534/claude-opus-5-5-demo`) | Otopilot kaynak-only kopyasi |
|---|---|---|
| evidence_id | `ev_5ee45742c84c87ff9e099eb8b1452ad9ec74e032603fe774ba12e32f30eaec49` | `ev_3c4991bcef90423679af685f1eebd3aedb360ab54fbb67a053a4784001570638` |
| konu sha256 | `664b58b3120ed6654990660679f5ecb9103ce33f92e19d1426a1f3b7c3d56513` | `25b61c2cb725f18418185405892f3d5d406320327bdbb3ae50e958c0c7e01f46` |
| kanit dosya boyutu | 161.310.877 B | 179.236.241 B |
| graf semasi / düğüm / kenar | JavaScriptApplicationGraph / 400 / 671 | / 2.296 / 4.019 |
| javascript-module düğüm | 330 | 1.845 |
| javascript-asset | 48 | 273 |
| **endpoint** | 2 | **155** |
| storage | 3 | 3 |
| package | 3 | 3 |
| electron-main | 2 | 1 |
| electron-renderer | 0 | 3 |
| yollu modül | 110 | 561 |
| modül formatı | esm 48 · diger 62 | commonjs 256 · unknown 288 · esm 0 |
| semantik: expression | 71.775 | 66.765 |
| semantik: call-site | 9.941 | 10.914 |
| semantik: property-slot | 7.885 | 7.685 |
| semantik: binding | 5.250 | 5.654 |
| semantik: parameter | 1.750 | 2.466 |
| semantik: literal | 1.383 | 669 |
| semantik: **function** | **1.109** | **2.200** |
| semantik: return-site | 773 | 2.249 |
| semantik: module | 43 | 89 |
| semantik: **boundary** | **12** | **486** |
| semantik: task | 0 | 547 |
| semantik: promise | 0 | 74 |
| semantik: event / timer | 28 / 26 | — (listelenmedi) |
| semantik graf düğüm tavanı | 100.000 | 100.000 (tavan) |

### Turetilmis oranlar
| Oran | Opus | Otopilot | Yorum |
|---|---|---|---|
| LOC / fonksiyon | ~16 | ~26 | Opus daha "sik" kod yazar |
| call-site / fonksiyon | 9,0 | 5,0 | Opus daha cok cagri zinciri kurar |
| return-site / fonksiyon | 0,70 | 1,02 | Opus daha az deger dondurur (daha çok yan etki) |
| boundary / fonksiyon | ~1% | ~22% | Opus ciktisinda **guvenlik siniri yok** (istemci demo) |
| endpoint | 2 | 155 | Otopilot bir **sunucu uygulamasi** |

### Giris mimarisi (REA import iliskileri)
- `pelican-bike/src/main.js` → **38** import · `qq-speed/src/main.js` → **41** import ·
  `cf-transport-ship/src/main.js` → 1 import (yapı farklı).
  → **ince orkestrator + duz domain modulleri** (hub-and-spoke).
- Otopilot giris adaylari: `ai-infapp/src/studios/*/index.js` (import 0-12),
  `ai-infapp/src/kutuphane/index.js` (1), `.../fotoroman/index.js` (11), `.../etsy/index.js` (12)
  → **katmanli ve dagitik** girisler; tek orkestrator yok.

### REA kanit kisitlari (REA'nin kendi ifadeleriyle)
- "CommonJS and ESM binding relationships were recovered from **inert syntax** and
  resolved only within the inventoried artifact container."
- "Graph coverage is **incomplete**; unavailable facts remain explicit and must not be
  read as absence."
- "JavaScript and HTML were parsed as **inert text**; bundle bootstrap code was never
  executed."
- "Static imports, entrypoints, workers, endpoints, and storage relationships **do not
  prove runtime execution**."
- "Webpack/Rspack factories were recovered from AST literals; REA did not invoke push
  handlers or bundle bootstrap code."
- "cf-transport-ship/src/index.html has 1 inline JavaScript body starting at line 14
  that was **not analyzed**" · "pelican-bike/index.template.html has 1 inline JavaScript
  body starting at line 316 that was not analyzed".
→ **Sonuc: REA "calisiyor" iddiasini kanitlamaz.** Yalniz yapiyi tanimlar.

## 2. Yapisal parmak izi (kendi olcum betigim: `scripts/parmak-izi.js`)

| Olcut | Opus 5.5 one-shot (3 oyun) | Otopilot (279 dosya) |
|---|---|---|
| dosya | 52 | 279 |
| kod satiri | 17.618 | 58.168 |
| bos satir | 836 | 5.505 |
| yorum satiri | 820 (**%4**) | 7.570 (**%11**) |
| modul satiri: min / medyan / max | 7 / **264** / 1.604 | 2 / **145** / 3.326 |
| >800 satirlik modul | 4 | 3 |
| throw | **5** | **845** |
| try / catch | 54 / 59 | 1.131 / 978 |
| throw / 1000 kod satiri | 0 | 15 |
| console.* | **5** | 324 |
| TODO/FIXME | 0 | 0 |
| **test dosyasi** | **0** | **97** |

En buyuk moduller:
- Opus: `cf-transport-ship/src/audio.js` 1.604 · `pelican-bike/src/main.js` 1.294 ·
  `qq-speed/src/props.js` 1.179 · `qq-speed/src/main.js` 1.003 · `pelican-bike/src/world.js` 775
- Otopilot: `ai-infapp/public/app.js` 3.326 · `ai-infapp/server.js` 1.457 ·
  `video-indirici/server.js` 1.326 · `ai-infapp/src/promptcraft.js` 778 · `lib/ortak.js` 776

## 3. Opus 5.5 ciktisinin modul yapisi (olculdu)
| Proje | modul sayisi | dosya | build | dagitim |
|---|---|---|---|---|
| `pelican-bike` | 11 JS (pelican/bicycle/ocean/fish/sky/effects/audio/util/world) | `index.template.html` 25,5 KB + `build.mjs` | esbuild | kendi CDN'i |
| `cf-transport-ship` | 18 JS + HTML/CSS (map/guns/weapons/bots/player/physics/viewmodel/hud/touch/textures/effects/env/character/actor/render/audio) | `src/index.html` | esbuild | Cloudflare Pages |
| `qq-speed` | 15 JS + HTML (vehicle/track/layouts/ai/maps/items/props/main) | + `wrangler.jsonc` | esbuild | Cloudflare Pages |

Ortak: `package.json` + `package-lock.json` + `build.mjs`; `node_modules/` ve `dist/`
**depoda degil**; README modelin yazdigi; build komutu `npm install && node build.mjs`
ile tek HTML uretir.

## 4. Opus'un kendi oturum kaydindan cikarilan yontem
Kaynak: `riba2534/claude-opus-5-5-demo/README.md`, "生成过程与验证" bolumu.
1. **资料考据** — resmi harita duzeni, tus haritasi, rehber aranip dogrulandi.
2. **自测** — headless browser: hatasiz yukleme, tus simule edilerek tam mac; pelican icin
   **320 sn hizli-bekletme (soak)**: tam gece-gun dongusu, geometri/doku sayisi sabit,
   JS heap **16-26 MB** duzgun (sizinti yok), ayrica **36 km kilometre modulo siniri**
   bilerek asilip dogrulandi.
3. **自我审查** — teslimden once **sub-agent** ile bagimsiz inceleme → **12 sorun bulundu,
   12'si duzeltildi** (uzun surusden sonra deniz yuzeyi atlamasi, kalite degisiminde
   bellek sizmamasi).
4. **线上修复** — canli siyah ekran → **NaN enjeksiyonu ile yeniden uretilip** yerlestirildi
   (bloom'un gecersiz piksele yayilmasi) → bloom oncesi temizlik pass'i + iki kaynagin
   duzeltilmesi → yeniden dagitildi.
5. **部署运维** — CDN yukleme + cache yenileme, Cloudflare Pages projesi, domain baglama +
   sertifika, eski proje temizligi.
6. **Depo hijyeni** — `node_modules/`/`dist/` depoda degil; README modelin yazdigi.

## 5. Istem korpusu — KAPSAM DUYARLILIGI (704 dosya: `yihui-dev/awesome-opus5-5-videos`)
**Depo toplami 707 dosya** (704 `.md` + `data/videos.json` 824.902 B + `.gitignore` + `LICENSE`).

**Tarama kapsami (olculdu):**
| Katman | Kapsam | Not |
|---|---|---|
| .md/.txt taramasi | **704/704 = %100** | 15 regex deseni, 281 eslesme, dosya basi 0,40 |
| Yapilandirilmis veri (`data/videos.json`) | **0/703 = %0** | 703 kayit; alanlar: slug, author, author_url, post_url, category, tech_tags, prompt, prompt_partial, poster_url, skillry_url, added, has_remake — **kullanilmadi** |
| Birebir (semantik) okuma | **0/704 = %0** | tek dosya icerigi okunmadi; yalniz desen frekansi olculdu |
| Tekrar kontrolu | 704 benzersiz (normalize sha1) | ayni icerik 0 kopya; 703/704'te "## Prompt" blogu var |
| Atlanan diger | 3 dosya (%.4) | .gitignore, LICENSE, videos.json |

**Desen frekanslari (dosya basi, 704 uzerinde):**
"Done means" **0 (%0)** · tek dosya 19 (%3) · harici bagimlilik yok 11 (%2) ·
60 fps 60 (%9) · dokunmatik/mobil/telefon 26 (**%4**) · calistirilabilir 27 (%4) ·
konsol hatasi 1 (%0) · no-gradient 1 (%0) · gorsel dogrulama 9 (%1) · dogrulama
sarti ("must/ensure/verify") 56 (%8) · no-emoji 0 · kendi hatasini bulma 0 ·
seed 1 · build 1

**Iki onemli durustluk notu:**
1. "Dokunmatik" onceki taramada **%5 (34 dosya)** cikti; bu taramada **%4 (26)**.
   Fark regexp'e: onceki alt-dizi (`touch|mobile|phone`) → bu kelime sinirli
   (`\btouch\b|\bmobile\b|\bphone\b`). **Daha genis eslesme %5, daha dar %4.**
2. Bu 15 desen **korpus okunmadan once, baska kaynaklardan (claude.rich, demo README)
   secildi** → "Done means 0" ifadesi **benim desen setim icin** gecerlidir; korpusun
   **tam taksonomisini degil**. Desen seti hipotez-onculu oldugu icin **onay yanliligi
   riski** vardir: kapsama %100 dosya olsa da **derinlik sinirlidir** (tek gecis, regex).

**Korpusun karakteri:** medyan **732** karakter (ortalama 1.169, min 454, max 63.233) →
kisa yaratici istemler. "Done means" deseni **bu korpusta yok**; belirli is akislarina
ozgudur (`claude.rich/demos` 4 tam istem + 100-HTML). Diger kaynak:
`claude.rich/demos` 4 tam istem + **sure/tur olcumu**:
51 dk/92 tur (satranc) · 56 dk/122 tur (nabiz) · 88 dk/116 tur (kablo araci) ·
111 dk/259 tur (WebGL film).

## 6. Bagimsiz gercek-log olcumu (gamlin, HF dataset, 27.09.2026, ayni Claude Code harness)
| | Opus 5.5 | DeepSeek V4.1 Flash (4×H200) |
|---|---|---|
| cagri | 26.680 | 853 |
| ilk yanit (tipik / yavas) | 3,5 s / 9,6 s | 12,8 s / 56,6 s |
| yazma hizi | ~85 tok/s | ~8 tok/s |
| medyan konusma token'i (okunan) | **542.000** | 24.000 |
| zor terminal kodlama | ~66 | ~31 |
| birlestirilmis degisiklik basina maliyet | ~$1 | $1,15-4,90 (tahmin) |
| **sevk edilen kod degisikligi** | **5.610** | **0** |
- "In our real Claude Code September, **96% of all input is re-reading old conversation**.
  One average call re-reads ~196,000 tokens before it writes anything. Per 1 token
  written, Claude reads **41,6 new + 1.042 old**."
- Kutu ekonomisi: yeni token 60 µs · **cache re-read 1,9 µs** · yazilan 189 µs.

## 7. Anthropic birincil kaynak (opus 5.5 duyurusu, 22.09.2026 + system card)
- Token/adim verimliligi: 200.000 satirlik denetim **<3 saat** (Opus 5: >20 saat, 2,5× token);
  GitHub CPO: "olctugu en az token ve adim", "yarisindan az adimla daha fazla terminal
  gorevi"; 680.000 satirlik gecis <1 gun; HAProxy C→Rust 9,5 saat (Fable 5,1: 12 saat).
- 1M baglam, 128K cikti; cache read $0,20/MTok; Opus 5'ten **%30+ hizli** cikti.
- Beceri **default effort'a indi**: "cogu iyilestirme maksimum muhakeme altinda da mevcut".
- Terminal-Bench 4.0 **66,4%** (xhigh) · FrontierCode 54,4-54,6% · CursorBench 57,8% ·
  SWE-bench Pro 89,9% · HLE 67,7% (aracli).
- Diger modeller ayni kiyaslamada: GPT-6 Astra TB4.0 57,9% · GPT-5.6 Sol 37,3% ·
  Fable 5,1 55,8% · Opus 5 52,3%. DeepSeek V4.1 Flash (HF kendi tablosu) TB4.0 **31,2%** ·
  DeepSWE v1.1 **74,2%** (Opus 5: 74,0) · CyberGym 88,1%.

## 8. Model fiyatlari (bu proje katalogu, aracı/aggregator fiyatlari)
| Model | 1M ctx | cikti | giriş | cikti | not |
|---|---|---|---|---|---|
| `claude-opus-5-5` | 1.000.000 | 128.000 | $8 | $32 | Anthropic liste fiyati $4/$20 + cache read $0,20 |
| `claude-opus-4-6` | 200.000 | 128.000 | $8 | $32 | bu makinede **calisan** tek frontier rota |
| `claude-fable-5-1` | 1.000.000 | 128.000 | $16 | $64 | |
| `gpt-6-luna` | 1.050.000 | 128.000 | $0,76 | $3,04 | bu makinede **cagrilamiyor** (503/401) |
| `deepseek-v4.1-flash` | 1.048.576 | 393.216 | $0,2 | $0,8 | acik kod, 1-100 reasoning effort |
| `minimax-m3` | 512.000 | 131.072 | $0,6 | $2,4 | acik kod |

## 9. Tweet / video iddiasinin denetimi
Kaynak: X `EngMoElgaraihy` (19.10.2026 03:05, 6.665 goruntulenme) → kaynak video
"DeepSeek V4.1 Flash v2 Matches Opus 5.5 for 90% LESS?" (World of AI, 17.10.2026).
- "1017" = V4.1 Flash **v2** (17 Ekim surumu).
- Videodaki Opus kosusu: **20 dk / ~$6**; DeepSeek: **1 saat / ~23 cent**.
- Tweet'teki Opus kosusu: **2s09 / $55,59**; DeepSeek: **1s21 / $0,46**.
  → **Ayni model, ayni gun, ~9× farkli maliyet** → 120× carpani **budge secimi**, model
  verimliligi degil.
- Tweet **kalite olcmez** (kod/diff/test/rubric yok, N=1). Kalite iddiasi yanitlarda.
