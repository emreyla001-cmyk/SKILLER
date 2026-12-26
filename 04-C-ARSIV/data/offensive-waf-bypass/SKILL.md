---
name: offensive-waf-bypass
description: "offensive-waf-bypass yetenek ve analiz rehberi."
---
## Tam Metodoloji

# WAF Bypass Teknikleri

Bir Web Uygulama Güvenlik Duvarı (WAF), HTTP isteklerini analiz edip şüpheli trafiği tespit ve engelleme kuralları uygulayan, web uygulamalarını çeşitli saldırılara karşı koruyan bir güvenlik aracıdır. Bu belge, güvenlik değerlendirmeleri sırasında WAF korumalarını bypass etmek için etkili teknikleri özetler.

```mermaid
graph TD
    A[Client] -->|HTTP Request| B[WAF]
    B -->|Filtered Request| C[Web Application]
    C -->|Response| D[WAF]
    D -->|Filtered Response| A

    E[Attacker] -->|Malicious Request| B
    B -->|Blocked| E

    F[Attacker with<br>Bypass Techniques] -->|Obfuscated<br>Malicious Request| B
    B -->|Request Appears Legitimate| C

    style B fill:#f9a,stroke:#333,color:#333
    style E fill:#f66,stroke:#333,color:#333
    style F fill:#f66,stroke:#333,color:#333
```

## WAF Genel Bakış

WAF'lar iki temel modelde çalışır:

- **Negatif Model (Blacklist tabanlı)**: Bilinen kötücül istekleri engellemek için önceden belirlenmiş imzaları kullanır; yaygın zafiyetlere karşı etkilidir
- **Pozitif Model (Whitelist tabanlı)**: Yalnızca belirli desenlere uyan isteklere izin verir; varsayılan olarak geri kalan her şeyi engeller

## Popüler WAF'lar

- **Cloudflare** — `__cf_bm`, `cf_clearance`, `cf_chl_*` çerezleri ve "/cdn-cgi/" yollarından tanınır (çerezler yaklaşık her 30 dakikada bir yenilenir)
- **Akamai**
- **Imperva/Incapsula** — "X-CDN: Incapsula" başlıklarına bakın
- **AWS WAF** — Genellikle `AWSALB` veya `AWSALBCORS` çerezlerini ayarlar
- **Sucuri** — "X-Sucuri-ID" başlıklarını kontrol edin
- **DataDome**
- **F5 Networks**
- **Barracuda**
- **Fortinet**
- **ModSecurity** — Açık kaynak WAF, genellikle Apache ile kullanılır
- **NAXSI** — NGINX için açık kaynak WAF
- **Azure Front Door**
- **Fastly Next-Gen WAF**
- **Cloudflare AI WAF**
- **Radware**
- **Coraza** — Go ile yazılmış modern açık kaynak WAF

## Tespit Yöntemleri

```mermaid
flowchart LR
    A[WAF Detection Methods] --> B[Control Page Analysis]
    A --> C[HTTP Header Inspection]
    A --> D[Cookie Analysis]
    A --> E[Route Examination]
    A --> F[JavaScript Object Analysis]

    B --> B1[Block Pages]
    B --> B2[Challenge Pages]
    B --> B3[CAPTCHA Systems]

    C --> C1[Custom Security Headers]
    C --> C2[Server Headers]
    C --> C3[CDN Markers]

    D --> D1[WAF-specific Cookies]
    D --> D2[Challenge Cookies]

    E --> E1[CDN Paths]
    E --> E2[WAF Asset Routes]

    F --> F1[Protection Objects]
    F --> F2[Challenge Scripts]

    style A fill:#f96,stroke:#333,stroke-width:2px,color:#333
```

1. **Kontrol Sayfalarını İnceleyin** — Birçok WAF erişimi engellerken belirli sayfalar gösterir
2. **HTTP Başlıklarını Analiz Edin** — Yanıt başlıklarında WAF'a özgü göstergeleri kontrol edin
3. **Çerezleri İnceleyin** — WAF'lar genellikle özel çerezler ayarlar (örn. Cloudflare için cf_clearance)
4. **Belirli Yolları Arayın** — örn. Cloudflare için /cdn-cgi/
5. **JavaScript Nesnelerini Kontrol Edin** — WAF'lar özel JS nesneleri enjekte eder (örn. `\_cf_chl_opt`)
6. **JA3/JA4/TLS Parmak İzleri** — İstemcinizin TLS parmak izini yaygın tarayıcı parmak izleriyle karşılaştırın; uyuşmazlıklar sıkça engellenir.
7. **HTTP/2/3 Desteği** — Protokol müzakeresini tespit edin; bazı WAF politikaları protokole göre farklılık gösterir.

### WAF'ların Parmak İzini Çıkarma

Yaygın WAF'lara özgü bazı parmak izleri:

- **Apache Genel**: Metot türünü küçük harfle yazmak (örn. `GET` yerine `get`)
- **IIS Genel**: Metottan önce sekme kullanmak (örn. `    GET /login.php HTTP/1.1`)
- **Cloudflare**: JavaScript doğrulamalı challenge sayfaları
- **ModSecurity**: Belirli hata mesajları ve engelleme sayfaları
- **AWS WAF**: AWSELB çerezleri ve belirli başlıklar
- **Fastly Next‑Gen WAF**: `fastly-debug-*` başlıkları (etkinse), yanıtlardaki servis kimlikleri
- **Cloudflare Bot Fight Mode/AI WAF**: Turnstile varlığı, managed challenge akışları, Bot Management başlıkları

## Bypass Teknikleri

### 1. Yerleşim (Residential) IP Kullanımı

- **Veri merkezi IP'leri** WAF'lar tarafından kolayca tespit edilir
- **Yerleşim (residential) IP'leri** ISP'lerden geldiği için meşru görünür
- **Mobil IP'ler** mobil kullanıcılara farklı içerik gösteren siteler için kullanışlıdır
- IP tabanlı hız sınırlamalarından kaçınmak için proxy rotasyon servisleri kullanın

### 2. Headless Tarayıcıları Sertleştirin

