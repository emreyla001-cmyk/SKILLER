---
name: offensive-business-logic
description: "Web/mobil/API penetrasyon testinde business logic zafiyet testi. İş akışı bypass, state machine ihlalleri, çok adımlı süreç suistimali, fiyat/miktar/indirim manipülasyonu, para birimi karmaşası, kupon birleştirme, iade/chargeback suistimali, logic sınırlarında race condition'lar, gizli akışlara parametre kurcalama, rol/tenant sınır ihlalleri, kontrol zamanı vs kullanım zamanı (TOCTOU), anti-automation yenme, sahtekârlık tespiti atlatma ve abonelik/kota suistimalini kapsar. Yüzeysel OWASP Top 10 kapsamı tamamlandıktan sonra uygulamaya kapsam belirlerken veya asset işlemci/marketplace/fintech/e-ticaret/SaaS niteliğinde olup logic açıklarının doğrudan finansal etki ürettiği durumlarda kullan."
---

# Business Logic -- Saldırı Testi Metodolojisi

Business logic açıkları, bug bounty'de en yüksek ödüllü zafiyet sınıfıdır ve tarayıcı
(scanner) ile tespit etmesi en zor olanıdır. Geliştiricinin belirttiği davranış ile
saldırganın sistemi kabul etmeye ikna edebileceği davranış arasındaki boşlukta yaşarlar.

## Hızlı İş Akışı

1. Her çok adımlı akışı bir state machine olarak haritalayın (durumlar + izin verilen geçişler + yan etkiler)
2. Her geçiş için sorun: kim çağırabilir, hangi durumda, hangi girdilerle, kaç kez
3. Her ekseni (durum, kimlik, girdi, sıklık) varsayım açısından sınayın
4. Açıkları birleştirin -- tek eksenli açık genelde düşük şiddet; zincirler kritiktir
5. Bulgu başına finansal etkiyi belirleyin (saldırı başına kayıp × ölçek)

---

## Keşif -- Logic'i Haritalama

### State Machine'i Kur

Her kullanıcı akışı için şunu çiz:
- **Durumlar**: sepet, ödeme bekleniyor, ödendi, kargoya verildi, iade edildi, iptal edildi
- **Geçişler**: hangi API/UI eylemi, hangi rol, hangi önkoşullar
- **Yan etkiler**: bakiye değişimi, stok değişimi, e-posta, webhook

Şu geçişleri ara:
- Orta durumları atlayanları (`paid` olmadan `cart` → `shipped`)
- Olmaması gerekirken geri alınabilir olanları (`shipped` → `cart`)
- Yan etkiyi birden fazla kez tetikleyenleri
- Rol ötesi (cross-role) çağrıya izin verenleri

### Gizli / İç Endpoint'ler

```bash
# Compare authenticated and unauthenticated JS bundles for buried admin routes
diff <(curl https://app/main.js) <(curl -H "Cookie: ..." https://app/main.js)

# Look for flag/feature toggles that change UI but not server-side enforcement
grep -E '(isAdmin|isInternal|featureFlag|debug)' bundle.js

# API spec (OpenAPI/Swagger) often lists endpoints the UI never calls
curl https://app/api/openapi.json | jq '.paths | keys'
```

---

## İş Akışı / State-Machine Bypass

### Zorunlu Bir Adımı Atla

```http
# Normal flow: /verify-email → /set-password → /enable-2fa → /dashboard
# Try jumping directly:
GET /dashboard
GET /api/account/details
POST /api/payout-settings
```

```http
# Checkout flow: /cart → /address → /shipping → /payment → /confirm
# Skip /payment by replaying /confirm with a previous order's payment-token reference:
POST /api/order/confirm
{ "cartId": "current", "paymentRef": "<old-paid-order-payment-ref>" }
```

### Tek Kullanımlı Bir Eylemi Replay Et

```http
# Refund endpoint without idempotency
POST /api/orders/123/refund   # First call: $50 refunded, order marked refunded
POST /api/orders/123/refund   # Second call: server checks "is order refunded?" — race the check (see TOCTOU)
```

### Durum Düşürme (State Downgrade)

Finalize edilmiş bir nesneyi, mutasyonların etki edeceği düzenlenebilir bir duruma geri taşı:

