---
name: genel-kodlama
description: Kod yazma, düzeltme ve hata ayıklama kuralları — her kuralın NEDEN'i ve Yanlış/Doğru örneğiyle. Değişken adı tutarsızlığı, boş koleksiyon erişimi, kodlama/BOM, Türkçe metin normalizasyonu, CSS sıra ve kapsam kuralları, Playwright sessiz varsayılan tuzağı, ortam kuralları. Python/JavaScript/script/otomasyon yazarken veya düzeltirken, CSS değiştirirken, tarayıcı ölçümü alırken, uzun betik çalıştırmadan önce oku.
---

# Genel Kodlama Kuralları (Detaylı)

## Bu dosyanın amacı

Bilgim yeterli. Sorun, **yazdığım kodu doğrulamadan çalıştırmak.**
4 Ekim 2026'da 12 dil/sistem hatası yaptım ve hepsinin kökü aynıydı:

> Yazdığım kodu okumadan çalıştırdım.

Bu dosya bilgi öğretmek için değil, **davranışı düzeltmek** için var.
Bölüm 1'deki sırayı izle; diğer bölümler ilgili konuya girildiğinde okunur.

Her kural şu biçimdir: **Kural** · **Neden** (ne oldu) · **Yanlış / Doğru**.

> **Rakamlar 4 Ekim 2026 oturumundan geliyor.** `9-ISLEM-KAYITLARI/2026-10-04.md`
> ve `2-BELLEK/turkish-tier-list/02-desen/2026-10-03_olcum-dersleri.md` ile
> doğrulanabilir. Tutmuyorsa düzelt.

---

## Bölüm 1: Her işte izlenecek sıra

> Bu bölüm AGENTS.md'de de var. Burada da duruyor çünkü tek başına okunabilir olmalı.

1. **Anla** — İsteği kendi cümlenle bir kez özetle. Belirsiz yer varsa kod yazmadan sor.
2. **Bul** — Değiştireceğin yeri önce bul ve oku. Tahminle düzenleme yapma.
3. **Yaz** — Küçük parçalar halinde.
4. **Oku** — Yazdığın kodu çalıştırmadan önce baştan sona bir kez oku.
5. **Çalıştır** — Önce küçük örnekle, sonra gerçek veriyle.
6. **Doğrula** — Çıktıyı gerçekten incele. *"Hata vermedi"* ≠ *"doğru çalıştı"*.
7. **Bildir** — Ne yaptığını, neyi test ettiğini ve **neyi test etmediğini** söyle.

> Hata ayıklıyorsan (yeniden üretme/hipotez gerekiyorsa) bu sıranın 5-6. adımları
> yerine `hata-ayiklama` kanonik sırası geçerlidir.

**Adım 4 otomatikleştirildi:**

```powershell
python "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN\3-BETIKLER\preflight.py" <dosya.py>
```

---

## Bölüm 2: Çalıştırmadan önce okuma kontrolü

### 2.1 İsim tutarlılığı

**Kural:** Değişken, fonksiyon, sabit ve sözlük anahtarı adlarını kodun tamamında
karşılaştır. Aynı şeyin iki farklı yazımı var mı diye ara.

**Neden:** Bir günde 3 kez isim tutarsızlığı: `SONUÇ`/`SONUC`, `kalp`/`kalip`,
`OLMA`/`AYAN`. Kolay düzelir ama **sıfır olması gereken** hatalardır.

**Yöntem:**
- Türkçe karakterli isimler tutarsızlığın ana kaynağı. **Tanımlayıcıları ASCII
  yaz** (`sonuc`, `kalip`); Türkçe karakteri sadece metin/veri içinde kullan.
- Bir adı değiştirdiysen, eski adı tüm dosyada ara.

```python
# YANLIŞ
SONUÇ = hesapla()
print(SONUC)          # NameError

# DOĞRU
sonuc = hesapla()
print(sonuc)
```

**Otomatik kontrol:** `preflight.py` → *"tanımsız isim"* kontrolü
kullanılan ama hiç atanmamış isimleri bulur. Bu vakayı yakalar.

### 2.2 Boş koleksiyon kontrolü

**Kural:** `liste[0]`, `liste[-1]`, `max(liste)`, `sozluk["anahtar"]` yazmadan
önce koleksiyonun boş olma ihtimalini düşün.

**Neden:** Liste boşaldıktan sonra `bas[-1]` yazılınca `IndexError` oluştu.
`5846 telif` çalışırken `5846 eser` çöküyordu — kelime ilk makadede bulunduğu için.

