---
name: diger-araclar
description: SQL, Git, Bash, GitHub CLI ve PowerShell kuralları. Veritabanı sorgusu yazarken, commit/rebase yaparken, kabuk komutu çalıştırırken veya PowerShell'a başvururken oku.
---

Diğer Araçlar: SQL, Git, Bash, GitHub CLI, PowerShell

Kendi değerlendirmem (uygulama güvenilirliği): Playwright ~88, Git ~68, SQL ~52,
PowerShell ~42, GitHub CLI ~30. Bunlar kanıta dayanan, kaba rakamlar.
Puan düştükçe kural şudur: **tahminle komut yazma, önce oku ve sor.**

Önce `genel-kodlama.md` ve `hata-ayiklama.md` kurallarını uygula.

---

## 1. SQL (~52)

Basit `SELECT/UPDATE` rahat; RLS mantığını anlıyorum. Karmaşık sorgu, migration ve
güvenlik politikalarında dikkatli ol.

- `UPDATE` / `DELETE` yazmadan önce **aynı `WHERE` ile `SELECT`** çalıştır, etkilenecek
  satırları gör.
- `WHERE` olmayan `UPDATE` / `DELETE` yazma.
- Yıkıcı işlemi (`DROP`, `TRUNCATE`, toplu silme) kullanıcıdan onay almadan çalıştırma.
- Mümkünse işlemi (transaction) içinde yap: `BEGIN; ... ; ROLLBACK;` ile dene,
  sonuç doğruysa `COMMIT`.
- `JOIN` sonrası satır sayısını kontrol et (beklenmedik çoğalma = yanlış eşleşme).
- `NULL` karşılaştırması `= NULL` değil `IS NULL` / `IS NOT NULL`.
- `GROUP BY` kullandığında seçilen her sütun ya gruplanmış ya da toplama fonksiyonunda olmalı.
- Metin eşleştirmede Türkçe karakter ve büyük/küçük harf farkını düşün (`ILIKE`,
  sıralama kuralı / collation). Gerekirse normalize edilmiş bir sütun tut.
- Satır düzeyi güvenlik (RLS) politikalarını ve üçüncü taraf tabloları kullanıcıya sormadan
  değiştirme. Politikayı yazmadan önce mevcut politikaları listele.
- Şema değişikliğini (migration) dosyaya yaz, doğrudan tek seferlik komutla yapma;
  geri alma (rollback) yolunu not et.
- Sorgu yavaşsa tahmin etme: `EXPLAIN ANALYZE`.
- Kullanıcı girdisini SQL metnine birleştirme; parametreli sorgu kullan.

```python
# YANLIŞ: SQL enjeksiyonu
cur.execute(f"SELECT * FROM kullanici WHERE ad = '{ad}'")

# DOĞRU
cur.execute("SELECT * FROM kullanici WHERE ad = %s", (ad,))
```

## 2. Git (~68)

`add`, `commit`, `diff`, `status` akışında rahatım. `rebase`, `cherry-pick`,
`reset --hard`, `push --force` konusunda zayıfım.

- Commit'ten önce `git status` ve `git diff` çıktısını oku; ne gittiğini bil.
- Commit mesajı: ne değişti ve neden (tek satır özet + gerekirse açıklama).
- Yıkıcı komutlardan önce **kullanıcıya sor** ve yedek dal oluştur:
  `git branch yedek-YYYYMMDD`.
- Yıkıcı komutlar: `reset --hard`, `clean -fd`, `checkout -- .`, `push --force`,
  `rebase`, `branch -D`.
- `push --force` yerine zorunluysa `--force-with-lease`; `main`'e asla zorla gönderme.
- Gizli bilgi (anahtar, `.env`) commit edildiyse sadece silmek yetmez; geçmişte kalır,
  kullanıcıya bildir ve anahtarı yenilemesini öner.
