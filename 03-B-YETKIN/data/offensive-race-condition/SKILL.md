---
name: offensive-race-condition
description: "offensive-race-condition yetenek ve analiz rehberi."
---
## Tam Metodoloji

# Race Condition

## Kısayol

- Hedef uygulamada race condition'a yatkın özellikleri tespit edin ve ilgili istekleri kopyalayın.
- Bu kritik isteklerin birden fazlasını sunucuya aynı anda gönderin. Bir kez gönderilmesi serbest ama çok kez gönderilmesi yasak olması gereken istekler hazırlamalısınız.
- Saldırının işleyip işlemediğini görmek için sonuçları kontrol edin. Başarı şansını artırmak için saldırıyı birden çok kez çalıştırmayı deneyin.
- Az önce bulduğunuz race condition'ın etkinin boyutunu değerlendirin.

## Mekanizmalar

Race condition'lar, bir sistemin davranışı farklı sıralarda gerçekleşebilecek olayların göreli zamanlamasına veya sırasına bağlı olduğunda oluşur. Web uygulaması güvenliğinde race condition'lar, birden çok eşzamanlı süreç veya iş parçacığının aynı kaynağa uygun senkronizasyon olmadan aynı anda erişip işlemesi sırasında meydana gelir.

```mermaid
sequenceDiagram
    participant Thread1 as Thread 1
    participant Resource
    participant Thread2 as Thread 2

    Thread1->>Resource: Read value (100)
    Thread2->>Resource: Read value (100)
    Thread1->>Thread1: Calculate new value (100-10=90)
    Thread2->>Thread2: Calculate new value (100-10=90)
    Thread1->>Resource: Write new value (90)
    Thread2->>Resource: Write new value (90)
    Note over Resource: Expected final value: 80<br/>Actual final value: 90
```

Bir race condition, güvenlik kontrollerini veya iş mantığını etkilediğinde güvenlik zafiyetine dönüşür. Kritik türleri şunlardır:

- Time-of-Check to Time-of-Use (TOCTOU): Bir kontrol yapılır ancak kontrol sonucu kullanılmadan önce koşulların değişmesi
- Read-Modify-Write: Birden çok sürecin paylaşılan bir kaynağı koordinasyonsuz biçimde okuyup değiştirip geri yazması
- Thread Safety Sorunları: Çok iş parçacıklı uygulamaların paylaşılan kaynakları hatalı yönetmesi
- Kaynak Tahsis Yarışları: Veritabanı bağlantısı veya bellek gibi sınırlı kaynaklara erişimde rekabet

```mermaid
graph TD
    subgraph "Common Race Condition Types"
    A[Race Conditions] --> B[TOCTOU]
    A --> C[Read-Modify-Write]
    A --> D[Thread Safety Issues]
    A --> E[Resource Allocation]

    B --> B1["Check balance, then debit"]
    C --> C1["Update counter or balance"]
    D --> D1["Shared cache or session data"]
    E --> E1["Limited coupon or inventory"]
    end
```

Yaygın zafiyetli senaryolar şunları içerir:

- Hesap Bakiyesi Manipülasyonu: Birden çok çekme/transferi eşzamanlı yapmak
- Kupon/Promosyon Kodu Tekrarı: Tek kullanımlık kodu birden çok kez kullanmak
- Dosya Yükleme İşleme: Doğrulama tamamlanmadan önce geçici dosyaları yüklenip erişilmeye açmak
- Kayıt Süreçleri: Aynı özgün tanımlayıcıyla birden çok hesap oluşturmak
- Token Doğrulama: Geçersiz kılınmadan önce kimlik doğrulama token'larını birden çok kez kullanmak

## Hunt

### Race Condition Zafiyetlerinin Tespiti

#### Hedef İşlevsellik Seçimi

Durum değişikliği, sınırlı kaynak veya kritik işlem barındıran özelliklere odaklanın:

- Finansal İşlemler: Para transferleri, para çekme, satın alma
- Envanter Sistemleri: Stok tahsisi, rezervasyon sistemleri
- Kupon/Puan Sistemleri: Kupon, puan veya ödül kullanma
- Oylama/Değerlendirme Sistemleri: Beğeni, yukarı oylama, aşağı oylama, anket
- Üyelik/Abonelik İşlemleri: Kullanıcı davet etme, gruba katılma/ayrılma, takip etme/bırakma
- Kayıt Sistemleri: Özgün niteliklerle hesap oluşturma
- Kaynak Yönetimi: Kaynak yükleme, işleme veya erişim
- Hız Sınırlı İşlemler: Parola sıfırlama, giriş denemeleri, kullanım limitli API endpoint'leri