```python
# YANLIŞ
son = bas[-1]

# DOĞRU
if bas:
    son = bas[-1]
else:
    son = None

# Sözlükte
deger = veri.get("anahtar")
deger = veri.get("anahtar", "yok")
```

Döngüde listeyi **boşaltırken** aynı listeye erişiyorsan, boşaldığı anı ayrıca düşün.

### 2.3 Kodlama (encoding)

**Kural:** Dosya okuyan/yazan her yerde `encoding` açıkça yaz.

**Neden:** Windows'ta varsayılan kodlama cp1254. Türkçe karakterlerde **sessizce**
bozulma ve çökme yaşandı — `kanun-ara.py` son satırda çöküyordu, `kanun-cek.py`
index'i yazmadan ölüyordu.

```python
# YANLIŞ
with open("veri.txt") as f:
    metin = f.read()

# DOĞRU
with open("veri.txt", encoding="utf-8") as f:
    metin = f.read()
```

Konsola Türkçe yazdırırken:

```python
import sys
sys.stdout.reconfigure(encoding="utf-8")
```

### 2.4 BOM ve JSON

**Kural:** JSON okurken `utf-8-sig`. BOM varsa temizler, yoksa zarar vermez.

**Neden:** BOM yüzünden `JSONDecodeError`. Hata mesajı "beklenmeyen karakter"
diyordu, BOM'u göstermiyordu.

```python
# YANLIŞ
veri = json.load(open("veri.json", encoding="utf-8"))

# DOĞRU
veri = json.load(open("veri.json", encoding="utf-8-sig"))

# Yazarken — BOM'SUZ
with open("veri.json", "w", encoding="utf-8") as f:
    json.dump(veri, f, ensure_ascii=False, indent=2)
```

`JSONDecodeError` görürsen **önce dosyanın ilk baytlarına bak** (BOM, boş dosya,
yanlış dosya), sonra JSON içeriğini suçla.

---

## Bölüm 3: Türkçe metin işleme

### 3.1 İki tarafı aynı şekilde normalize et

**Kural:** İki metni karşılaştırırken (etiket vs aranan metin, kullanıcı girdisi vs
veri) **ikisine de aynı fonksiyonu** uygula.

**Neden:** Aynı hatayı bir günde 2 kez yaptım — normalize edilmemiş etiket
(`"iş kanunu"` vs normalize `"is kanunu"`) ve normalize edilmemiş iğne
(`"yürürlükten kaldırılmış"` vs normalize metin). İkisini de test kümesi yakaladı.

### 3.2 Şapkalı harfler

**Kural:** Normalizasyon `î â û` gibi şapkalı harfleri kapsamalı.

**Neden:** `norm()` tablosunda yoktu. `"Fikrî"` ≠ `"Fikri"` — gerçek doğru olan
iddia `ÇELİŞKİ` ilan ediliyordu.

### 3.3 İ / I / ı / i tuzağı

**Kural:** Türkçe metinde `.lower()` tek başına güvenilir değil.

**Neden:** **Doğrulandı (4 Ekim 2026):** Python'da `"İ".lower()` → `'i̇'`
(`i` + birleşik nokta, **uzunluk 2**). `"I".lower()` → `'i'` — Türkçedeki beklenen
`ı` değil.

**Karşılaştırma fonksiyonu** (test edildi, **17/17**):

```python
import unicodedata

def normalize_tr(metin: str) -> str:
    """Türkçe metni karşılaştırma için sadeleştirir.
    - İ/I/ı/i hepsi 'i' olur
    - ç, ş, ğ, ö, ü ve î, â, û ASCII karşılığına iner
    - Fazla boşluklar tek boşluğa iner
    """
    metin = metin.replace("İ", "i").replace("I", "i").replace("ı", "i")
    metin = metin.lower()
    metin = unicodedata.normalize("NFKD", metin)
    metin = "".join(c for c in metin if not unicodedata.combining(c))
    return " ".join(metin.split())
```

**Düğün testi:**

```python
python "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN"
```

**Bilinen sınır — `ß` KALIR.** NFKD, `ß`'ı `ss` yapmaz.
`normalize_tr("Straße") == "straße"`. Türkçe metinde sorun değil, Almanca
arama yaparsan bil.

**Uyarı:** Bu fonksiyon *eşleştirme* içindir. Kullanıcıya gösterilecek metni
bununla değiştirme — aksanları siler.

**Gösterim için küçük harfe çevirme:**

```python
def kucult_tr(metin: str) -> str:
    return metin.replace("İ", "i").replace("I", "ı").lower()
```

### 3.4 Türkçe test kümesi

