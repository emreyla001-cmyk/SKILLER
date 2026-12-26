# 02 — Mimari: Opus 5.5 ciktisinin yapisal parmak izi

Sayisal kanit: `00-olcum.md` §1-3. Burada **ne kopyalanir, ne kopyalanmaz**.

## 1. Olculebilir yapisal imza
| Ozellik | Opus 5.5 ciktisi | Bizim production kodumuz | Karar |
|---|---|---|---|
| Giris modulu → import sayisi | 38 / 41 / 1 | 0-12 (dagitik girisler) | **Kopyala: ince orkestrator** |
| Medyan modul satiri | 264 | 145 | Kopyala: sorumluluk parcalari |
| En buyuk modul | 1.604 (audio.js) | 3.326 (ai-infapp/public/app.js) | Bizde **kir** |
| >800 satirlik modul | 4/52 | 3/279 | Kirp |
| Modul formatı | **esm** | commonjs (256) | Bizde karisik; yeni modul → ESM |
| Test dosyasi | 0 (dogrulama disarida) | 97 | **Bizde koru** |
| boundary / function | ~1% | ~22% | **Bizde koru** (sunucu uygulamasi) |
| endpoint | 2 | 155 | **Bizde koru** |

## 2. Modul ayristirma kurallari (olculmus oranlardan)
1. **Bir modül = tek sorumluluk.** Opus orneginde moduller fizik/efekt/hud/bot/silah/
   doku/harita/oyuncu/kamera/etkilesim/ortak-utility olarak ayrilmis; hicbiri "game.js"
   dev dosyasi degil (en buyugu 1.604 satır, o da ses motoru).
2. **Giris ince olur.** `main.js` 38-41 modul import eder, is mantigi tutmaz.
   Bizde: `panel.js`/`server.js` yalniz route/lifecycle tutsun.
3. **Ortak yardimci dosyalari ayri** (`util.js`, `lib/ortak.js`) ama **ic ice gömme yok**.
4. **Modul buyuklugune sert limit koy.** Opus 1.604'e kadar cikmis; bizim icin
   onerilen tavan: **yeni dosya <400 satir**, mevcut 800+ dosyalar kirpilir.
5. **Bagimlilik yonu tek yonlu olsun.** Opus `main.js -> domain modulleri` tek yonlu;
   domain modulleri birbirini import etmesin (dongu import = gizli bagimlilik).

## 3. Build / paketleme / dagitim
- Opus orneginde: `build.mjs` (esbuild) → **tek HTML**; `package.json`+`package-lock.json`
  (kilit dosya depoda); `wrangler.jsonc` (Cloudflare Pages); build ciktisi depoda degil.
- **Turetilmis kural:** Teslim edilebilir artefakt **tek dosya** veya **tek komutla
  uretilir**; "calistirmak icin 5 adim" bir teslim degil, bir acik.
- Bizim projeye uyarlama: `npm test` + `node <cli>.js <is>` zaten tek komut; yeni panel
  ozelligi icin **`npm run <ozellik>`** tarzi bir giris noktasi tercih et.

## 4. Depo hijyeni
- Icerik: kaynak, kilit dosyalar, README, build betigi, ornek yapilandirma, testler.
- Icerik degil: `node_modules/`, `dist/`, uretim ciktilari, gizli anahtarlar, loglar.
- Opus README'si modelin yazdigi ve **calistirma komutunu** iceriyor → teslim dokumanin
  bir parcasi.

## 5. Guvenlik siniri farki (EN ONEMLI TIKANAK)
Opus ciktisi **istemci tarafi bir demo**: `boundary` (guvenlik siniri) 12, `endpoint` 2,
`task` 0, `promise` 0. Bizim projede: boundary **486**, endpoint **155**, task 547,
promise 74. **Opus'un "az savunma katmani" yuzeyi bir sunucu/otomasyon uygulamasinda
regresyondur.** Kopyalanacak olan: **dogrulama dongusu**; kopyalanmayacak: **yok
savunma**.

## 6. ESM/CommonJS karisimi (bizim gercek sorunumuz)
REA olcumu: bizde 256 modül **commonjs**, 288 modül formatı **cozulmedi (unknown)**;
Opus tarafinda 48 modül **esm** (hepsi cozulebildi). Yani bizim agacimizda bagimlilik
grafigi REA icin **belirsiz** — kaliteyi olcmeyen bir olcum araci bile kodumuzu
okuyamadi. Cozum: yeni dosyalar **ESM**; CommonJS dosyalari kademeli olarak ESM'e
tasinir (once leaf moduller, sonra yuksek seviye).

## 7. Uygulanacak kontrol listesi (yeni modul icin)
- [ ] Tek sorumluluk; dosya <400 satir
- [ ] Giris dosyasi is mantigi tasimiyor
- [ ] Bagimlilik yonu tek yonlu, dongu import yok
- [ ] Yeni dosya ESM
- [ ] Public API (varsa) acikca isaretli ve testli
- [ ] Hata yolu tanimli (throw) — "hicbir yerde 0 throw" bir hedef **degil**
- [ ] Olcum noktasi tanimli (neye bakacagim)