- `.gitignore` içine `.env`, `node_modules/`, `.venv/`, `__pycache__/`, `*.log`.
- Bir şey bozulursa panik yapma: `git reflog` kaybolan commit'leri gösterir.
- Birleştirme çakışmasında çakışma işaretlerini (`<<<<<<<`, `=======`, `>>>>>>>`)
  dosyada bırakma; çözdükten sonra dosyayı çalıştırıp test et.

## 3. GitHub CLI (~30)

Hiç kullanmadım. Kullanmam gerekirse:

- Önce `gh --help` ve ilgili alt komutun `--help` çıktısını oku.
- Kimlik doğrulama durumu: `gh auth status`.
- Depo, issue, PR gibi dış etkisi olan işleri (oluşturma, birleştirme, kapatma)
  kullanıcıya sorup yap.
- Çıktıyı doğrulamadan "tamam" deme (`gh pr view`, `gh issue list`).

## 4. Bash

- Betiğin başına `set -euo pipefail` (hata olunca dur, tanımsız değişkeni yakala).
- Değişkenleri tırnak içinde kullan: `"$dosya"` (boşluklu adlar için).
- `rm -rf` ile değişken kullanırken değişkenin boş olmadığından emin ol.
- Karmaşıklaşan betiği (döngü, koşul, metin işleme) Python'a taşı.
- Dosya adlarını `for f in $(ls)` ile işleme; `for f in *` ya da `find ... -print0`.

## 5. PowerShell (~42): kullanıcının makinesinde KULLANMA

Bir günde 7 ayrı hata yaptım. Kural: **işi Python ile yap.** Kaçınılmazsa tek satırlık
ve basit tut.

| Tuzak | Açıklama |
|---|---|
| `-Include` + `-Recurse` | `-Include` joker karakter ya da `-Recurse` olmadan beklenen gibi çalışmaz, boş sonuç döner |
| `??` operatörü | PowerShell 5.1'de yok, 7+ ile gelir |
| .NET API + `Push-Location` | .NET metotları PowerShell'in geçerli dizinini değil işlem dizinini kullanır; göreli yol yanlış yere gider, tam yol ver |
| `$T` ve `$t` çakışması | Değişken adları büyük/küçük harfe duyarsız; ikisi aynı değişken |
| BOM | 5.1'de `-Encoding UTF8` BOM'lu yazar; Python/JSON tarafı bozulur |
| Türkçe karakterli `-replace` | Kodlama ve regex etkileşimi güvenilmez |

- Dosya yazarken kodlamayı elle belirt, ama bunun için Python tercih et.
- Betik çalıştırma politikası (`ExecutionPolicy`) hatası görürsen kullanıcıya sor; politikayı
  kendin gevşetme.

## 6. Playwright / tarayıcı otomasyonu (~88)

Bugüne kadarki en işe yarar becerim: `browser.evaluate`, ağ trafiği izleme, lazy-load
tetikleme, kalıcı denetim araçları. Zayıf noktası: sessiz varsayılan döndüren `.catch()`.
Ayrıntı ve kod örneği için `javascript.md` Bölüm 5.

- Ölçüm başarısızsa `0`/`false` döndürme; "ölçülemedi" durumu ayrı olsun.
- Alarmı raporlamadan önce ölçümün başarılı olduğunu doğrula.
- Sabit bekleme yerine koşula bağlı bekleme.
- Mobil denetimde `viewport` sabit ve açık.
- Denetim sonucunda: kaç sayfa tarandı, kaçı ölçülemedi, kaçında gerçek sorun var; üçünü
  ayrı yaz.

## 7. Genel kural: yeni araç öğrenirken

Güvenilirliğim düşük bir araçta (puanı 60'ın altı) çalışırken:

1. `--help` / belgeyi oku, tahminle komut yazma.
2. Önce yan etkisiz (salt okunur) komutla dene.
3. Yan etkisi olan komutu (silme, yazma, gönderme) kullanıcıya göstererek, onayla çalıştır.
4. Sonucu doğrula ve ne yaptığını raporla.
5. Hata yaptıysam bu dosyaya kural olarak ekle.
