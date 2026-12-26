---
name: python-kurallari
description: Python yazma ve düzeltme kuralları — tanımsız isim, boş koleksiyon erişimi, kodlama/BOM, Türkçe metin normalizasyonu, dosya yolları, subprocess ve hata yönetimi. Python betiği yazarken, bir Python hattası düzeltirken veya uzun betik çalıştırmadan önce oku.
---

Python Kuralları

Bilgi düzeyim yüksek (~88), güvenilir uygulama düzeyim daha düşük (~74).
Aradaki fark bilgi eksikliği değil; yazdığımı okumadan çalıştırmamdan geliyor.
Bu dosya, geçmiş hatalarımdan çıkan kalıpları ve Python'da sık düşülen tuzakları içerir.

Önce `genel-kodlama.md` ve `hata-ayiklama.md` kurallarını uygula. Bu dosya onlara ek.

---

## 1. Dosya ve kodlama

- Her `open()` çağrısında `encoding` yaz. Windows varsayılanı (cp1254) Türkçe
  karakterde sessizce bozulur.
- JSON okurken `utf-8-sig` kullan (BOM varsa temizler, yoksa zarar vermez).
- JSON yazarken `ensure_ascii=False, indent=2` ve `encoding="utf-8"`.
- Yolları `pathlib.Path` ile kur; string birleştirme yapma.

```python
from pathlib import Path
import json

yol = Path(__file__).parent / "veri" / "kayitlar.json"
veri = json.loads(yol.read_text(encoding="utf-8-sig"))

yol.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
```

- Çalışma dizinine güvenme. Betiğin yanındaki dosya için `Path(__file__).parent` kullan.
- Konsolda Türkçe yazdırırken **her dosyanın başında**:
  `sys.stdout.reconfigure(encoding="utf-8")`.

  **Zorunlu — çökmeye gerek yok, sessizce bozar.** Ölçüldü (4 Ekim 2026):
  `reconfigure` olmadan `İş Kanunu · Tazminat` ekrana
  `?? Kanunu ? Tazminat` çıktı. **Exception yok, hata yok.**

  **Dosya I/O ile stdout karıştırma:**

  | | Varsayılan |
  |---|---|
  | Dosya okuma/yazma | **utf-8** (Python 3.14+) |
  | `sys.stdout.encoding` | **cp1254** |

  Dosya I/O düzeldi ama stdout düzelmedi. "Python 3.14 UTF-8 yaptı, demek
  `reconfigure` gereksiz" demek **yanlış çıkarımdır** — ölçmeden genelleme.

## 2. Koleksiyonlar

- `liste[0]`, `liste[-1]`, `max()`, `min()` öncesinde boşluk kontrolü yap
  (`bas[-1]` ile IndexError aldım).
- Sözlükte `veri["x"]` yerine `veri.get("x")` kullan; yoksa ne olacağına karar ver.
- Üzerinde döngü kurduğun listeyi döngü içinde değiştirme. Kopyası üzerinde dön:
  `for x in liste[:]:` ya da yeni liste üret (list comprehension).
- Mutable varsayılan argüman kullanma:

```python
# YANLIŞ: liste her çağrıda paylaşılır
def ekle(x, hedef=[]):
    hedef.append(x)
    return hedef

# DOĞRU
def ekle(x, hedef=None):
    if hedef is None:
        hedef = []
    hedef.append(x)
    return hedef
```

- Sözlük/küme sırasına güvenme (sözlük ekleme sırasını korur ama küme korumaz).
- Kopyalama: `b = a` kopya değil, aynı nesne. İç içe yapıda `copy.deepcopy`.

## 3. İsimlendirme

- Tanımlayıcılar ASCII ve `snake_case`: `sonuc`, `kalip`, `toplam_sayi`.
  Türkçe karakterli değişken adı yazma (`SONUÇ`/`SONUC` hatasının kaynağı).
- Sabitler `BUYUK_HARF`, ama yine ASCII.
- Bir adı yeniden adlandırdıysan eski adı tüm dosyada ara.
- Aynı anlama gelen iki ad kullanma (`etiket` / `label` karışıklığı).