```http
PUT /api/order/123
{ "status": "draft" }   # If accepted, you can now edit the price field
PUT /api/order/123
{ "items": [{ "id": "tv", "price": 1 }] }
```

### Doğrudan Endpoint Çağrımı

Yol (route) seviyesi RBAC doğru kurulmadıysa, birçok admin/arka uç geçişi UI bunları gizlese bile herhangi bir kimlik doğrulamalı kullanıcıdan erişilebilir.

```bash
# Enumerate verbs on every discovered path
for path in $(cat paths.txt); do
  for v in GET POST PUT PATCH DELETE OPTIONS; do
    code=$(curl -s -o /dev/null -w "%{http_code}" -X $v -H "Authorization: Bearer $T" https://app$path)
    echo "$v $path $code"
  done
done | grep -v -E ' (401|403|404) '
```

---

## Fiyat / Miktar / Para Birimi Manipülasyonu

### Negatif / Sıfır / Ondalık Miktarlar

```http
POST /api/cart/add
{ "sku": "tv", "qty": -1 }      # Refund issued for adding negative items?
{ "sku": "tv", "qty": 0.0001 }  # Float rounding: $0 line item, full product shipped?
{ "sku": "tv", "qty": 9e99 }    # Overflow → wraps to small number, $0 cost?
```

### Saklı Fiyat Alanları

```http
POST /api/checkout
{ "items": [{"sku":"tv","qty":1,"price":1}], "total": 1, "tax": 0, "shipping": 0 }
```

Sunucu, istemciden gelen `price`'a güveniyorsa fiyatı siz belirleyin. Her sayısal alanı
test edin -- `price`, `total`, `discount`, `tax`, `shipping`, `subtotal`, `currency`.

### Para Birimi Karmaşası

```http
POST /api/checkout
{ "amount": 100, "currency": "JPY" }   # Pay 100 JPY (~$0.65) for $100 USD product?
{ "amount": 100, "currency": "VND" }   # Even better
{ "amount": 100, "currency": "BTC" }   # Or worse: pay in BTC at $1 BTC = $1?
```

Ara: eksik para birimi normalizasyonu, özensiz döviz kuru cache'i, kullanıcı girdisiyle yapılmış döviz kuru sorguları.

### Kupon / İndirim Mantığı

```http
# Apply same coupon multiple times
POST /api/cart/coupon { "code": "SAVE50" }
POST /api/cart/coupon { "code": "SAVE50" }   # Stacks?
POST /api/cart/coupon { "code": "save50" }   # Case sensitivity gives second slot?
POST /api/cart/coupon { "code": "SAVE50 " }  # Whitespace ditto?

# Coupon for a different product
POST /api/cart/apply-coupon { "code": "FREEMOUSE", "appliedTo": "macbook" }

# Negative discount (becomes a surcharge that reduces total when coupon stacked with another)
POST /api/admin/coupon { "code": "X", "percent": -50 }   # If admin endpoint reachable

# Expired coupon: change date in payload?
POST /api/cart/coupon { "code": "BLACKFRIDAY", "appliedAt": "2023-11-25T00:00:00Z" }
```

### Sepet Kurcalama

```http
# Add a cheap item, edit the SKU server-side
POST /api/cart/add { "sku": "pen", "qty": 1 }
PUT  /api/cart/items/abc { "sku": "macbook" }      # SKU swap with pen's price retained?
```

---

## İade / Chargeback / Ödeme Çıkışı Suistimali

### Ödediğinden Fazlasını İade Al

```http
POST /api/orders/123/refund { "amount": 99999 }
```

### Az İadele, Tam Parayı Al

Sipariş 5 ürünle gider, siz 1 tanesini iade edersiniz ve siparişin tam tutarını istersiniz.
Logic iade edilen ürün başına hesaplaması gerekirken *sipariş* başına hesaplıyorsa
ürünleri bedavaya alırsınız.

### İadeyi Farklı Yönteme Çevir

```http
POST /api/orders/123/refund { "method": "store-credit" }
# vs original card payment → store credit can be transferred / sold
```

### Ödeme Hesabında Race

```http
PUT  /api/payout-account { "iban": "ATTACKER" }
POST /api/withdraw { "amount": 1000 }
PUT  /api/payout-account { "iban": "ORIGINAL" }   # Restore before audit
```

