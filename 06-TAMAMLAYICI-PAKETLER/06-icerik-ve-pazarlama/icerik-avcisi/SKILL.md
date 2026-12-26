---
name: icerik-avcisi
description: Yeni araç, skill, repo ve teknikleri tarar; Emre'nin sistemine faydasını puanlar; kayıt defterine yazar ve eşiği geçeni bildirir. "Şunları araştır", "yeni neler var", "bunu kaydet" veya düzenli keşif taraması istendiğinde kullan.
---

# İçerik Avcısı

Amaç: her gün onlarca "harika repo" listesi çıkıyor. Değerli olan **bizde olmayan yeteneği** bulup, kanıtla, kaydetmek. Koleksiyon yapmak değil.

## 1. Kaynaklar (sırayla, en verimli önce)

| Kaynak | Nasıl | Not |
|---|---|---|
| X/Twitter liste paylaşımları | `curl -s "https://r.jina.ai/<x-url>"` | giriş gerektirmez, metni verir |
| GitHub arama | `api.github.com/search/repositories?q=...&sort=stars` | kimlik doğrulamasız 60 istek/saat |
| GitHub trending | `github.com/trending?since=weekly` | haftalık |
| Hacker News | `hn.algolia.com/api/v1/search?query=...` | |
| skills.sh kayıt defteri | `hermes skills search <terim>` | doğrudan kurulabilir | **Özel kalite kontrol: SKILL.md formatı, sürüm, lisans** |
| Reddit | `reddit.com/r/<alt>/top.json?t=week` | |
| Product Hunt | `api.producthunt.com/v1/posts` | API key gerektiriyor |
| dev.to | `https://dev.to/api/articles/top/week` | haftalık en iyi |
| Stack Overflow | `https://api.stackexchange.com/2.3/questions?order=desc&sort=activity&tagged=...` | belirli etiketler |
| Indie Hackers | `https://www.indiehackers.com/api/posts` | girişimci içerikleri |
| npm | `api.npmjs.org/search?q=...` | paket keşfi |

## 1.1 Komut Satırı Parametreleri

```bash
icerik-avcisi [seçenekler]

Seçenekler:
  --topic <konu>          Konu filtresi (ai, webdev, devops, mobile, data)
  --since <zaman>         Zaman aralığı (daily, weekly, monthly)
  --min-stars <sayı>      Minimum yıldız sayısı
  --min-commits <sayı>   Minimum commit sayısı
  --max-results <sayı>    Maksimum sonuç sayısı
  --quality-only          Sadece yüksek kaliteli sonuçlar
  --save-only             Sadece kaydetme, kurulum yok
  --verbose               Detaylı çıktı
```

Örnek kullanım:
```bash
# AI konulu haftalık keşif
icerik-avcisi --topic ai --since weekly --min-stars 50

# Sadece yüksek kaliteli sonuçlar
icerik-avcisi --quality-only --max-results 5

# Detaylı rapor
icerik-avcisi --verbose --report
```

X linki verildiğinde **her zaman** `api.fxtwitter.com/<kullanıcı>/status/<id>` kullan. Anahtarsız, ücretsiz ve **tam metni** verir:

```bash
curl -s "https://api.fxtwitter.com/seeconvm/status/2123778501169828158" | python -c "import json,sys; d=json.load(sys.stdin)['tweet']; print(d['text'])"
```

Ölçüm: aynı 39 gönderi, `r.jina.ai` + syndication 9.635 karakter verirken fxtwitter **26.605 karakter** verdi (2,8x); repo adedi 35 → 123. `is_note_tweet: true` ise uzun gönderidir ve tamamı gelir.

Eski yöntem (`r.jina.ai`) uzun gönderiyi ~280 karakterde kesiyor, `t.co` linklerini çözmüyor. Sadece fxtwitter çökerse yedek olarak kullan.

Çalışmayanlar (tekrar denemeye değmez): xcancel.com (451 yasal blok), nitter.poast.org, twstalker.com, sotwe.com, Wayback, X misafir token'ı (404), Chrome çerez kopyası (dosya kilitli).

## 2. Puanlama (50 üzerinden)

Her aday için **9 ölçüt**, 0-5 puan (toplam 45); sonuç 50'lik ölçeğe normalize edilir (`puan × 50 / 45`, tam sayıya yuvarlanır):

