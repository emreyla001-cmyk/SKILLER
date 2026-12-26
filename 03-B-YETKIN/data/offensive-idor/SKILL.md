---
name: offensive-idor
description: "offensive-idor yetenek ve analiz rehberi."
---
## Tam Metodoloji

# Insecure Direct Object References (IDOR)

## Kestirme Yol

```mermaid
flowchart LR
    A[Create Test Accounts] --> B[Discover Features]
    B --> C[Intercept Traffic]
    C --> D[Switch IDs in Requests]
    D --> E{IDOR Found?}
    E -->|Yes| F[Document Vulnerability]
    E -->|No| G[Try Protection Bypass]
    G --> H[Monitor Information Leaks]
```

- Her uygulama rolü için iki hesap oluştur; birini saldırgan hesabı, diğerini kurban hesabı olarak belirle.
- Uygulamada IDOR'a yol açabilecek özellikleri keşfet. Hassas bilgi döndüren veya kullanıcı verisini değiştiren özelliklere özellikle dikkat et.
- 2. adımda keşfettiğin özelliklere geri dön. Proxy ile, hassas işlevler arasında gezinirken tarayıcı trafiğini yakala.
- Her hassas isteği proxy ile yakala ve isteklerde gördüğün ID'leri değiştir. ID değişimi başka bir kullanıcının bilgisine erişim sağlıyor veya onun verisini değiştirmene izin veriyorsa bu bir IDOR'dur.
- Uygulama IDOR'a bağışıklı görünüyorsa umutsuzluğa kapılma. Bu fırsatta bir koruma atlatma tekniği dene. Uygulama kodlanmış (encoded), hash'lenmiş veya rastgeleştirilmiş ID kullanıyorsa, kodu çözmeyi veya ID'yi tahmin etmeyi deneyebilirsin. Ayrıca uygulama bir ID istemediği halde ona bir ID verebilirsin. Son olarak, bazen istek metodu tipini veya dosya tipini değiştirmek her şeyi değiştirir.
- Dışa aktarma dosyalarında, e-postada ve diğer metin uyarılarında bilgi sızıntısını izle. Bugünkü bir IDOR yarın bir bilgi sızıntısına yol açabilir.

## Mekanizmalar

```mermaid
flowchart TD
    A[IDOR Vulnerabilities] --> B[Missing Authorization Checks]
    A --> C[Client-Side ID Transmission]
    A --> D[Predictable Resource Identifiers]
    A --> E[Insufficient Access Control Logic]
    A --> F[Improper Session Handling]
    A --> G[Reliance on Obfuscation]

    B --> H[Horizontal Access Control Failures]
    C --> H
    D --> I[Vertical Access Control Failures]
    E --> I
    F --> J[Context-Dependent Access Control Failures]
    G --> J
```

Insecure Direct Object References (IDOR), uygulama bir iç uygulama nesnesine referansı yetersiz erişim kontrolüyle dışa açtığında ortaya çıkar. Bu güvenlik açıkları, saldırganın bu referansları manipüle ederek yetkisiz verilere erişmesini veya yetkisiz eylemler yapmasını sağlar.

IDOR güvenlik açıkları, bir kullanıcının belirli bir kaynağa erişme veya onu değiştirme izni olup olmadığını doğrulamayan kusurlu erişim kontrol mekanizmalarından doğar. Başlıca uygulama sorunları şunlardır:

- **Eksik Yetkilendirme Kontrolleri**: Nesnelere erişirken kullanıcı izinlerinin doğrulanmaması
- **İstemci Tarafında ID İletimi**: Sunucu tarafında doğrulama yapılmadan istemcinin verdiği tanımlayıcılara dayanılması
- **Öngörülebilir Kaynak Tanımlayıcıları**: Sıralı veya kolayca tahmin edilebilir nesne referansları
- **Yetersiz Erişim Kontrol Mantığı**: Doğru yetkilendirme olmadan kimlik doğrulaması
- **Hatalı Oturum Yönetimi**: Kaynakların kullanıcı oturumuna bağlanmaması
- **Gizlemeye (Obfuscation) Dayanma**: Gerçek erişim kontrolü olmadan karmaşık tanımlayıcı kullanımı

IDOR'lar çeşitli kalıplarda görünür:

- **Yatay Erişim Kontrol Başarısızlıkları**: Aynı yetki seviyesindeki diğer kullanıcıların kaynaklarına erişim
- **Dikey Erişim Kontrol Başarısızlıkları**: Daha yüksek yetki gerektiren kaynaklara erişim
- **Bağlama Bağlı Erişim Kontrol Başarısızlıkları**: Hatalı bağlamsal durumlara dayalı erişim

## Hunt

### IDOR Güvenlik Açıklarının Tespiti

#### Hazırlık

1. **Birden Fazla Test Hesabı Oluştur**:
   - Farklı yetki seviyelerinde hesaplar kur (ör. normal kullanıcı, premium kullanıcı)
   - Aynı yetki seviyesi içinde birden fazla hesap oluştur

2. **Taban Davranışı (Baseline) Tespit Et**:
   - Normal kaynak erişim örüntülerini belgele
   - Nesne referansı veren tüm uygulama uç noktalarını haritala
   - İsteklerdeki kaynak tanımlayıcılarını tespit et
   - Numaralandırma sırasında varlık (existence) kanal sızıntısı verebilecek önbellek başlıklarını (ETag/Last-Modified) değerlendir

3. **İstek Yakalama Kurulumu**:
   - Bir proxy kur (ör. Burp Suite, OWASP ZAP)
   - Mobil uygulamalar için proxy'nin CA sertifikasını cihaza veya emülatöre kur (ör. mitmproxy veya Burp Mobile Assistant ile) ki HTTPS trafiği yakalanabilsin.
   - Kaynak tanımlayıcı içeren tüm etkileşimleri kaydet
   - Potansiyel IDOR test hedeflerinin bir envanterini çıkar

#### IDOR Güvenlik Açıklarının Bulunması

1. **İstek Parametre Analizi**:
   - URL'lerde, istek gövdelerinde, çerezlerde ve başlıklardaki tanımlayıcıları ara
   - Sık görülen parametre adları:
     ```
     id, user_id, account_id, file, doc, document, record, item, order, number, profile,
     edit, view, filename, object, num, key, userid, uuid, group, role
     ```
   - JWT claim'lerinde (`sub`, `org_id`) veya imzalı çerezlerdeki tanımlayıcılara dikkat et; sunucu yeniden yetkilendirme yapamıyorsa kurcala.

2. **Parametre Manipülasyon Teknikleri**:
   - **Doğrudan Değiştirme**: Sayısal ID'leri değiştir (ör. `id=1` → `id=2`)
   - **Eksik ID'leri Ekle**: Başlangıçta ID içermeyen isteklere ilgili ID'leri eklemeyi dene (ör. `user_id`, `account_id`) (`GET /api/messages` → `GET /api/messages?user_id=<victim_uuid>`). Parametre adları genellikle diğer isteklerden çıkarılabilir veya Arjun gibi araçlarla keşfedilebilir.
   - **GUID/UUID Değişimi**: Bir kullanıcının GUID'ini diğerininkiyle değiştir
   - **Çöz ve Değiştir**: Değiştirmeden önce base64/hex kodlu parametrelerin kodunu çöz
   - **Dizi/Nesne Manipülasyonu**: API isteklerinde dizi elemanları ekle veya değiştir
     ```json
     {"items": [{"id": 123, "owner": "victim"}]} → {"items": [{"id": 456, "owner": "attacker"}]}
     ```
   - **Dosya Tipi Manipülasyonu**: İstenen dosya tiplerini değiştirmeyi veya uzantı eklemeyi dene (ör. `.json`, `.xml`, `.config`). Ruby uygulamaları `/resource/123` ile `/resource/123.json` isteklerine farklı yanıt verebilir.
   - **Joker Karakter Testi**: ID'leri joker karakterle değiştir (ör. `GET /api/users/*`). Nadir görülür ama denemeye değer.
   - **Dizi Tabanlı Erişim**: ID'leri bir dizi içinde sarmalamayı dene (ör. `{"id":19}` → `{"id":[19]}`).
   - **JSON Nesne Sarmalama**: ID'yi iç içe bir JSON nesnesine sarmalamayı dene (ör. `{"id":111}` → `{"id":{"id":111}}`).
   - **Sayısal vs Sayısal Olmayan ID'ler**: Uygulama sayısal olmayan ID kullanıyorsa (GUID, kullanıcı adı), olası sayısal karşılıklarla değiştirmeyi dene (ör. `account_id=UUID` → `account_id=123`).
   - **Parametre Adı Değiştirme**: Alternatif parametre adları dene (ör. album_id → account_id). Kullanıcılar arası değişiklikler için JSON Patch (RFC 6902) ve JSON Merge Patch (RFC 7386) gövdelerini fuzz et.