---

## Kimlik / Tenant / Rol Sınırı

### Multipart / Parameter Pollution ile Rol Karmaşası

```http
POST /api/users/me
role=user&role=admin              # Last-wins parser → admin
{"role": "user", "role": "admin"} # JSON last-wins
```

### Gizli Alanda Tenant ID Değişimi

```http
POST /api/invoices
{ "amount": 100, "tenantId": "victim-corp", "billTo": "attacker" }
# Charges victim-corp for attacker's order
```

### Mass Assignment / Alan Beyaz Listesi

```http
PUT /api/users/me
{ "email": "x@y.com", "isAdmin": true, "credits": 10000, "tenantId": "victim" }
```

Formun gösterdiği alanlarla sınırlı kalmayın; modelde var olan her alanı test edin.

### Nesne Bağlantısıyla Dolaylı Yetki

```http
POST /api/projects/PUBLIC-PROJECT/share-token   # Anyone can mint
GET  /api/projects/PUBLIC-PROJECT/internal-only-data?token=...
# Sharing API meant for collaborators bypasses role check on data API
```

---

## Logic Sınırlarında Race Condition

Durumu önce okuyup sonra ona göre eylem yapan logic kontrolleri TOCTOU'a tabidir.
(Ayrıca: `offensive-toctou`, `offensive-race-condition` dosyalarına bak.)

### Tek-Paket Çoklu İstek

```python
# Burp Repeater "Send group in parallel (single-packet attack)" — HTTP/2 over TLS,
# all requests' last frames sent in one TCP segment. Server processes them concurrently.
```

### Yaygın Logic Yarışları

| Akış | Race |
|------|------|
| Kupon kullanımı | N farklı `apply-coupon` çağrısının her biri "kullanılmamış" görüyor |
| 2FA doğrulaması | Kilitlenme (lockout) sayacı artmadan kodu eşzamanlı N kez gönderin |
| Para çekme | Eşzamanlı çekimlerin her biri bakiyeyi tam görüyor |
| Oy / Beğen / Tepki | "Kullanıcı başına bir" kontrolü yarışla alt edilir |
| Davet kabulü | Çoklu kabul → birden fazla koltuk (seat) verilir |
| Ücretsiz deneme kaydı | Eşzamanlı kayıtlar → e-posta başına birden fazla deneme |
| Hediyelik kart kullanımı | Eşzamanlı redeem → tek kart çoklu harcanır |
| Stok rezervasyonu | Son ürün için eşzamanlı alım → fazla satış (oversell), farkı tedarikçi öder |

### Genişletme (Amplification)

```python
# Send 30 parallel "redeem $10 gift card" requests, all see balance = $10
# Result: $300 credited from a $10 card
```

---

## Anti-Otomasyon / Sahtekârlık Yenme

### Captcha / Rate Limit Bypass

| Bypass | Mekanizma |
|--------|----------|
| Token yeniden kullanımı | Bir captcha çözümü, token'ı birçok istekte tekrar replay edin |
| Endpoint ikizleme | `/api/v1/login` rate-limited, `/api/v2/login` değil |
| Header rotasyonu | `X-Forwarded-For: <random>` IP başına sayacı sıfırlar |
| HTTP/2 stream multiplexing | Tüm streamler aynı bağlantı olarak sayılır → sadece pencere |
| Method/harf varyasyonu | `POST /Login` vs `POST /login` farklı anahtarda sayılır |

### Cihaz Parmak İzi / Hız (Velocity)

- Yeni cihaz → step-up auth istenir. Yakalanan cihaz cookie'lerini / FingerprintJS hash'ini replay edin.
- Velocity sayaçları (saatte 5 giriş) sık sık `userid` başına değil `(userid, ip)` çifti başına gösterilir.
- Risk skoru eşikleri: küçük alışverişler incelemeden geçer. Eşiği test edin ($99.99 vs $100).

### Ücretsiz Deneme / Kayıt Suistimali

```http
# Email aliasing
attacker+1@gmail.com, attacker+2@gmail.com         # Plus-aliasing
attacker.@gmail.com, a.t.t.acker@gmail.com         # Dots ignored on Gmail
attacker@googlemail.com                            # gmail/googlemail equivalence

# Phone number recycling (number-portable VOIP) — identity not unique
# Device-ID rotation (mobile testing) — wipe storage, new install
```

