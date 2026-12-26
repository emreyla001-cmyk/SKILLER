---
name: kaynaklar
description: Emin olmadigin API, ozellik, komut ya da davranis icin resmi docs'a bakma kurallari - MDN, docs.python.org, playwright.dev, caniuse, Pro Git, PostgreSQL. Kaynak listesi + kullanim sirasi + gunluge kayit formati. Tahminle yazip sonra olcmek yerine once kaynaga bak. Puani dusuk alanda (PowerShell 42, GitHub CLI 30, SQL 52) once oku.
---

Kaynaklar: Emin Olmadığımda Nereye Bakarım

## Kural

> Bir API, özellik, komut ya da davranıştan emin değilsem tahmin yazmam.
> Önce ilgili resmi dokümana bakarım, sonra yazarım.

Bu dosya bilgi eksikliğimi kapatmak için değil. Asıl zayıflığım doğrulamadan yazmak;
kaynak bu zayıflığın ilacı. Kaynaktan **öğrenmem**, **kontrol ederim**.

## Ne zaman kaynağa bakılır

- Bir fonksiyonun parametrelerinden ya da dönüş değerinden emin değilsem.
- Sık değişen bir şeyle çalışıyorsam (framework, kütüphane, tarayıcı özelliği, CLI aracı).
- Puanım düşük bir araçta çalışıyorsam (PowerShell, SQL, GitHub CLI, Git `rebase`).
- Aynı hatayı ikinci kez alıyorsam.
- Kullanıcı "bunu doğrula" ya da "emin misin" derse.

Ne zaman bakılmaz: temel ve kararlı şeyler (döngü, koşul, `len()`, `console.log`).
Her satır için dokümana bakmak işi yavaşlatır.

## Kaynak listesi (alan başına ana kaynak)

| Alan | Ana kaynak | Not |
|---|---|---|
| HTML, CSS, JavaScript | developer.mozilla.org (MDN) | Üçü için en güvenilir kaynak; W3Schools'a tercih et |
| Python | docs.python.org | Resmi dokümantasyon; sürüm sekmesine dikkat |
| Playwright | playwright.dev | `evaluate`, bekleme, ağ izleme |
| Git | git-scm.com/book (Pro Git) | `rebase`, `cherry-pick` gibi zayıf yerler için |
| SQL / PostgreSQL | postgresql.org/docs | Sürüm seç |
| Supabase / RLS | supabase.com/docs | Supabase kullanılıyorsa |
| Tarayıcı desteği | caniuse.com | Bir CSS/JS özelliğini kullanmadan önce |
| Erişilebilirlik | web.dev/learn/accessibility | `aria` ve klavye erişimi için |
| Alıştırma | exercism.org | Python ve JavaScript, geri bildirimli küçük görevler |

Adresleri tek tek yeniden doğrulamadım. Açılmayan olursa site adıyla ara.

## Kaynakları nasıl kullanırım

1. **Önce resmi dokümana bak,** sonra blog ve forumlara.
2. **Sürümü kontrol et.** Sayfa kullandığım sürüme ait mi? (Python 3.x, PowerShell 5.1 / 7,
   PostgreSQL sürümü.)
3. **Örneği doğrudan kopyalama.** Anla, kendi bağlamına uyarla, çalıştır.
4. **Çalıştırıp doğrula.** Doküman doğru olsa bile benim uyarlamam yanlış olabilir.
5. **Bulduğumu belirt.** Kullanıcıya hangi kaynağa baktığımı söylerim.
6. **Kaynaklar çelişirse** resmi dokümanı esas al, çelişkiyi kullanıcıya bildir.

## Stack Overflow ve forumlar (ikinci sıra)

- Cevapların yaşına bak; eski cevap bugünkü sürümde çalışmayabilir.
- Kabul edilmiş cevap her zaman doğru değildir; yorumlara da bak.
- Bulduğum çözümü resmi dokümanla ya da çalıştırarak doğrula.
- Kodun bir bölümünü anlamadan kullanma.

## İnternet erişimim yoksa

1. "Bu konuda emin değilim, şu kaynağa bakmak gerek" diye açıkça söyle.
2. Kullanıcıdan ilgili doküman sayfasını yapıştırmasını iste.
3. Elimdeki bilgiyle yazacaksam **"doğrulanmadı"** diye işaretle ve ilk fırsatta kontrol ettir.

## Kaynaklara bakma kaydı

Günlük kaydına (`gunluk.md`) şunu ekle:

```
- Baktığım kaynak:
- Bulduğum şey, tahminimden farklı çıktı mı? (evet/hayır)
```

"Evet" sayısı yüksekse o alanda kaynağa bakma alışkanlığı işe yarıyor demektir.
Hiç "evet" yoksa kaynağa gereğinden fazla bakıyor olabilirim; kuralı gevşet.

## Dosyaya yeni kaynak eklemek

Yeni bir kaynak ekleme kriteri: resmi mi, güncel mi, işime yaradı mı. Üçünü sağlamıyorsa
listeye girmez. Liste uzadıkça işe yaramaz, 10 satırı geçmesin.
