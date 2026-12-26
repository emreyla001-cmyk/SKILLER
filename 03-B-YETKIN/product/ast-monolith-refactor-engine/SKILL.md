---
name: ast-monolith-refactor-engine
description: >-
  AST tabanlı monolit ayrıştırma ve sembol bağımlılığı haritalama motoru: Kosaraju ile döngü
  tespiti, kapsamlı isim çözümleme ve diferansiyel test. Büyük tek dosyalık modülleri alan
  sınırlarına göre bölerken kullan.
---

# AST Monolith Refactor & Dependency Engine

Bu yetenek, büyük Python depolarını monolitik yapıdan modüler ve servis
tabanlı mimariye dönüştürürken kullanılan kanıta dayalı analiz motorudur.

## NASIL ÇALIŞTIRILIR

```bash
python <skill_yolu>/analyzer.py <kaynak_kok_dizini> --ozet
python <skill_yolu>/analyzer.py <kaynak_kok_dizini> --json sonuc.json
```

| seçenek | ne yapar |
|---|---|
| (zorunlu) | analiz edilecek kaynak kök dizini |
| `--ozet` | yalnızca özet metni yazdırır (döngü listesi dahil) |
| `--json DOSYA` | tüm sonucu (semboller + kenarlar + sorunlar) JSON'a yazar |

**Örnek:**
```bash
python analyzer.py "C:/proje/backend/app" --ozet
```

## GERÇEK ÇIKTI ÖRNEĞİ (ölçüldü, 11 Ekim 2026)

```
Eigent backend/app  →  256 modül · 3.939 sembol · 82 kenar · 1 döngü
                        workspace_runtime.routing -> workspace_runtime.service
```

## API — ÇAĞRILABİLECEK 6 ŞEY

Başka koddan kullanmak için `from analyzer import ...`:

| ad | ne yapar |
|---|---|
| `analyze(source_root) -> dict` | **ana giriş.** `symbols`, `edges`, `issues`, `components` döndürür |
| `index_modules(source_root) -> dict` | dosya yolu → modül adı eşlemesi kurar |
| `collect_imports(...)` | bir modülün iç/dış import'larını kanıtla toplar |
| `strongly_connected_components(graph)` | **Kosaraju SCC** — döngüleri bulur |
| `SymbolCollector(module)` | sınıf/fonksiyon sembollerini toplar |
| `Evidence` / `Symbol` | veri sınıfları (frozen dataclass) |

## VERİ MODELLERİ

**`Evidence`** — bir bağımlılık kanıtı:
```
source · target · relation · file · line · method · confidence
method     = ast | type-checker | runtime-trace | manual
confidence = exact | candidate | unresolved
```

**`Symbol`** — bir tanım:
```
id · module · qualified_name · kind · line
kind = class | function | async_function
```

## GÜVEN SEVİYELERİ (`confidence`)

| değer | anlamı |
|---|---|
| `exact` | hedef modül kesin biliniyor — import doğrudan eşleşti |
| `candidate` | `from X import Y` → `X.Y` **bir olasılık**; `Y` gerçekten `X`'in üyesi olmayabilir |
| `unresolved` | harici kütüphane veya çözülemeyen — iç bağımlılık **sayılmaz** |

> **Kural:** `unresolved` olan bir kenarı "bağımlılık yok" diye **yorumlama.**
> Harici bir kütüphane de davranışı değiştirebilir.

## NE YAPAR (3 aşama)

1. **Modül envanteri** — `source_root` altındaki her `.py` → kararlı modül adı.
   `__init__.py` paket kökü olur; `.git/.venv/__pycache__/node_modules` atlanır.
   **Çakışan modül kimliği → `ValueError`** (sessiz üstüne yazma yok).

2. **Kenar toplama** — `IMPORTS` ilişkileri AST'den. Her kenar kanıt taşır:
   dosya + satır + güven seviyesi.

3. **Döngü tespiti** — Kosaraju (iteratif, özyineleme yok). `len(c) > 1`
   olan bileşenler döngüdür. **SCC otomatik servis sınırı değildir** —
   yalnızca mevcut döngüsel bağlılığın göstergesidir.

## ⚠️ SINIRLAR — bu sürümde OLMAYANLAR

**Differential testing / `compare_implementations` YOK.**
Önceki sürümün `SKILL.md`'si bu özelliği vaat ediyordu ama kodda
karşılığı **bulunmuyordu**. Bu sürümde karakterizasyon testi,
gölge trafik ve canary geçiş kapıları **kapsam dışıdır.**
Geçiş kapıları için ayrıca test altyapısı kurulmalıdır.

**Sınırlar:**
- Yalnızca **Python** (`ast` ile çalışır; JS/TS yok)
- Dinamik davranış izlenmez — `getattr`, `importlib`, plugin yükleme görünmez
- `candidate` kenarları tür denetimiyle doğrulanmaz
- `parse` edilemeyen dosyalar `issues` içine girer; **analiz tamamlanmış sayılmaz**

## KULLANIM İLKESİ

Grafikte az kenar kesmek tek başına iyi mimari üretmez.
İlk hedef çoğu zaman doğrudan mikroservis değil,
**modüler monolit** olur.
