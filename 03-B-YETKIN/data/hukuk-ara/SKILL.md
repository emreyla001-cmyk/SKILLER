---
name: hukuk-ara
description: Türkiye Cumhuriyeti kanunlarında araştırma ve bilgi. Mevzuat Bilgi Sistemi'nden (mevzuat.gov.tr) indirilmiş 4.275 madde tam metin taranır — Borçlar (6098), Ceza (5237), Ceza Muhakemesi (5271), İş (4857), Ticaret (6102), Sosyal Sigortalar (5510), KVKK (6698), Bilişim (1136), Tüketicinin Korunması (6502) ve diğerleri. Kullanıcı "kanun ne diyor", "hakkım ne", "X durumumda ne olur", "kiracı hakları", "işten atılma", "veri ihlali", "tazminat", "sözleşme bozma", "tüketici hakları", "siber suç" derse KULLAN. Hukuki görüş/tavsiye VERMEZ — kanun ne dediğini bulur ve aktarır, kararı kullanıcı/avukat verir.
slash: true
---

# Hukuk Araştırması (TR)

Kanun metinleri **indirilmiş ve hazır**: `~/.config/opencode/bellek/alanlar/hukuk/kanunlar/`
Her kanun için tam metin `.txt` + `_index.json` (numara, ad, kapsam, madde sayısı).

---

## ⛔ SINIR — bu kural bozulamaz

| Yapamam | Yapabilirim |
|---|---|
| "Sen şu durumda haklısın" | "6098 m.1 şunu diyor" — **metni aktar** |
| Kazanma/kaybetme tahmini | Hangi kanunlar **ilgili**, hangi **maddeye bakılır** |
| Kesin vergi hesabı | "Vergi Kanunu 2026 için şunu düzenliyor" |
| Avukat yerine geçmek | **Hangi avukata sorulur** — branş, uzmanlık |

> Bu çıktı **bilgilendirme amaçlıdır, hukuki tavsiye değildir.** Bağlayıcı karar için avukata danışılır.

EMRE'nin isteği: *"kanunları öğren, biri sorduğunda doğrudan cevap ver."* — Bu **kanun
ne dedi** demektir. **"Sen ne yapmalısın"** demek değil.

---

## Yöntem — adım adım

### 1) Konuyu kanuna bağla

| Soru | Kanun (korpusta VAR) | Durum |
|---|---|---|
| **Boşanma / miras / nafaka / tapu / eşya / kişiler** | **4721 Türk Medeni Kanunu** | ✅ **1.015 madde** |
| Sözleşme / borç / tazminat / gecikme | **6098** Borçlar | ✅ 643 madde |
| Ceza / suç / hırsızlık / dolandırıcılık / iftira | **5237** Ceza | ✅ 338 madde |
| Yargılama / delil / itiraz / usul | **5271** Ceza Muhakemesi | ✅ 333 madde |
| İşten atma / tazminat / mesai / izin | **4857** İş | ✅ 122 madde |
| Şirket / Limited / AŞ / temsil / konkordato | **6102** Ticaret | ✅ 1.535 madde |
| Emeklilik / SGK / sağlık raporu / iş kazası | **5510** Sosyal Sigortalar | ✅ 112 madde |
| Veri işleme / rıza / saklama / veri ihlali | **6698** KVKK | ✅ 33 madde |
| İptal / iade / ayıplı ürün / iade sözleşme | **6502** Tüketicinin Korunması | ✅ 88 madde |
| Telif / hak sahipliği / lisans / eser | **5846** Fikrî Haklar | ✅ 91 madde |
| Vergi beyanı / mükellef / KDV / matrah | **213** Vergi Usul | ✅ 372 madde |
| Bilgi edinme / kamu kayıtları / RTK talebi | **4982** Bilgi Edinme Hakkı | ✅ 33 madde |
| Avukatlık / vekaletname / noter / hukuki temsil | **1136** Avukatlık Kanunu | ✅ 198 madde |