- **Çoklu Değer Testi**: Aynı parametreye birden fazla değer ver (ör. `id=123&id=456`, `user_id=attacker_id&user_id=victim_id`, `user_id=attacker_id[]&user_id=victim_id[]`). Atlatma Teknikleri bölümündeki HTTP Parameter Pollution'a bak.
- **Yeni Özellik Odağı**: Yeni eklenen özelliklere özel dikkat et; erişim kontrolleri zayıf olabilir. Mobil ve eski API sürümlerini de dahil et.
- **Önbellek Sondajı**: Tam erişim olmadan varlığı çıkarsamak için CDN önbellek anahtarlarını ve `If-None-Match` sondajını kullan.

3. **Uç Nokta Analizi Soruları**:
   Nesne ID kabul eden her uç nokta için şunu sor:
   - Bu ID özel veya hassas bir kaynağa mı (halka açık kaynağa değil) referans veriyor?
   - Bu tip kaynak için _benim_ meşru ID'lerim neler?
   - Bu API ile hangi farklı kullanıcı rolleri etkileşiyor? (kullanıcı, admin, yönetici vb.)

4. **Gizli Parametre Keşfi**:
   - İstemci tarafındaki JavaScript kodunu gizli parametreler için analiz et
   - Mobil uygulama API haberleşmesini kontrol et
   - Ek tanımlanabilir referanslar için yanıt verilerini incele

5. **Websocket Keşfi**:
   - Websocket'lerin nasıl başlatıldığını tespit et
   - Bir şeyi değiştirmek için manipüle edilebilir mi kontrol et
   - Hedefin mobil/masaüstü uygulamalarını da test ettiğinden emin ol
   - Nesne ID içeren mobil derin bağlantıları (deep link) ve intent filter'ları incele; uygulama dışı çağrı (cross-app invocation) dene.

6. **Test Metodolojisi**:
   1. Kaynağa A Kullanıcısı olarak eriş ve isteği yakala
   2. Tüm tanımlayıcıları not et (açık ve gizlenmiş)
   3. B Kullanıcısı olarak giriş yap
   4. A Kullanıcısının isteğini B oturumuyla yeniden oynat (replay)
   5. Diğer kullanıcılara ait kaynaklara erişmek için tanımlayıcıları değiştir
   6. Hem okuma hem yazma işlemlerini test et (ve tüm diğer uygulama sınır alanlarını)
   7. Mobil uygulama varsa o platform için ayrı bir kullanıcı oluştur ve orada da IDOR testi yap

### İleri Düzey IDOR Test Teknikleri

```mermaid
mindmap
  root((IDOR Testing))
    ::icon(fa fa-bug)
    style root fill:#f96,stroke:#333,stroke-width:2px

    id1(Blind Detection)
      ::icon(fa fa-eye-slash)
      style id1 fill:#bbf,stroke:#33f,stroke-width:1px
      id1.1[Comparative Response Analysis]
        style id1.1 fill:#ddf,stroke:#33f
      id1.2[Out-of-Band Detection]
        style id1.2 fill:#ddf,stroke:#33f
      id1.3[Side-Channel Analysis]
        style id1.3 fill:#ddf,stroke:#33f

    id2(Mass Testing)
      ::icon(fa fa-rocket)
      style id2 fill:#fbf,stroke:#939,stroke-width:1px
      id2.1[Automated Identifier Enumeration]
        style id2.1 fill:#fdf,stroke:#939
      id2.2[Parallel Testing with Burp]
        style id2.2 fill:#fdf,stroke:#939
      id2.3[Pattern Recognition]
        style id2.3 fill:#fdf,stroke:#939

    id3(Protection Bypass)
      ::icon(fa fa-shield)
      style id3 fill:#bfb,stroke:#393,stroke-width:1px
      id3.1[ID Obfuscation Bypass]
        style id3.1 fill:#dfd,stroke:#393
      id3.2[Access Control Bypass]
        style id3.2 fill:#dfd,stroke:#393
      id3.3[Reference Leakage Exploitation]
        style id3.3 fill:#dfd,stroke:#393
```