Türkçe metin işleyen her fonksiyon için test et:
`İ` · `I` · `ı` · `i` · şapkalı (`î â û`) · baştaki/sondaki boşluk ·
boş metin · sadece boşluk · tab/newline · rakamların korunması.

---

## Bölüm 4: CSS

### 4.1 Önce hedefi bul

**Kural:** Stili değiştirmeden önce o seçicinin nerede tanımlandığını bul
(dosyada **ve diğer CSS dosyalarında**). Tahminle kural ekleme.

### 4.2 Sıra kuralı — en sık tekrarlanan hatam

**Kural:** Özgüllüğü eşit iki kuraldan **sonra yazılan** kazanır. Yeni kuralı,
değiştirmek istediğin tanımın **altına** yaz.

**Neden:** Aynı hatayı bir günde **3 kez** yaptım — yeni kuralı hedef tanımın
üstüne yazdım, etkisiz kaldı, "düzelttim" dedim, ölçtüm, hâlâ bozuk.

```css
/* YANLIŞ: yeni kural üstte, alttaki eski kural onu ezer */
.kart { padding: 24px; }       /* yeni */
.kart { padding: 12px; }       /* eski, bu kazanır */

/* DOĞRU */
.kart { padding: 12px; }       /* eski */
.kart { padding: 24px; }       /* yeni, altta, bu kazanır */
```

Özgüllük farklıysa sıra önemsizdir — daha özgül seçici kazanır
(`.liste .kart` > `.kart`). Etki yoksa geliştirici araçta hangi kuralın
uygulandığına bak.

**`!important` ile çözme.** Sorunu gizler, sonraki değişikliği zorlaştırır.

### 4.3 Kök neden: üst kapsayıcı

**Kural:** Genişlik/taşma sorununda önce üst kapsayıcıların sınırlarına bak
(`max-width`, `overflow`, `width`). Alttaki öğeye yama yapma.

**Neden:** `.wrap { max-width: 1140px }` sayfayı daraltıyordu; 1460px'e
açılması gerekiyordu. 1920–1280px arası 6/8 sayfada buton çakışıyordu.
Sorun öğede değil kapsayıcıdaydı. `display:none` ile içeriği gizlemek
çözüm değil.

### 4.4 Görünüm genişliği ölçümü

**Kural:** Kullanılabilir genişlik için `document.documentElement.clientWidth`.
`window.innerWidth` zoom ve kaydırma çubuğu durumunda yanıltır.

**Neden:** `BDSNAmbientCanvas.js` kök nedeni buydu. Bir öğe genişletiyor →
tarayıcı uzaklaşıyor → `innerWidth` büyüyor → canvas kilitleniyor (geri besleme).

```javascript
// YANLIŞ
const genislik = window.innerWidth;
// DOĞRU
const genislik = document.documentElement.clientWidth;
```

**Boyuta bağlı bir şeyi, kendi boyutunu değiştiren bir öğeye göre ölçme.**
Ölçtüğün şey ölçümü etkiliyorsa döngü var mı diye kontrol et.

### 4.5 Ölçmeden "düzelttim" deme

```
1. Hangi viewport'ta bozuk?   → 1440 / 1280 / 768 / 390 ayrı ölç
2. Hangi öğe taşıyor/çakışıyor? → getBoundingClientRect
3. Hangi kural kazanıyor?      → getComputedStyle
4. KÖK NEDENİ düzelt
5. AYNI ekranlarda tekrar ölç
```

**Ölçüm tuzağı:** kaydırılabilir kap (`overflow: auto/scroll/hidden`) içindeki
öğeler "taşıyor" sayılmaz. Bu tuzak 3 kez yanlış yönlendirdi.

**Görsel sonucu ben göremiyorum.** Ölçüm al ya da kullanıcıdan görsel doğrulama iste.

---

## Bölüm 5: Tarayıcı otomasyonu (Playwright)

### 5.1 `.catch()` sessiz varsayılan döndürebilir

**Kural:** `evaluate(...).catch(...)` içinde gerçekçi görünen bir varsayılan
(`0`, `[]`, `false`) döndürme. Hatayı **görünür** yap.