> ### ⚠️ MEDENİ KANUNU: 743 DEĞİL, **4721**
> Bu skill'in önceki sürümü "boşanma / miras / nafaka / tapu → **743**
> Medeni" diyordu. **Bu hukuki olarak yanlıştı.**
>
> **743 sayılı Türk Kanunu Medenisi 1 Ocak 2002'de YÜRÜRLÜKTEN
> KALDIRILDI**, yerine **4721 sayılı Türk Medeni Kanunu** (1.015 madde)
> yürürlüğe girdi. 743 artık yalnızca **tarihsel karşılaştırma** içindir
> (mal ayrılığı → edinilmiş mallara katılma rejimi gibi değişiklikleri
> anlamak için korpusda duruyor).
>
> **Boşanma, miras, nafaka, velayet, tapu sorusunda 4721'yi aç.**

### ⚠️ KORPUSUN DIŞINDAKİ KANUNLAR — YANIT UYDURMA

Aşağıdakiler **mevzuat.gov.tr'de PDF olarak YOK** (1.1–1.5 hepsi HTML
döndürdü, 4 Ekim 2026'da ölçüldü). Korpusta da yok. **Bunlar için madde
numarası söyleme — kullanıcıya "metnimde yok, mevzuat.gov.tr'den bak" de.**

| Konu | Kanun | Durum |
|---|---|---|
| Boşanma / miras / nafaka / tapu / mal paylaşımı | **743** Medeni | ❌ MBS'de PDF yok |
| Siber suç / e-imza / BTK log | **6567** SİT | ❌ MBS'de PDF yok |
| Bilişim sistemi suçları / veri kaydı | Bilişim Sistemleri Kanunu | ❌ numarası doğrulanmadı |
| Kira / tahliye / ev sahibi–kiracı | **1955** Konut Kiracıları | ❌ MBS'de PDF yok |
| BTK yetki / BTK cezaları | **5807** Elektronik Haberleşme | ❌ MBS'de PDF yok |

### ESKİ YANLIŞ EŞLEŞMELER (4 Ekim 2026'da düzeltildi — tekrar etme)

| Yanlış yazılmıştı | Gerçek olan |
|---|---|
| `4982 Konut Kiracıları` | **4982 = Bilgi Edinme Hakkı Kanunu** |
| `5230 BTK` | **5230 = Pamukbank–Halk Bankası devir kanunu** |
| `6183 Vergi Kanunu` | **6183 = Amme Alacaklarının Tahsil Usulü · Vergi = 213** |
| `2133 SİT` | **2133 = Devlet Kitapları · SİT = 6567** |
| `1136 Bilişim Sistemleri` | **1136 = Avukatlık Kanunu** |

### 2) Kanunda ara (gerçek metin)

```powershell
cd "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN\3-BETIKLER"
python kanun-ara.py 6098 "tazminat"
python kanun-ara.py 4857 "fesih bildirimi"
python kanun-ara.py liste
```

Çıktı: eşleşen madde numaraları + ilgili metin.

> **4 Ekim 2026 düzeltmesi:** Bu betik Windows'ta **çöküyordu** (son satırdaki
> ⚠️ satırı cp1254 hatası → `UnicodeEncodeError`, exit 1). `stdout/stderr`
> UTF-8'a zorlanarak düzeltildi. Artık 3 komut da çıkış **0** veriyor.

### 2b) Arama boş dönerse — MemPalace `union` modu

`kanun-ara.py` **kelime** arar. Cümle hâlinde soruyorsan tutmayabilir
("işten çıkarılma bildirim süresi" → 0 eşleşme, çünkü kanunda
**"ihbar" değil "bildirim"** yazıyor).

O zaman MemPalace'i **`candidate_strategy: "union"`** ile kullan — vektör +
BM25 anahtar kelime birleşimi. Ölçüldü (4 Ekim 2026, 8 soruluk test):

| Yöntem | Top-5 içinde doğru madde |
|---|---|
| `vector` (varsayılan) | **1/8** |
| **`union`** | **5/8** |

```js
// mcp: mempalace / palace_query
{ "target": "search", "wing": "hukuk",
  "query": "işten çıkarılma bildirim süresi",
  "candidate_strategy": "union", "limit": 5 }
```