#### Test Ön Koşulları

1. Paralel istek gönderme araçları:
   - Burp Suite Turbo Intruder veya Repeater (çok iş parçacıklı)
   - Threading kabiliyetli özel betikler
   - Race condition test framework'leri (örn. Racepwn)

2. İstek yakalama ve analiz kabiliyetleri:
   - Trafiği kesip değiştirmek için HTTP proxy
   - Race kaynaklı anomalileri tespit etmek için yanıt analiz araçları

3. Ağ Yakınlığı: Test altyapınızın hedef sunucuya göre fiziksel/ağ konumunu değerlendirin. Gecikmeyi küçültmek (örn. hedefle aynı bölge/sağlayıcıda bir VPS kullanmak) race condition kazanma şansını belirgin biçimde artırır.

#### Test Metodolojisi

```mermaid
flowchart TD
    A[Race Condition Testing] --> B[Baseline Analysis]
    A --> C[Race Condition Detection]
    A --> D[Timing Manipulation]
    A --> E[Proof of Concept]

    B --> B1[Identify state-changing operations]
    B --> B2[Document normal transaction flow]

    C --> C1[Send identical requests simultaneously]
    C --> C2[Observe state changes]

    D --> D1[Identify critical timing windows]
    D --> D2[Vary delays between requests]

    E --> E1[Create reproducible exploit]
    E --> E2[Document impact scenarios]
```

1. Temel Davranış Analizi (Baseline):
   - Durum değiştiren işlemleri tespit edin
   - Normal istek/yanıt örüntülerini anlayın
   - Uygulamanın standart işlem akışını belgeleyin

2. Race Condition Tespiti:
   - Özdeş istekleri eşzamanlı gönderin (10-100 iş parçacığı)
   - Uygulama durumu üzerindeki etkileri gözleyin
   - Yanıtlarda veya durum değişimlerinde anomali arayın

3. Zamanlama Manipülasyonu:
   - Kritik zamanlama pencerelerini tespit edin
   - Senkronizasyon noktalarını hedefleyin
   - İstekler arasında değişken gecikmelerle test edin

### İleri Test Teknikleri

#### API Tabanlı Race Condition Testi

1. Durum tutan (stateful) API endpoint'lerini tespit edin
2. Paralel API istekleri için otomatik betikler hazırlayın:

```python
import requests
import threading

def make_request():
    requests.post('https://target.com/api/redeem',
                  json={'coupon_code': 'ONCE123'},
                  headers={'Authorization': 'Bearer token'})

threads = []
for _ in range(20):
    t = threading.Thread(target=make_request)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

#### İşlem (Transaction) Tabanlı Race Condition Testi

1. Çok adımlı işlemleri tespit edin
2. Kritik durum değişikliği isteklerini bulun
3. Durum güncellemeleri yayılmadan önce son adımı paralel çalıştırın:
   ```
   Step 1: Start purchase (single request)
   Step 2: Apply coupon (single request)
   Step 3: Send 20 simultaneous "confirm order" requests
   ```

#### İş Parçacığı Senkronizasyon Testi

Belirli zamanlama pencerelerini hedefleyen koordine saldırılar hazırlayın:

```python
import requests
import threading
import time

start_gate = threading.Event()

def synchronized_request():
    start_gate.wait()  # All threads wait here until flag is set
    requests.post('https://target.com/api/withdraw',
                  json={'amount': '100'},
                  headers={'Authorization': 'Bearer token'})

threads = []
for _ in range(50):
    t = threading.Thread(target=synchronized_request)
    t.daemon = True
    threads.append(t)
    t.start()