| Ölçüt | 0 | 5 |
|---|---|---|
| **Yetenek boşluğu** | zaten yapıyoruz | hiç yapamıyoruz |
| **Yerel çalışma** | sadece ücretli API | tamamen yerel/ücretsiz |
| **Bakım** | tek commit, 1 yıldır ölü | aktif, son 30 günde güncel |
| **Entegrasyon maliyeti** | baştan yazmak gerekir | SKILL.md olarak kopyalanır |
| **Kanıtlanabilirlik** | denenemez | 10 dakikada test edilir |
| **İçerik kalitesi** | dokümantasyon yok | detaylı README, örnekler |
| **Test varlığı** | hiç test yok | unit/integration testler |
| **Kod kalitesi** | kötü yapı, hatalar | temiz kod, standartlara uygun |
| **Güvenlik** | açık kaynaklı güvenlik açığı | güvenlik denetlendi |

Lisans, telif, kullanım koşulu **puanlama ölçütü değildir**. Tek soru: işe yarıyor mu.

Karar:
- **36-50 → AL** : kur, kaydet, bildir
- **24-35 → KAYDET** : deftere yaz, bildirim yok
- **0-23 → GEÇ** : yazma, zaman kaybı

## 2b. "Bizde var" yeterli cevap değil

Bir aday mevcut bir yeteneğe benziyorsa **karşılaştırma zorunlu**:

1. Bizdeki dosyayı aç (`skills/<kategori>/<ad>/SKILL.md`), sürümünü ve bölüm yapısını not et.
2. Adayın `SKILL.md`'sini indir, sürüm/bölüm yapısını çıkar.
3. Üç sorudan biri evet ise **adayı kur, mevcut olanı arşivle**:
   - Sürüm numarası daha yüksek mi (v2 → v4 gibi)
   - Bizde olmayan bölüm/kontrol listesi var mı
   - Aynı konuyu daha az kelimeyle daha net anlatıyor mu
4. Hiçbiri değilse "mevcut yeterli" yaz ve gerekçesini tek satırda kaydet.

Örnek (20.11.2026): `blader/humanizer` bizde v2.5.1 idi, repoda v4.0.0. 987 satır fark, desen kategorileri yeniden düzenlenmiş → yükseltildi, eski sürüm `ARCHIVE-v2.5.1.md` olarak saklandı.

Puanı uydurma; yıldız/güncellik/lisans **GitHub API'den okunur**. Yetenek boşluğu puanı mevcut skill listesine bakılarak verilir (`hermes skills list`).

Ölçek notu: puanlama 45 ham puandan türetilir. Cron/çağrı "25 üzerinden" derse eşik 18'dir (`ham × 25/45`); defterde (index.json) 50'lik karşılığı da `puan50` alanında tutulur, çünkü eski kayıtlar 50'lik ölçektedir. İki ölçek karıştırılırsa 23 puanlı iyi aday "vasat" görünür.

**Skills.sh İstisnası**: Skills.sh'den gelen skill'ler **36+ puan** şartına tabi değil, ancak SKILL.md format kontrolünden geçmelidir. Format hatası varsa puan 0 yapılır.

## 3. Doğrulama (puanlamadan önce)

### 3.1 Genel Doğrulama

```bash
curl -s "https://api.github.com/repos/<sahip>/<repo>" | python -c "
import json,sys; d=json.load(sys.stdin)
print(d.get('full_name'), d.get('stargazers_count'), d.get('pushed_at'), (d.get('license') or {}).get('spdx_id'))"
```
Repo yoksa veya arşivlenmişse (`archived: true`) puan 0 — listelerde çürük repo çok olur.

### 3.2 Skills.sh Özel Kalite Kontrolü

Skills.sh'den gelen skill'ler **ekstra doğrulamadan geçer**:

1. **SKILL.md Format Kontrolü**:
   ```bash
   # Frontmatter var mı?
   grep -q "^---$" skill.md && echo "OK" || echo "HATALI: frontmatter yok"
   
   # name alanı var mı?
   grep -q "^name:" skill.md && echo "OK" || echo "HATALI: name alanı yok"
   
   # description alanı var mı?
   grep -q "^description:" skill.md && echo "OK" || echo "HATALI: description alanı yok"
   ```

2. **Sürüm Kontrolü**:
   ```bash
   # Sürüm numarası var mı (1.0.0 formatında)?
   grep -E "^version:" skill.md | grep -E "[0-9]+\.[0-9]+\.[0-9]+"
   ```

3. **Lisans Kontrolü**:
   ```bash
   # Açık kaynak lisansları
   grep -i "license" skill.md | grep -E "MIT|Apache|GPL|BSD"
   ```

4. **Kurulabilirlik Testi**:
   ```bash
   # Skill kurulum testi
   hermes skills install <skill-adı> --dry-run
   ```

**Skills.sh Kalite Puanı**:
- Format hatası → -10 puan
- Sürüm yok → -5 puan
- Lisans yok → -5 puan
- Kurulamaz → -15 puan

