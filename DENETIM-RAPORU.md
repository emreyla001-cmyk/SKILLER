# Denetim Raporu — 1.587 Beceri, Kademeye Göre Ayrıştırma

- **Kaynak:** `github.com/emreyla001-cmyk/SKILLER`
- **Ölçüm standardı:** `arena.site` v2 (Yetenek Kapsamı — 10 ZIP / 229 MB / 14.983 dosya)
- **Yöntem:** Her beceri klasörü dosya sisteminde yeniden denetlendi: `SKILL.md` boyutu, dosya sayısı,
  `references/` · `scripts/` · `assets/` katmanlarının varlığı, baskın dosya türü. Puan yapısal kanıtla çaprazlandı.

## Kademe tablosu

| Kademe | Ad | Kayıt | Pay | Ort. puan | Ort. dosya | references | scripts | Tek dosya | Boyut |
| :---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **S** | Uzman | 25 | %1.6 | 95.2 | 35.4 | %68 | %52 | %0 | 0.5 MB |
| **A** | İleri | 374 | %23.6 | 84.0 | 21.6 | %63 | %22 | %10 | 6.7 MB |
| **B** | Yetkin | 856 | %53.9 | 73.0 | 2.4 | %31 | %3 | %61 | 7.8 MB |
| **C** | Temel / Arşiv | 332 | %20.9 | 55.2 | 1.2 | %3 | %1 | %87 | 1.5 MB |

## Bulgular

### F1 · 145 — S+A kademesinde `references/` eksik
Yüksek puanlı beceriler kaynakça katmanı taşımadan sınıflanmış. Puan iddiası ile fiziksel kanıt arasındaki en büyük fark burada.
**Önerilen aksiyon:** `references/` ekleyerek A→S terfi adayı.

### F2 · %53 — Kütüphanenin yarısı tek dosya
1587 kayıttan 848 tanesi yalnızca bir `SKILL.md` içeriyor. Tanım güçlü, yürütme malzemesi yok.
**Önerilen aksiyon:** B kademesine script ve örnek eklenebilir.

### F3 · 125 (%7.9) — Yalnızca %8'i betik taşıyor
`scripts/` klasörü olan beceri sayısı 125. Otomasyona en hazır küme bu; geri kalanı talimat seviyesinde kalıyor.
**Önerilen aksiyon:** En yüksek getirili yatırım alanı.

### F4 · 188 — `SKILL.md` 2 KB altında
Tanım ince. Ajanın ne zaman devreye gireceği net değilse beceri hiç çağrılmayabilir.
**Önerilen aksiyon:** Tetikleyici cümlesi genişletilmeli.

### F5 · 1 — Yanlış kademe neredeyse yok
C kademesinde 5+ dosyalık yalnızca 1 kayıt var. Puan bandı ile dosya disiplini büyük oranda tutarlı; ayıklama güvenle yapılabilir.
**Önerilen aksiyon:** Ayırmayı olduğu gibi uygulayabilirsin.

---

## Birleştirme sonrası kontrollü kalite ölçümü

Önce ve sonra **aynı ölçüm kuralıyla**, kaynak `.agents/.claude` klasörleri ile birleştirilmiş `SKİLLER-SABC` aktif klasörleri üzerinde ölçüldü (karşılaştırılabilir taban).

| Bulgu (aynı ölçüm kuralı) | Önce | Sonra | Fark |
|---|---:|---:|---:|
| F1 · S+A'da references/ eksik | 143 | 142 | -1 |
| F2 · Tek dosyalık | 848 | 832 | -16 |
| F3 · scripts/ taşıyan | 140 | 138 | -2 |
| F4 · SKILL.md <2KB | 188 | 184 | -4 |
| F5 · C'de 5+ dosya | 1 | 1 | +0 |
| Ort. dosya / beceri | 7.28 | 7.39 | +0.11 |