# Release all threads simultaneously
time.sleep(2)  # Ensure all threads are waiting
start_gate.set()
```

#### Ağ Seviyesinde Zamanlama Manipülasyonu

Uygulama seviyesinde threading'in ötesinde, ağ seviyesinde zamanlama manipülasyonu etkili olabilir:

- **HTTP/2 / HTTP/3 Single-Packet ve Last-Byte-Sync Teknikleri**: Klasik HTTP/1.1 pipelining çoğu sunucuda devre dışıdır. Modern test siteleri mikrosaniye düzeyinde eşzamanlılık için HTTP/2 multiplexing'ine veya HTTP/3 akışlarına dayanır. Burp Repeater (2023.9+) ve Turbo Intruder bunu _Send group in parallel (single-packet attack)_ olarak sunar.
- **Last-Byte-Sync / Request Splitting**: Birden çok bağlantı açın, neredeyse tamamlanmış istekler gönderin, sonra son baytları eşzamanlı boşaltın. Burp'ta her sekmeyi _single packet attack_ gate'i ile gönderin; veya Turbo Intruder'da:

```python
def queueRequests(target, wordlists):
    engine = RequestEngine(
        endpoint=target.endpoint,
        concurrentConnections=1,
        engine=Engine.BURP2)

    for _ in range(20):
        engine.queue(target.req, gate='race')

    engine.openGate('race')
```

#### Rate-Limiter ve CAPTCHA Yarışları

- Paylaşılan sayaçları yoklamak için birden çok oturum/IP üzerinden eşzamanlı giriş veya OTP istekleri gönderin.
- Global, kullanıcı-başına ve IP-başına kovaları ayırt edin; burst ile sürekli örüntüleri sınayın.

## Zafiyetler

### Yaygın Race Condition Zafiyet Desenleri

```mermaid
graph LR
    subgraph "Race Condition Vulnerability Impacts"
    A[Race Conditions] --> B[Financial Systems]
    A --> C[Account & Authentication]
    A --> D[Resource Management]
    A --> E[Application-Specific]
    A --> F[Rate Limiting & Anti-Automation]

    B --> B1[Double Withdrawal]
    B --> B2[Transaction Rollback Abuse]

    C --> C1[Multiple Account Creation]
    C --> C2[Token Reuse]
    C --> C3[MFA Bypass]

    D --> D1[Upload-Download Race]
    D --> D2[Resource Over-allocation]

    E --> E1[Shopping Cart Race]
    E --> E2[Auction Sniping]
    F --> F1[OTP/Reset Code Reuse]
    F --> F2[CAPTCHA Reuse]
    end
```

#### Finansal Sistem Zafiyetleri

- Double Withdrawal: Aynı para çekme isteğinin iki kez işlenmesi
- Transaction Rollback Abuse: İşlem tamamlanırken işlem geri alma (rollback) başlatmak
- Balance Check Bypass: Bakiye doğrulaması ile işlem işleme arasındaki yarışı kullanmak

#### Hesap ve Kimlik Doğrulama Zafiyetleri

- Birden Çok Hesap Oluşturma: Aynı özgün tanımlayıcıyla hesap açmak
- Token Tekrarı: Tek kullanımlık token'ları birden çok kez kullanmak
- Session Fixation Yarışı: Oturum oluşturma ile kimlik doğrulama arasındaki yarış
- MFA Bypass: MFA kontrolü ile doğrulanmış kaynak erişimi arasındaki yarış

#### Kaynak Yönetimi Zafiyetleri

- Yükleme-İndirme Yarışı: Güvenlik kontrolleri tamamlanmadan yüklenmiş dosyalara erişmek
- Kaynak Tahsis Yarışı: Sınırlı kaynakları aşırı tahsis etmek
- Geçici Dosya Yarışları: İşleme sırasında geçici dosyalar üzerinde işlem yapmak

#### Uygulamaya Özgü Desenler

- Alışveriş Sepeti Race Condition'ları: Belirli indirim pencerelerinde ürün eklemek
- Açık Artırma Sniping Yarışı: Minimum teklif artışlarını aşmak için teklifleri zamanlamak
- Rezervasyon Sistemi Yarışları: Sınırlı envanteri çift rezerve etmek

### Zamana Duyarlı Zafiyetler

1. Aynı hesap için paralel parola sıfırlama istekleri gönderin
2. Sıfırlama token'larının özdeş olup olmadığını kontrol edin
3. Bir istekte kurbanın kullanıcı adını değiştirerek test edin
4. Olası race condition'lar için yanıt sürelerini analiz edin

### Oturum Yönetimi Bypass'ı

Bazı uygulama framework'leri (varsayılan oturum yönetimli PHP gibi) `session_start()` çağrıldığında oturum dosyasını kilitler ve _aynı_ oturumdan gelen eşzamanlı isteklerin eşzamanlı çalışmasını engeller. Uygulama, kullanıcının birden çok etkin oturuma sahip olmasına izin veriyorsa bu bypass edilebilir:

1.  Birkaç geçerli oturum tanımlayıcısı (örn. `PHPSESSID`) edinmek için birden çok kez kimlik doğrulaması yapın.
2.  Race condition saldırınızda her eşzamanlı isteğe özgün bir oturum kimliği atayın. Bu, sunucunun her isteği farklı bir oturumdan gelen sanmasını sağlar ve oturum kilidini aşar.

### Veritabanı İzolasyon Seviyesi Testi

Farklı veritabanı izolasyon seviyeleri eşzamanlılığı farklı biçimde yönetir. Race zafiyetlerini tespit etmek için her seviyeyi test edin:

**PostgreSQL İzolasyon Seviyeleri:**

```sql
-- READ UNCOMMITTED (treats as READ COMMITTED in PostgreSQL)
BEGIN TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;

