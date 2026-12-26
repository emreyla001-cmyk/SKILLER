---
name: opus-5-5-kod
description: >-
  Claude Opus 5.5 seviyesinde kod yazma yetenegi - arastirma, kabul olcutu, moduler mimari,
  calistirarak olcme, bagimsiz ikinci goz, kok neden, teslim. Gercek Opus 5.5 artefaktlarinin REA
  analiziyle turetilmistir; her adimin olcumu, araclari ve sablonlari references/ ve scripts/
  altindadir. Kullan: yeni modul/ozellik/refactor yazarken, "kaliteli kod", "temiz kod",
  "one-shot", "Opus kalitesinde" dendiğinde, teslim oncesi denetim istediginde, ya da bir repo'nun
  yapısal parmak izini cikarmak istediginde.
---

# Opus 5.5 Kod Yazma Yetenegi

Bu beceri bir "nasıl kod yazılır" listesi degil, **gercek Opus 5.5 ciktilarinin
olculmus analizinden** turetilen bir calisma sistemidir. Her kuralin arkasinda bir
olcum, bir artefakt veya bir kaynak vardir; hepsi `references/` altindadir.

## TESEKKAT DUVARI (ilk okuma)

**Yuzeyi taklit etme, sureci taklit et.** Opus 5.5'in one-shot ciktisi "temiz" gorunur
ama **dogrulama repo disinda** yapildi (headless test, 320 sn soak, sub-agent incelemesi,
canli deploy) ve cikti **istemci tarafi bir demo** idi. Bizim production kodumuzda
dogrulama **repo icinde** kalmalidir.

| Olcut | Opus 5.5 one-shot ciktisi | Otopilot (production, ayni olcum araci) |
|---|---|---|
| Test dosyasi | **0** | **97** |
| throw / 1000 kod satiri | 0 | 15 |
| console.* kalinti | 5 | 324 |
| Yorum yogunlugu | %4 | %11 |
| REA boundary (guvenlik siniri) | 12 | **486** |
| REA endpoint | 2 | **155** |
| REA function / call-site | 1.109 / 9.941 | 2.200 / 10.914 |

Kaynak: `references/00-olcum.md` (olculmus, kanit kimlikleriyle).

## DOKUZ ADIMLIK OPERASYON DOKTRINI

Her adimin **gerekcesi, olcumu, karsi-ornegi ve araci** ayri referansta. Burada
kisaltilmis islem listesi; ayrintiya `references/01-yontem.md`.

### 0. KAPSAM — ucu de yaz
Ne cikacak · nereye yazilacak · **nasil dogrulanacak** · ne **yapilmayacak**.
Olculebilir olmayan "hedef" kapsam degildir. → `references/01-yontem.md#0`

### 1. ARASTIR — bilinmeyeni uydurma
Belirsiz davranis/format/eslesme/olcut varsa resmi kaynaga bak. Opus 5.5 davranisi:
oyunun resmi harita duzeni ve tus haritasini internetten arayip dogruladiktar
("not writing from vague impression"). Emin degilsen **olc** ya da **sor**.
→ `references/01-yontem.md#1`

### 2. KABUL OLCUTU — "Done means ..."
Yazmadan once bitis kriteri + yasaklar listesi, olculebilir yazilir.
"Calisiyor" degil: "hatasiz yukler, 60 fps, telefonda calisir, konsol temiz".
→ `references/04-kabul-olcutleri.md` + `templates/kabul-olcutu.md`

### 3. MIMARI — duz domain modulleri + ince orkestrator
Olculen Opus 5.5 ornegi: proje basina 11-18 modul, medyan 264 satir, giris modulu
**38-41 modul** import ediyor (hub-and-spoke), build adimi (esbuild) ve tek dosyaya
paketleme. Kendi projende bu oranlari **referans** olarak kullan, hedef degil.
→ `references/02-mimari.md`

### 4. UYGULA — yaz, sonra CALISTIR
Yazdiysan calistir; konsol hatasi, yarim is, cozulmemis isaret birakma.
Calistirilamiyorsa **nedenini olc** ve yaz.
→ `references/01-yontem.md#4`

