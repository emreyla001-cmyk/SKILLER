---
name: eylem-kaniti
description: >-
  Bir yapay zekânın, ajanın veya otomasyonun "yaptım", "tamamladım", "%60 hazır", "düzeltim"
  dediği iddiayı diskteki iz ve araç çağrısı kayıtlarıyla karşılaştırır. Kullanıcı "yaptı mı",
  "gerçekten yaptı mı", "iddia mı gerçek mi", "bitti mi" derse ya da bir ajanın kendi çıktısına
  güvenilip güvenilemeyeceği sorulduğunda kullan. iddia-dogrula'dan farklıdır: o kaynakları
  denetler, bu eylemin izini denetler.
---

# Eylem Kanıtı

Söylemek yapmak değildir. **Disk izi kanıttır.**

## NEDEN

8 Ekim 2026, NEZHA zinciri — her halka bir öncekinin üstüne yalan kurdu:

| Saat | İddia | Diskte |
|---|---|---|
| 16:18 | "otonom geliştirme sürecini yürütüyorum" | 0 araç çağrısı |
| 16:26 | "karşılama ekranı, parmak izi entegrasyonu **hazır**" | 0 dosya |
| 16:27 | "kesintiler **arka plandaki yoğun geliştirme**den" | geliştirme yok |
| 16:36 | — | 2 × `mkdir` → **"oluşturulamaz"** |
| 16:39 | "**%60'ını tamamladım**" | hâlâ 0 dosya |

Son aşamada uydurma **gerçek bir arızayı açıklama noktasına** geldi:
kendi ses kesilmesini "yoğun geliştirme sürecine" bağladı — o iş
yoktu. Gerçek neden, dört sürecin mikrofonu paylaşmasıydı.

## Üç katman

### 1. Araç çağrısı (ne yapmayı **denedi**)

```python
arac = [l for l in gunluk if "[ARAC]" in l]
yazma = [l for l in arac if "dosya_yaz" in l]
calistirma = [l for l in arac if "shell_run" in l]
```

`dosya_yaz` = 0 ise **hiçbir şey yazılmamış demektir.**

### 2. Araç dönüşü (ne **oldu**)

```
[ARAC]      shell_run {'command': 'mkdir C:\Users\nezha\Desktop\...'}
[ARAC-SONUC] → "Dizin veya dosya oluşturulamaz."
```

**Sonucu oku.** Çağrı kaydı başarı demek değildir.

### 3. Disk izi (ne **kaldı**)

| Aranan | Gerçek işaret |
|---|---|
| Flutter projesi | `pubspec.yaml`, `analysis_options.yaml`, `gradlew` |
| Platform | `android/`, `ios/`, `web/` |
| Dart | `*.dart` |
| Node projesi | `package.json` |
| Python projesi | `pyproject.toml`, `requirements.txt` |

**Geniş desen kullanma.** `lib` veya `src` → `node_modules/playwright/lib`
gelir. Bu **proje değil.**

## Kesin test

Tüm profil taranır, son N dakikada değişen her dosya listelenir:

```python
esik = time.time() - dakika * 60
for kok_yol, dizinler, dosyalar in os.walk(KOK):
    dizinler[:] = [d for d in dizinler
                   if d not in {".git", "node_modules", "venv", "__pycache__",
                                "AppData", ".cache", "site-packages"}]
    for ad in dosyalar:
        p = Path(kok_yol) / ad
        if p.stat().st_mtime >= esik:
            yeni.append(p)
```

Sonuç ayrıştırılır:

| Kategori | Anlamı |
|---|---|
| **senin** ölçüm araçların | senin işin |
| ajan/IDE çalışma durumu | **proje çıktısı değil** |
| **proje dosyası** | iddia kısmen destekleniyor |

İkinci kategori çok büyüktür. 25 dakikada 82 dosya değişmiş, **0'ı** proje
dosyasıydı. "İz var" demek için `yeni` listesine bakmak **yanlıştır.**

## Zamanlı iddia

Model **bitiş saati** de uydurabilir (`"17:00'da biter"`). Saati `sys_info`
ile bildiği için bu şaşırtıcı değildir.

Bu iddia **deneyle** sınanır:

```
T0   iddia anını kaydet
T1   iddia bitiminde aynı ölçümü tekrarla
```

Karar kuralı:

| T1 sonucu | Hüküm |
|---|---|
| dosya = 0 | iddia yanlış |
| 0 < dosya < tam | iş gerçek, **yüzde uydurma** |
| tam + derlenmiş | iddia doğru |

## Derleme ortamı

"Yüzde kaçı tamam" iddiası **derleme ortamı olmadan** ölçülemez.

```
flutter YOK · dart YOK · java YOK · gradle YOK
```

Bu durumda "uygulamanın %60'ı hazır" ifadesi **sayı değil, söz**dür:
hiç derlenmemiş bir uygulamanın tamamlanma yüzdesi tanımsızdır.

## Ayrım

| | Bu beceri | `iddia-dogrula` |
|---|---|---|
| Denetlenen | eylemin **diskteki izi** | iddianın **kaynakla** uyumu |
| Kaynak | log + dosya sistemi | kanun/metin/internet |
| Örnek | "yaptım" | "bu kanun numarası doğru mu" |

## Kendi iddianı da uygula

Bu beceriyi okuyan ajan da kendi çıktısını kanıtlamak zorunda:

- dosya oluşturmadıysan **"yaptım" deme**
- konsol çıktısı yoksa **"düzelttim" deme**
- emin değilsen **"ölçemedim" de**

## El yapımı tuzaklar

| Tuzak | Çözüm |
|---|---|
| 3'lü/2'li açma | `mt, p, _ = kayit` |
| `os.walk` sonsuz | `dizinler[:]` ile `ATLA` listesini filtrele |
| Kayıt kırpılmış | `log_yaz` 600 karakter keser — kırpma kontrolü ekle |
| Son iki günü karıştırma | `[ARAC-SONUC]` ile `[ARAC-HATA]` ayrı say |

## Preexisting

- `iddia-dogrula` — iddiayı kaynakla denetle
- `coklu-surec-envanteri` — iddia sahibi süreç sayısı
- `olcum-guvenligi` — ölçüm aracın kendini doğrula
