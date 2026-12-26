---
name: offensive-oauth
description: "offensive-oauth yetenek ve analiz rehberi."
---
## Tam Metodoloji

# OAuth Güvenlik Testi

## Kısayol

- Hatalı redirect doğrulamasını ara (open redirect'ler)
- state parametresi manipülasyonunu/eksikliğini test et
- Kimlik doğrulamayı bypass etmek için OAuth akışlarını manipüle et
- redirect_uri'de URL path traversal dene
- Kaynak kod/repo'larda client secret sızıntısı avla
- Hatalı scope doğrulamasını ara

## Mekanizmalar

- **OAuth 2.0**, token'lar aracılığıyla kaynaklara sınırlı erişim yetkisi verir; kimlik için **OIDC** ile eşleştirilir.
- **Temel Akışlar**:
  - Authorization Code (public client'lar için PKCE ile)
  - Client Credentials (servis-servise)
  - İmkân olduğunda Implicit ve ROPC'den kaçın
- **Ana Bileşenler**:
  - Resource Owner (kullanıcı)
  - Client (üçüncü parti uygulama)
  - Authorization Server (token'ları verir)
  - Resource Server (korumalı kaynakları barındırır)
  - Token'lar (access ve refresh)
- **Sağlamlaştırma Eklentileri**:
  - PAR (Pushed Authorization Requests), JAR (Request Objects), JARM (JWT-secured responses)
  - Sender-constrained token'lar (DPoP, mTLS)
  - Confidential client'lar için `private_key_jwt` veya mTLS client authentication

### OAuth/OIDC Hususları

- **Her yerde PKCE**: Confidential client'lar ve native uygulamalar dahil; `code_verifier` zorunlu kılınmalı ve doğrulanmalı.
- **Nonce/state bağlama**: OIDC'de `nonce` mevcut ve eşleşmiş olmalı; `state` tahmin edilemez ve session'a bağlı olmalı.
- **`redirect_uri` birebir eşleşme**: Önceden kayıtlı allowlist'e karşı birebir string eşleşmesi dayat; wildcard/path traversal yok.
- **`aud`/`azp`/`iss` dayatması**: Token'ları sıkı doğrula; clock skew ve JWKS `kid` rotasyonu davranışı dahil.
- **Front-channel logout/login CSRF**: Logout CSRF'sini doğrula; saldırgan hesabına zorla giriş saldırılarından savun.
- **ID Token vs Access Token**: API'ler ID token kabul etmemeli; `token_type` ve audience'yi kontrol et.
- **Device Code ve CIBA**: Polling hız limitlerini, kod süre bitişini ve device/user kodu bağlamayı doğrula.
- **Refresh Token Rotasyonu**: Yeniden kullanım tespiti ve global geçersizleştirme zincirleri dayat.
- **PAR/JAR/JARM**: Birebir redirect_uri ve girdileri sabitlemek, front-channel parametrelerini korumak için kullan.

### OAuth 2.1 Güncellemeleri

- **Implicit Flow Artık Kullanılmıyor**: Yetkilendirme sunucuları `response_type=token` desteklememeli
- **Password Grant Artık Kullanılmıyor**: ROPC (Resource Owner Password Credentials) güvensiz kabul ediliyor
- **PKCE Zorunlu**: Confidential client'lar dahil tüm OAuth client'lar için zorunlu
- **Birebir Redirect URI Eşleşmesi**: Substring veya prefix eşleşmesine artık izin verilmiyor
- **Refresh Token Sender Constraint**: Refresh token'lar DPoP veya mTLS ile sender-constrained olmalı

### Finansal Düzey API (FAPI) Güvenliği

#### FAPI 1.0 Advanced Profil

- **İmzalı Request Object'ler (JAR)**: Yetkilendirme istekleri imzalı JWT olarak
- **Hybrid Flow**: Ek güvenlik için `response_type=code id_token` kullanır
- **MTLS Client Authentication**: Sertifikaya bağlı token'lar
- **JARM**: JWT ile korunmuş authorization yanıt modu
- **Request Object Şifreleme**: Hassas parametreler şifrelenir

#### FAPI 2.0 Security Profil

- **Pushed Authorization Requests (PAR)**: İstek parametreleri ayrılmış endpoint'e POST edilir
- **DPoP (Demonstrating Proof-of-Possession)**: Token, istemcinin key çiftine bağlanır
- **Client Authentication**: `private_key_jwt` veya MTLS zorunlu
- **Grant Management**: Zengin yetkilendirme istekleri ve grant yönetim API'si

```mermaid
graph TD
    User[Resource Owner] -->|Initiates flow| Client
    Client -->|Authorization Request| AuthServer[Authorization Server]
    AuthServer -->|Authentication| User
    User -->|Approves access| AuthServer
    AuthServer -->|Authorization Code| Client
    Client -->|Code + Client Secret| AuthServer
    AuthServer -->|Access Token| Client
    Client -->|Access Token| ResourceServer[Resource Server]
    ResourceServer -->|Protected Resource| Client

    style User fill:#b7b,stroke:#333,color:#333
    style Client fill:#aae,stroke:#333,color:#333
    style AuthServer fill:#9f9,stroke:#333,color:#333
    style ResourceServer fill:#e9a,stroke:#333,color:#333
```

## Hunt

- OAuth akışlarını proxy ile araya girerek yakala (Burp/ZAP)
- redirect_uri parametrelerini manipüle et
- state parametresini kaldır/boz
- PKCE implementasyonlarını test et
- Tarayıcılarda token işlenişini incele
- Client secret sızıntısı var mı bak
- Scope işleme mantığını analiz et
- Hesap bağlama/kaldırmayı test et
- Token doğrulama prosedürlerini gözden geçir
- Refresh token güvenliğini incele

#### Native/Mobil

- Callback havuza alınmaması (hijacking) için App Links/Universal Links doğrulamasını kontrol et.
- Mobildeki OAuth proxy bileşenleri issuer ve JWKS doğrulasın; client secret'ları binary'ye gömme.

#### SPA/Tarayıcı

- Authorization Code + PKCE kullan; haklı gerekçe yoksa Implicit/Hybrid'den kaçın.
- Token'ları bellekte tut; cookie kullanılacaksa `__Host-` prefix'i ve `HttpOnly; Secure; SameSite` ile ayarla.

### Authorization Code Flow

- İlk yetkilendirme isteği `response_type=code` içerir
- İstek biçimi: `/authorization?client_id=12345&redirect_uri=https://client-app.com/callback&response_type=code&scope=openid%20profile&state=ae13d489bd00e3c24`
- Callback authorization code içerir: `/callback?code=a1b2c3d4e5f6g7h8&state=ae13d489bd00e3c24`
- Daha güvenli; backend kodu token'lara çevirir

```mermaid
sequenceDiagram
    participant User
    participant Client
    participant AuthServer as Authorization Server
    participant API as Resource Server

    User->>Client: 1. Click "Login with Service"
    Client->>AuthServer: 2. Authorization Request (response_type=code)
    AuthServer->>User: 3. Login & Consent
    User->>AuthServer: 4. Approves Access
    AuthServer->>Client: 5. Redirect with Authorization Code
    Client->>AuthServer: 6. Token Request (code + client_secret)
    AuthServer->>Client: 7. Access & Refresh Tokens
    Client->>API: 8. API Request + Access Token
    API->>Client: 9. Protected Resource
```

### Implicit Flow

- İlk yetkilendirme isteği `response_type=token` içerir
- İstek biçimi: `/authorization?client_id=12345&redirect_uri=https://client-app.com/callback&response_type=token&scope=openid%20profile&state=ae13d489bd00e3c24`
- Access token doğrudan URL fragment'ında döner: `/callback#access_token=z0y9x8w7v6u5&token_type=Bearer&expires_in=5000&scope=openid%20profile&state=ae13d489bd00e3c24`
- Frontend token işlenişi nedeniyle daha yüksek zafiyet potansiyeli

```mermaid
sequenceDiagram
    participant User
    participant Client as Client (Browser)
    participant AuthServer as Authorization Server
    participant API as Resource Server

    User->>Client: 1. Click "Login with Service"
    Client->>AuthServer: 2. Authorization Request (response_type=token)
    AuthServer->>User: 3. Login & Consent
    User->>AuthServer: 4. Approves Access
    AuthServer->>Client: 5. Redirect with Access Token in Fragment
    Note over Client: Token stored in browser
    Client->>API: 6. API Request + Access Token
    API->>Client: 7. Protected Resource
```

## Zafiyetler

- **Hatalı redirect_uri doğrulaması**
  - Open redirect'ler
  - Subdomain/path doğrulama bypass
- **CSRF saldırıları** (eksik veya hatalı state parametresi)
- **Token sızıntısı** (referrer header'larındaki URL fragment'lar)
- **Scope yükseltme** (hatalı yetkilendirme)
- **Hesap ele geçirme**, hatalı bağlama/kaldırma yoluyla
- **JWT zafiyetleri** (zayıf imza, doğrulama eksikliği)
- **Client secret ifşası** — kaynak kod/git repo'larında
- **Authorization bypass** — hatalı yapılandırılmış implementasyonlarda
- **Session fixation** saldırıları
- **Access token çalması** — XSS/man-in-the-middle ile

#### Authorization Code Injection / Code Değiştirme

- Saldırgan, kurbanın authorization code'unu saldırgan oturumuna enjekte ederek kurban hesabını kendi hesabına bağlar. Etkisizleştirme: state-nonce bağlama ve PKCE.

#### Yöntem 1: OAuth Implicit Flow'da Auth Bypass

- Kullanıcı bilgisi (email, username) ve access token içeren POST isteğini bul
- Implicit flow'da sunucular access token'ı genelde düzgün doğrulamaz
- Token'ı sabit tutarak kullanıcı parametrelerini (email, username) değiştirmeyi dene
- Sunucu, istemcinin sağladığı kimliklere güveniyorsa diğer kullanıcıları taklit etmek mümkün olabilir

#### Yöntem 2: Zorlanmış Profil Bağlama

- OAuth profil bağlama işlevselliğini hedefle
- Yetkilendirme isteklerinde `state` parametresi eksik mi kontrol et
- Auth URL'ini code/token kullanılmadan önce kopyalayarak CSRF saldırısı oluştur
- Direkt link veya gömülü iframe olarak kurban'a teslim et
- Saldırganın sosyal medya hesabı kurbanın hesabına bağlanabilir

#### Yöntem 3: redirect_uri ile Hesap Ele Geçirme

- redirect_uri parametresi içeren yetkilendirme isteğini tespit et
- redirect_uri manipülasyonunu test et (harici domain'ler veya open redirect'ler)
- redirect_uri'yi saldırgan kontrolündeki bir endpoint'e (webhook) yönlendir
- Kurbanın authorization code'unu yakalamak için değiştirilmiş auth URL'ini kurban'a teslim et
- Çalınan code ile OAuth akışını tamamla ve kurbanın hesabına eriş

## Metodolojiler

- **Araçlar**:
  - Burp Suite (OAuth Scanner eklentisi)
  - OWASP ZAP
  - OAuth 2.0 Threat Model Toolkit
  - API testi için Postman
  - Token analizi için JWT_Tool
  - OAuthSecurity Cheatsheet Scanner
- **Teknikler**:
  - Akış manipülasyonu
  - Parametre bozma (tampering)
  - Token analizi
  - Replay saldırıları
  - Sosyal mühendislik (token için phishing)
  - DPoP proof doğrulama testi
  - MTLS sertifika doğrulama testi
  - PAR endpoint istismarı
  - Token exchange akışı testi

## Zincirleme ve Yükseltme

### OAuth → Tam Hesap Ele Geçirme

1. **Open Redirect → Authorization Code Çalma**:
   - Güvenilir bir domain'de open redirect keşfet
   - redirect_uri'yi open redirect'e yönlendiren OAuth akışı hazırla
   - Kurban kötü amaçlı linke tıklar, OAuth akışını tamamlar
   - Authorization code, open redirect üzerinden saldırgana yönlenir
   - Saldırgan code'u access token'a çevirir

2. **CSRF → Hesap Bağlama Saldırısı**:
   - Sosyal hesap bağlamak için OAuth akışı başlat
   - Code kullanılmadan önce authorization callback URL'ini yakala
   - URL'i CSRF yoluyla kurban'a teslim et
   - Kurbanın hesabı saldırganın sosyal hesabına bağlanır
   - Saldırgan sosyal hesapla giriş yaparak kurbanın hesabına erişir

3. **XSS → Token Çalma**:
   - Uygulamada XSS zafiyeti bul
   - localStorage'dan access token çalmak için script enjekte et
   - Çalınan token'larla kurbanın API kaynaklarına eriş
   - Refresh token'lar da çalındıysa kalıcı erişim sürdür

### OAuth → Yanal Hareket

1. **Token Exchange → Servis Taklidi**:
   - Düşük yetkili bir access token al
   - RFC 8693 token exchange ile farklı bir servis için token talep et
   - Zayıf doğrulama, yetkisiz servise erişime izin verir
   - Microservice'ler arasında yanal hareket et

2. **Scope Yükseltme → Yetki Yükseltme**:
   - Sınırlı scope'lu bir token al
   - Refresh token exchange'ini manipüle ederek daha geniş scope talep et
   - Zayıf scope doğrulaması, yükseltilmiş izin verir
   - Ayrıcalıklı API endpoint'lerine eriş

3. **IdP Confusion → Cross-Tenant Erişim**:
   - Birden fazla IdP'li çok kiracılı (multi-tenant) uygulama
   - Tenant A'nın IdP'sinden authorization code al
   - Code'u Tenant B'nin token endpoint'inde çevir
   - Zayıf issuer doğrulaması, cross-tenant erişim sağlar

### OAuth → Backend İstismarı

1. **JWT Algorithm Confusion → Signature Bypass**:
   - Geçerli bir JWT access token al
   - Algoritmayı RS256'dan HS256'ya çevir
   - Token'ı public key ile imzala (HMAC secret gibi kullanarak)
   - Backend algoritmayı düzgün doğrulayamıyor
   - Yetki yükseltme için keyfi token'lar üret

2. **redirect_uri üzerinden SSRF → İç Servis Erişimi**:
   - OAuth sağlayıcısı iç redirect_uri'ye izin veriyor
   - redirect_uri'yi iç serviçe yönlendir (http://169.254.169.254)
   - Authorization yanıtı iç serviçe gönderilir
   - Bulut metadata'sına veya iç API'lere erişmek için kullan

3. **Token Replay → Session Hijacking**:
   - Ağ dinlemesi (sniffing) veya loglar üzerinden access token yakala
   - Token istemciye bağlanmamış (DPoP/MTLS yok)
   - Token'ı saldırganın sisteminden replay et
   - Kurbanın oturumunu ele geçir ve kaynaklara eriş

## Düzeltme Önerileri

### OAuth 2.1 / Modern Implementasyon

- **OAuth 2.1'i uygula**: En güncel güvenlik önerilerini benimse
  - Implicit ve Password grant'ları kullanımdan kaldır
  - Tüm client'lar (public ve confidential) için PKCE zorunlu kıl
  - redirect_uri için birebir eşleşme dayat
  - Yeniden kullanım tespiti olan refresh token rotasyonu uygula

- **state parametresini dayat**: Her zaman zorunlu, kriptografik rastgele, tek kullanımlık
- **Token claim'lerini sıkı doğrula**:
  - `aud` (hedef kitle): resource server ile eşleşmeli
  - `iss` (veren): bilinen issuer'lara karşı doğrula
  - `exp` (son geçerlilik): clock skew toleransıyla dayat (maks 60s)
  - `nbf` (geçerlilik başlangıcı): varsa doğrula

- **Güvenli token saklama**:
  - localStorage'ı asla kullanma (XSS ile çalınabilir)
  - `__Host-` prefix'li httpOnly cookie veya yalnızca bellek içi saklama kullan
  - Uygun cookie flag'lerini ayarla: `HttpOnly; Secure; SameSite=Strict`

### Gelişmiş Güvenlik Özellikleri

- **PAR (Pushed Authorization Requests) uygula**: Parametreleri `/par` endpoint'ine POST et
- **DPoP (Demonstrating Proof-of-Possession) kullan**: Access token'ları istemcinin public key'ine bağla
- **Confidential client'lar için MTLS uygula**: Sertifikaya bağlı access token'lar
- **JAR (JWT-secured Authorization Request) kullan**: Yetkilendirme isteği parametrelerini imzala
- **JARM (JWT-secured Authorization Response) değerlendir**: İmzalı yetkilendirme yanıtları

### Token Yönetimi

- **Kısa ömürlü access token'lar**: En fazla 5-15 dakika
- **Refresh token rotasyonu**: Her kullanımda yeni refresh token ver
- **Refresh token yeniden kullanım tespiti**: Yeniden kullanımda token ailesinin tamamını iptal et
- **Token binding**: Token'ları DPoP veya MTLS ile istemciye bağla

### Standartlar ve Uyumluluk

- **OAuth 2.1** (draft) rehberliğini izle
- Finansal veriyle çalışıyorsan **FAPI** uygula
- **RFC 6819** OAuth threat model'ini izle
- Native uygulamalar için **RFC 8252**'yi benimse
- Güvenli token exchange için **RFC 8693**'ü değerlendir
- DPoP için **RFC 9449**'u uygula

### Düzenli Güvenlik Uygulamaları

- İmza key'lerini düzenli döndür (6-12 ayda bir)
- Kısa TTL'li (< 1 saat) JWKS uygula
- İstemci yapılandırmasında güvenilir issuer'ları sabitle
- Düzenli OAuth güvenlik denetimi yap
- Kütüphane ve bağımlılıkları güncel tut