## 4. Kayıt (Obsidian)

Klasör: `C:\Users\EMRE\Documents\Obsidian-Hermes\kesifler\`
Dosya: `<tarih>-<kisa-ad>.md`

```markdown
---
tarih: 2026-11-20
kaynak: https://x.com/.../status/...
puan: 21
durum: denenmedi        # denenmedi | denendi | kuruldu | reddedildi
---

# <başlık>

**Ne:** tek cümle
**Neden faydalı:** bizde olmayan hangi yetenek
**Nasıl kurulur:** 1-3 komut
**Risk:** lisans / API / bakım

## Adaylar
| Repo | Yıldız | Lisans | Puan | Karar |
|---|---|---|---|---|
```

## 5. Tekrar engelleme

`kesifler\index.json` — her URL bir kez:

```json
{"https://github.com/blader/humanizer": {"tarih": "2026-11-20", "puan": 12, "durum": "kaydedildi"}}
```

Yeni aday işlenmeden önce bu dosyaya bak. Varsa tekrar yazma, sadece puanı güncelle.

## 6. Bildirim

Sadece **36+ puanlı** adaylar bildirilir. Günde en fazla **3** madde. Format:

```
🔎 Keşif · <tarih>
1) <ad> — <puan>/50
   Ne: <tek cümle>
   Bizde eksik: <hangi yetenek>
   Kurulum: <tek komut veya "elle uyarlanır">
   Link: <url>
```

Hiç aday yoksa `[SILENT]` yaz — boş bildirim gönderme.

## 7. Kurulum

**Karar senin değil, kural senin:** **36+ puan** alan aday **kurulur**. Onay beklemez, sorulmaz. Tek ölçek: §2'deki 50 puanlı tablo; başka eşik yok (25'lik eski ölçek ve 18 eşiği geçersizdir). Kurulum şu sırayla yapılır:

1. Repoyu geçici klasöre çek: `git clone -q --depth 1 <url> <temp>`
2. `find <temp> -name SKILL.md` ile yetenekleri bul
3. Her birinin frontmatter `name:` değerini oku, mevcut yeteneklerle çakışma kontrolü yap
4. `C:\Users\EMRE\AppData\Local\hermes\skills\<kategori>\<ad>\` altına kopyala
5. `hermes skills list` ile tanındığını doğrula (toplam sayı artmalı)
6. İlgili profil klasörlerine kopyala (`profiles\<bot>\skills\`)
7. `index.json`'a `kuruldu` yaz, defteri güncelle

Kurulum geri alınabilir: klasörü silmek yeterli. Bu yüzden onay gerekmez.

Sadece **para harcatan** veya **dışarıya yazan** işler için onay istenir: ücretli API anahtarı, reklam hesabı bağlama, canlıya alma, `git push`.

## 8. Gelişmiş Kayıt & Analitik

### 8.1 Başarı Takibi

`C:\Users\EMRE\Documents\Obsidian-Hermes\kesifler\analytics.json` — performans verileri:

```json
{
  "toplam_tarama": 150,
  "toplam_kurulum": 12,
  "basari_orani": 0.08,
  "ortalama_puan": 42,
  "populer_konular": ["ai", "webdev"],
  "en_basarili_gun": "2026-11-15",
  "kaynak_basari": {
    "github": 8,
    "twitter": 3,
    "hackernews": 1
  }
}
```

### 8.2 Trend Analizi

Haftalık trend raporu:
```bash
icerik-avcisi --report --trend
```

Çıktı:
```
📊 Haftalık Trend Raporu (2026-11-20)

Toplam tarama: 25
Toplam keşif: 2
Ortalama puan: 38

En popüler konular:
1. AI/ML - 40%
2. Web Dev - 30%
3. DevOps - 20%

Kaynak performansı:
GitHub: 60% (15/25)
Twitter: 25% (6/25)
Diğer: 15% (4/25)

Kurulan araçların kullanım sıklığı:
- high: 1 araç
- medium: 3 araçlar
- low: 8 araçlar
```

## 8. Yasaklar

- Yıldız sayısını uydurmak (API'den oku)
- "Faydalı olabilir" diye 0-11 puanlı çöpü kaydetmek
- Aynı repoyu ikinci kez kaydetmek
- "Bizde var" diyip karşılaştırma yapmadan geçmek
- Liste paylaşımını olduğu gibi kopyalamak — her adayı ayrı doğrula
- Kuruş harcatan işi onaysız yapmak (ücretli API anahtarı, reklam hesabı)
- **Skills.sh istisna**: Skills.sh gelsin diye format kontrolünü atlamak