#### Blind IDOR Tespiti

1. **Karşılaştırmalı Yanıt Analizi**:
   - Geçerli ve geçersiz kaynak ID'leri arasındaki yanıtları karşılaştır
   - Yanıt sürelerinde, boyutlarında veya hata mesajlarındaki ince farkları ara
   - Birden fazla istekteki varyasyonları tespit için otomasyondan yararlan

2. **Bant Dışı Tespit**:
   - Değiştirilebilir parametrelere izleme URL'leri yerleştir
   - Kaynağa erişildiğinde callback olup olmadığını izle
   - Başarılı erişimi tespit için sunucu callback'lerini kullan

3. **Yan Kanal (Side-Channel) Analizi**:
   - Ek ipuçları için ağ trafiğini analiz et
   - Zamanlama farklarını veya yanıt boyutu varyasyonlarını ara

#### Toplu IDOR Testi

1. **Otomatik Tanımlayıcı Numaralandırma**:

```python
import requests

session = requests.Session()
# Login code here...

# Test range of IDs
for id in range(1, 1000):
    response = session.get(f"https://example.com/api/documents/{id}")
    if response.status_code == 200:
        print(f"Found accessible document: {id}")
        # Log response for later analysis
```

2. **Burp ile Paralel Test**:
   - Sıralı ID'ler için sayı payload'ları kullan (büyük aralıkları test et, ör. 100-1000+).
   - Gözlemlenen örüntülerden GUID/UUID'ler için özel sözcük listeleri kullan
   - Başarılı erişimi tespit etmek için Grep Match kuralları kur

3. **Örüntü Tanıma**:
   - Sık IDOR imzaları için yanıt örüntülerini analiz et
   - Tekrar eden veya öngörülebilir erişim örüntülerini ara

## Atlatma Teknikleri

### ID Gizleme (Obfuscation) Atlatması

- **Hash'lenmiş ID'ler**: Meşru hash'lenmiş ID'leri topla ve kullanıcılara eşleştir
- **Kodlanmış ID'ler**: base64/hex kodlamalarını çöz ve değerleri değiştir
  ```
  /api/document/MjQ2 (base64 of "246") → /api/document/MjQ3 (base64 of "247")
  ```
- **Şifrelenmiş ID'ler**: Şifreleme örüntülerini tespit et ve ilgili ID'leri test et

### Erişim Kontrol Atlatması

- **HTTP Metot Değiştirme**: GET'i POST veya PUT ile değiştir
  ```
  GET /api/users/123 → POST /api/users/123
  ```
- **İçerik Tipi Manipülasyonu**: Content-Type başlıklarını değiştir
  ```
  Content-Type: application/json → Content-Type: application/xml
  ```
- **Parameter Pollution (HTTP)**: Farklı değerlerle parametreyi çoğalt. Sunucu ilk veya son tekrarı tercih olarak farklı davranabilir.
  ```
  GET /api/document?id=attacker_id&id=victim_id
  GET /api/users?user_id=attacker_id[]&user_id=victim_id[]
  ```
- **Parameter Pollution (JSON)**: JSON nesnesinde aynı anahtarı iki kez ver. Davranış ayrıştırıcıya bağlıdır.
  ```json
  { "user_id": "attacker_id", "user_id": "victim_id" }
  ```
- **Büyük/Küçük Harf / Yol Normalizasyonu Atlatması**: Yol veya router kontrollerini atlatmak için farklı büyük/küçük harf kombinasyonlarını, harmanlanmış kodlamaları, dot-segment'leri (../) ve URL kodlu eğik çizgileri (%2F) dene.
  ```
  GET /admin/profile → GET /ADMIN/profile
  ```
- **Path Traversal Atlatması**: Nesneye referans veren parametreler içinde path traversal dizileri kullan.
  ```
  POST /users/delete/MY_ID/../VICTIM_ID
  ```