Headless tarayıcılar, WAF'ların onları otomasyon aracı olarak tanımasına yardım eden özel başlıklar veya değişkenler ayarlar. Headless tarayıcıları insan benzeri göstermek için şu kütüphaneleri kullanın:

- Selenium için `undetected_chromedriver`
- Puppeteer/Playwright için `puppeteer-extra-plugin-stealth`
- Playwright için `playwright-extra` + `playwright-extra-plugin-stealth`

### 3. Web Scraping API'lerini Kullanın

ZenRows gibi servisler şu gelişmiş anti-bot tekniklerini uygular:

- Premium proxy'ler
- JS rendering
- WAF bypass kabiliyeti
- CAPTCHA çözme
- Protokol emülasyonu (HTTP/2 push/HTTP/3), humanization özellikleri

### 4. Origin Sunucusuna Doğrudan Bağlanın

- Origin sunucusunun IP'sini bulmak için Shodan gibi servisleri veya CloudFlair gibi araçları kullanın
- İstekler geçerli bir alan adından geliyormuş gibi görünecek biçimde düzenleyin
- Sunucuya doğrudan bağlanarak WAF katmanını tamamen bypass edin
- Geçmiş DNS kayıtlarını kontrol edin (örn. `securitytrails` API ile) – 2024 araştırması, Fortune‑100 origin'lerinin yaklaşık %40'ının bayat A kayıtlarıyla açık olduğunu buldu
- HTTP/3 için `Alt-Svc` sızıntısını, Workers/Edge yönlendirmelerinin bucket hostname'lerini ifşa eden yanlış yapılandırmalarını kontrol edin

```mermaid
sequenceDiagram
    participant Attacker
    participant WAF
    participant Origin as Origin Server

    Note over Attacker,Origin: Normal Route (Blocked)
    Attacker->>WAF: Malicious Request
    WAF->>Attacker: Request Blocked

    Note over Attacker,Origin: Origin Bypass
    Attacker->>Attacker: Find Origin IP (Shodan, etc.)
    Attacker->>Origin: Direct Request with Host Header
    Origin->>Attacker: Response (WAF Bypassed)
```

### 5. WAF Solver'ları Kullanın

- **BypassWAF** — Eski DNS A kayıtlarına bakarak güvenlik duvarlarını aşar
- **Cfscrape** — Cloudflare korumasını bypass etmek için Python modülü
- **Cloudscraper** — Cloudflare bekleme odasından kaçmak için Python kütüphanesi

### 6. JavaScript Challenge'larını Tersine Mühendislik Yapın

- WAF'ların enjekte ettiği JavaScript parçacıklarını analiz edin
- Challenge'ın nasıl çalıştığını anlayın
- Challenge gereksinimlerini karşılayan özel çözümler üretin

### 7. CAPTCHA Bypass Teknikleri

- **Cloudflare Turnstile** — düşük sürtünmeli CAPTCHA alternatifi; bkz. `cloudflare_turnstile_bypass` PoC (GUI tabanlı, YMMV)
- **CAPTCHA çözme servislerini kullanın** — Genellikle pahalıdır ve her zaman güvenilir değildir
- **Otomatik CAPTCHA solver'lardan yararlanın** — Farklı CAPTCHA türleri için çeşitli kütüphaneler vardır
- **Önleme önlemlerini uygulayın** — CAPTCHA'ların ortaya çıkmasını engelleyen teknikler kullanın

#### Cloudflare Turnstile Bypass

```javascript
// Visibility bypass: Complete Turnstile in hidden iframe
const iframe = document.createElement("iframe");
iframe.style.display = "none";
iframe.src = "https://challenges.cloudflare.com/...";
document.body.appendChild(iframe);

// Token reuse test: Check if cf_clearance tokens are single-use
// Save token from successful solve, attempt reuse across sessions

// Timing attack: Solve challenge, delay submission to test token expiry
setTimeout(() => submitWithToken(token), 60000);
```

**Araçlar:**

