# 01 — Yontem doktrini (9 adim, gerekce + karsi-ornek + arac)

Sayisal kanitlar `00-olcum.md` icinde. Bu dosya **ne yapacagini** anlatir.

## 0. KAPSAM — ucu de yaz
**Gerekce:** "Kod yazacagim" sozu olculebilir bir hedef degildir; kapsam belirsizse
dogrulama da belirsizdir, "bitti" karari da.
**Yapilacak:**
- Ne cikacak (tek cumle, cikti bicimiyle)
- Nereye yazilacak (dosya yolu, modül, endpoint)
- **Nasil dogrulanacak** (hangi komut, hangi olcum, hangi ekran goruntusu)
- **Ne yapilmayacak** (kapsam disi, bilerek birakilacak)
**Kotu:** "Paneli hizlandir."
**Iyi:** "Panel liste ekranini 800 satirdan <300'e indir; olcum: `panel-calistirma.test.js`
sure testi; ekran goruntusu: liste + arama; kapsam disi: arama motoru degisimi."
**Cikis:** Tek cumlelik kapsam + dogrulama yontemi.

## 1. ARASTIR — bilinmeyeni uydurma
**Gerekce (olculdu):** Opus 5.5 ciktisinin README'si "资料考据" maddesinde resmi harita
duzenini ve tus haritasini **internetten arayip dogruladigini** yazar; ayni bolumde
"not writing from vague impression" vurgulanir.
**Yapilacak:**
- Format/protokol/kolaylik/kisit belirsizse → resmi kaynak (README, dokuman, API referansi)
- "Dogru davranis" belirsizse → mevcut kodu oku, ciktiyi olc, **kararini yaz**
- Emin degilsen → en iyi tahmini yap + belirt, ya da sor (kapsama gore)
**Kotu:** "HTTP 200 donen JSON'da `status` alani muhtemelen 'ok' string'idir."
**Iyi:** `curl` ile ornek ciktiyi al, alanlari listele, kodu ona gore yaz.
**Arac:** `webfetch` / `curl` / mevcut testler. **Cikis:** Kaynak veya olcum referansi.

## 2. KABUL OLCUTU
**Gerekce:** "Bitti" karari subjektif olursa teslim kalitesi de subjektif olur.
**Yapilacak:** `Done means: ...` + yasak listesi → `04-kabul-olcutleri.md`.
**Cikis:** Olculebilir bitis kriteri (bkz. `templates/kabul-olcutu.md`).

## 3. MIMARI
**Gerekce (olculdu):** Opus 5.5 ciktisinda giris modulu 38-41 domain modulunu import ediyor
(ince orkestrator), medyan modul 264 satir; dev dosya yok. Bizde medyan 145, en buyuk
3.326 satır (`ai-infapp/public/app.js`) → **sorumluluk dagilimi zayif** (bkz. `02-mimari.md`).
**Yapilacak:** sorumluluk bazli modul, duz bagimlilik yonu, giris dosyasi ince kalsin.
**Cikis:** Modul haritasi + giris noktasi.

## 4. UYGULA — yaz ve CALISTIR
**Gerekce:** Kod yazildi ama hic calistirilmadiysa "calisiyor" iddiasi kanitsizdir.
**Yapilacak:**
- Yaz → calistir → hatayi oku → duzelt → tekrar calistir
- Konsol ciktisini **oku** (bos cikti da bir veridir)
- Calistirilamiyorsa: nedeni olc ve yaz (hata mesaji teslim bilgisidir)
**Kotu:** "Yazdim, calistirmadim."
**Iyi:** "Yazdım; `node x.js` → hata: EADDRINUSE; port degistirilip tekrar calistirildi."
**Cikis:** Calisan (veya olculmus hata) cikti.

## 5. OLCE ve KANITI BIRAK
**Gerekce (olculdu):** Opus ciktisinda 0 test dosyasi var ama dogrulama **repo disinda**
yapildi. Bizim standardimiz: kanit **repo icinde** kalsin.
**Yapilacak:** olc + sonucu dosyaya yaz (kalite.json, manifest, rapor, ekran goruntusu).
**Cikis:** Yeniden okunabilir kanit dosyasi.

## 6. BAGIMSIZ IKINCI GOZ
**Gerekce (olculdu):** Opus 5.5 teslimden once **sub-agent** incelemesi yapti → 12 sorun
bulundu, 12'si kapandi. Ayni modelin ayni baglamda "kontrol ettim" demesi **denetim
degildir**.
**Yapilacak:** `templates/ikinci-goz-istemi.md` ile bagimsiz bir ajana ver; bulgulari
**tek tek** kapat; bulgu kapatildiysa kanitini da ekle.
**Cikis:** Bulgu listesi + kapatma kaniti.
**Karsi-ornek:** Ayni baglamda "bir daha baktim, temiz" → yalnizca okuma, kanit yok.

## 7. KOK NEDEN
**Gerekce (olculdu):** Opus canli siyah ekrani **NaN enjeksiyonu ile yeniden uretip**
bulgu yerlestirdi (bloom'un gecersiz piksele yayilmasi), sonra iki kaynagi duzeltti.
Yamayla gizlemek, ayni hatayi 3 hafta sonra baska yerde uretir.
**Yapilacak:** belirti → yeniden uret (mumkunse deterministik) → kok neden → duzelt →
yeniden dogrula → dagit.
**Cikis:** Kok neden + yeniden uretim kaniti + duzeltme dogrulamasi.

## 8. TESLIM
**Gerekce (olculdu):** Opus ciktisinda `node_modules/` ve `dist/` depoda degil; README
modelin yazdigi; build komutu tek satirlik.
**Yapilacak:** temiz depolama · README + calistirma komutu · geri alinabilirlik
(commit/branch/yedek) · "yapilmayanlar"in acikca yazilmasi.
**Cikis:** `templates/teslim-notu.md` dolu.

## 9. KAPANIS (yeni eklendi — dongunun sonu)
**Gerekce:** Opus 5.5 gercek hayatta **canliya cikti** (CDN/Cloudflare Pages/domain) ve
orada kalan hatayi duzeltti. "Yerelde calisiyor" teslim icin yeterli degil.
**Yapilacak:** teslim hedefi canliysa → dagitimi yap, **canlida dogrula**, belirti varsa
7. adima don. Yayin/onay gerekiyorsa **insan onayini kendin gecme**.
**Cikis:** Canli dogrulama kaydi (veya "canliya cikilmedi" acikca).

## DONGUNUN KISAYOLU
```
KAPSAM → ARASTIR → OLCUT → MIMARI → YAZ → CALISTIR → OLCE/KANIT
   ↑                                                            ↓
KOK NEDEN ← CANLI BELIRTI ← BAGIMSIZ IKINCI GOZ ← (teslim oncesi)
   └──────────────────────── KAPANIS (canli dogrulama) ─────────┘
```