- **Eski API Sürümü Testi**: Birden fazla API sürümü varsa (ör. /v1/, /v2/), IDOR'ü eski, muhtemelen daha zayıf güvenlikli sürümlerde test et.
  ```
  GET /v3/users/123 → 403 Forbidden
  GET /v1/users/123 → 200 OK
  ```

### IDOR için Request Smuggling

- **HTTP Request Smuggling**: Arka uç isteklerine kurbanın ID'sini enjekte etmek için CL.TE veya TE.CL smuggling kullan

  ```
  POST / HTTP/1.1
  Content-Length: 4
  Transfer-Encoding: chunked

  1
  Z
  Q
  ```

  Ön uç `user_id` parametresini siler ama arka uç, smuggle edilmiş istek parçasından geçirir

### Mass Assignment IDOR

- **Parametre Enjeksiyonu**: Orijinal şemada olmayan alanlar ekle
  ```json
  { "name": "John", "role": "admin", "user_id": "victim_id", "is_admin": true }
  ```
- **Harf Düzeni Varyasyon Testi**: Hem camelCase hem snake_case varyantlarını test et
  ```
  userId vs user_id vs UserId vs USER_ID
  ```
- **İç İçe Nesne Enjeksiyonu**: İç içe nesnelere yetkilendirme alanları ekle
  ```json
  {
    "profile": {
      "name": "John",
      "owner_id": "attacker_id",
      "target_id": "victim_id"
    }
  }
  ```

### Referans Sızıntısı İstismarı

- **HTML/JS Kaynaklarından ID Toplama**:
  - Sayfa kaynağından, JavaScript dosyalarından ID'leri çıkar
  - Sızan ID'ler için AJAX isteklerini analiz et