-- READ COMMITTED (default) - prone to races
BEGIN TRANSACTION ISOLATION LEVEL READ COMMITTED;
SELECT balance FROM accounts WHERE id = 123;
-- Race window here
UPDATE accounts SET balance = balance - 100 WHERE id = 123;
COMMIT;

-- REPEATABLE READ - prevents some races
BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;

-- SERIALIZABLE - strongest protection
BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;
```

**Test Stratejisi:**

1. Uygulamadaki kritik işlemleri tespit edin
2. İşlem penceresi sırasında eşzamanlı istekler gönderin
3. Tutarsız durum oluşup oluşmadığını kontrol edin
4. Açık tablo kilitleme ile test edin:
   ```sql
   SELECT * FROM table FOR UPDATE;  -- Row-level lock
   LOCK TABLE table IN EXCLUSIVE MODE;  -- Table-level lock
   ```

**MySQL/MariaDB:**

```sql
-- Test for missing row locks
START TRANSACTION;
SELECT balance FROM accounts WHERE id = 123;
-- Send parallel transactions here
UPDATE accounts SET balance = balance - 100 WHERE id = 123;
COMMIT;

-- Test with explicit locking
SELECT * FROM accounts WHERE id = 123 FOR UPDATE;
```

**Advisory Lock Testi:**

```sql
-- PostgreSQL advisory locks
SELECT pg_try_advisory_lock(12345);

-- Test if application uses them
-- Send parallel requests and monitor pg_locks table
SELECT * FROM pg_locks WHERE locktype = 'advisory';
```

### WebSocket Race Condition'ları

WebSocket bağlantıları kalıcı durum taşır ve race condition'lara açık olabilir:

**Mesaj İşleme Yarışları:**

```javascript
// Send concurrent WebSocket messages
const ws = new WebSocket("wss://target.com/socket");

ws.onopen = () => {
  // Send multiple messages rapidly
  for (let i = 0; i < 50; i++) {
    ws.send(
      JSON.stringify({
        action: "transfer",
        amount: 100,
        to: "attacker",
      }),
    );
  }
};
```

**Bağlantı Upgrade Yarışları:**

```bash
# Multiple simultaneous WebSocket handshakes
for i in {1..20}; do
  curl -i -N \
    -H "Connection: Upgrade" \
    -H "Upgrade: websocket" \
    -H "Sec-WebSocket-Key: SGVsbG8sIHdvcmxkIQ==" \
    -H "Sec-WebSocket-Version: 13" \
    https://target.com/socket &
done
wait
```

**Test Senaryoları:**

- Eşzamanlı kimlik doğrulama mesajları
- Aynı anda oda/kanal katılımı
- Paralel durum değiştiren komutlar
- Bağlantı kopması ile son mesajın işlenmesi arasındaki yarış

### Bulut ve Serverless Race Condition'ları

#### AWS Lambda'ya Özgü

**Eşzamanlı Çalıştırma Testi:**

```python
import boto3
import concurrent.futures

lambda_client = boto3.client('lambda')

def invoke_lambda():
    return lambda_client.invoke(
        FunctionName='vulnerable-function',
        InvocationType='RequestResponse',
        Payload='{"action": "redeem_coupon", "code": "SAVE50"}'
    )

# Test concurrent invocations
with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
    futures = [executor.submit(invoke_lambda) for _ in range(50)]
    results = [f.result() for f in futures]
```

**Reserved Concurrency Bypass:**

- Lambda'da reserved concurrency sınırı olup olmadığını kontrol edin
- Birden çok hesap/bölgenin sınırları aşılıp aşamayacağını test edin
- ConcurrentExecutions metriği için CloudWatch'u izleyin

**DynamoDB Conditional Write Testi:**

```python
import boto3
from boto3.dynamodb.conditions import Attr

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('coupons')