**Varsayılanı kullanma.** Hukuk kanadında vektör tek başına güvenilmez;
drawer'lar 203 karakterlik parçalar olduğu için konu taşıyamıyor.
Grep tutmazsa union'a geç, o da tutmazsa **uydurma** — madde numarası söyle.

### 2c) Sağlık kontrolü — araç sağlıksız mı?

**4 Ekim 2026'da bu araçlar üç kez sessizce bozuldu** ve hiçbiri fark
edilmedi (çökme, `IndexError`, BOM). Hata vermiyorlar, **yanlış sonuç**
veriyorlardı. Şimdi tek komutla ölçülüyor:

```powershell
python "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN"
```

**16 kontrol:** betik sözdizimi · BOM · JSON · indeks/disk eşitliği ·
**dosya adı = içeriği** · 0 maddeli kanun · 4 komut · **IndexError tuzağı** ·
olmayan numara reddi · madde metni geliyor mu.

**Kanun cevabı vermeden ÖNCE bunu çalıştır** — 1 saniye sürer.
`FAIL` varsa kanun numarası uydurma; önce aracı düzelt.

> Kırma testiyle doğrulandı: 4 bozma senaryosunun **4'ünü de** yakalıyor
> (BOM, sözdizimi, yanlış numara, okunamayan başlık).

---

### 3) Cevabı şu yapıyla ver

```
İlgili kanun: <ad> (<no>) madde <n>

Kanun ne diyor: <aktarılan metin, özet değil>

İlgili diğer madde: <n>, <n>

⚠️ Bu bilgilendirme amaçlıdır. <branş> avukatına danış.
```

---

## Bilinen boşluk — dürüst ol

**4 Ekim 2026'da yeniden ölçüldü.** Aşağıdakiler mevzuat.gov.tr'de PDF
olarak **yok** — 1.1 / 1.2 / 1.3 / 1.4 / 1.5 sürüm kodlarının **hepsi**
HTTP 200 + `text/html` (ana sayfa) döndürüyor.

| Konu | Kanun | Durum |
|---|---|---|
| ~~Boşanma / miras / nafaka / tapu~~ | **4721** Türk Medeni | ✅ **KORPUSTA — 743 değil, 4721** |
| Siber suç / e-imza | **6567** SİT | ❌ MBS'de PDF yok |
| Kira / tahliye | **1955** Konut Kiracıları | ❌ MBS'de PDF yok |
| BTK yetki / BTK cezaları | **5807** Elektronik Haberleşme | ❌ MBS'de PDF yok |

> **Sürüm kodu ipucu (4 Ekim 2026'da bulundu):** MBS'de her kanun `1.5`
> altında değil. Medeni için `5.3.743.pdf`, Türk Medeni için
> `1.5.4721.pdf` gerekti. `kanun-cek.py` artık
> `1.5 → 1.4 → 1.3 → 5.3 → 1.2 → 1.1` sırayla dener.
> **Bu 3 kanun (6567, 1955, 5807) için başka sürüm kodu olabilir** —
> bulunamadı, `kanun-cek.py` listesine eklenmeli.

> **DİKKAT — eski not düzeltildi.** Önceki sürümde "5846 Fikrî Haklar,
> 6183 Vergi, 2133 SİT eksik" yazıyordu. **Bu üçü KORPUSTA VE DOĞRU:**
> 5846 → Fikrî Haklar ✅ · **213** → Vergi Usul ✅ · 6567 SİT gerçekten yok.
> 6183 ve 2133 **yanlış kanun numaralarıydı** (bkz. eski yanlış eşleşmeler).

Bunlar için **uydurma yanıt verme.** "MBS'de tam metin yok, ilgili maddeyi
mevzuat.gov.tr'den sen kontrol et" de. Adını bildiğin madde numarasını yazabilirsin
(örn. 743 m.1794 miras payı) ama **metni tahmin etme.**

---

## Kayıt kuralı

Mevzuat değişir. İndirilen metinler **4 Ekim 2026** tarihlidir. **6 aydan eski
sorgularda** "metni doğrula" uyarısı ekle. Değişiklik varsa:
`python kanun-cek.py <no>` ile tazele.

Kaynak: https://www.mevzuat.gov.tr/ — her cevapta kaynak belirt.