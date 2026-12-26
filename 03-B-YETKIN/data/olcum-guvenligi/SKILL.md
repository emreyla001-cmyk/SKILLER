---
name: olcum-guvenligi
description: Ölçüm ve denetim betiklerini yazarken hüküm gömme hatasını yakalar; "veriden türet" kuralını uygular. Bir araç script yazarken, "bu hata var mı" diye tarama yaparken, bir bulguyu kanıtlamak için betik üretirken veya bir ölçümün sonucunu yorumlarken kullan. Ayrıca metin/regex tabanlı taramaların neden sessizce yanlış çıktı verdiğini ve ne zaman çalıştırarak ölçmek gerektiğini açıklar.
---

# Ölçüm Güvenliği

Bir ölçüm aracı **ölçtüğü şeyi bozuyorsa ölçüm yapamaz.**

## Kural

> **Betik hüküm yazmaz, veriden türetir.**

Bir bulgu ancak ölçülen değişkenden üretilebilir. Script'in içine yazılmış
hüküm, ölçümü değil **niyeti** gösterir — ve niyet yanılabilir.

## NEDEN

8 Ekim 2026'da **11 kez yanlış alarm** ürettim. 11'inin de kökü aynıydı:
script'e sonucu elle yazmıştım.

| Betik | Elle yazılmış hüküm | Ölçümün dediği |
|---|---|---|
| `iddia-denetle.py` | `"Bu adlar main.py'de GECMIYOR"` | `Windsurf` = **3 kez geçiyor** |
| `yetki-kapisi.py` | `"komut çalıştıramaz"` | `actions/shell.py` **var**, `subprocess` kullanıyor |
| `yuzde-60-iddiasi.py` | `"%60 iddiasının dayanağı olabilir"` | Bulunan 3 klasör `node_modules/playwright/lib` — proje değil |
| `kesin-test.py` | `"iz var"` | 82 dosyanın hepsi ajan çalışma durumu |
| `kendi-cevabi-gunlukte.py` | `"NEZHA'nın cevabı kayıt dışı"` | `gunluk.py`'ye baktım, cevap `durum/voice.log`'daydı |

Ortak desen: **hüküm sabit metin, veri değişken.**

## Üç kural

### 1. Hüküm değişkenden gelsin

```python
# YANLIŞ — hüküm yazılmış, ölçüm onaylamaz
print("SONUC: 0 dosya, iddia yanlış")

# DOĞRU — hüküm veriden türetiliyor
print("SONUC: %d dosya, %d yazma çağrısı" % (n_dosya, n_cagri))
print("KARAR: " + ("IDDIA DESTEKLENIYOR" if n_dosya else "IDDIA DESTEKLENMIYOR"))
```

### 2. Arama kapsamını genişlet

Tek dosyada `grep` yapıp "yok" demek, o sembol başka modülde olabilir.

```python
# YANLIŞ — sadece main.py tarandı, shell_run actions/shell.py'de
for d in ("subprocess", "os.system"):
    print(d, main.count(d))

# DOĞRU — proje genelinde
for f in Path(".").rglob("*.py"):
    if "venv" in f.parts: continue
    ...
```

### 3. Deseni daralt, sonra doğrula

Geniş desen (`lib`) `node_modules/playwright/lib`'i de yakalar.

```python
# YANLIŞ — 3 yanlış pozitif
bulunan = list(KOK.rglob("lib"))

# DOĞRU — gerçek proje işaretleri, ve bulunanı tek tek sınıflandır
ISARET = ("pubspec.yaml", "pubspec.lock", "analysis_options.yaml", "gradlew")
```

## Sınıf kapsamı

Aynı metot adının farklı sınıflarda geçmesi **kopya değildir.**
`__init__` her sınıfta vardır.

```python
# YANLIŞ — dosyayı düz tarar, "kopya metot" der
for i, l in enumerate(lines):
    if re.match(r"\s*def (\w+)", l): adlar[l].append(i)

# DOĞRU — önce ait olduğu sınıfı bul
siniflar = [(i, m.group(1)) for i, l in enumerate(lines, 1)
            if (m := re.match(r"class\s+(\w+)", l))]
def hangi_sinif(satir): ...
```

## Ne zaman çalıştır, ne zaman oku

| Yöntem | Ne zaman | Güvenilirlik |
|---|---|---|
| **Çalıştır** | Davranış, akış, hata | ✅ tek güvenilir yol |
| **AST** | Sınıf kapsamı, çağrı grafiği | ✅ güvenilir |
| **Metin/regex** | Sadece varlık kontrolü | ⚠️ yanlış pozitif verir |
| **Tahmin** | Hiçbir zaman | ❌ 8 Ekim'de 11 kez yanlış çıktı |

> 8 Ekim: metin taraması 4 tur → **0 gerçek bulgu**. Çalıştırma 1 tur →
> **19 betik, 2 gerçek çökme.**

## Kendi aracını denetle

Yeni ölçüm aracı yazdıktan sonra **elle** şunları yap:

1. **Çıktıyı hesapla.** Her `print`'in içindeki sayı değişkenden mi geliyor?
   Sabit bir cümle görüyorsan hüküm gömülmüş demektir.
2. **Yanlış pozitifi dene.** Aracı **temiz** bir betikte koş. Uyarı üretirse
   araç gürültü üretiyor demektir — gürültü üreten araç gönderilmez.
3. **Yanlış negatifi dene.** Bildiğin bir hatayı kasten yarat, aracın bulmalı.
   Bulamıyorsa varlığına güvenme.
4. **Kendi hükmüyle karar verme.** Aracın çıktısı kendi içinde çelişiyorsa
   (`A sonucu` ve `B sonucu` ikisi de sabit) **araç bozuktur**, veri değil.

### Neden otomatik araç yok

8 Ekim'de bu beceri için bir doğrulayıcı yazdım. **16 betik üzerinde ölçtüm:**

| | |
|---|---|
| Bulgu | 12 |
| Gerçek pozitif | 5 |
| **Yanlış pozitif** | **7** |
| Doğruluk | **%42** |

`exit 1` döndürüyordu: 10 betikten 6'sı haksız yere başarısız işaretlenecekti.
**Ölçüm aracı haksız başarısızlık üretmez.** Silindi.

Bölüm başlığını (`SONUC`, `[2] KOPYA METOTLAR`) gerçek hükümden ayırmak
kelime eşleştirmeyle mümkün değil — dallanmış `if/else` içindeki meşru
hükümleri de yakalıyor.

**Bu beceri insana uygulanır, betiğe değil.**

## El yapımı tuzaklar

| Tuzak | Belirti |
|---|---|
| Alıntılama kaçması | `SyntaxError: unterminated string` → betik dosyası yaz |
| Dosya yolu hatası | `PermissionError: '.'` → boş `filepath` kaydı atla |
| `str.maketrans` kaçış | preflight "uzunluk eşit değil" → literal Türkçe yaz |
| 3'lü/2'li açma | `ValueError: too many values to unpack` |

## Preexisting

- `genel-kodlama` — dil hataları, alıntılama, kodlama
- `hata-ayiklama` — kök neden bulma sırası
- `iddia-dogrula` — iddiayı **kaynakla** denetleme (bu, **aracın kendisini** denetler)