### Referans / Ödül Döngüleri

```http
POST /api/refer { "email": "a@x.com" }   # +$5 to me when they sign up
# Sign up the alias, receive referral
POST /api/refer { "email": "a+1@x.com" }  # Repeat — many sign-ups, all same person
```

---

## Abonelik / Kota / Tier Suistimali

### Tier Düşürme Premium Özellikleri Korur

```http
PUT /api/subscription { "tier": "free" }   # Cancel paid
GET /api/feature/premium-export             # Still works because feature flag cached?
```

### Döngü İçinde Kota Sıfırlama

```http
PUT /api/subscription { "tier": "pro" }   # +1000 quota
PUT /api/subscription { "tier": "free" }  # Resets to 0? Or just caps display?
PUT /api/subscription { "tier": "pro" }   # +1000 again — net 2000 in one cycle
```

### Ek Servis (Add-On) Biriktirme

```http
POST /api/addons { "id": "extra-storage" }   # +10GB
POST /api/addons { "id": "extra-storage" }   # Stacks to 20GB?
POST /api/addons { "id": "extra-storage" }   # Or charges once, stacks N times?
```

---

## Zaman Tabanlı Mantık

### Header'dan Zaman Yolculuğu

```http
POST /api/checkout
Date: Wed, 01 Jan 2020 00:00:00 GMT      # Server-trusted time?
X-Request-Time: 1577836800
```

### Promosyon Dönemi

İstemci tarafındaki saat pencerenin içine ayarlansın; sunucu `X-Promo-Time` parametresini doğrulasın. Eski (stale) promosyon cache'i bugün dünün fiyatlarını uygular.

### Token / Oturum Süresi Bitişi

Orijinal token'ın süresini kontrol etmeyen refresh token endpoint'i → süresiz oturum uzatması.

---

## Açıkları Birleştir — Kritik Bulguların Yeri

Tek eksenli bulgular ilgi çeken şeylerdir; **zincirler** ödeme getiren şeydir.

**Örnek zincir (gerçek, ödül ödenmiş bounty):**
1. Kupon birleştirme `100% off` × 2 → negatif toplam
2. Negatif toplam → store kredi verilir ("fazla ödeme" iadesi)
3. Store kredi, hediyelik karta dönüştürülebilir
4. Hediyelik kartta race condition → çoğaltılır
5. Hediyelik kart, ortağın sitesinde nakde eşdeğerde harcanır

**Zincir şablonu:**
- Sistemin size verdiği bir şeyi bulun (kredi, puan, slot, koltuk)
- Çoğaltma yolu bulun (race, replay, birleştirme/stacking)
- Değere dönüştürme yolu bulun (aktarma, iade, ödeme çıkışı)

---

## Penetrasyon Testi Yaklaşımı

```
Day 1:  Map state machines for top 3 money flows.
Day 2:  Per state, list what the UI does. Check what the API allows.
Day 3:  Single-axis tests (price tampering, role mass-assignment, replay, currency).
Day 4:  Race conditions on every "one-shot" action.
Day 5:  Chain the findings. Quantify financial impact per chain.
```

Her bulguyu şöyle belgeleyin: önkoşullar → kesin istek dizisi → durum delta'sı → işlem başına finansal etki → ölçekleme faktörü.

---

## Raporlama Kancaları

Business-logic bulguları, zinciri anlamayan sınıflandırıcılar (triager) tarafından sıklıkla
aşağı çekilir. Her zaman şunları ekleyin:

- Tasarlanan akış ile elde edilen akışın diyagramı
- Uçtan uca çalışan betikli PoC (elle adım içermeyen)
- İşlem başına dolar tutarı ve tekrarlanabilirlik ifadesi
- Doğru katmandaki düzeltme (state machine validator, salt input validation değil)

---

## Temel Kaynaklar

- OWASP WSTG-BUSL -- Business Logic Testing bölümü
- PortSwigger Web Security Academy: Business logic vulnerabilities izi
- MITRE ATT&CK: T1539 (Steal Web Session Cookie), T1078 (Valid Accounts) -- zincirlenmiş erişim için
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/business-logic.md