# Test if conditional writes are used
def redeem_coupon():
    table.update_item(
        Key={'code': 'SAVE50'},
        UpdateExpression='SET used = :val',
        ConditionExpression=Attr('used').eq(False),  # Should prevent races
        ExpressionAttributeValues={':val': True}
    )
```

#### GCP Cloud Functions

**Eşzamanlı Tetikleyici Testi:**

```bash
# Test HTTP-triggered Cloud Functions
for i in {1..50}; do
  curl -X POST https://region-project.cloudfunctions.net/function \
    -H "Content-Type: application/json" \
    -d '{"action": "claim_reward"}' &
done
wait
```

#### Azure Functions

**Singleton Testi:**

```csharp
// Check if Azure Functions use Singleton attribute
[Singleton] // Should prevent concurrent execution
public static void Run([QueueTrigger("queue")] string msg) { }
```

### Protokole Özgü Saldırı İlkelleri

- **Single-Packet Attack (HTTP/2)** ve **Last-Byte-Sync (HTTP/1)** araştırması (PortSwigger Black Hat 2023), ≤ 4 µs istek kaymasını (skew) mümkün kılıyor; ikisi de artık Burp Repeater ve Turbo Intruder'da doğrudan destekleniyor.

### GraphQL ve gRPC notları

- GraphQL batch mutation'ları conventional CSRF ve rate-limit kontrollerini aşabilir. Tek POST gövdesinde 20 özdeş mutation replay ederek çift durum değişikliği olup olmadığını test edin.
- gRPC'de, backend durumu commit etmeden önce birden çok eşzamanlı `SendMsg` çerçevesi açın.

### Bulut ve serverless eşzamanlılığı

- Serverless fonksiyonlar (AWS Lambda, GCP Cloud Run, Azure Functions) aynı olayı paralel işleyebilir. Idempotency key'leri veya reserved-concurrency ayarlarıyla azaltın.

### Gözlemlenebilirlik ve tespit

- Dağıtık izlemeyi (OpenTelemetry, Jaeger) etkinleştirin ve race condition semptomlarını görünür kılmak için aynı trace span içinde duplicate-call metrikleri üretin.

### Modern savunma örüntüleri

- Yaz-kez (write-once) semantiği için atomik **UPSERT / ON CONFLICT** ifadeleri kullanın.
- **Idempotency-Key** başlıklarını (IETF draft 2024) kısa TTL'li depolamayla uygulayın.
- Hizmetler arası kaynak kilitleme için Redis/etcd Redlock veya PostgreSQL advisory lock'ları kullanın.

### Ek kaynaklar

- PortSwigger whitepaper'ı _Smashing the State Machine_ + lablar (Black Hat 2023).
- OWASP ASVS v5 (2024) bölüm 7.6 "Concurrency Controls".

## Etki Değerlendirmesi

#### Kritik Etki Senaryoları

- **Finansal Kayıp**: Çift harcama, hatalı hesap bakiyeleri
- **Yetki Yükseltme**: Kimlik doğrulama veya yetkilendirmeyi aşmak
- **Veri Bütünlüğü İhlalleri**: Veritabanı durumunu bozmak
- **Hizmet Kesintisi**: Sınırlı kaynakları tüketmek
- **Bilgi İfşası**: Kısmen işlenmiş veriye erişmek

#### Örnek İstismarlar

1. **Bankacılık Uygulaması Çift Çekme**:
   - Başlangıç bakiyesi: $1000
   - Her biri $100 olan 10 eşzamanlı çekme isteği gönderilir
   - Sonuç: $1000 çekilir ancak bakiye yalnızca bir kez azalır
2. **E-ticaret Kupon Tekrarı**:
   - Tek kullanımlık kupon $50 indirim sağlar
   - Aynı kuponla 5 paralel istek gönderilir
   - Sonuç: Birden çok $50 indirimi uygulanır

3. **Hesap Kaydı E-posta Doğrulama Bypass'ı**:
   - Farklı token'larla birden çok doğrulama isteği gönderilir
   - Doğrulama ile hesap tedariki arasında yarış
   - Sonuç: Hesap geçerli e-posta olmadan doğrulanır

## Metodolojiler

### Araçlar

#### Race Condition Test Araçları

- **Burp Suite Uzantıları**:
  - Turbo Intruder: Yüksek hacimli paralel istek göndericisi.
  - Authorize: Token/oturum verisi manipülasyonu
  - Collaborator: Bant dışı (out-of-band) etkileri tespit etmek için

- **Özel Araçlar**:
  - Racepwn: Race condition testine özgü framework
  - Race-the-Web: Web uygulaması race condition bulucu
  - Raceocat: Ham soket isteklerini µs hassasiyetiyle replay eden CLI tarayıcı
  - URL-Race-Condition-Scanner: Burp geçmişinden endpoint üretir ve yarıştırır
  - OWASP ZAP + paralel istek betikleri

#### Özel Betik

- **Threading/Asyncio ile Python**:

```python
import asyncio
import aiohttp

