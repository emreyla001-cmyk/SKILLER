---
name: ai-toplanti
description: Birden fazla yapay zekâ modelini arka planda toplantıya çağırır, birbirlerine cevap vermelerini sağlar, sonunda Claude Opus net bir karar verir. Kullanıcı "toplantı aç", "AI toplantısı", "modelleri bir araya getir", "bunu modellere sor", "ne düşünüyorlar", "farklı modeller ne diyor" derse kullan. Karar verme, tartışmalı konu, mimari seçim, "ne en iyisi" soruları için.
slash: true
---

# AI Toplantısı — arka planda çoklu model konuşması

Modeller sırayla konuşur, birbirlerini okur, cevap verir. Sonunda en güçlü model net kararı verir. Kullanıcı tarayıcı açmaz — **sen çalıştırır, okursun, özetlersin.**

## Tetikleme sınırı

| Kullan | Kullanma |
|---|---|
| "X modeller ne diyor", "toplantı aç", "bunu tartış" | Tek cevap verebileceğim basit sorular |
| Mimari karar, 2+ seçenekli karşılaştırma | Kod yazma, refactor — bunlar `orkestra` |
| "Karar ver" + belirsizlik var | `karar-ver` skill'i tek başına yeter |

**Tek model yeterliyse toplantı açma.** Maliyet ve süre var; 3 model 45 saniye, 5 model 90 saniye. Gereksiz çağırma.

## Nasıl çalıştırılır

```powershell
cd "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN\3-BETIKLER"
$env:PYTHONIOENCODING="utf-8"
python toplanti.py "konu veya soru"
```

| Seçenek | Anlamı |
|---|---|
| *(varsayılan)* | 3 model / 3 aile — Opus, GPT-OSS, Gemini 3.5 |
| `genis` | 5 model / 3 aile — Sonnet ve Gemini 3.1 de katılır |
| `hizli` | 2 model (Gemini 3.5 + GPT-OSS) — hızlı tartışma, en az derinlik. Üçüncü aday Gemini 3.1 aynı aileden olduğu için elenir |
| `--tur 2` | İkinci tur: her model ilk turu okuyup pozisyonunu değiştirir (2× süre) |
| `--tur 3` | Üçüncü tur — pahalı, çoğu zaman gereksiz |
| `--cikti rapor.md` | Konuşmayı + kararı markdown'a yaz |

## Model havuzu (ölçülmüş, 3 Ekim 2026)

| Model | Aile | Not |
|---|---|---|
| `claude-opus-4-6-thinking` | Anthropic | Konuşur **ve** kararı verir |
| `claude-sonnet-4-6` | Anthropic | Opus yedek |
| `gpt-oss-120b-medium` | OpenAI | En hızlı (3,5 sn) |
| `gemini-3.5-flash-lite` | Google | Dayanıklı |
| `gemini-3.1-flash-lite` | Google | Gemini 3.5 yedeği |

**Ölü modeller:** `gemini-3.8-flash-tiered`, `gemini-3-flash` — üç denemede de timeout.

Tüm modeller OmniRoute'un `antigravity/*` rotasından gelir. **OpenRouter kullanılmaz → kredi harcanmaz.**

## Kritik kural — aynı aileden ikinci model gelmez

Claude Opus + Claude Sonnet birlikte çağrılırsa ikisi de aynı eğilimleri paylaşır, birbirini onaylar, çeşitlilik ölür. Bu yüzden `sec()` her aileden en fazla bir model alır. **Genişletirken aile sayısını koru, adet ekleme.**

## Zorunlu işaretleme

Toplantı çıktısında modelin dediğini **aktarmakla yetinme.** Kullanıcıya şunu ver:

1. **Karar** — tek cümle, ne yapılacak
2. **Neden** — hangi model neye dayandı
3. **Çelişki** — modeller nerede anlaşamadı (varsa), bu genelde en değerli kısım
4. **Süre ve maliyet** — kaç model, kaç saniye

Modellerin arasındaki **anlaşmazlığı** saklama. Üçünün de birbirini onayladığı toplantı, bir modele sormaktan farklı bir şey üretmez — o zaman söyle.

## Çıktı biçimi

```
Toplantı: 3 model (Anthropic, OpenAI, Google) · 45 sn · 3.515 token · 0 hata

Karar: <tek cümle>
Neden: <hangi model, hangi gerekçe>
Çelişki: <varsa — en değerli kısım>
```

## Tuzaklar

| Tuzak | Gerçek |
|---|---|
| "429 aldım, modeller ölmüş" | Hayır — paralel istekten. Sırayla deneyince çalışır |
| "Toplantıda 8 model daha iyi" | Hayır — aile çeşitliliği adetten önemli |
| "3 turda daha derin düşünürler" | 2. tur bazen fark yaratır, 3. tur neredeyse hiç |
| "Modeller birbirini onaylıyor, işe yaramaz" | Anlaşmazlık yoksa zaten tek model yeterli, açıkça söyle |

Aracı çalıştırmadan önce konuyu net yaz. Belirsiz konu, belirsiz toplantı demektir.