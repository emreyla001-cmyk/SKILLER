---
name: hafiza
description: Konuşma sonlanmadan önce karar ve tespitleri kalıcı dosyaya kaydeder, sonraki oturumda geri yükler, birden çok oturumu tek raporda birleştirir. Kullanıcı "bunu not al", "kaydet", "bu sefer ne konuştuk", "devam", "kaldığımız yer", "rapor çıkar" derse veya oturum kapanmadan önce otomatik kullan.
---

# Hafıza — Kaydet, Geri Yükle, Raporla

Chat geçmişi silinir. Dosya kalır. Bir sonraki oturumda sıfırdan başlamamak için
kullanılan yetenek.

**Sen teşhis yapmazsın.** Teşhis başka skill'lerin işi. Sen kaydeder, geri yükler, birleştirirsin.

---

## Neden var

Şu an her yeni oturum sıfırdan başlıyor. Kullanıcı "dün konuştuğumuz gibi" dediğinde
elimde kayıt yok. `ACIK-IŞLER.md` bunu elle tutmaya çalışıyor — ama tek dosya,
tarih yok, versiyon yok, "neden" bilgisi kayboluyor.

Bu skill bunu kalıcı ve geri alınabilir yapar.

---

## Dosya yapısı

```
%USERPROFILE%\.config\opencode\bellek\  (kopru: C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN\2-BELLEK)
├── turkish-tier-list\
│   ├── 001_<slug>\
│   │   └── 2026-10-03-1420_ozet.md
│   ├── 002_<slug>\
│   └── RAPOR.md
└── <proje-adi>\
```

**Proje adı:** çalışma dizininin adı. Otomatik belirlenir, kullanıcı değiştirebilir.

**Dosya adı:** `YYYY-AA-GG-SSaa_<kisa-baslik>.md` — sıralama kronolojik çalışsın.

### Kayıt dosyası biçimi

```markdown
---
tarih: 2026-10-03 14:20
proje: turkish-tier-list
baslik: RLS sızıntısı kapatıldı, ekonomi RPC'lerine geçildi
durum: devam             # devam | beklemede | kapandi
sonraki_adim: user_metadata temizligi
kaynak: dogrulama
---

## Ne konusuldu
(3-6 cümle, ne yapıldı)

## Kesin tespitler
- Ölçülmüş, kanıtlı olan. Her satırda kanıt.
- Anonim profiles sorgusu [] döndü (HTTP 200)

## Kullanıcının reddettiği yollar
- "reward_coins admin-only olsun" → UYGULANMADI, ödül sistemi çalışmaz

## Kararlar ve gerekçeleri
- Para kaynağı profiles oldu; metadata hile vektörü (kullanıcı serbestçe yazabiliyor)

## Test edildi / test edilmedi
Test edilen: ...
Test edilmeyen: ...

## Geri dönüş noktası
- Çalışan kod: 8fbd34f
- Etiket: YEDEK-ekonomi-oncesi
```

**Kural:** Sadece **gerçekten konuşulan ve doğrulanmış** şeyi yaz. Varsayım yazma.
Test edilmemişi "test edilmedi" diye açıkça işaretle.

---

## Tetikleyiciler

| Söylerse | Yap |
|---|---|
| "bunu not al", "kaydet", "bu sefer ne konuştuk" | Şu anki oturumu kaydet |
| "devam", "kaldığımız yer", "son konuştuğumuz" | Son kaydı geri yükle ve özetle |
| "rapor çıkar", "özetle" | Proje raporunu üret/güncelle |
| "listele", "ne kaydımız var" | Kayıtları listele (tarih + başlık + durum) |
| oturum kapanıyor, uzun iş bitti | Otomatik kaydet — **sorarak** |

---

## Kaydetme disiplini

1. **Önce ne konuşulduğunu belirle.** Konuşulmamışsa kaydetme.
2. **Tespit ile varsayımı ayır.** Ölçtüğün yaz, tahmin ettiğin yaz.
3. **Reddedilen yolları da yaz.** Gelecekte aynı öneriyi tekrarlamamak için kritik.
4. **Geri dönüş noktasını yaz.** Commit, dosya, komut.
5. Dosyayı yaz ve **yolu kullanıcıya söyle.**

---

## Geri yükleme

Son kaydı oku ve şunları söyle:
- Ne yapılmış (2-3 cümle)
- Nerede kaldık (tek madde)
- Sıradaki adım ne
- Kayıt yolu

**Emin değilsen tahmin etme.** "Bu konuda kayıt yok, bulamadım" de.

---

## Rapor üretme

Projedeki tüm kayıtları zaman sırasına koy, tek bir `RAPOR.md` yaz.

**Kural:** Her cümle geri izlenebilir olmalı — hangi kayıtta geçtiği belli olsun.
Gereksiz tekrarı birleştir, çelişkileri işaretle (ikisi de kayıtlıysa hangisinin
sonra alındığına bak).

Rapor yapısı:
```markdown
# <Proje> — Birikmiş Rapor
Son güncelleme: <tarih> · <N> kayıt

## Şu anki durum
## Zaman çizelgesi
## Alınan kararlar (gerekçesiyle)
## Test edildi / test edilmedi
## Kullanıcının reddettiği yollar
## Açık kalan işler
```

---

## Sınırlar

- Silme. Kayıt biriktir. (Düzeltme gerekiyorsa yeni kayıt aç, `durum: kapandi` yap eskiyi)
- Başka projelerin kayıtlarına karışma.
- Kullanıcının özel verisini (şifre, anahtar) kayda yazma.