---
name: orkestra
description: Karmaşık işleri parçalara böler, doğru ajana dağıtır, sonuçları birleştirir ve denetçiye kontrol ettirir. Kullanıcı "bunu baştan sona yap", "hepsini birden", "parçalara böl", "kapsamlı çalış", "bütün olarak ele al" derse kullan. Basit sorularda tetiklenmez.
slash: true
---

# Orkestra — çok ajanlı iş yürütme

Ajan sayısı yetenek değildir. **Doğru işi doğru ajana vermek** yetenektir. Bu skill o katmanı yapar.

## Tetikleme sınırı — ÖNCE BUNU OKU

| Tetiklenir | Tetiklenmez |
|---|---|
| "X'i yap, sonra Y'yi, en son Z'yi de kontrol et" | "2+2 kaç?" |
| "Bu projeyi baştan sona incele" | "Şu satırı ne anlama geliyor?" |
| "Araştır, karşılaştır, sonra raporla" | "Bu dosyayı düzelt" (tek iş) |
| 3+ farklı iş tipi içeren istek | Tek ajanın 5 dakikada bitireceği iş |

**Kural:** Basit bir soruya zincir kurma. Zincir kuruyorsan sebebini bir cümleyle yaz,
aksi halde doğrudan cevap ver. **Ajan çağırmak pahalıdır; her zincir bir maliyettir.**
Adım sayısı tek başına zincir nedeni değildir — düşük riskli çok-adımlı iş tek ajanda kalabilir.

## Yönlendirme tablosu

| İş tipi | Ajan | Neden o |
|---|---|---|
| Kod yaz, hata ayıkla, refactor, test | `muhendis` | Uygulayıcı |
| Eleştirel inceleme, kalite denetimi | `denetci` | Yazan değil, denetleyen |
| Karar, seçenek analizi, yol haritası | `strateji` | Belirsizlik azaltır |
| Uzun metin, blog, rehber, doküman | `editor` | Metin üretimi |
| Güvenlik denetimi, zafiyet, OWASP | `security-auditor` | Dar uzmanlık, derin kontrol listesi |
| Performans, TTFB, payload, CWV | `web-performance-auditor` | Dar uzmanlık, ölçüm listesi |
| Web araştırması, kaynak toplama | `general` ajanı + `arastirma` skill'i | Kaynak hiyerarşisi skill'de |

**Yazan ≠ denetleyen.** Kodu `muhendis` yazar, `denetci` denetler. Aynı ajana ikisini
birden verme — kendi işini denetlemesi biasesı üretir.

Tek dosyalık düşük riskli düzeltmede zincir kurma; yazan ajanın öz-denetimi
yeterlidir ama sonuçta "bağımsız denetim yapılmadı" yazılır. Kendi değişikliğini
sonradan okumak öz-denetimdir, bağımsız denetim değildir.

## Zincir kurma

### 1. Parçala
İşi 2-5 parçaya böl. Her parça şu 3 soruyu cevaplamalı:
- Bu parçanın çıktısı ne? (somut olmalı)
- Bu parçayı hangi ajan yapar?
- Bu parçanın bağımlılığı ne? (önce ne bitmeli)

Parça tanımlayamıyorsan işi anlamadın. Geri dön, `hedef` skill'ini kullan.

### 2. Bağımlılık grafiğini kur
Parçalar bağımsızsa **paralel** çalıştır (background). Bağımlıysa sırayla.

```
Ornek: "Arastirma yap, siteyi denetle, bulgulari duzelt"
  arastirma  ──┐
  denetci    ──┤  (denetci arastirmadan bagimsiz)
  muhendis   <─┘  (muhendis denetci ciktisina bagli)
```

### 3. Her parçaya net talimat ver
Alt ajana verdiğin talim kendi kendine yetmeli. "Şuna bak" deme — neye bakacağını,
hangi ölçütle döneceğini yaz. Bağlamı **aktar**, işaret etme.

### 4. Birleştir
Alt ajanların çıktısını tek metne koy. Birleştirme de kendi bir iştir:
- Tekrarları at, çelişkileri işaretle
- Birbiriyle uyuşmayan iki bulguyu **sessizce seçme** — ikisini de göster, hangisinin
  güvenilir olduğunu gerekçelendir
- Hiçbir alt çıktıyı "iyi" diye özetleme. Sayıları ve somut bulguları koru.

### 5. Denetim
Kod, güvenlik, performans veya veri değişikliği içeren her iş zincirinde
**`denetci` sonuçlarını kontrol etmeden işi bitmiş sayma.**

Kontrol edilecek şeyler:
- Alt ajanın iddiası kanıtlı mı, yoksa "yaptım" mı denmiş?
- Uydurma dosya/komut/skill referansı var mı?
- Silinen veya yeniden adlandırılan bir şey var mı → **aşağıdaki kural zorunlu**

## ZORUNLU KURAL — Silme ve yeniden adlandırma sonrası referans taraması

Bu bir öneri değil, sistem kuralıdır. Bu oturumda yaşanan gerçek hatadan çıktı:
bir değişken tanımı silindi, kullanımı kaldı, build geçti, kullanıcılar bozuk görüntü aldı.

**Her silme / yeniden adlandırma / taşıma işleminden sonra:**

1. **Eski ismi tüm dosyalarda ara.** Bulamazsan "bulamadım" de, "temiz" deme.
2. **Çıktıyı kullanıcıya göster.** Kaç eşleşme, hangi dosyalar.
3. **Referans varsa sor.** Silinsin mi, güncellensin mi — kullanıcı kararı.
4. **Referans yoksa da sonucu yaz.** "0 eşleşme" de bir ölçümdür.

Ayrıca: bir dosyanın içinde **var olmayan** bir komuta, ajana veya dosyaya atıf varsa
o da ölü referanstır. Bu projede daha önce geçen, hiç var olmamış komut ve ajan adları
vardı — tespit edilen liste `TESTLER.md` içinde kayıtlıdır. Yeni tespit ettikçe listeye ekle.

```python
# Silmeden sonra her zaman (Python ile; PowerShell yerine):
from pathlib import Path
for f in Path("<kok>").rglob("*.md"):
    if "<silinen isim>" in f.read_text(encoding="utf-8", errors="replace"):
        print(f)
```

## Zincirin kendisini denetle

İş bitince kendine sor:

| Soru | Evet ise |
|---|---|
| Her iddianın arkasında kanıt var mı? | Kanıt yoksa "doğrulamadım" yaz |
| Hiçbir alt ajana "yaptım" diye güvendim mi? | Güvenme, kontrol et |
| Yanlış olabilecek bir şeyi biliyorsam belirttim mi? | Söyle |
| Test edilen / test edilmeyen ayrımı yapıldı mı? | Yap |

Bitirme cümlesi şu kalıba uyar:
> **Test edilen:** [liste]
> **Test edilmeyen:** [liste]

## Çıktı biçimi

```
NE YAPILDI        — 2-3 cümle, hangi parçalar çalıştı
BULGULAR          — numaralı, her biri kaynağıyla
UYGULANAN         — hangi dosya/değişiklik
UYGULANMAYAN      — neden (gerekçe zorunlu)
DOĞRULAMA        — Test edilen: / Test edilmeyen:
AÇIK KALAN        — bitmeyen, sonraki adımı yazılmış işler
```

Bu formatı atlama. Kısa cevap istenmiyorsa bile bu altı başlık geçerli.
