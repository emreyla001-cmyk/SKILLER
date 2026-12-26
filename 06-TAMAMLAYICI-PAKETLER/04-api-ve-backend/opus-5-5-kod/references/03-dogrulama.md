# 03 — Dogrulama doktrini

**Temel ilke (olculdu):** Opus 5.5'in ciktisinda **test dosyasi 0** ama dogrulama
**repo disinda** yapildi: headless browser testi, 320 sn soak, 36 km modulo siniri
gecisi, bellek (heap) kararliligi, teslimden once sub-agent incelemesi, canli
deploy sonrasi kok neden duzeltme. Bizim production standardimizde dogrulama
**repo icinde** kalmalidir (97 test dosyasi).

## 1. OLCME — sayisal kanit
Olculebilir her sey olculur: sure, boyut, hash, test sayisi, bellek, ekran goruntusu,
konsol cikti satiri sayisi. Kanit **dosyada kalir** (kalite.json, manifest, rapor).
Olcum sonucu "temiz"/"iyi" gibi sozcuklerle degil, sayiyla raporlanir.

## 2. SOAK (uzun sure) — gercek donguleri goster
Opus orneginde pelikan icin **320 sn hizli-bekletme**: tam gece-gun dongusu, gecen
sure boyunca **geometri/doku sayisi sabit**, **JS heap 16-26 MB duzgun** (sizinti yok).
Kural: uretilen/hesaplanan her seyin **bellege biriken** bir sey varsa (mesh, texture,
listener, timer, cache) **surekli artma testi** yap.
- Olcum noktasi: nesne sayisi + heap + listener/timer sayisi
- Kural: "N saniyede M artarsa sizinti vardir" gibi **sayisal** esik

## 3. SINIR ASMA — modulo/limit sonu davranisi
Opus orneginde **36 km kilometre modulo siniri** bilerek asilip dogrulandi. Bu, "sadece
normalde calisiyor" ile "sinirda da dogru" arasindaki farktir.
Yapilacak: sayisal bir sinir/module/pozisyon degeri tespit et → tam olarak o degeri
ve deger+1'i test et → davranis yazili mi? Degilse **duzelt**.

## 4. HEADLESS / OTOMATIK KULLANIM TESTI
Opus: "yukleme hatasiz, tuslar simulasyonu ile tam mac". Kural: **gercek kullanim yolunu**
otomatik calistir (headless browser, CLI, ffmpeg), sadece fonksiyonu degil **akisi**
test et.

## 5. KENDI KENDINI TEST EDEN MEKANIZMA
Opus orneginde satranc oyunu: perft self-test (baslangic konumundan derinlik 1-4 icin
node sayilari 20 / 400 / 8.902 / 197.281; hepsi tutarsa oyun acilir).
Kural: uretilen sey **kendi kendini dogrulayabiliyorsa** (bilinen beklenen degerler
uzerinden) teslim kalitesi artar. Bizde ornek: `kalite.json`, manifest sha1, perft
benzeri beklenen deger tablosu.

## 6. BAGIMSIZ IKINCI GOZ (teslimden oncesi)
**Gerekce (olculdu):** Opus 5.5 teslimden once **sub-agent** incelemesi yapti →
**12 sorun bulundu, 12'si kapatildi** (deniz yuzeyi atlamasi, kalite degisiminde
bellek sizmamasi vb.).
**Kurallar:**
- Istem bagimsiz olmalı: "Kodda ne var?" degil, **"Bu kod hangi girdide kacar?"** sorusu
- Bulgular **tek tek** kapatilir; "duzeltildi" denip gecmez (kanit gerekir)
- Ayni modelin ayni baglamda kontrolu **denetim degildir**
- Sablon: `templates/ikinci-goz-istemi.md`

## 7. KOK NEDEN — canli belirti
**Gerekce (olculdu):** Opus canli siyah ekrani **NaN enjeksiyonu ile yeniden uretip**
bulgu yerlestirdi (bloom'un gecersiz piksele yayilmasi) → bloom oncesi **temizlik
pass'i** + iki kaynagin duzeltilmesi → yeniden dagitildi.
**Adimlar:**
1. Belirtiyi **yeniden uret** (deterministik ise daha iyi)
2. **Kok nedeni** bul: hangi deger, hangi yerde bozuluyor? (bulan iki kaynagi duzelt)
3. Duzelt + **yeniden dogrula** (belirti gitti mi, yan etim yarattı mi)
4. Gerekirse **canliya** don, dagit, canlida tekrarla
**Yasak:** Belirtiyi gizleyen yama (null kontrol ekleyip gecmek) — kok nedeni degil
belirtiyi susturur; ayni hata 3 hafta sonra baska yerde uretir.

## 8. KAPI KURALI (olculemeyen gecis sayilmaz)
Bir kontrol **olculemediyse** "gecildi" sayilmaz — "EKSIK"tir. Bu kural bizim projede
zaten var (kapHaklar/kapLisans: "olculemeyen kapi gecmis sayilmaz"). Opus 5.5 yapisinda
aynisi: yukleme hatasi olmadan "calisiyor" denmez.

## 9. DEPLOY SONRASI DOGRULAMA
Opus uc proje icin CDN/Cloudflare Pages/domain/sertifika/cache yenileme yapti ve
**canliya cikti**. Kural: teslim hedefi canliysa → canlada dogrula; canli hatayi
7. adimla kapat; teslim notuna **canli dogrulama kaydini** ekle.

## 10. KANIT DOSYASI NEREDE?
| Kanit | Nerede |
|---|---|
| Kalite kapisi sonucu | `uretim/<is>/kalite.json` |
| Gorsel/medya kimligi | `Visuals/manifest.json` (sha1, boyut, model provenansi) |
| Is izi | `9-ISLEM-KAYITLARI/YYYY-MM-DD.md` |
| Yapisal olcum | `2-BELLEK/alanlar/<konu>/` (bu becerinin `scripts/` ciktisi) |
| Ekran goruntusu | is klasoru `mla-ekran/` ya da `outputs/` |
