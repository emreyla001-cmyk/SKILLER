# 06 — Butce ekonomisi: token, tur, sure, dogrulama maliyeti

## 1. Olcumenin ozeti (gercek loglar, gamlin 27.09.2026)
| Olcut | Opus 5.5 (Claude Code) | DeepSeek V4.1 Flash (4×H200) |
|---|---|---|
| Yazilan 1 token basina **okunan** token | 41,6 yeni + **1.042 eski** | — |
| Girdinin yeniden-okuma orani | **%96** | — |
| Medyan konusma token'i | **542.000** | 24.000 |
| Yazma hizi | ~85 tok/s | ~8 tok/s |
| Birlesik degisiklik basina maliyet | ~$1 | $1,15-4,90 (tahmin) |
| Sevk edilen degisiklik | **5.610** | **0** |
| Kutu ekon: yeni token / cache re-read / yazilan | 60 µs / **1,9 µs** / 189 µs | 16.621 / 521.027 / 5.281 tok/sn |

**Cikarim:** Opus 5.5'in kalitesi **token sayisiyle degil, yeniden-okuma dongusuyle** iliskili.
Dogrulama = okuma. Dogrulama yapmayan model **ucuz** kalir ama **birlestirilmis degisiklik
uretmez** (0).

## 2. Effort tier secimi (Anthropic + DeepSeek)
- Opus 5.5: **adaptive thinking, her zaman acik**; default effort `medium`; "cogu iyileştirme
  maksimum muhakeme altinda da mevcut" → **Max'a gerek yok**.
- DeepSeek V4.1 Flash: `reasoning_effort` **1-100**; benchmarkler `effort=100` ile.
- **Kural:** once `medium`/orta effort ile dene; yetersizse artir. Yuksek effort her zaman
  daha iyi **degildir** (FrontierCode: medium 54,6 > max 54,4 — "grader out-of-scope
  editleri cezalandirir").

## 3. Gercek Opus 5.5 kosulari (sure/tur)
| Is | Sure | Tur |
|---|---|---|
| Satranc motoru (perft self-test) | 51 dk | 92 |
| Nabiz monitörü (kamera + DSP) | 56 dk | 122 |
| Kablo araci oyunu (fizik + ses) | 88 dk | 116 |
| WebGL2 film (raymarch, ses, grain) | 111 dk | 259 |
→ Bir "one-shot" is, modele gore **saatler** surer. Beklenti buna gore ayarlanmali.

## 4. Dogrulama maliyeti vs hata maliyeti
- Ucuz model + dogrulama yok = **0 birlestirilmis degisiklik** (olculdu).
- Pahalı model + dogrulama = birlesik degisiklik **~$1** (olculdu).
- Bizim projede donanimimiz: ayni 3 hatayi (karisik manifest hak kapisi boslugu) **iki
  ayri flash denetci** buldu → yazar duzeltti → tam paket 1058/1058. Yani **ucuz denetim +
  guclu yazim** maliyeti **dramatik** azaltir.
- **Kural:** dogrulama maliyeti, hatanin maliyetinden **ucuz** oldugu surece dogrulamayi
  kisma.

## 5. Tekrarlanan kurallari skill'e sabitle (token tasarrufu)
Bir gercek Opus 5.5 ureticisi 6 proje/5 gun yaptiginda **"3B model dogrulama ve UI/UX
kurallarini skill'e sabitleyerek belirgin token tasarrufu sagladim"** dedi.
Bizim halimiz: `genel-kodlama`, `hata-ayiklama`, `css-kurallari`, `javascript-kurallari`
zaten bu islevi goruyor → **kural varsa skill'e degil, mevcut kuralin yerine yaz**.

## 6. Butce tablosu (karar araci)
| | Ucuz model | Frontier model |
|---|---|---|
| Kod yazma | riskli (yuzey kopyalanir) | tercih |
| Denetim/denetleme | tercih (ucuz, hizli, iki bagimsiz goz) | gerekmez |
| Mimari karar | — | tercih |
| Kritik/geri alinamaz karar | — | tercih + olcum |
| Sevk edilen sonuc | 0 birlestirilmis degisiklik olcumde | 5.610 (olculdu) |

## 7. Ne zaman DUR
- Kabul olcutu saglanmissa → **dur** (Opus 111 dk/259 tur'da durdu; daha fazla tur
  kalite degil maliyet).
- Ayni hata 2. denemede tekrarlaniyorsa → **yaklasimi degistir** (3. denemede dur, raporla).
- Olcum araci bozulduysa (kendi hatasi) → **olcumu duzelt**, ciktiya guvenme.