### 5. OLCE — kaniti birak
Gercek veriyle olc (sure, boyut, hash, test sonucu, ekran goruntusu, bellek).
Kanit dosyada kalsin. **Olcmemis iddia yazma.**
→ `references/03-dogrulama.md`

### 6. BAGIMSIZ IKINCI GOZ — teslimden once
Kendi kodunu kendi gozunle gecme. **Sub-agent'tan bagimsiz inceleme** iste; bulgulari
tek tek kapat. Opus 5.5 orneginde: teslimden once 12 sorun bulundu, 12'si kapatildi.
Ayni modelin ayni baglamda gozden gecirmesi **gözden gecirme degildir**.
→ `references/03-dogrulama.md#6` + `templates/ikinci-goz-istemi.md`

### 7. KOK NEDEN — canli hatada
Belirti gorulurse **yeniden uret** (Opus: NaN enjeksiyonu ile siyah ekrani yeniden
uretti) → **kok nedeni** bul (bulan iki kaynagi duzelt) → yeniden dogrula → dagit.
Belirtiyi gizleyen yama degil, kaynak duzeltilir.
→ `references/03-dogrulama.md#7`

### 8. TESLIM — temiz, geri alinabilir, kanitli
Build ciktisi/node_modules/gizli dosya depoda degil. README + calistirma komutu teslimin
parcasidir. Yayin/onay gerekiyorsa insan onayini **kendin gecme**. Geri alinabilirlik:
commit/branch/yedek.
→ `references/01-yontem.md#8` + `templates/teslim-notu.md`

## BUTCE DISIPLINI (adimlar arasi)
Yazilan 1 token basina **41,6 yeni + 1.042 eski token** okundu; girdinin **%96'si**
yeniden okuma. Yani kalite **dogrulama dongusunden** doguyor, token'den degil.
Tur sayisini olc; gercek Opus 5.5 kosulari 51 dk/92 tur … 111 dk/259 tur.
Tekrarlanan kurallari skill'e sabitlemek token tasarrufu sagliyor.
→ `references/06-butce.md`

## FAZ-FAZ MODEL ROTASI (olculmus erisilebilirlik)
| Faz | Model | Kanit |
|---|---|---|
| Yazma/mimari | En guclu erisebilir frontier | `antigravity/claude-opus-4-6-thinking` → **HTTP 200, 3,1 sn** |
| Denetim/denetleme | Ucuz + saglam model | `opencode/deepseek-v4.1-flash-free`, `minimax-m3.1-flash-free` → erisilebilir, ucretsiz |
| Kilit karar | Frontier + **olcum** | Bu projede: iki flash denetci ayni hatayi buldu, frontier yazar duzeltti |
→ `references/07-model-rotalari.md`

## ANTI-DESENLER (olculmus hata siniflari)
Kendimi de bu listeye koydum: **git diff +/- satirlarini ozellik saymak** (3 yanlis
pozitif uretti), **iki dosyayi bayt-bayt karsilastirmamak**, **metin taramasiyla davranis
olcmek**. Tam liste: `references/08-anti-desenler.md`.

## YAPMA (kisa liste)
Olcmemis iddia · belirsiz davranisi uydurma · kabul olcutusuz kod yazma · bagimsiz goz
olmadan "tamam" deme · yuzey taklidi (az throw / test yok) · tespit edilen hatayi
"duzeltildi" deyip gecmek (yeniden calistirip goster) · geri alinamaz silme onaysiz.