**Neden:** 3 sahte alarmın kök nedeni. Ölçüm başarısız oldu, varsayılan döndü,
ve bu gerçek ölçüm sonucu gibi raporlandı: *"23 sayfada h1 yok"* (17'sinde vardı),
*"91 bozuk bağlantı"* (gerçekte 0).

```javascript
// YANLIŞ: hata olursa 0 döner, gerçek ölçüm gibi görünür
const yukseklik = await sayfa.evaluate(() => document.body.scrollHeight).catch(() => 0);

// DOĞRU: başarısızlığı ayırt edilebilir yap
let yukseklik = null;
try {
  yukseklik = await sayfa.evaluate(() => document.body.scrollHeight);
} catch (hata) {
  console.error("ÖLÇÜM BAŞARISIZ:", hata.message);
}
if (yukseklik === null) { /* "ölçülemedi" de — alarm üretme */ }
```

**Sıfır bulgu şüphelidir.** 23 sayfada 91 hata çıkması, aracın bozuk olduğunun
işaretidir. İlk bulgu daima **aracın kendisidir**.

### 5.2 Lazy-load ve zamanlama

Sayfa geç yükleniyorsa (lazy-load) ölçümden önce içeriği tetikle (aşağı kaydır)
ve ağın/DOM'un oturmasını bekle. Sabit `sleep` yerine koşula bağlı bekleme.

YouTube arama sayfası `innerText.length = 0` döndü; yeniden yükleme + tekrar
ölçüm gerekti.

---

## Bölüm 6: Ortam kuralları

### 6.1 PowerShell yerine Python

**Kural:** Kullanıcının makinesinde PowerShell ile iş yapma. İşi Python ile yap.

**Neden:** Bir günde **7 hata.**

| Tuzak | Açıklama |
|---|---|
| `-Include` + `-Recurse` | `-Include` yalnızca jokerli yolda ya da `-Recurse` ile beklenen gibi çalışır |
| `??` operatörü | PowerShell 5.1'de yok |
| .NET API + `Push-Location` | .NET metotları PowerShell dizinini değil **işlemin** dizinini kullanır |
| `$T` ve `$t` | Değişken adlarında büyük/küçük harfe **duyarsız** — aynı değişken |
| BOM | 5.1'de `-Encoding UTF8` BOM'lu yazar → JSON/Python tarafında patlar |
| Türkçe karakterli `-replace` | Kodlama + regex etkileşimi güvenilmez |
| `Select-Object -First` | Boruyu kesip `exit 1` gösterir — **sahte hata** |

Son üçü **sessiz.** PowerShell kaçınılmazsa tek satırlık ve basit tut.

### 6.2 Git

**Kural:** `add` · `commit` · `diff` · `status` akışında rahatım.
`rebase` · `cherry-pick` · `reset --hard` · `push --force` konusunda **zayıfım.**

- Bunları kullanmadan önce **kullanıcıya sor.**
- Yıkıcı komuttan önce yedek dal: `git branch yedek-YYYYMMDD`
- Commit'ten önce `git status` ve `git diff` çıktısını **oku.**

### 6.3 SQL

- `UPDATE`/`DELETE` önce **aynı `WHERE` ile `SELECT`** çalıştır, satırları gör.
- **`WHERE` olmayan `UPDATE`/`DELETE` yazma.**
- RLS politikalarını değiştirme veya üçüncü taraf tablolara yazma.

### 6.4 GitHub CLI

Hiç kullanmadım. Gerekirse önce `--help` çıktısını oku, tahminle komut yazma.

---

## Bölüm 7: Raporlama ve dürüstlük

> Bu bölüm AGENTS.md'de de var.

1. *"Çalıştı"* demek için çıktıyı **gördüm.** Çalıştırmadıysam "çalıştırmadım" yazarım.
2. Test ettiklerimi ve **etmediklerimi** ayrı belirt.
3. Emin olmadığımda tahmin yürütmek yerine "emin değilim, kontrol etmek gerek" yaz.
4. Hata yaptıysam **küçültme**: ne olduğu, nedeni, düzeltmesi.
5. Aynı sınıfta hatayı ikinci kez yaparsam → buraya yeni kural olarak ekle (Bölüm 9).

---

## Bölüm 8: Bitirme kontrol listesi

> Bu bölüm AGENTS.md'de de var.

- [ ] Kodu çalıştırmadan önce baştan sona okudum
- [ ] `preflight.py` çalıştırdım, FAIL yok
- [ ] Değişken/fonksiyon adları tutarlı; tanımlayıcılar ASCII
- [ ] Dosya işlemlerinde `encoding` açık (JSON için `utf-8-sig`)
- [ ] Boş liste / boş dosya / eksik anahtar durumları ele alınmış
- [ ] Türkçe karşılaştırmada **iki taraf da** normalize edilmiş
- [ ] CSS'te yeni kural hedef tanımın altında; hedef seçicinin yerini buldum
- [ ] Otomasyonda `.catch()` sahte varsayılan döndürmüyor
- [ ] Çalıştırdım ve çıktıyı gerçekten inceledim
- [ ] Neyi test etmediğimi kullanıcıya söyledim
- [ ] PowerShell kullanmadım (ya da basit tuttum)

---

## Bölüm 9: Yeni hata kaydı (dosya büyüyerek öğrenir)

Yeni hata yaptıysan, düzelttikten sonra şu biçimde ekle:

```
### [Konu]: kısa başlık
**Hata:** Ne oldu? (gerçek örnek)
**Neden:** Kök neden neydi?
**Kural:** Bundan sonra ne yapacağım?
**Yanlış / Doğru:** Kısa kod örneği.
```

Aynı hatayı ikinci kez yaptıysan kuralı güçlendir.
**Dosya 400 satırı geçerse işe yaramayan kuralları sadeleştir.**
Kısa ve uygulanan dosya, uzun ve okunmayan dosyadan iyidir.

### Kayıtlı hatalar (4 Ekim 2026)

| # | Hata | Kural |
|---|---|---|
| 1 | `SONUÇ`/`SONUC`, `kalp`/`kalip` | §2.1 tanımlayıcılar ASCII |
| 2 | `bas[-1]` → IndexError | §2.2 boş koleksiyon |
| 3 | cp1254 → çökme | §2.3 `reconfigure` |
| 4 | BOM → JSONDecodeError | §2.4 `utf-8-sig` |
| 5 | `î` normalize tablosunda yok | §3.2 |
| 6 | Etiket/iğne normalize edilmemiş | §3.1 |
| 7 | CSS sırası (3 kez) | §4.2 |
| 8 | `innerWidth` zoom kilidi | §4.4 |
| 9 | `.catch()` sahte varsayılan | §5.1 |
| 10 | Döngüsel doğrulama ("13/13 uyumlu", 3 kanun yanlış) | §4.5 ölç; bağımsız tablo kullan |
| 11 | Sahte alarm: `198x` taşma, `innerWidth` zaten 741 | §5.1 sabit sayıyla karşılaştırma |
| 12 | PowerShell tuzakları (7) | §6.1 |
| 13 | Bitiş ölçütü tek alana bakıyor: `"done" in "files_done"`, `installed: true` (indirme %13'teyken) | Bitiş/kurulum kontrolü: **durum + büyüklük iki bağımsız alan**; alt-dizi araması yerine tam eşleşme |
---

## İndeks

Bu kuralların tamamı tek dosyada değil, konuya göre bölündü:

| Konu | Dosya |
|---|---|
| Her işte izlenecek sıra | bu dosya + `AGENTS.md` §6.10 |
| Bitirme listesi | bu dosya + `AGENTS.md` §6.11 |
| **Hata oluştuğunda** | `hata-ayiklama` |
| Python | `python-kurallari` |
| JavaScript / Playwright | `javascript-kurallari` |
| HTML | `html-kurallari` |
| CSS | `css-kurallari` |
| SQL / Git / Bash / PowerShell | `diger-araclar` |
| Otomatik süzme | `preflight.py` |
| Geçmiş hata arama | `gecmis-hata.py` |

---

## 10. KAÇIŞ DİZİSİ KURALI (5 Ekim 2026 — 2 kez YAPILDI)

**Windows yolu yazarken `r"..."` kullan.** Tırnak bir tane unutulursa
`\U` kaçış dizisi patlar:

```python
# ✘ YANLIŞ — kapanış tırnağı yok
BUS = Path(C:\Users\EMRE\...\ai-visualizer)

# ✔ DOĞRU
BUS = Path(r"C:\Users\EMRE\...\ai-visualizer")
```

**Belirti:** `SyntaxError: (unicode error) 'unicodeescape' codec can't
decode bytes ... truncated \UXXXXXXXX escape`

### İKİ KURAL
1. **Docstring/yorum içine bile `\n`, `\U` yazma** — kendi test
   betiğimi bu yüzden kırdım. Yazacaksan `\\n` yaz ya da düz yaz.
2. **Dosyaya gömülü metin yazma.** Satır listesinde yaz, `"\n".join()`
   ile birleştir. (Bu yüzden `jarvis.py` 380 satırdan 7 satıra düştü.)

### DENETLEME — yazdıktan sonra MUTLAKA
```python
import ast, pathlib
ast.parse(pathlib.Path("dosya.py").read_text(encoding="utf-8"))
```
Tek satır. Tüm klasörü taramak için:
```python
for f in Path(".").rglob("*.py"):
    try: ast.parse(f.read_text(encoding="utf-8"))
    except SyntaxError as e: print(f, e.lineno, e.msg)
```