- `cf-clearance-scraper` (Turnstile destekli 2024 fork'u)
- `cloudflare-turnstile-solver` — Tarayıcı otomasyonuyla otomatik çözme
- `turnstile-bypass` — Turnstile uygulamalarını test etmek için araştırma aracı

### 8. Honeypot Tuzaklarından Kaçının

- Görünmez öğelerle (`display: none`) etkileşime girmeyin
- Opaklığı sıfır veya ekran dışına konumlanmış öğeleri atlayın
- Olası honeypot'ları tespit etmek için HTML yapısını analiz edin
- Gizli form alanlarını doldurmaktan kaçının

### 9. Tarayıcı Parmak İzini Alt Edin

- Canvas parmak izi sonuçlarını rastgeleleştirin veya yanlış gösterin
- Parmak izi verisine gürültü ekleyen eklentiler kullanın
- User agent'i ve diğer HTTP başlıklarını periyodik olarak değiştirin
- Farklı cihazlar gibi görünmek için donanım/yazılım özelliklerini yanlış gösterin

### 10. TLS Parmak İzi Kaçışı

- Handshake sırasında TLS parametrelerini değiştirin
- SSL/TLS yapılandırmasının özelleştirilmesine izin veren kütüphaneler kullanın
- Meşru tarayıcıların TLS parmak izleriyle eşleşin
- `noble-tls` veya `ja4py` gibi kütüphanelerle JA3 ve JA4 parmak izlerini rastgeleleştirin
- Desteklenen SSL/TLS şifrelerini bulmak için `abuse-ssl-bypass-waf` aracını düşünün
- Şifre takımlarını, ALPN sırasını ve imza algoritmalarını hedef tarayıcı sürümleriyle hizalayın.

### 11. İnsan Davranışı Simüle Edin

- İstekler arasında rastgele gecikmeler ekleyin
- Mantıksal gezinme örüntüleri izleyin
- Fare hareketi ve kaydırma davranışı uygulayın
- Sayfa öğeleriyle doğal biçimde etkileşime girin
- İstek örüntülerini ve zamanlamayı değişken tutun
- DOM API'leri ve canvas davranışıyla eşleşmek için stealth eklentili tarayıcı motorları (Playwright/Selenium) kullanın.

```mermaid
mindmap
  root((WAF Bypass Techniques))
    Network Level
      Residential IPs
      Origin Server Direct
      IP Rotation
      Distributed Requests
    Browser Emulation
      Headless Browser Fortification
      TLS Fingerprint Evasion
      JS Challenge Solving
      Human Behavior Simulation
    Request Manipulation
      Header Manipulation
      Parameter Pollution
      HTTP Protocol Tricks
      Encoding Variations
    Attack Specific
      SQLi Bypasses
      XSS Obfuscation
      JSON-Based Injection
      Protocol Level Bypass
    Tools & Services
      WAF Solvers
      CAPTCHA Services
      Proxy Rotators
      Web Scraping APIs
```
### 12. SQL Enjeksiyonuna Özgü WAF Bypass'ları

- **Büyük/küçük harf varyasyonu**: `SELECT`, `UNION` yerine `SeLeCt`, `UnIoN`
- **Yorum enjeksiyonu**: Anahtar kelimeleri bölmek için `UN/**/ION SE/**/LECT`
- **Alternatif kodlamalar**:
  - URL kodlama: `UNION` → `%55%4E%49%4F%4E`
  - Hex kodlama: `SELECT` → `0x53454C454354`
  - Unicode kodlama
- **Boşluk manipülasyonu**: `UNION/**/SELECT` veya sekme/yeni satır/carriage return kullanımı
- **Sayısal temsiller**:
  - `1` → `1-0`, `1+0`, `CHAR(49)`
- **String birleştirme**:
  - MySQL: `CONCAT('a','b')`
  - Oracle: `'a'||'b'`
  - MSSQL: `'a'+'b'`
- **Null byte enjeksiyonu**:
  ```
  %00' UNION SELECT password FROM Users WHERE username='xyz'--
  ```
- **Çift kodlama**:
  ```
  First pass: / → %2f
  Second pass: %2f → %252f
  ```
- **SQLMAP tamper script'leri**:
  - Tamper script önerisi için Atlas aracını kullanın
  - Birden çok tamper script'i kombinasyon halinde deneyin
  - Belirli WAF'lar için tamper script'lerini özelleştirin
- **JSON tabanlı SQL Enjeksiyonu** (CVE-2023-50969):
  - Birçok WAF (AWS, Cloudflare, F5, Imperva) SQL'deki JSON sözdizimini düzgün desteklemez
  - Örnek: `{"id": {"$gt": "' OR 1=1--"}}`
  - İstismar için JSON parametre desteğiyle SQLMap kullanın
- Yarım genişlik (half-width) Unicode, overlong UTF‑8 gibi karışık kodlamaları, gömülü yorumları ve harf katlama (case folding) farklılıklarından yararlanın.

```mermaid
graph TD
    A[SQL Injection WAF Bypass] --> B[Syntax Manipulation]
    A --> C[Character Encodings]
    A --> D[Alternative Representations]
    A --> E[SQLMap Tamper Scripts]

    B --> B1[Case Variation<br>SeLeCt]
    B --> B2[Comment Insertion<br>UN/**/ION]
    B --> B3[Whitespace Manipulation<br>UNION++++SELECT]

    C --> C1[URL Encoding<br>%55%4E%49%4F%4E]
    C --> C2[Hex Encoding<br>0x53454C454354]
    C --> C3[Double Encoding<br>%252f]
    C --> C4[Unicode Encoding]

    D --> D1[String Alternatives]
    D --> D2[Numeric Alternatives]
    D --> D3[JSON-Based Injection]

    E --> E1[Multiple Script Chaining]
    E --> E2[WAF-Specific Scripts]

    style A fill:#f96,stroke:#333,stroke-width:2px,color:#333
    style B,C,D,E fill:#bbf,stroke:#333,color:#333
```

### 13. XSS'e Özgü WAF Bypass'ları

- **Bağlam Farkındalıklı Payload'lar**: Payload'ları yerleştirilecekleri konuma göre hazırlayın:

  ```
  # HTML Context
  <img src=x onerror=alert(1)>

  # HTML Attribute Context
  " onmouseover="alert(1)

  # JavaScript Context
  ';alert(1);//
  ```

- **Mutation XSS (mXSS)**: Sanitizörleri bypass etmek için HTML ayrıştırma tuhaflıklarını kullanın:

  ```
  <noscript><p title="</noscript><img src=x onerror=alert(1)>">
  ```

- **Alternatif Etiket Kullanımı**:

  ```
  <svg onload=alert(1)>
  <body onload=alert(1)>
  <details open ontoggle=alert(1)>
  ```

- **JavaScript Obfiskasyonu**:

  ```
  <script>eval(atob('YWxlcnQoMSk='))</script>
  <img src=x onerror="window['al'+'ert'](1)">
  ```

- **Kara Listeye Alınmış Kelimelerden Kaçınma**:

  ```
  <script>al\u0065rt(1)</script>
  <svg onload=setTimeout('al'+'ert(1)')>
  ```

- **Protokol Obfiskasyonu**:

  ```
  <a href="javas&#99;ript:alert(1)">Click Me</a>
  <a href="data:text/html;base64,PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg==">Click Me</a>
  ```

- **CSS Tabanlı Saldırılar**:

  ```
  <style>@keyframes x{}</style><xss style="animation-name:x" onanimationend="alert(1)"></xss>
  <div style="background-image:url('javascript:alert(1)')">
  ```

- **CSP Bypass Teknikleri**:
  - JSONP endpoint kötüye kullanımı: `<script src="https://allowed-domain.com/jsonp?callback=alert(1)"></script>`
  - DOM clobbering: `<form id=self><input name=location>` sonrasında `self.location`
  - İzin verilen alan adlarını kullanmak: CSP'de whitelist'e alınmış ve kötüye kullanılabilecek script kaynaklarını bulun
  - İzin verilen origin'lerdeki JSONP, postMessage veya gadget endpoint'lerini kötüye kullanın; Trusted Types boşluklarını kontrol edin.

- **Polyglot XSS**: Birden çok bağlamda çalışan payload'lar:
  ```
  jaVasCript:/*-/*`/*\`/*'/*"/**/(/* */oNcliCk=alert() )//%0D%0A%0D%0A//</stYle/</titLe/</teXtarEa/</scRipt/--!>\x3csVg/<sVg/oNloAd=alert()//>\x3e
  ```

### 14. HTTP Protokol Seviyesinde Bypass'lar

- **HTTP Metot Obfiskasyonu**:
  - Sıra dışı HTTP metotları kullanmak
  - HTTP metotlarının büyük/küçük harfini değiştirmek (örn. `GET` yerine `gEt`)
  - HTTP metotlarından önce sekme veya boşluk eklemek

- **İstek Başlığı Manipülasyonu**:
  - WAF işlemesini şaşırtmak için aşırı sayıda başlık eklemek
  - Farklı değerlerle mükerrer başlıklar kullanmak
  - İsteği dahili ağlardan geliyormuş göstermek veya kimliği yanlış göstermek için başlıklar eklemek. Özellikle yanlış yapılandırılmış reverse proxy arkasındaki birçok uygulama, istemci IP'sini veya istenen host'u belirlemek için `X-Forwarded-For` veya `X-Forwarded-Host` gibi başlıklara güvenir. Bunları manipüle etmek çeşitli zafiyetlere yol açabilir:
    - Parola Sıfırlama Zehirlenmesi (Password Reset Poisoning): `X-Forwarded-Host: attacker.com` gibi başlıklar, uygulamanın saldırganın alan adına giden parola sıfırlama bağlantıları üretmesine yol açabilir.
    - IP Kısıtlaması Bypass'ı: Sunucu başlığa güveniyorsa `X-Forwarded-For: <trusted_ip>` veya benzeri başlıklar IP tabanlı erişim kontrollerini bypass edebilir.
    - Açık Yönlendirme (Open Redirect): Host ile ilgili başlıkları (`X-Forwarded-Host`, `Referer`) manipüle etmek kullanıcıları kötücül sitelere yönlendirebilir.
    - SSRF: `X-Forwarded-For` veya `X-Real-IP` gibi başlıklar, dahili IP'leri hedeflemek için manipüle edilebilir (örn. AWS metadata servisi için `169.254.169.254`).
  - Yaygın Spoofing/Bypass Başlıkları: Saldırganlar sunucu davranışını manipüle etmek veya WAF kurallarını aşmak için çeşitli başlıklar kullanabilir. Bazı yaygın örnekler:
    ```
    X-Forwarded-Host: attacker.com
    X-Forwarded-For: 127.0.0.1
    X-Client-IP: 127.0.0.1
    Client-IP: 127.0.0.1
    X-Real-IP: 127.0.0.1
    X-Originating-IP: 127.0.0.1
    X-Remote-IP: 127.0.0.1
    X-Remote-Addr: 127.0.0.1
    Forwarded: for=127.0.0.1;host=attacker.com
    Referer: attacker.com
    Origin: null / attacker.com
    # And many variations like X-Forwarded, X-Forwarded-By, etc.
    ```

- **HTTP Parameter Pollution**:
  - Aynı adda birden çok parametre kullanmak

  ```
  ?id=safe&id=malicious
  ```

  - Proxy/gateway'lerdeki öncelik belirsizliklerinden yararlanmak için kaynakları (query, body, headers, cookies) karıştırın.

- **HTTP RFC Tutarsızlıkları**:
  - Sunucuların HTTP belirtimini işleme biçimindeki farklılıkları sömürmek
  - Yeni satır varyasyonlarından yararlanmak (CR, LF, CRLF)
  - Başlıklara beklenmedik satır sonları eklemek

- **Host Header Spoofing**:
  - `Host` başlığı, istemcinin bağlanmak istediği hostname'i belirler; sanal barındırma (virtual hosting) ve reverse proxy için kritiktir.
  - Bir WAF/proxy filtreleme için yalnızca `Host` başlığına güveniyorsa, meşru bir `Host` değeri gönderilip fiili bağlantının (örn. TLS'de SNI'ı, IP adresi) engellenmiş veya farklı bir hedefe işaret etmesiyle bypass edilebilir.
  - **Mekanizma**:
    1. İstemci `evil.example.com`'a bağlanır (örn. `evil.example.com` IP adresine).
    2. TLS handshake'indeki SNI `evil.example.com` olabilir.
    3. HTTP `Host` başlığı `legit.example.net` (WAF'ın izin verdiği bir alan adı) olarak ayarlanır.
    4. WAF `Host: legit.example.net` görür ve isteğe izin verebilir; altyapı yönlendirme için `Host` başlığını kullanıyorsa veya IP zaten `evil.example.com` olarak çözümlendiyse istek `evil.example.com`'a yönlendirilir.

  - **`curl` ile örnek**:

    ```bash
    # SNI will be evil.example.com (matching the URL)
    # Host header is spoofed to legit.example.net
    curl -H "Host: legit.example.net" https://evil.example.com
    ```

    ```mermaid
    sequenceDiagram
        participant Alice as Alice (Attacker)
        participant Proxy as WAF/Proxy
        participant TargetServer as evil.example.com
        participant AllowedServer as legit.example.net

        Alice->>Proxy: TLS Handshake (SNI: evil.example.com, connects to IP of evil.example.com)
        Proxy-->>TargetServer: Forwards TLS Handshake
        TargetServer-->>Proxy: TLS Handshake Response
        Proxy-->>Alice: TLS Handshake Response

        Alice->>Proxy: HTTP Request (Host: legit.example.net) [Encrypted in TLS]
        Note over Proxy: Proxy inspects Host header 'legit.example.net' (Allowed)
        Proxy->>TargetServer: HTTP Request (Host: legit.example.net)
        TargetServer->>Proxy: HTTP Response
        Proxy->>Alice: HTTP Response
    ```

  - **Uygulanabilirlik**:
    - Yalnızca `Host` başlığını kontrol eden filtreleri bypass eder.
    - Yanlış gösterilen `Host`, kısıtlaması daha az bir alan adına işaret ediyorsa dosya yükleme boyut sınırı gibi kısıtlamaları da aşabilir.
  - **Koruma**:
    - WAF'lar SNI'daki hostname ile `Host` başlığının özdeş olduğunu doğrulamalıdır.
    - Uyuşmazlık halinde istek engellenmelidir (örn. Fortinet'in "Domain Fronting Protection" özelliği).
    - Bu kontrol, yukarıda anlatılan basit Host Header Spoofing'i önler.
    - Katı ALPN ve sertifika SAN kontrollerini zorunlu kılın; HTTP/2'de `:authority` ≈ SNI dayatın.

### 15. İleri Seviye Teknikler

- **HTTP İstek Manipülasyonu**:
  - **Birden Çok Content-Encoding Başlığı**: Çelişen değerlerle birden çok başlık gönderin
    ```
    Content-Encoding: invalid
    Content-Encoding: gzip
    ```
  - **8k Bypass**: WAF işlemesini boğmak için istek parametrelerini aşırı doldurun
  - **Unicode Normalizasyonu Sömürüsü**: Kötücül değerlere normalize olan karakterler kullanın
    ```
    # Using NFKD normalization forms
    unicodedata.normalize('NFKD', payload)
    ```

- **WAF Fuzzing Otomasyonu**:
  - WAF bypass keşfini otomatikleştirmek için "Wafer" gibi araçları kullanın
  - WAF kural işlemesinin kenar durumlarını sistematik olarak test edin
  - Birden çok kaçış tekniğini otomatik dizilerde birleştirin
  - ML tabanlı tespitten kaçmak için geri besleme destekli payload evrimi (genetik algoritma) ekleyin.

- **İleri Kodlama Teknikleri**:
  - **HTML Etiket Kodlamaları**: Belirli noktalara sembol enjekte etmek
  - **Özel DOM Olayları**: Filtreyi aşan DOM olayları tetiklemek
  - **Çift Unicode Kaçışı (Double Unicode Escaping)**: '1' karakteri için `\u00\u0036\u0031`
  - **MIME Smuggling**: Multipart boundary hileleri, zincirli proxy'ler üzerinden karışık `Content‑Type` bildirimleri.

- **IP Parçalama (Fragmentation) Saldırıları**:
  - HTTP isteklerini birden çok pakete dağıtın
  - WAF'lar bunları hedef sunucudan farklı biçimde yeniden birleştirebilir
  - Modern middlebox'ların parçaları normalize edip attığına dikkat edin; kullanmadan önce uygulanabilirliği ölçün.

- **Zamanlama Tabanlı Teknikler**:
  - WAF zaman aşımı (timeout) tutarsızlıklarından yararlanın
  - WAF işlemesinin yoğun olduğu anlarda istek gönderin
  - İnceleme zamanlamasını değiştirmek için request coalescing ve uzun ömürlü HTTP/2 akışlarını kullanın.

- **Makine Öğrenmesi Tabanlı Kaçış (ML-Based Evasion)**:
  - Tespitten kaçan payload'lar üretmek için ML kullanın
  - WAF geri beslemesine göre payload'ları ayarlayın
  - İmza tespitinden kaçmak için saldırı örüntülerini aşamalı evriltirin
  - Cloudflare **AI WAF Attack Score**, payload'lar daha az ağırlıklı özelliklere gömülerek kandırılabilir (örn. multipart dosya adları)
  - n‑gram/gömmeli (embedding) modelleri yanıltmak için entropy'yi ve payload tokenizasyonunu değişken tutun.

- **Tarayıcı Hatalarının Sömürüsü**:
  - Tarayıcıya özgü ayrıştırma tuhaflıklarından yararlanın
  - WAF'lar ile tarayıcıların içeriği yorumlama farklarından yararlanın

### 16. HTTP/2, HTTP/3 ve İleri Protokol Bypass'ları

- **HTTP/2 `:authority` Başlığı Bypass'ı**:
  - HTTP/2, hedef URI için `Host` başlığının yerine `:authority` pseudo-header'ını kullanır. `:authority` alanı hostname'i ve isteğe bağlı portu içerir.
  - HTTP/2'nin ikili ve sıkıştırılmış protokolünü düzgün ayrıştıramayan WAF/proxy'ler `:authority` alanını çıkaramayabilir veya SNI ile karşılaştıramayabilir.
  - Bu, HTTP/1.1'in `Host` başlığına dayalı domain fronting veya `Host` başlık doğrulama kontrollerini bypass edebilir.
  - Örneğin, bazı WAF'ların domain fronting koruması yalnızca HTTP/1.1 için etkili olabilir, HTTP/2 için değil.
  - Örnek (`curl`, `Host` başlığı verildiğinde HTTP/2 için otomatik olarak `:authority` kullanır):
    ```bash
    curl --http2 -H "Host: legit-looking-domain.com" https://actual-target-server.com/index.html
    ```

- **HTTP/3 (QUIC) Bypass**:
  - HTTP/3, QUIC (UDP) üzerinden çalışır; akışları çoğullar (multiplex) ve TLS 1.3+'ı entegre eder.
  - Bir WAF veya proxy QUIC/HTTP/3 trafiğini desteklemiyorsa veya derinlemesine incelemiyorsa, HTTP içeriğine ya da SNI'ya (QUIC'in TLS handshake'i içinde) dayalı politikaları uygulamak için şifreli akışı analiz edemez.
  - Kurumlar standart olmayan portlara giden UDP'yi engelleyebilir; ancak HTTP/3 genellikle 443/UDP kullanır. İzin veriliyorsa bypass vektörü olabilir.
  - Sunucular, HTTP/1.1 veya HTTP/2 isteklerine verilen yanıtlardaki `Alt-Svc` başlığıyla HTTP/3 desteğini duyurabilir.
  - Örnek (`curl`):
    ```bash
    curl --http3 https://example.net
    ```

- **HTTP/2 Rapid Reset flood** (CVE‑2023‑44487): Ön uç WAF'lar HTTP/1.1'e proxy yaparken arka uçları bunaltmak için bir dizi `RST_STREAM` çerçevesi gönderin.
- **HTTP/2 CONTINUATION Flooding** (2024 araştırması): Middlebox'larda başlık sıkıştırma/HPACK işlemesini zorlayın.

### 17. GraphQL'e Özgü WAF Bypass'ları

- **Introspection ve alias spam'i**: Derinlik limitlerini aşmak için derin biçimde iç içe alias'lar kullanın.
- **Batch işlemleri**: Yüzeysel query-string filtrelerinden payload geçirmek için birçok sorguyu tek istekte toplayın.
- **Query adı tahribatı (Query name tampering)**: Kötücül alanları masum adların arkasına gizleyin.
- **Araçlar**: Otomatik fuzzing için `graphql‑cop`, `inql`, `Escape p‑cli`.
- Farklı işlem adları, dosya yükleme scalar'ları ve özel directive'lerle batch sorguları test edin; birçok WAF GraphQL'i yüzeysel olarak ayrıştırır.

### 18. SNI (Server Name Indication) Manipülasyonu ve Kaçış

Server Name Indication (SNI), istemcinin TLS handshake sırasında bağlanmaya çalıştığı hostname'i bildirdiği bir TLS protokol uzantısıdır. Tek IP adresi üzerinde birden çok web sitesi barındıran sunucular için kritiktir. SNI tipik olarak düz metin gönderilir (`ClientHello` mesajında; Encrypted Client Hello - ECH - kullanılmadıkça), bu yüzden web filtreleri politika dayatmak için onu inceleyebilir.

SNI spoofing, SNI değerine yalnızca veya ağırlıklı olarak güvenen web filtrelerini aşmaya yönelik bir tekniktir. Saldırgan, whitelist'lenmiş bir alan adına ait SNI gönderirken fiili trafiği farklı, muhtemelen engellenmiş bir sunucunun IP adresine yönlendirir.

**Mekanizma:**

1.  İstemci TLS handshake'ini başlatır ve web filtresi/proxy'sına izin verilen bir alan adının SNI'sini verir (örn. `allowed.example.com`).
2.  Aynı anda istemci, TCP bağlantısını hedef sunucunun IP adresine yönlendirir (örn. `blocked.example.org` için `198.51.100.23`).
3.  Sonraki (şifreli) HTTP isteğindeki HTTP `Host` başlığı da fiili hedef sunucuya (`blocked.example.org`) ayarlanmış olabilir.

**Örnekler:**

- **`openssl` kullanımı**:

  ```bash
  # Connects to IP 198.51.100.23 (blocked.example.org)
  # but presents 'allowed.example.com' as SNI
  openssl s_client -connect 198.51.100.23:443 -servername allowed.example.com
  ```

- **`curl` kullanımı**:
  ```bash
  # Tells curl to connect to 198.51.100.23 (IP of blocked.example.org)
  # for any request to allowed.example.com.
  # The SNI will be 'allowed.example.com'.
  # The Host header is explicitly set to 'blocked.example.org'.
  curl -k --connect-to allowed.example.com::198.51.100.23 \
       -H "Host: blocked.example.org" \
       https://allowed.example.com
  ```

  - `-k`: Sertifika uyarılarını yok sayar (sunulan sertifika `blocked.example.org` için olacak, `allowed.example.com` ile eşleşmeyecektir).
  - `--connect-to host1:port1:host2:port2`: `host1:port1`'in çözümünü `host2:port2`'ye çevirir. Burada `allowed.example.com` (varsayılan port 443), `198.51.100.23`'e yönlendirilir (IP sonrasında belirtilmezse varsayılan port 443'tür).
  - `-H "Host: blocked.example.org"`: Uygulama katmanı için HTTP Host başlığını ayarlar.

**Uygulanabilirlik ve Proxy Türleri:**

- **Temel SNI Filtreleri**: Yalnızca SNI değerini kontrol eden filtreler üzerinden etkilidir.
- **Şeffaf (Transparent) Proxy'ler**: İstemci DNS çözümünü (veya IP seçimini) ve ilk TLS handshake'ini kontrol ettiğinden etkili olabilir.
- **Açık (Explicit) Proxy'ler (Normal/Şeffaf Olmayan)**:
  - Yine de etkili olabilir. İstemci, HTTP `CONNECT` isteğinde proxy'ye hedef IP'yi belirtebilir.
  - İstemci sonra TLS handshake'ini proxy üzerinden gerçekleştirir ve spoof edilmiş SNI'yı gönderir.
  - `curl` ve açık proxy ile örnek:
    ```bash
    curl --proxy http://proxy.internal:8080 -k \
         --connect-to allowed.example.com::198.51.100.23 \
         -H "Host: blocked.example.org" \
         https://allowed.example.com
    ```
  - **Proxy Davranış Farkları**: Bazı proxy'ler `CONNECT` isteğindeki IP'ye uyar; diğerleri SNI'daki hostname'i kendileri çözebilir ve bypass'ı bozabilir.
- **TLS İnceleyen Proxy'ler**: Proxy, istemcinin spoof edilmiş SNI'sını ilerletip `CONNECT` isteğindeki IP'ye bağlanırsa (spoof edilmiş SNI'yı çözmek yerine), SNI spoofing TLS incelemesi yapılsa bile bazen çalışabilir.

**Sınırlamalar ve Korumalar:**

- **SNI vs Sertifika Doğrulaması**: İleri WAF/filtreler, SNI'yı sunucunun sunduğu TLS sertifikasındaki Subject Alternative Name (SAN) veya Common Name (CN) ile karşılaştırır.
  - Uyuşmazlık halinde bağlantı işaretlenebilir veya düşürülebilir (örn. FortiGate'in "Server certificate SNI check" ayarı "Strict" olduğunda).
- **Sertifika Kontrollerini Bypass Etme**: Bunu bypass etmek için saldırganın hedefin (`blocked.example.org`) sunucu sertifikasını kontrol edip spoof edilmiş SNI ile (`allowed.example.com`) eşleştirmesi gerekir. Bu, saldırgan kontrolündeki sunucuda `allowed.example.com` için self-signed sertifika kullanımını içerebilir.
- **Sertifika Zinciri Doğrulaması**: Filtreler her zaman tüm sertifika zincirini doğrulamalı ve güvenilmeyen sertifikalı bağlantıları reddetmelidir (örn. filtre/istemci politikası açıkça güvenmiyorsa self-signed sertifikalar).

- **SNI'yı Atlayan Bypass (Omitting SNI)**:
  - TLS `ClientHello`'daki SNI uzantısı RFC 6066'ya göre isteğe bağlıdır.
  - İstemciler hostname yerine doğrudan sunucunun IP adresine bağlanarak SNI'yı atlayabilir.
  - **Mekanizma**:
    1. İstemci TCP bağlantısını sunucunun IP adresine kurar.
    2. TLS handshake başlar; `ClientHello`, SNI uzantısı olmadan gönderilir.
    3. Sunucu varsayılan bir sertifika döndürebilir (örn. genel bir CDN hostname'i için); istemcinin yok sayması gereken bir uyuşmazlık uyarısına yol açabilir (örn. `curl --insecure`).
    4. Şifreli istekteki HTTP `Host` başlığı yine istenen hedef hostname'e ayarlanabilir.
  - **Örnek (`curl`)**:
    ```bash
    # Request to IP 151.101.194.133, no SNI sent.
    # Spoofed Host header: compass-test.global.ssl.fastly.net
    curl --insecure -v -H "Host: compass-test.global.ssl.fastly.net" https://151.101.194.133/index.html
    ```
  - **Etki**: Bu, SNI'nın varlığına dayalı politika uygulaması veya domain fronting tespiti (SNI'yı `Host` başlığıyla karşılaştırır) yapan WAF/proxy'leri aşabilir.
    - Açık proxy'ler, yapılandırıldıysa `CONNECT` isteklerinde doğrudan IP bağlantılarını engelleyebilir.
    - Şeffaf proxy'ler yalnızca SNI'yı inceliyorsa daha duyarlı olabilir.

- **Encrypted Client Hello (ECH) Bypass**:
  - ECH (Encrypted Client Hello; ESNI'nin halefi), `ClientHello` mesajının çoğunu SNI dahil şifreler.
  - Bu, ağ aracılarının (WAF, proxy, ISP) SNI'yı izleyip hedef sunucuyu belirlemesini engeller.
  - WAF filtreleme veya yönlendirme için SNI'ya güveniyorsa ECH, SNI'yı okunmaz yaparak bunu fiilen bypass eder.
  - **Azaltıcı Tedbir (Defansif)**: Savunmacılar ECH bağlantılarını engellemeyi veya DNS `HTTPS` kayıtlarından ECH bilgisini strip etmeyi seçebilir. Ancak bu, ECH etkin meşru istemcileri bozar ve gizlilik etkileri vardır.
  - Not: ECH desteği modern tarayıcılarda genişliyor; 2025'te yaygınlığın artmasını bekleyin.

### 19. Domain Fronting

Domain fronting, bir bağlantının gerçek hedefini gizleyerek web filtrelerini ve sansürü aşmaya yönelik bir tekniktir. İçerik Delivery Ağları'ndan (CDN) yararlanır: meşru, izin verilen bir alan adının SNI (Server Name Indication) değeriyle istek gönderilirken, HTTP `Host` başlığı aynı CDN'in servis ettiği farklı, muhtemelen engellenmiş bir alan adını gösterir.

**Mekanizma:**

1.  İstemci, izin verilen bir alan adının SNI'ını kullanarak CDN ile TLS handshake'ini başlatır (örn. `allowed-via-cdn.com`).
2.  Web filtresi, CDN'e yapılan bağlantıyı ve izin verilen SNI'yı görür; bağlantıya izin verebilir.
3.  Şifreli TLS bağlantısı içindeki HTTP `Host` başlığı fiili hedef sunucuya ayarlıdır (örn. `blocked-target.com`).
4.  CDN, istekleri `Host` başlığına göre yönlendiriyorsa ve hem `allowed-via-cdn.com` hem `blocked-target.com`'a ev sahipliği yapıyorsa (veya bir frontable alan üzerinden `blocked-target.com` için proxy yapılandırıldıysa), isteği `blocked-target.com`'a iletir.
5.  Trafik ağ/TLS katmanında `allowed-via-cdn.com` için görünür; ancak içerik `blocked-target.com`'dan sunulur.

```mermaid
sequenceDiagram
    participant Alice as Alice (Attacker)
    participant Firewall as Web Filter/Firewall
    participant CDN as CDN Server
    participant TargetServer as blocked-target.com
    participant AllowedFront as allowed-via-cdn.com (front domain)

    Alice->>Firewall: TLS Handshake (SNI: allowed-via-cdn.com, connects to CDN IP)
    Firewall->>CDN: Forwards TLS Handshake (SNI: allowed-via-cdn.com)
    Note over CDN: CDN handles TLS for allowed-via-cdn.com
    CDN-->>Firewall: TLS Handshake Response
    Firewall-->>Alice: TLS Handshake Response

    Alice->>Firewall: HTTP Request (Host: blocked-target.com) [Encrypted in TLS]
    Firewall->>CDN: Forwards Encrypted HTTP Request
    Note over CDN: CDN decrypts, sees Host: blocked-target.com
    CDN->>TargetServer: Proxies/Routes Request to blocked-target.com
    TargetServer->>CDN: HTTP Response
    CDN->>Firewall: HTTP Response [Encrypted in TLS]
    Firewall->>Alice: HTTP Response

```

**Önemli Noktalar:**

- **CDN Bağımlılığı**: İstekleri `Host` başlığına göre yönlendiren ve SNI'yı `Host` başlığıyla katı biçimde doğrulamayan CDN'lere dayanır.
- **Meşru SNI**: SNI'da meşru bir alan adı kullanılır; bu alanın sertifikası genellikle CDN tarafından üretilmiştir ve ilk TLS handshake geçerli görünür.
- **Gizli Hedef**: Asıl hedef (`Host` başlığı) şifreli HTTP trafiğinin içinde gizlenir.

**Örnek: `curl` ve Fastly CDN**

Fastly, domain fronting'e izin vermesiyle bilinen bir CDN'dir (referans makalenin yazıldığı tarihte).

1.  **Evil Sunucu Kurulumu**: `evil.example.com` adında bir sunucu kurulur.
2.  **Fastly Yapılandırması**:
    - Bir Fastly servisi oluşturun.
    - Origin'i `evil.example.com` yapın.
    - Fastly `your-service.global.ssl.fastly.net` gibi bir alan adı sağlar. `Host` başlığında bu kullanılır.
3.  **Frontable Alan Adı Bulun**: Fastly'in servis ettiği ve `your-service.global.ssl.fastly.net` ile IP altyapısını paylaşan meşru bir alan adı bulun (örn. `frontable.example.org`).
4.  **Domain Fronting'i Yürütün**:
    ```bash
    # SNI will be frontable.example.org (allowed domain on Fastly)
    # Host header is your-service.global.ssl.fastly.net (points to evil.example.com)
    curl -H "Host: your-service.global.ssl.fastly.net" https://frontable.example.org/
    ```

    - İstek bir Fastly IP'sine gider.
    - SNI `frontable.example.org`'dur; Fastly bunun için geçerli bir sertifika sağlar.
    - `Host` başlığı `your-service.global.ssl.fastly.net`, Fastly'e içeriği `evil.example.com`'dan almasını söyler.

**CDN'lerin Domain Fronting Duruşu:**

- **İzin Verenler (Tarihî/Muhtemel)**: Fastly.
- **Engelleyenler**: AWS CloudFront, Google Cloud CDN, Azure CDN. Bu CDN'ler tipik olarak SNI ile `Host` başlığının eşleşip eşleşmediğini kontrol eder ve eşleşmediğinde isteği engeller.
- Karışık: Bazı satıcı POP'ları veya partner edge'ler farklı davranabilir; bölge bazında davranışı doğrulayın.

**Tespit ve Koruma:**

- **SNI/Host Başlık Uyuşmazlığı**: WAF'lar ve proxy'ler, SNI'daki hostname'i şifresi çözülmüş HTTP isteğindeki `Host` başlığıyla karşılaştırarak domain fronting'i tespit edebilir. Farklıysa istek işaretlenebilir veya engellenebilir.
- **TLS İnceleme (TLS Inspection)**: Bu tespit, TLS inceleme yeteneği gerektirir.
- **Sınırlamalar**: Tespit olsa bile, gelişmiş saldırganlar bu kontrolleri aşmanın yollarını bulabilir; örneğin izin verilen CDN'lerde daha gevşek politikaya sahip alt alan adları veya servisler arayabilir.

### 20. ML Tabanlı WAF'lardan Kaçış

```bash
# 1. Semantic Evasion: Use synonyms and paraphrasing
# Instead of: <script>alert(1)</script>
# Try: <svg/onload=self[atob('YWxlcnQ='):](1)>

# 2. Adversarial Token Injection: Add noise tokens
<script>/*benign benign benign benign benign*/alert(1)</script>

# 3. Embedding Space Manipulation: Use non-ASCII lookalikes
<ѕcript>alert(1)</ѕcript>  # Cyrillic 's' characters

# 4. Feature Engineering Bypass: Target low-weight features
# AI WAFs often ignore certain request parts
POST /upload
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary
Content-Disposition: form-data; name="file"; filename="<script>alert(1)</script>"
# Payload in filename field (often not heavily weighted)

# 5. Context Confusion: Mix attack vectors
# Combine SQL injection syntax with XSS to confuse classifiers
'><script>alert(1)</script>' UNION SELECT 1--
```

**Araçlar:**

- `ml-waf-evasion-toolkit` (2024) — ML WAF sağlamlığını test etmek için araştırma aracı
- `adversarial-payload-generator` — WAF sınıflandırıcılarına karşı adversarial örnekler üretir

## Önerilen Araçlar

### WAF Parmak İzi Araçları

- **WAFW00F** — En büyük parmak izi veritabanına sahip, başlıca WAF fingerprinting aracı
- **IdentYwaf** — Özgün parmak izi yöntemleri kullanan kör WAF tespit aracı
- **Ja3er/ja4plus** — TLS parmak izi analizi ve spoofing yardımcıları

### WAF Test Araçları

- **GoTestWAF** — WAF tespit mantığını ve bypass'ları test eder
- **Lightbulb Framework** — Python tabanlı WAF test paketi
- **WAFBench** — Microsoft'un WAF performans test paketi
- **Framework for Testing WAFs (FTW)** — WAF kuralları için titiz bir test framework'ü
- **WAF Testing Framework** — Imperva'nın test aracı
- **graphql‑cop** — WAF bypass testi içeren GraphQL API fuzzer'ı
- **GoReplay/Mitmproxy** — WAF kararlarını karşılaştırmak için trafiği farklı ağ yollarında kaydedin ve yeniden oynatın

### WAF Kaçış Araçları

- **WAFNinja** — WAF'lar üzerinde fuzzer çalıştırır ve bypass önerir
- **WAFTester** — Payload'ları obfiske eden araç
- **libinjection-fuzzer** — libinjection bypass'ları bulmak için fuzzer
- **bypass-firewalls-by-DNS-history** — Origin sunucuları bulmak için eski DNS kayıtlarını kullanır
- **abuse-ssl-bypass-waf** — WAF kaçışı için desteklenen SSL/TLS şifrelerini bulur
- **SQLMap Tamper Scripts** — WAF'lardan kaçmak için SQL payload'larını gizler
- **Bypass WAF BurpSuite Plugin** — İstekleri dahiliymiş gibi göstermek için başlık ekler
- **enumXFF** — Kısıtlamaları aşmak için X-Forwarded başlıklarındaki IP'leri numaralandırır
- **WAF Bypass Tool** — Nemesida'dan açık kaynak araç
- **noble‑tls / uTLS / tls-client** — Tarayıcı sınıfı TLS yığınlarını programatik olarak spoof eder

## WAF Bypass Zincirleme (Chaining)

Daha etkili bypass için birden çok tekniği birleştirin:

1. Residential proxy'ler kullanın
2. Sertleştirilmiş headless tarayıcı uygulayın
3. İnsan benzeri davranış simülasyonu ekleyin
4. Gerektiğinde CAPTCHA bypass uygulayın
5. Honeypot tuzaklarından kaçının
6. Birden çok kodlama tekniğini karıştırın
7. İstek ayrıştırma tutarsızlıklarını sömürün
8. İmza tespitinden kaçan, ML ile üretilmiş payload'lar kullanın
9. TLS/JA3'ü gerçek tarayıcılarla hizalayın ve incelemenin zayıf olduğu yerlerde HTTP/3'e geçin
10. Mümkün olduğunda origin'e geçin; gerekirse humanization içeren stealth tarayıcı otomasyonuna dönün