async def make_request(session):
    async with session.post('https://target.com/api/action',
                           data={'param': 'value'}) as response:
        return await response.text()

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [make_request(session) for _ in range(50)]
        responses = await asyncio.gather(*tasks)
        # Analyze responses

asyncio.run(main())
```

- **Go ile Çok İş Parçacıklı Test**:

```go
package main

import (
    "net/http"
    "sync"
)

func main() {
    var wg sync.WaitGroup
    for i := 0; i < 50; i++ {
        wg.Add(1)
        go func() {
            http.Post("https://target.com/api/action",
                      "application/json",
                      strings.NewReader(`{"param":"value"}`))
            wg.Done()
        }()
    }
    wg.Wait()
}
```

### Test Stratejileri

#### Kapsamlı Race Condition Test Metodolojisi

```mermaid
sequenceDiagram
    participant Tester
    participant Application
    participant Database

    Note over Tester: Preparation Phase
    Tester->>Application: Identify state-changing operations
    Tester->>Application: Create test accounts
    Tester->>Tester: Prepare concurrent request tools

    Note over Tester: Discovery Phase
    Tester->>Application: Send 50+ parallel requests
    Application->>Database: Multiple concurrent operations
    Note over Database: Race condition occurs
    Database->>Application: Inconsistent state
    Application->>Tester: Observe anomalous behavior

    Note over Tester: Exploitation Phase
    Tester->>Tester: Fine-tune timing parameters
    Tester->>Application: Execute optimized attack
    Tester->>Tester: Document impact