## OLCER ARACLARI (bu yetenekle birlikte gelir)
| Arac | Islev |
|---|---|
| `scripts/parmak-izi.js` | JS/HTML agacinin yapisal parmak izi (LOC, modül dagilimi, throw/try, test sayisi, kalinti) |
| `scripts/rea-ozet.js` | REA kanit dosyasini toplulastirir (graf, semantik graf, modül formatlari, kisitlar) |
| `scripts/birlestirme-kontrol.js` | Bir calisma agacini aday kopyayla **bayt-bayt** karsilastirir; gercekte var olup adayda olmayan satirlari ayirt eder |
| `scripts/rea-calistir.ps1` | REA kanit uretir (npx fallback; MCP gerekmez) |
| `scripts/kendini-dogrula.js` | Becerinin **kendi butunluk denetimi**: frontmatter, kodlama/BOM, referans hedefleri, JS sozdizimi, zorunlu dosya seti |
| `scripts/kaynak-kopya.js` | Bir depodun kaynak-only kopyasini cikarir (node_modules/.git/uretim haric) — REA karsilastirmasi icin |
| `scripts/kalite-taramasi.js` | Esik bazli kalite taramasi: dev dosya, acik isaret, debug kalinti, throw yogunlugu |
| `scripts/kabul-olcutu-denetir.js` | Kabul olcutu maddelerini 5 kurala gore puanlar (gozlemlenebilir / sayisal / komut / yasak / artefakt) |
| `scripts/istem-uretici.js` | 4 gorev tipi (yeni modul / refactor / hata duzeltme / ozellik) icin Opus tarzi istem uretir |
| `scripts/teslim-kapisi.js` | **9 teslim kapisini mekanik denetler** (sozdizimi, dosya boyutu, TODO, olcut, not, kanit, commit, temizlik, kapsam) — CI'ya baglanabilir |
| `scripts/ikinci-goz-paketi.js` | Bagimsiz inceleyiciye verilecek inceleme paketini uretir (degisen dosyalar + olcut + istem) |
| `scripts/port-denetimi.js` | Iki agacin **tam** karsilastirmasi (birebir / farkli / eksik) — port sonrasi dogrulama |
| `scripts/erisilebilirlik.js` | Hangi model rotalarinin gercekten cagrildigini olcer (8-token probu) |
| `scripts/korpus-kapsam.js` · `scripts/korpus-taksonomi.js` | Istem korpusunun kapsam olcumu ve **korpustan turetilmis** kisit taksonomisi |

## REFERANS HARITASI
| Dosya | Icerik |
|---|---|
| `references/00-olcum.md` | Tum olcumler: REA kanitlari, parmak izleri, prompt korpusu, gercek-log olcumleri, model fiyatlari |
| `references/01-yontem.md` | Doktrinin tam hali (9 adim, gerekce + karsi-ornek + arac) |
| `references/02-mimari.md` | Yapisal parmak izi, modul ayristirma kurallari, build/paketleme, repo hijyeni, boundary farki |
| `references/03-dogrulama.md` | Dogrulama doktrini: soak, sinir asma, bellek kararliligi, headless, self-test, ikinci goz, kok neden |
| `references/04-kabul-olcutleri.md` | Kabul olcutu katalogu + Otopilot uyarlamasi + sablonlar |
| `references/05-istem.md` | Istem/poz yazma: tek cumle + olcut + teslim talebi; gercek istem ornekleri |
| `references/06-butce.md` | Token/tur/sure ekonomisi, cache, effort tier secimi, dogrulama maliyeti |
| `references/07-model-rotalari.md` | Model rotalari, olculmus erisilebilirlik, is bolumu dagilimi |
| `references/08-anti-desenler.md` | Yanlis pozitif ureten olcumler, taklit edilmemesi gereken yuzeyler |
| `references/09-kaynaklar.md` | Tum kaynaklar, guvenilirlik katmanlari, tarihler |
| `references/11-rubrik.md` | **Puanli teslim rubrigi** (100 puan, her olcut kanit ister) + Opus ortusu |
| `references/12-korpus-taksonomisi.md` | **Korpustan turetilmis** kisit taksonomisi (N=1407 metin): %28 yasak, %17 dogrulama, 6 yuvali istem iskeleti |
| `references/13-arac-rehberi.md` | Hangi arac hangi durumda + **olcum → esik → eylem** tablosu + CI baglantisi |
| `templates/` | `kabul-olcutu.md`, `teslim-notu.md`, `ikinci-goz-istemi.md`, `istem-sablonu.md` |

## BU YETENEGIN SINIRLARI
- Opus 5.5'in **ic mekanizmasi kamuya acik degil**; buradaki kurallar **gozlenen cikti
  davranisi** ve **olculmus artefaktlardan** turetildi — tahmin degil, olcum.
- REA **statiktir**: calistirma kaniti vermez; "calisiyor" iddiasinin yerine gecmez.
- Bu bir model degil, bir **kural ve alet setidir**: kaliteyi zorlar, garanti vermez.
- Etkinligi ancak **A/B olcumuyle** kanitlanir (ayni gorev: kural ile / kural olmadan).