- **API Yanıt Analizi**:
  - Liste yanıtlarını diğer kullanıcıların kaynaklarının ID'leri için kontrol et
  - Hata mesajlarında veya hata ayıklama bilgisinde ID ara
  - Tanımlayıcı çevirebilecek uç noktaları kontrol et (ör. e-postadan GUID'a).
  - ID'leri analitik beacon'larından, log uç noktalarından, GraphQL hata önerilerinden veya arama/otomatik tamamlama API'lerinden topla.

## Güvenlik Açıkları

### Yaygın IDOR Güvenlik Açığı Kalıpları

```mermaid
graph LR
    A[IDOR Patterns] --> B[API Endpoint Vulnerabilities]
    A --> C[Function-Specific Vulnerabilities]

    B --> D[RESTful API IDORs]
    B --> E[GraphQL IDORs]
    B --> F[JSON/XML Parameter IDORs]

    C --> G[Account Management]
    C --> H[Financial Operations]
    C --> I[Content Management]
    C --> J[Administrative Functions]
```

#### API Uç Noktası Güvenlik Açıkları

- **REST API IDOR'ları**: REST API'larda kaynak tanımlayıcılarının doğrudan manipülasyonu

  ```
  GET /api/users/123/profile → GET /api/users/456/profile
  ```

- **GraphQL IDOR'ları**: GraphQL sorgularında nesne tanımlayıcılarının değiştirilmesi

  ```graphql
  query {
    user(id: "attacker_id") {
      changePassword(newPassword: "pwned")
    }
  }
  ```

- **JSON/XML Parametre IDOR'ları**: İç içe parametrelerin değiştirilmesi
  ```json
  {"user": {"id": 123, "action": "view"}} → {"user": {"id": 456, "action": "view"}}
  ```

#### İşleve Özgü Güvenlik Açıkları

- **Hesap Yönetimi IDOR'ları**:
  - Başka bir kullanıcının profiline, ayarlarına veya kişisel bilgisine erişim
  - Başka bir kullanıcının hesap detaylarını değiştirme

- **Finansal IDOR'lar**:
  - Başka bir kullanıcının ödeme yöntemlerine veya finansal kayıtlarına erişim
  - Sipariş detaylarını, fiyatları veya ödeme bilgisini değiştirme

- **İçerik Yönetimi IDOR'ları**:
  - Özel belgelere, medyaya veya gönderilere erişim
  - İçerik sahipliğini veya izinleri değiştirme

- **Yönetimsel İşlev IDOR'ları**:
  - Yönetimsel arayüzlere veya işlevlere erişim
  - API uç noktaları üzerinden yetkili eylemler çalıştırma

- **OAuth/OIDC IDOR'ları**:
  - OAuth akışlarında `state` veya `code` parametrelerinin manipülasyonu
  - Diğer kullanıcıların yetkilendirme kodlarıyla token uç noktalarına erişim
  - IDOR üzerinden PKCE code_verifier atlatması

- **2FA/MFA IDOR'ları**:
  - Başka kullanıcılar için yedek kod üretim uç noktalarına erişim
  - `/api/users/{user_id}/totp-secret` üzerinden TOTP sırlarını alma
  - Başka hesapların 2FA'sını kapatma

- **Bildirim/Webhook IDOR'ları**:
  - Bildirim tercihlerini değiştirme: `/api/notifications/settings/{user_id}`
  - Diğer kiracıların (tenant) webhook yapılandırma uç noktalarına erişim
  - Başka kullanıcıların bildirim geçmişini okuma

- **Gerçek Zamanlı Özellik IDOR'ları**:
  - Doğrudan nesne referansı olarak Socket.io/WebSocket oda ID'leri
  - Öngörülebilir oda tanımlayıcılarıyla canlı sohbet odasına erişim
  - Kullanıcı/org ID'li gerçek zamanlı gösterge veri akışları

### GraphQL

- Yetkilendirmeyi yalnızca kök resolver'da değil alan (field) bazında uygula; aliasing, fragment'lar, topaklı (batched) ve kalıcı (persisted) sorguları test et.
- Üretim ortamında introspection'ı kısıtla veya kapıla (gate); hata mesajlarını temizle. Kardeş nesne tiplerine ulaşmak için `__typename` geçişlerini fuzz et.
- Mutasyonlarda ve topaklı sorgularda `id` argümanlarını ve iç içe nesne ID'lerini değiştir; nesne bazında sahiplik kontrollerini doğrula.

### gRPC / Protobuf

- Mikroservisler giderek gRPC kullanıyor; ID'ler ikili (binary) mesajlarda yaşar. grpcurl ve fuzz'lerle test et; her metottan yetkilendirmeyi doğrula.
- Sunucu reflection açıksa `.proto` tanımlarını çek; üretimde reflection'ı mümkün olduğunca kapat.

### Cloud-Native Nesne URL'leri

- Presigned URL'ler (S3/GCS/Azure) doğrudan nesne referansıdır; kısa süre Sonu, metot kapsamı, opsiyonel IP kısıtı ve GET'te arka uçta yeniden doğrulama gerektir.
- `Key=`/nesne yolunu, sorgu parametrelerini veya kimlik bilgilerini (ör. `X-Amz-Security-Token`) kurcalayıp başkalarının dosyalarını yeniden oynatmayı dene; kiracılar arası (cross-tenant) yeniden kullanımı test et.

### Gözlemlenebilirlik / OpenTelemetry Sızıntıları

- Zipkin veya Jaeger gibi trace sistemleri genellikle kullanıcı ID'leri içeren span özniteliklerini ifşa eder.
- `/api/v2/traces` veya `/v1/traces` gibi uç noktaları sorgula, ID'leri topla ve korunan API'lere karşı yeniden oynat.

## Yetkilendirme-as-Code Tuzakları (OPA, Cedar)

- Organizasyonlar yetkilendirmeyi politika motorlarına (OPA, Cedar) devreder. Politika girdilerini doğrudan fuzz et (ör. `POST /v1/data/authz/allow`).
- Rego/Cedar içinde açık sahibi/kiracı kontrollerini doğrula; BOLA vakaları için birim testleri ekle; ilk adımda varsayılanı reddet (deny-by-default).

## Modern Tespit & CI/CD Araçları

- Roller arası paralel test için Burp (Repeater/Intruder/Turbo Intruder) ve auth-diff uzantılarını (ör. Autorize/AuthMatrix) kullan.
- gRPC araçlarını (grpcurl, gRPC Inspector) kullan; üretimde reflection'ı mümkün olabildiğince kapat.
- BOLA/IDOR vakaları üreten CI araçlarını (ör. Pynt, StackHawk, RESTler) kullan ve başarısızlıkta merge'i blokla.

## Metodolojiler

### Araçlar

#### Otomatik IDOR Tespit Araçları

- **Burp Suite Uzantıları**:
  - Authorize: Kullanıcılar arası yanıtları karşılaştırır
  - Authz: Otomatik erişim kontrol testi
  - Auto Repeater: İstekleri değişiklikle yeniden oynatır
  - IDOR Scanner: Özel IDOR tespit uzantısı
  - Pynt: BOLA/IDOR test vakalarını otomatik üreten CLI / CI tarayıcısı.
  - StackHawk: CI'da doğal tarayıcı; BOLA modülü IDOR kontrolleri başarısızsa merge'i bloklar.

- **Özel Araçlar**:
  - Arjun / Parameth: IDOR testinde sık ilgili gizli parametreleri keşfetmek için faydalıdır.
  - AuthMatrix: Web uygulamalarında yetkilendirme testi
  - Astra: REST API'ler için otomatik güvenlik testi
  - IIS-Shortname-Scanner: Yol ifşası testi

- **Çerçeveye Özgü Araçlar**:
  - RESTler: Durum bilgili REST API fuzzing
  - GraphQLmap: GraphQL uç noktalarını IDOR'lar için test etme
  - Kiterunner: API uç nokta keşfi; gizli ve IDOR eğilimli uç noktaları bulur

#### Manuel Test Araçları

- **Proxy Araçları**: Burp Suite, OWASP ZAP
- **API Testi**: Postman, Insomnia
- **Özel Betikler**: requests kütüphaneli Python

### Test Metodolojileri

#### Kapsamlı IDOR Test Süreci

1. **Keşif (Recon) Aşaması**:
   - Tüm uç noktaları ve işlevleri haritala
   - Kimlik doğrulama mekanizmalarını tespit et
   - Tüm nesne referanslarını ve formatlarını belgele

2. **Tespit Aşaması**:
   - Farklı yetki seviyelerinde birden fazla hesap kur
   - Uygulamayla tüm etkileşimleri yakala
   - Potansiyel IDOR test noktalarının katalogunu çıkar

3. **Test Aşaması**:
   - Tespit edilen tüm noktalarda parametre kurcalaması yap
   - Hem okuma hem yazma IDOR'unu test et
   - Her uç nokta için birden fazla atlatma tekniği dene
   - Dolaylı referansları test et (ör. dosya yüklemeleri, dışa aktarmalar)

4. **İstismar Aşaması**:
   - Güvenilir Proof-of-Concept istismarlar geliştir
   - Bulunan güvenlik açıklarının etkisini değerlendir
   - Kapsamı ve ciddiyeti belirle

5. **Raporlama Aşaması**:
   - Net yeniden üretim adımları belgele
   - Gerçek/potansiyel iş etkisini göster
   - Düzeltme önerileri ver

#### Standart Test Senaryoları

##### Hesap Yönetimi Testi

1. A Kullanıcısı olarak giriş yap ve profil ayarlarına eriş
2. Profil görüntüleme/düzenleme isteklerini yakala
3. B Kullanıcısı olarak giriş yap
4. A Kullanıcısının isteklerini B oturumuyla yeniden oynat
5. A Kullanıcısının profiline erişmek/değiştirmek için tanımlayıcıları değiştir

##### Belge Erişimi Testi

1. A Kullanıcısıyla belgeleri yükle
2. Belge erişim/indirme isteklerini yakala
3. B Kullanıcısı olarak giriş yap
4. A Kullanıcısının belgelerine erişmek için tanımlayıcıları değiştir
5. Hem doğrudan erişimi hem liste/arama arayüzlerini test et

##### API Testi

1. Tüm API uç noktalarını ve parametrelerini haritala
2. Nesne tanımlayıcı kabul eden uç noktaları tespit et
3. Yatay erişimi test et (aynı yetki seviyesindeki kullanıcılar arası)
4. Dikey erişimi test et (farklı yetki seviyeleri arası)
5. Dolaylı referansları test et (iç içe nesneler, ilişkiler)
6. İlgili mobil API uç noktalarını farklar veya sızıntılar için kontrol et.
7. Paralel yönetimsel uç noktaların olup olmadığına bak (ör. `/api/users/myinfo` vs `/api/admins/myinfo`).

### Yüksek Etkili IDOR Hedefleri

IDOR ararken şu yüksek etkili uç noktalara öncelik ver:

1. **Kullanıcı Profil Ayarları**:
   - /settings/profile
   - /user/profile
   - /user/settings
   - /account/settings
   - /username
   - /profile

2. **Ödeme ve Finansal Uç Noktalar**:
   - Salt okunur görünen nesnelerde bile create/update/delete işlemlerini test et (ör. PUT isteğiyle fiyat değiştirme).
   - Ödeme bilgisi işleyen her uç nokta
   - Sipariş işleme sistemleri
   - Finansal kayıt erişim noktaları

3. **Yönetimsel İşlevler**:
   - Kullanıcı yönetimi arayüzleri
   - Sistem yapılandırma uç noktaları
   - Erişim kontrol ayarları

4. **Kimlik Doğrulama & MFA Uç Noktaları**:
   - /api/users/{id}/backup-codes
   - /api/users/{id}/totp
   - /api/users/{id}/disable-2fa
   - /oauth/authorize (state parametresi)
   - /api/users/{id}/sessions

5. **Bildirim & Haberleşme**:
   - /api/notifications/{id}
   - /api/webhooks/{id}/config
   - /api/users/{id}/email-preferences
   - /api/alerts/{id}/settings

6. **Gerçek Zamanlı & İşbirliği**:
   - /socket.io/?room={id}
   - /api/rooms/{id}/join
   - /api/live-sessions/{id}
   - /api/collaborative-docs/{id}

## Zincirleme ve Yükseltme

IDOR güvenlik açıkları sık sık başka sorunlarla zincirlenebilir veya yetki yükseltmeye kullanılabilir:

- **IDOR + Bilgi İfşası**: IDOR öngörülemez bir tanımlayıcı (ör. UUID) gerektiriyorsa, bu tanımlayıcıları sızdıran başka bir açık bul (ör. kullanıcıları listeleyen bir API uç noktası). Sızan ID'leri IDOR'u istismarda kullan.
- **IDOR + Stored XSS**: IDOR diğer kullanıcıların görebileceği veriyi değiştirmeye izin veriyorsa (ör. profil adını değiştirme, yorum gönderme), bir XSS payload'ı enjekte et. Bu, IDOR'ü diğer kullanıcıları etkileyen Stored XSS'e yükseltir.
- **Özellik İstismarı için IDOR**: IDOR'ü uygulama özelliklerini istismar için kullan — başka bir kullanıcının sepetine ürün atmak, onun adına eylemler tetiklemek veya hesabına bağlı kaynakları tüketmek gibi.

## Düzeltme Önerileri

- **Uygun Yetkilendirmeyi Uygula**: Her kaynak isteği için erişim haklarını doğrula
- **Dolaylı Referanslar Kullan**: Doğrudan referansları oturum başına geçici token'larla değiştir
- **Sunucu Tarafında Doğrulama**: İstenen nesnenin geçerli kullanıcıya ait olduğunu doğrula
- **Bağlamsal Erişim Kontrolleri**: Yalnız kaynak sahipliğinin ötesinde bağlamı da dikkate al
- **Yetkilendirme Çerçeveleri**: ABAC, RBAC gibi özel yetkilendirme çerçeveleri kullan
- **En Az Ayrıcalık İlkesi**: Erişimi gereken gereklilikle sınırla
- **Hız Sınırlandırma (Rate Limiting)**: Brute force IDOR keşfini önlemek için hız sınırı uygula
- **Aktivite Kaydı**: Hassas kaynaklara erişim denemelerinin tümünü logla
- **Oturum Bağlama**: Kaynakları doğrulanmış oturumlara açıkça bağla
- **Girdi Doğrulaması**: Tüm girdi parametrelerini tip, format ve aralık yönünden doğrula
- **Varsayılanı Reddet (Deny-by-Default)**: Nesne sahibini ve kiracıyı ilk katmanda yetkilendir; fail-closed uygula.
- **Birim/Sözleşme Testleri**: Uç nokta/alan başına yetkilendirme birim testleri ve BOLA vakası üreten CI tarayıcıları ekle.
- **Önbellek Bölmeleme**: CDN önbelleklerini kimlik başlıklarına göre böl; özel kaynaklarda önbelleğe alınabilir 200/304 verme.