```

1. **Hazırlık Fazı**:
   - Durum değişimi barındıran uygulama işlevlerini haritalayın
   - Birden çok test hesabı oluşturun
   - Paralel istek araçlarını ve izlemeyi hazırlayın

2. **Keşif Fazı**:
   - Tüm kritik işlevlerde TOCTOU sorunlarını test edin
   - Çok adımlı işlemlerde son adımları eşzamanlı göndererek test edin
   - Kaynak çekişmesi zafiyetlerini arayın
   - Dosya işlemlerinde race condition testi yapın

3. **İstismar Fazı**:
   - Zamanlama ve eşzamanlılık parametrelerinde ince ayar yapın
   - Doğrulanmış sorunlar için kanıt hizmet edecek exploit'ler hazırlayın
   - Kontrollü istismarla etkiyi ölçün
   - Bulguları net yeniden üretim (reproduction) adımlarıyla belgeleyin

4. **Doğrulama Fazı**:
   - Farklı eşzamanlılık seviyelerini test edin (10, 50, 100 istek)
   - Zamanlama örüntülerinde değişkenlik kullanın (senkronize vs kademeli)
   - Farklı ağ koşullarında test edin

### Gerçek Dünyadan Test Örnekleri

#### E-ticaret Uygulaması Testi

1. Sınırlı stoklu ürünü sepete ekleyin
2. 20 eşzamanlı ödeme (checkout) isteği gönderin
3. Stok sınırlı olmasına rağmen birden çok satın almanın başarıp başaramayacağını doğrulayın

#### Bankacılık Uygulaması Testi

1. Para transferi işlevini tespit edin
2. Aynı tutarda 50 eşzamanlı transfer isteği oluşturun
3. Transferler tamamlandıktan sonra hesap bakiyesini doğrulayın
4. İşlem (transaction) loglarındaki tutarsızlıkları kontrol edin

#### Race Condition için API Testi

1. Durum tutan (stateful) API endpoint'lerini tespit edin
2. Paylaşılan kaynakları değiştiren istekler hazırlayın
3. İstekleri birden çok istemciden eşzamanlı çalıştırın
4. Kaynak durum tutarlılığını doğrulayın

## İleri Race Condition Senaryoları

### Çok Endpoint'li Race Condition'lar

İşlevsellik birden çok istekle zincirlendiğinde, örneğin e-ticarette:

```
- /product --> for the product
- /cart    --> Add to cart that product
- /cart/checkout  --> Buy that product
```

1. Gerekli tüm istekleri sırayla Burp Repeater'a gönderin
2. Her istek için sekme oluşturun
3. Çalıştırma için "Send Parallel (single Packet Attack)" kullanın

### Tek Endpoint'li Race Condition'lar

Genellikle e-posta değiştirme işlevselliğinde görülür:

1. Kurulum:
   ```
   Account A: Attacker --> attacker@email.com
   Account B: Victim --> victim@email.com
   ```
2. Uygulama onay gelmeden önce e-postayı veritabanında güncelliyorsa
3. E-postayı saldırgan ve kurban adresleri arasında değiştiren paralel istekler gönderin
4. Uygulama onay bağlantılarını eşzamanlı üretirse, her ikisi de aynı e-postaya gönderilebilir
5. Etki: Hesap Devralma (Account Takeover) olasılığı

## Çözüm Önerileri

- **İşlem İzolasyonu (Transaction Isolation)**: Uygun veritabanı işlem izolasyon seviyelerini uygulayın
- **Kötümser Kilit (Pessimistic Locking)**: İşlemlerden önce kaynakları kilitleyin
- **İyimser Eşzamanlılık Kontrolü**: Sürüm numaraları veya zaman damgaları kullanın
- **Atomik İşlemler**: Desteklendiği yerlerde atomik operasyonlar kullanın
- **Idempotent API'ler**: API'leri güvenle yeniden denenebilir biçimde tasarlayın
- **Dağıtık Kilitler**: Mikroservisler için dağıtık kilitleme uygulayın
- **Kuyruk Tabanlı Mimari**: İstekleri kuyruklar üzerinden sırayla işleyin
- **Hız Sınırlandırma**: Kullanıcı başına makul istek hızlarını dayatın
- **Durumlu Senkronizasyon**: Uygulama durumunu tutarlı tutun
- **Özgün Kısıt Dayatma**: Veritabanı seviyesinde kısıt doğrulaması

### Bağlantı Havuzu Tükenmesi Yarışları

Bağlantı havuzu kullanan uygulamalar (veritabanı, Redis, HTTP istemcileri) zafiyetli olabilir:

```python
# Test connection pool exhaustion
import requests
import threading

def hold_connection():
    # Keep connection open without releasing
    r = requests.get('https://target.com/long-running-query', stream=True)
    # Don't close, hold for 30 seconds
    time.sleep(30)

# Exhaust pool
threads = []
for _ in range(100):  # More than pool size
    t = threading.Thread(target=hold_connection)
    threads.append(t)
    t.start()

# Now test if race conditions occur in queue processing
```

**Test Stratejisi:**

1. Bağlantı tutan endpoint'leri tespit edin (uzun süren sorgular, dosya indirmeleri)
2. Havuzu tutulan bağlantılarla tüketin
3. Tükenme sırasında kritik işlemleri test edin
4. Zaman aşımlarının temizleme mantığında race condition yaratıp yaratmadığını kontrol edin

### CI/CD Hattı Race Condition'ları

Yayılma (deployment) süreçleri güvenliği etkileyen race condition'lar barındırabilir:

**Artefakt Yayınlama Yarışları:**

- Birden çok hattın aynı artefaktı eşzamanlı yayınlaması
- Artefakt yüklemesi ile yayınlanması arasındaki yarış
- Konteyner imaj etiket yarışları (`latest` etiketinin eski imaja bakması)

**Veritabanı Migration Yarışları:**

```bash
# Two deployment instances running migrations simultaneously
# Test by triggering parallel deployments

# Check for migration locks
kubectl get pods -l job-name=db-migrate