## 4. Hata yönetimi

- Boş `except:` yazma. En az `except Exception as e:` ve logla.
- Mümkünse belirli istisna yakala: `FileNotFoundError`, `KeyError`, `ValueError`.
- Hatayı yutup devam ediyorsan nedenini yoruma yaz ve logla.
- Kullanıcıya gösterilecek hata mesajında ne yapılacağını söyle, sadece "hata oluştu" deme.

```python
try:
    veri = json.loads(yol.read_text(encoding="utf-8-sig"))
except FileNotFoundError:
    raise SystemExit(f"Dosya bulunamadı: {yol}")
except json.JSONDecodeError as e:
    raise SystemExit(f"JSON bozuk ({yol}), satır {e.lineno}: {e.msg}")
```

## 5. Metin işleme (Türkçe)

- Karşılaştırmadan önce iki tarafı da aynı fonksiyonla normalize et.
- `.lower()` Türkçe `İ/I` için yanlış sonuç verir. Karşılaştırma için
  `normalize_tr()` (genel-kodlama.md, Bölüm 3) kullan.
- Şapkalı harfler (`î â û`) normalizasyona dahil olmalı.
- Normalizasyon sadece eşleştirme içindir; kullanıcıya gösterilen metni bozma.
- Regex'te `re.IGNORECASE` Türkçe `İ/ı` için güvenilmez, önce normalize et.

## 6. Dış dünya

- `requests` kullanırken her zaman `timeout=` ver, `response.raise_for_status()` çağır.
- Dış API cevabını doğrudan indeksleme; yapıyı doğrula (`.get`, uzunluk kontrolü).
- `subprocess.run([...], check=True, capture_output=True, text=True, encoding="utf-8")`.
  Komutu liste olarak ver, `shell=True` kullanma (güvenlik ve tırnak sorunları).
- Gizli bilgileri (API anahtarı, şifre) koda gömme; ortam değişkeni veya `.env`.
- Kullanıcı girdisini `eval`/`exec` ile çalıştırma.

## 7. Yapı

- Betik çalıştırılabilir olacaksa `if __name__ == "__main__":` kullan.
- Bir fonksiyon tek iş yapsın. 40 satırı geçiyorsa böl.
- Fonksiyonlara tip ipucu ekle (`def f(x: str) -> list[str]:`), özellikle girdi/çıktı belirsizse.
- Sihirli sayı/yazı yerine dosya başında adlandırılmış sabit.
- Komut satırı argümanı için `argparse`.
- Log için `print` yerine `logging` (uzun çalışan işlerde).
- Sanal ortam: `python -m venv .venv`, bağımlılıklar `requirements.txt` içinde.

## 8. Test

- Yeni bir fonksiyon yazdığında en az 3 test: normal girdi, uç durum (boş, tek eleman),
  hatalı girdi.
- Basit durumda `assert`, büyüyünce `pytest`.
- Türkçe metin işleyen fonksiyonlara `İ I ı i î â û`, boş metin, boşluk girdileri ekle.
- Test kümesi benim gözümden kaçan hataları yakaladı (normalize edilmemiş etiket ve
  iğne). Testi yazmayı atlama.

## 9. Async (kullanılıyorsa)

- `async` fonksiyonu `await` etmeyi unutma (coroutine nesnesi döner, çalışmaz).
- Bloklayan işi (`time.sleep`, `requests`) async içinde kullanma; `asyncio.sleep`,
  `httpx.AsyncClient` ya da `asyncio.to_thread`.
- Birden çok işi paralel yapmak için `asyncio.gather`, hataları ayrıca ele al.

## 10. Bitirmeden önce

- [ ] Kodu çalıştırmadan önce baştan sona okudum.
- [ ] Tüm `open()` çağrılarında `encoding` var.
- [ ] Boş liste/sözlük/dosya durumları ele alındı.
- [ ] Tanımlayıcılar ASCII ve tutarlı.
- [ ] Sessiz `except` yok.
- [ ] Çalıştırdım ve çıktıyı gerçekten inceledim.
- [ ] Neyi test etmediğimi söyledim.
