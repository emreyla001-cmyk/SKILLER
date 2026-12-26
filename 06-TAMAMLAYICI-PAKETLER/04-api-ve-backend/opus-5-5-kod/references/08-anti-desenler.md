# 08 — Anti-desenler: taklit edilmemesi gerekenler ve benim olcum hatalarim

## A. TAKLIT EDILMEMESI GEREKEN YUZEYLER
| Opus ciktisi | Bizim durumumuz | Karar |
|---|---|---|
| 0 test dosyasi | 97 test dosyasi | **Kopyalama** — dogrulama repo disinda kaldi; bizde iceride kalmali |
| 5 throw (tüm proje) | 845 throw | **Kopyalama** — sunucu uygulamasinda savunma gerekli |
| 5 console.* | 324 console.* | **Kopyalama** — gelistirme gunlugu ile urun logu ayrilmali |
| %4 yorum | %11 yorum | Bizim oranimiz daha iyi; **koru** |
| 2 endpoint, 12 boundary | 155 endpoint, 486 boundary | **Kopyalama** — biz sunucu uygulamasiyiz |
| 0 TODO | 0 TODO | **Ayni — koru** |

## B. OLCUM YANLIS POZITIFLERI (kendi hatalarim — 19.10.2026)
1. **`git diff HEAD` +/- satirlarini "ozellik silinmis" saydim.** Gercekte bunlar kod
   blogunun *yeniden yazilmis* hali. Bu hatayla **3 yanlis pozitif** urettim; iki "engel"
   gercekte yoktu. **Duzeltme:** iki dosyayi **bayt-bayt** karsilastir
   (`scripts/birlestirme-kontrol.js`).
2. **Iki dosyayi hic bayt-bayt karsilastirmadim.** `lib/kuyruk-motoru.js` gercek depoda
   **ayni** (sha256 `CE9AD3C5…`) ama "geri alma riski" ilan edildi. Ders: once aynilik
   kontrolu, sonra fark analizi.
3. **Metin/regex taramasiyla davranis olcmek.** "0" cikan bir taramayi "temiz" saymak.
   Ders: metin tarama **tarama/teshis** icindir; dogrulama **calistirarak** olur.
4. **Iki ayri denetim turunda fixture hatasi yaptim** (asset ≥2, license ≥3 kurallari)
   → 2 tur kayip. Ders: fixture'i **canli koda** bakarak kur, tahmin etme.
5. **Ic ice tırnakli PowerShell komutu** (`node -e '...'`) → 1 tur kayip. Ders: betik
   dosyasina yaz, calistir.
6. **Olcum aracinin kendi hatasini bulgu saymak.** `birlestirme-kontrol.js` once HEAD'e
   gore calisiyordu; duzeltilince 3 "engel" 1'e indi.

## C. GENEL KODLAMA ANTI-DESENLERI
- "Duzeltildi" deyip **yeniden calistirmadan** gecmek → kanitsiz.
- Test **yazmadan** "calisiyor" deme → olcum yok.
- Ayni hata 2. kez → **yaklasimi degistir**; 3. kez → dur, varsayimlari yaz.
- Olcum aracini **guvenilmez** oldugunda ciktiya guvenme → once araci dogrula.
- Bir ajanin "bitti" mesaji → **diskteki izi** dogrula (dosya, test cikti, commit).
- Ayni modele hem yazdirip hem onaylatma → **bagimsiz goz** kullan.
- Kodu calistirmadan "temiz kod" deme → **olc** (LOC/fonksiyon, throw, test).

## D. BU BECERIYI KISITLI KULLAN
- **Kucuk/tek dosyalik islerde** tam dongu gereksiz (1 dosya, 1 fonksiyon) → sadece
  KAPSAM + OLCUT + CALISTIR + OLC.
- **Yaratici/estetik islerde** kabul olcutu "ne gorunecek" olur, "hangi komut" degil →
  `04-kabul-olcutleri.md` §1 notu.
- **Arastirma-only islerde** kod dongusu degil, kaynak dogrulama.
- **Uretim ortaminda** (canliya cikis, silme) → insan onayi kapisini **asla** gecme.
- **Yeniden yazma/refactor** → once **etki analizi** (`change-impact`), sonra bu dongu.