# Test concurrent schema changes
```

**Konfigürasyon Yayınlama:**

- Konfigürasyon güncellemesi ile uygulamanın yeniden yüklenmesi arasındaki yarış
- Birden çok örneğin bayat (stale) konfigürasyonu okuması
- Aktif istekler sırasında secret rotasyonu

**Test Yaklaşımı:**

1. Birden çok eşzamanlı yayını tetikleyin
2. Bozulan artefakt veya kısmi yayın izleri için izleyin
3. Çelişkiler için veritabanı migration loglarını kontrol edin
4. Konfigürasyon tutarlılığını örnekler arasında doğrulayın

## Gerçek Dünya Vakaları ve CVE'ler

### Öne Çıkan Race Condition Zafiyetleri

1. **CVE-2023-6690 - GitHub Enterprise Server**:
   - GraphQL mutation race condition
   - Düşük yetkili kullanıcılar kendilerine site-admin yetkisi verebiliyordu
   - Etki: Tam yönetici ele geçirme

2. **CVE-2021-41091 - Docker (Moby)**:
   - Konteyner kaldırma sırasında izin kontrolünde race condition
   - Root olmayan kullanıcılara keyfi dosya silme olanağı verdi
   - Etki: Host sistem ele geçirme

3. **CVE-2019-5736 - runc Container Escape**:
   - Konteyner çalışma zamanındaki race condition
   - Saldırgan host'taki runc binary'sini ezebildi
   - Etki: Host'a konteyner kaçışı

4. **CVE-2016-5195 - Dirty COW (Linux Kernel)**:
   - Bellek yönetiminde race condition (Copy-on-Write)
   - Root'a yetki yükseltmeye izin verdi
   - Etki: Tam sistem ele geçirme

5. **PayPal - Çift Ödeme Race Condition**:
   - Eşzamanlı ödeme istekleri iki kez işlendi
   - Kullanıcıdan bir kez ücret alındı ama satıcıya iki kez ödendi
   - Etki: Finansal kayıp

6. **Shopify - Hediye Kartı Race Condition**:
   - Tek kullanımlık hediye kartları birden çok kez kullanılabildi
   - Bakiye kontrolü ile düşme (deduction) mantığı arasındaki yarış
   - Etki: Finansal dolandırıcılık

7. **Uber - Promosyon Kodu Yarışı**:
   - Tek kullanımlık promo kodları birden çok kez kullanılabildi
   - Aynı kodla eşzamanlı yol istekleri
   - Etki: Gelir kaybı

### HackerOne Raporları

1. **Bayrak Gönderimi**: Aynı CTF bayrağının birden çok kez gönderilmesine ve kullanıcı puanının adaletsiz yükseltilmesine izin veren race condition
2. **Davet Sistemi**: Aynı üye tek bir takıma birden çok kez davet etmeyi mümkün kılan race condition
3. **Retest Ödemesi**: Tek retest için birden çok ödeme yapılmasını sağlayan race condition
4. **Grup Üye Yönetimi**: Yöneticinin grup üyelerini çıkarmasını engelleyen race condition
5. **Kullanıcı Takip Etme**: Aynı kullanıcıyı birden çok kez takip etmeyi mümkün kılan race condition
6. **Rapor Oylaması**: Tek raporda birden çok upvote/downvote olanağı veren race condition
7. **CTF Grubuna Katılma**: Aynı CTF grubuna birden çok kez katılmayı mümkün kılan race condition
8. **Davet Limiti Bypass'ı**: Davet limiti kısıtını aşan race condition
9. **Hediye Kartı Kullanımı**: Aynı hediye kartının birden çok kez kullanılabilmesini sağlayan race condition
10. **OAuth Token Üretimi**: Token üretimi sırasındaki yarış, tek authorization code'u için birden çok geçerli token üretilmesine olanak sağladı

### Etki Kategorileri

- **Kritik**: Finansal kayıp, yetki yükseltme, veri bozulması
- **Yüksek**: İş mantığı bypass'ı, kaynak tükenmesi, yetkisiz erişim
- **Orta**: Rate limit bypass'ı, tekrar edilen işlemler, tutarsız durum
- **Düşük**: Arayüz hataları, güvenlik etkisi olmayan tutarsızlıklar

## Burp Suite Test Yöntemleri

### Burp 2023.9.x ve Üzerini Kullanma

1. İsteği birden çok örnek için Repeater'a gönderin
2. Tüm istekler için sekmeler oluşturun ve "Send Parallel (single Packet Attack)" seçin
3. Çalıştırın ve sonuçları analiz edin

### Hız Limiti Testi için Turbo Intruder

```python
def queueRequests(target, wordlists):
    engine = RequestEngine(endpoint=target.endpoint,
                         concurrentConnections=1,
                         engine=Engine.BURP2)

    passwords = wordlists.clipboard

    for password in passwords:
        engine.queue(target.req, password, gate='1')

    engine.openGate('1')

def handleResponse(req, interesting):
    table.add(req)
```

