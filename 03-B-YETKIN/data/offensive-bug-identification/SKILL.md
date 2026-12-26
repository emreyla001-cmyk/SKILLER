---
name: offensive-bug-identification
description: "offensive-bug-identification yetenek ve analiz rehberi."
---
## Tam Metodoloji

# Hata Tanımlama

## Genel Bakış

Hata tanımlama; statik analiz, dinamik analiz ve fuzzing dahil olmak üzere çeşitli tekniklerle yazılımdaki olası güvenlik açıklarını keşfetme sürecidir. Bu belge, etkili güvenlik araştırması için metodolojileri ve araçları özetler.

Pratik exploit geliştirme için Exploit Development bölümüne bakın.

```mermaid
flowchart TD
    BugId["Bug Identification"]

    %% Main Methods
    Static["Static Analysis"]
    Dynamic["Dynamic Analysis"]
    Fuzzing["Fuzzing"]
    AI["AI-Assisted"]

    %% Static Analysis Methods
    CodeReview["Manual Code Review"]
    RevEng["Reverse Engineering"]
    PatchDiff["Patch Diffing"]
    StaticTools["Static Analysis Tools"]
    SBOM["Supply Chain Analysis"]

    %% Dynamic Analysis Methods
    DebugTrace["Debugging/Tracing"]
    DBI["Dynamic Binary Instrumentation"]
    Taint["Taint Analysis"]
    SymExec["Symbolic Execution"]
    Snapshot["Snapshot Analysis"]

    %% Fuzzing Methods
    DumbFuzz["Dumb Fuzzing"]
    SmartFuzz["Smart Fuzzing"]
    EvoFuzz["Evolutionary Fuzzing"]
    LLMFuzz["LLM-Guided Fuzzing"]

    %% AI Methods
    LLMTriage["LLM Crash Triage"]
    MLPattern["ML Pattern Recognition"]
    AutoVariant["Automated Variant Analysis"]

    %% Connections
    BugId --> Static
    BugId --> Dynamic
    BugId --> Fuzzing
    BugId --> AI

    Static --> CodeReview
    Static --> RevEng
    Static --> PatchDiff
    Static --> StaticTools
    Static --> SBOM

    Dynamic --> DebugTrace
    Dynamic --> DBI
    Dynamic --> Taint
    Dynamic --> SymExec
    Dynamic --> Snapshot

    Fuzzing --> DumbFuzz
    Fuzzing --> SmartFuzz
    Fuzzing --> EvoFuzz
    Fuzzing --> LLMFuzz

    AI --> LLMTriage
    AI --> MLPattern
    AI --> AutoVariant

    %% Combinations
    Taint -.-> Fuzzing
    SymExec -.-> Fuzzing
    RevEng -.-> Fuzzing
    AI -.-> Fuzzing
    AI -.-> Static

    class BugId primary
```

## Güvenlik Araştırması Metodolojisi

### Faz 1: Keşif (Reconnaissance)

- **Hedef sayımı (Enumeration):** Sürüm, bağımlılıklar ve yapılandırmayı belirle
- **Saldırı yüzeyi haritalama:** Tüm giriş vektörlerini, API'leri ve protokolleri listele
- **Dokümantasyon incelemesi:** RFC'ler, spesifikasyonlar, geliştirici dokümanları
- **Önceden yapılmış çalışma analizi:** CVE veritabanı, exploit-db, hata takip sistemleri

### Faz 2: Statik Analiz

- **Kaynak incelemesi:** Kaynak mevcutsa parse/doğrulama koduna odaklan
- **İkili (binary) analiz:** Ghidra/IDA ile ters mühendislik
- **Patch diffing:** Güvenlik açığı bulunan sürüm ile yamalı sürümü karşılaştır
- **SBOM analizi:** Üçüncü parti bileşen güvenlik açıklarını kontrol et

### Faz 3: Dinamik Analiz

- **Davranış analizi:** Syscall'ları, ağı, dosya G/Ç'sini izle
- **Hata ayıklama:** Kontrollü girdiyle yürütme yollarını izle
- **Enstrümantasyon:** Kapsam yönlendirmeli keşif
- **Taint analizi:** Girdi yayılımını izle

### Faz 4: Fuzzing

- **Corpus üretimi:** Geçerli seed girdileri oluştur
- **Harness geliştirme:** Hedef işlevselliği izole et
- **Kapsam izleme:** Test edilmemiş kod yollarını belirle
- **Çökme triyajı:** Bulguları sınıflandır ve önceliklendir

### Faz 5: Exploitation (İstismar)

- **Primitive geliştirme:** Hatayı güvenilir primitive'lere dönüştür
- **Azaltım (mitigation) atlama:** ASLR, DEP, CFG vb. aş
- **Payload geliştirme:** Çalışan exploit oluştur
- **Silahlaştırma:** Gerçek kullanım için paketle (yetkili ise)

## Saldırı Yüzeyi Tanımlama

Belirli hata avlama tekniklerine dalmadan önce, güvenlik açıklarını nerede araman gerektiğini anlamak şart.

### Windows Kullanıcı Modu

- Paylaşılan Bellek (Shared Memory)
- RPC
- Named Pipes
- Dosya ve Ağ G/Ç
- Windows Mesajları
- Kimlik doğrulamayla ilgili güvenlik açıkları için Windows Auth bölümüne bakın

### Çekirdek (Kernel)

- _Cihaz Sürücüleri_
  - Hedef alınabilecek sürücülere sahip çok sayıda üçüncü parti yazılım var
  - `IOCTL` arayüzü üzerinden kullanıcıdan rastgele girdi kabul edebilir
  - Ayrıca üzerinde `open,close` gibi handle işlemleri yaptığımızda da aksiyon alır
- _İşletim Sistemi_
  - Donanımı ve kullanıcı girdisini işleyen sürücüler
  - Kullanıcıdan çekirdeğe geçişleri kesiyor/yönetiyor
- _Modern Linux arayüzleri (sıcak noktalar)_
  - **io_uring**: SQE boyut/offset karışıklıkları, gönderim/tamamlama yarış (race) pencereleri, kullanıcı tamponlarından türetilen çekirdek kopyalama boyutları
  - **userfaultfd**: fault işleme sırasında çapraz-iro (cross-thread) write-what-where ve TOCTOU primitive'leri
  - **seccomp user-notifier**: broker süreçlerinde confused-deputy desenleri; notifier'da time-of-check ile time-of-use arası boşluklar
- _Hyper-V ve VTL Arayüzleri_ – Modern Windows 11 sistemlerinin çoğunda (özellikle destekleyen donanımda 24H2) Sanallaştırmaya Dayalı Güvenlik (VBS) ve VTL1 etkin veya politika ile kolayca etkinleştirilebilir durumdadır. Hipervizör yüzeyini (örn. `hvix64.exe` ve sentetik MSR'ler) sıradan bir çekirdek hedefi olarak ele alın ve varsayımlara başlamadan önce makinede VBS/HVCI durumunu doğrulayın.

### Sürücüler

- _DriverEntry_: geridönüşleri (callback), kurulum yapısını vb. kaydeder
- _G/Ç Handler'ları_: bir süreç sürücüye `open,close,etc` yapmaya çalıştığında çağrılan handler'lar; `IOCTL`, sürücü işlevselliğinin kullanıcı süreçlerinde çağrılmasını sağlar
- Pratik triyaj örneği (CVE-2025-8061):
  - Sabit boyutlu struct kabul eden ve kullanıcı kontrollü `PHYSICAL_ADDRESS` değerini doğrudan `MmMapIoSpace'a geçen IOCTL handler'ları
  - ardından eşlenen bellekten memcpy ile okuma/yazma yapan handler'lar (bazen src/dst yer değiştiren wrapper'larla) — fiziksel bellek okuma/yazma primitive'i işareti
  - Benzer şekilde, korumasız MSR okuma/yazma yolları `RDMSR/WRMSR` primitive'lerine işaret eder
- `LnvMSRIO.sys` Lenovo vaka çalışması için windows-kernel.md belgesine bakın

### eBPF ve XDP

- **BPF helper'ları ve verifier**: işaretçi sızıntıları, verifier atlama (bypass), JIT hataları
- **Kullanıcı giriş vektörleri**: `bpf()` syscall'ı, Kubernetes'te ayrıcalıklı pod'lar, Cilium datapath
- **Araçlar**: hızlı triyaj için `bpftool`, verifier logları, `bpftrace` script'leri
- **CO-RE skeleton'ları** (`bpftool gen skeleton`) taşınabilir tracing probe'larının paketlenmesini kolaylaştırır.
- **BPF LSM** hook'ları; kritik çekirdek yollarında düşük maliyetli kapsam geri bildirimi sağlar; olayları `trace_pipe` ile dışa aktarın.

### Konteyner ve Mikro-VM Yüzeyi

- Namespace/cgroup kaçışları, device-mapper kötüye kullanımı, snapshotlama arka uçlarındaki yarış durumları (örn. overlayfs)
- Firecracker, CloudHypervisor, Kata Containers'daki mikro-VM hypercall'ları
- Ayrıntılı konteyner istismarı teknikleri için Container bölümüne bakın

### Bulut Doğuşlu ve IAM Hataları

- Yanlış yapılandırılmış IAM politikaları, ayrıcalık artıran API eylemleri (AWS `sts:AssumeRole`, Azure Golden SAML)
- Metadata servislerine açılan SSRF yolları (`169.254.169.254`, IMDSv2 bypass teknikleri)
- Yönetilen control-plane bileşenlerinde yarış koşulları (Kubernetes API sunucusu, AWS Lambda worker'ları)
- Kubernetes saldırı vektörleri: daha derin kontrol listesi için kubernetes belgesine bakın
- **Sunucusuz (Serverless) Güvenlik Açıkları:**
  - Lambda katman (layer) zehirlenmesi
  - Function URL kimlik doğrulama atlatma
  - SQS/SNS/EventBridge üzerinden olay enjeksiyonu
  - Soğuk başlangıç (cold start) yarış koşulları

### Ağ / Taşıma Protokolü Parser'ları

- **QUIC / HTTP/3**: birleşik frame'ler, yeniden sıralama/zamanlama uç durumları; RFC 9000 (QUIC) ve RFC 9114 (HTTP/3) referanslarıyla doğrulayın
- **HTTP/2**: stream durum makinesi desenkronizasyonu; flow-control tamsayı uç durumları (RFC 7540)
- **gRPC / Protobuf**: dil FFI'ları arasında uzunluk kesmesi (truncation), map/list dönüşümleri; gRPC framing ve protobuf varint kurallarına bakın
- **GraphQL**: girdi dönüşümü ve resolver özyineleme limitleri; tip dönüşüm anlamları için GraphQL spesifikasyonuna bakın

### WebAssembly Çalışma Ortamları (Runtime)

- V8, Wasmtime, Wasmer'daki WASM JIT optimizasyon hataları
- Host-call arayüzleri üzerinden WASI sandbox kaçışları
- Typed-Func-Refs, GC, Tail-call'lar ve Memory64; tip/sınır karışıklığı yüzeyini büyütür. Güncel durum ve motor benimsemesi için WebAssembly proposals durum sayfasına bakın.
- **Kontrol listesi**:
  - table eleman tiplerini/import imzalarını/hostcall marshalling'ini doğrula
  - karışık 32/64-bit bellekleri fuzz et
  - _Fuzzing ipucu_: hızlı ve deterministik mutasyon döngüleri için native kütüphaneleri WASM'a derle

### Tarayıcı / JS Motoru İstismarı

#### Modern V8 Mimarisi (2024-2025)

V8 artık ayrı istismar özelliklerine sahip çok katmanlı bir JIT hattı kullanıyor:

- **Ignition (Interpreter):** Bytecode yorumlayıcısı; nadiren doğrudan hedeflenir
- **Maglev (Orta katman JIT):** Chrome 115+ ile geldi; TurboFan'dan daha basit IR
- **TurboFan (Optimize eden JIT):** Agresif optimizasyon; geleneksel istismar hedefi
- **Turboshaft:** TurboFan iç yapısını değiştiren yeni IR; farklı optimizasyon desenleri yeni hata sınıfları yaratıyor
  - Confusion hatalarını etkileyen tip lattice değişiklikleri
  - Maglev → Turboshaft geçiş yolları durum tutarsızlıklarını açığa çıkarıyor
  - Node tabanlıdan block tabanlı IR'ye geçiş

#### V8 Maglev İstismarı

- Maglev'in fast-path aritmetiğinde tamsayı taşması
- Maglev bounds check atlamasıyla bozulan HeapNumber backing store
- Polimorfik inline cache'lerde Map/ElementsKind karışıklığı

#### WebAssembly JSPI (JavaScript Promise Integration)

- **Stack Heap Spray:** Askıya alınmış WASM stack'leri heap'te tahsis edilir; düzen öngörülebilir
- **Tip Karışıklığı:** `WebAssembly.Suspending` wrapper tip uyuşmazlığı
- **Bilgi Sızıntısı:** Promise çözümleme zincirleri üzerinden stack işaretçileri sızar
- **Sandbox Kaçışı:** JSPI, JS/WASM sınırını köprüler; geleneksel WASM izolasyonunu aşar

#### Spectre-BHB Tarayıcı Azaltımları

- **Chrome 120+:** Frame başına Site Isolation; paylaşılan array buffer kısıtlamaları
- **Firefox 122+:** JIT trampoline'lerinde BHI fence'li process-per-site
- **Safari 17.4+:** Tip kontrollerinde WebKit JIT spekülasyon korumaları

#### Site Isolation Plus

- **Frame düzeyinde süreç izolasyonu:** Her cross-origin frame ayrı süreçte
- **Cross-origin bellek koruması:** Donanım destekli bellek izolasyonu
- **Yeni IPC saldırı yüzeyi:** Kaçış için Mojo arayüz istismarı gerekir
- **Renderer → Browser gereksinimleri:** Mojo race veya tip karışıklığı gerektirir
- Yeni bilgi-sızıntısı gereksinimleri:
  - Geleneksel `SharedArrayBuffer + Atomics` zamanlama saldırıları daha az güvenilir
  - Alternatif yan kanallar gerekli: CSS zamanlama, WebGL shader yürütmesi, AudioContext
  - Cross-origin bilgi sızıntıları birden çok primitive'in zincirlenmesini gerektirir

#### Pratik Tarayıcı İstismarı İş Akışı

1. **Hedef seçimi:**
   - Chrome/Edge için V8 Maglev (daha hızlı geliştirme döngüsü = daha çok hata)
   - Safari için JSC (V8'den daha az incelemeye tabi)
   - Firefox için SpiderMonkey (IonMonkey/Warp hâlâ uygulanabilir)

2. **Primitive geliştirme:**
   - `addrof`: Nesne adreslerini sızdır (bilgi sızıntısı)
   - `fakeobj`: Sahte nesne üret (tip karışıklığı)
   - `arbread/arbwrite`: Rastgele bellek erişimi
   - `shellcode`: RWX sayfası veya WASM JIT kötüye kullanımı

3. **Sandbox Kaçışı:**
   - Mojo IPC yarış koşulları
   - WebGL üzerinden GPU süreci istismarı
   - Utility süreci TOCTOU (Chrome'un yeni mimarisi)

4. **Exploit Sonrası:**
   - Chrome: Mojo üzerinden browser sürecini hedefle
   - Safari: Sandbox kaçışı için XPC servis istismarı
   - Firefox: IPC üzerinden ebeveyn süreci hedefle

### Firmware ve Gömülü Sistemler

- UEFI DXE sürücü kusurları, BMC web konsol kimlik doğrulama atlatma, ECU/CAN mesaj enjeksiyonu
- BLE ve Zigbee yığın taşmaları, `btstack` ve `lwIP` içinde heap exploit'leri

### macOS / Apple Silicon Çekirdeği

- IOKit user-client girdi doğrulamaları, IOMFB tahsisci uç durumları
- `hv_fuzz` ile Hypervisor.framework fuzzing

### Mobil Platformlar (iOS/Android)

#### iOS 17+ İstismarı

- **PAC Atlatma:** imza gadget'larıyla Pointer Authentication Code atlatma
- **PPL Atlatma:** çekirdek okuma/yazma için Page Protection Layer istismarı
- **Secure Enclave:** hatalı biçimli Mach mesajlarıyla SEP istismarı
- **Neural Engine:** ANE çekirdek sürücü saldırı yüzeyi

#### Android 14+ İstismarı

- **MTE (Memory Tagging):** tag çakışmalarıyla olasılıksal atlatma
- **GKI (Generic Kernel Image):** saldırı yüzeyi olarak vendor hook'ları
- **Scudo Sıkılaştırma:** sertleştirilmiş tahsisçiyle heap istismarı
- **Donanım Doğrulama (Attestation):** Keymaster/StrongBox TEE saldırıları

#### Çapraz Platform Mobil

- **Flutter:** Dart VM tip karışıklığı, FFI sınır sorunları
- **React Native:** JavaScript köprüsü serileştirme hataları
- **Unity:** IL2CPP bellek bozulması, native eklenti güvenlik açıkları

### Tedarik Zinciri Saldırı Yüzeyi

#### Paket Yöneticisi Güvenlik Açıkları

- **Dependency Confusion:** iç ve dış paket adı çakışmaları
- **Typosquatting:** benzer paket adları (numpy vs numpi)
- **Manifest Manipülasyonu:** lock dosyası zehirlenmesi, sürüm sabitleme atlama
- **Derleme zamanı enjeksiyonu:** kötü niyetli install script'leri, post-install hook'ları

#### CI/CD Hattı Analizi

- **GitHub Actions:** fork edilmiş repolardan gelen PR ile workflow zehirlenmesi
- **Jenkins:** Groovy script enjeksiyonu, eklenti güvenlik açıkları
- **Docker:** build argument istismarı, base image değiştirme
- **Sır (Secret) Sızması:** build loglarındaki ortam değişkenleri, artifact sızıntıları

### Yapay Zekâ ve LLM Uygulama Güvenliği

- Prompt-enjeksiyon, sandbox sınır kaçışları, gizli kanal veri dışa aktarımı
- Daha derin kontrol listesi için AI Security belgesine bakın

### Gizli Bilişim (Confidential Computing) / TEE Yüzeyi

- **Intel TDX**: yeni GPA→HPA doğrulama kontrollerini yakalamak için çekirdek LTS dalları arasında `tdx.ko` veya `tdx_psci.c` diff'leyin.
- **AMD SEV-SNP**: PSP firmware'inde kontrolsüz `VMGEXIT` leaf'lerini arayın; IDA giriş noktalarını bulmak için `sevtool --decode` yardımcı olur.
- **Arm CCA / RMM**: Realm Management Monitor (RMM) EL3 firmware'i içindeki SMC handler'larını analiz edin.
- **Bulut ürünleri (Azure CCE, Google C3)**: guest'lere açılan paravirtualize MMIO ve attestation rapor akışlarına odaklanın.
- TEE'ye özel istismar için Secure Enclaves bölümüne bakın

### GPU ve vGPU Yüzeyi

- **HGX HMC (CVE/duyuruları doğrulayın)**: araştırmalar, hatalı biçimli NVLINK-C2C paketlerinin HMC register uzayını bozabileceğini gösteriyor; belirli platform için vendor duyurularıyla teyit edin.
- **vGPU yöneticisi IOCTL'leri**: `nvidia-vgpu-mgr`'ı aylık olarak diff'leyin; `VGPU_PLUGIN_IOCTL_GET_STATE` ve benzeri çağrılarda kontrolsüz tampon arayın.
- **LeftoverLocals bilgi sızıntısı**: çok kiracılı (multi-tenant) yapay zekâ kümelerinde ardışık VRAM tahsisleri önceki kiracıların verisini sızdırabilir.

### Donanım Güvenliği Saldırı Yüzeyi

#### Yan Kanal Analizi (Side-Channel)

- **Güç Analizi:** kriptografik işlemler üzerinde DPA/SPA saldırıları
- **Elektromanyetik (EM):** işlemci emisyonlarının yakın-alan (near-field) sondajı
- **Zamanlama Saldırıları:** cache zamanlama, dal tahmini anahtarı analizi
- **Akustik:** CPU ses emisyonlarıyla anahtar çıkarma

#### Hata Enjeksiyonu (Fault Injection)

- **Voltaj Glitching:** secure boot üzerinde brown-out saldırıları
- **Saat Glitching:** talimat yürütmeyi atlatır
- **Lazer Hata Enjeksiyonu (LFI):** hedefli bit çevirme (bit flips)
- **EM Darbe Enjeksiyonu:** geniş alanda hata üretimi

#### Donanım Implantları ve Tedarik Zinciri

- **PCB Modifikasyonu:** eklenen bileşenler, iz yeniden yönlendirme
- **Firmware Arka Kapıları:** UEFI/BMC kalıcı implantları
- **Donanım Truva Atları:** IC'ler içinde kötü niyetli lojik
- **DMA Saldırıları:** PCIe, Thunderbolt, FireWire istismarı

### EDR Sürücü Güvenlik Araştırması

#### EDR sürücülerinde sıradan güvenlik açığı tipleri

- Yetkilendirme atlatma sorunları
- IOCTL handler'larında bellek bozulması
- Sürücü iletişiminde yarış koşulları
- Uygun olmayan girdi doğrulama
- Detaylı EDR analiz teknikleri için EDR belgesine bakın

#### Araştırma metodolojisi

1. Erişilebilir sürücü arayüzlerini belirle
2. IOCTL/mesaj handler'larını tersine mühendislik et
3. Yetkilendirme mekanizmalarını analiz et
4. Girdi doğrulama kusurlarını test et
5. Yarış koşulları ve bellek bozulması ara

#### Sürücü analizi araçları

- Ters mühendislik için IDA Pro / Ghidra
- Dinamik analiz için WinDbg
- Davranış analizi için Process Monitor
- Arayüz testi için özel fuzzing araçları

#### Hızlı triyaj ölçütü (çökme sonrası)

- Buffer overflow vs UAF: erişim tipine, tahsis ömrüne ve red-zone'lara bak (ASan/KASAN raporları)
- Tamsayı sorunları: boyut/uzunluk ve tahsis matematiğini izle; kesme (truncation)/cast arayın
- Mantık hataları: bellek hatası olmadan beklenmedik durum geçişleri; auth/flag'leri doğrulayın
- Bilgi sızıntıları: başlatılmamış okumalar, OOB okumalar, işaretçi/dize formatlayıcıları

#### Önce kapsam (coverage-first) keşif kontrol listesi

- Tek bir başlangıç kapsam çalışması üretin (örn. `drcov`, Intel® PT veya Lighthouse import)
- Saldırgan girdilerinden erişilebilen soğuk (cold) yolları belirleyin
- Seed corpus: hedef parser'ları geçen minimal geçerli örnekleri içersin
- Sinyali en üst düzeye çıkarmak için elverişli yerlerde hafif oracle'lar açın (ASan/UBSan/KASAN)

## Statik Analiz Yöntemleri

Statik analiz, olası güvenlik açıklarını tespit etmek için kodu çalıştırmadan inceler.

### Manuel Kod İncelemesi

- Hedef uygulamayı kurmak ve yapısını incelemek
- Uygulamaya girdi vermenin yollarını numaralandırmak
- Uygulamanın kullandığı dosya formatlarını ve ağ protokollerini incelemek
- Mantıksal güvenlik açıkları veya bellek bozulmalarını konumlandırmak
- Windows'a özgü teknikler için Windows Kernel belgesine bakın
- Linux'a özgü teknikler için Linux belgesine bakın

### Patch Diffing

Patch diffing, güvenlik yamalarıyla ilgili değişiklikleri tespit etmek için ikili dosyaların güvenlik açığı bulunan ve yamalı sürümlerini karşılaştırır.

#### Patch Diffing Nedir

Patch diffing; ikili dosyaların sürümler arası, güvenlik yamalarıyla ilgili değişiklikleri belirleme tekniğidir. Bir ikili dosyanın güvenlik açığı bulunan sürümünü yamalı sürümle karşılaştırır, değişiklikleri öne çıkarır ve sürümler arası yeni, eksik veya ilginç işlevselliği keşfetmeye yardımcı olur.

##### Faydalar

- **Tek Doğru Kaynak (Single Source of Truth):** CVE blog yazısı veya örnek POC yoksa, patch diff değişiklikleri belirlemek ve orijinal sorunu çıkarım yapmak için tek bilgi kaynağı olabilir.
- **Güvenlik Açığı Keşfi:** Orijinal sorunu anlarken, o sorunlu kod bölgesinde ek güvenlik açıkları bulabilirsiniz.
- **Yetenek Geliştirme:** Patch diffing, ters mühendislikte odaklı pratik sağlar ve çeşitli güvenlik açığı sınıfları için zihinsel modeller oluşturmaya yardımcı olur.

##### Zorluklar

- **Asimetri:** Küçük kaynak kod değişiklikleri derlenmiş ikili dosyaları ciddi biçimde etkileyebilir.
- **Güvenlikle İlgili Değişiklikleri Bulmak:** Güvenlik yamaları genellikle yeni özellikler, hata düzeltmeleri ve performans iyileştirmeleri gibi başka değişiklikler de içerir.
- **Gürültüyü Azaltmak:**
  - Alakasız güncellemeleri analiz etmemek için doğru ikili dosyaları diff'leyin
  - Karşılaştırılan sürümler arasındaki zaman farkını kısın
  - Karşılaştırmalara hassasiyet katmak için, varsa ikili dosya sembollerini kullanın

#### Araçlar

- DarunGrim ve Diaphora gibi eklentilerle IDA Pro
- BinDiff — IDA veya Ghidra analiz çıktılarıyla çalışır
- [Ghidriff](https://github.com/clearbluejar/ghidriff): Ghidra ikili diff motoru
- Radare2 (radiff2)
- Ghidra Version Tracking aracı
- Ghidra 11 gömülü Partial Match Correlator

#### Patch Diffing İş Akışı

Patch diffing süreci genellikle şu adımları izler:

1. **Hazırlık**
   - Bir diffing oturumu oluştur
   - İkili sürümleri yükle (güvenlik açıklı ve yamalı)
   - İkili dosyaların önkoşulları geçtiğinden emin ol
   - Her iki ikili üzerinde otomatik analiz çalıştır

2. **Değerlendirme**
   - Benzerlikleri bulmak için correlator'lar çalıştır
   - İkili dosyalar arasında eşleşmeler oluşturun
   - Fonksiyonlar arasındaki eşleşmeleri değerlendir
   - Eşleşen fonksiyonları onayla
   - Yeterli anlayışa ulaşıncaya dek farkları analiz et

3. **Fonksiyon Analizi**
   - **Yeni fonksiyonları belirle:** Patched binary'de, orijinalde eşleşmesi olmayan fonksiyonlar
   - **Silinmiş fonksiyonları belirle:** Orijinalde olup patched sürümde eşleşmesi olmayan fonksiyonlar
   - **Değişmiş fonksiyonları belirle:**Her iki sürümde de mevcut ama değiştirilmiş fonksiyonlar
   - Güvenlikle ilgili fonksiyonlara odaklanın (adlarından veya CVE açıklamalarından belli olur)

4. **Sonuçların Yorumlanması**
   - Yeni fonksiyonlar genellikle eklenen güvenlik kontrollerini veya doğrulamayı gösterir
   - Değişmiş fonksiyonlar uç durumları işleyen mantıkta değişiklik gösterebilir
   - Uygun olduğunda, değişiklikleri kamuya açık CVE bilgileriyle eşleştirin
   - Yamaların mutlaka atomik olmadığını unutmayın — tek bir güncelleme birden çok sorunu çözebilir

Ghidra'nın Version Tracking'i kullanırken:

- Yeni veya silinmiş fonksiyonları belirlemek için "Show Only Unmatched Functions" filtresini kullanın
- Modifiye edilmiş fonksiyonları bulmak için benzerlik puanı 1.0'ın altındaki fonksiyonlara bakın
- Ne gibi güvenlik kontrolleri eklendiğini anlamak için değişmiş fonksiyonları inceleyin

Ghidra 11'den itibaren (Aralık 2024) gömülü _Partial Match Correlator_ çoğu PatchDiffCorrelator kullanımını karşılıyor; eklentiyi yalnızca toplu-mnemonic puanlaması gerekiyorsa kurun.

#### Vaka Çalışması: 7-Zip Symlink Path Traversal

- Hedef: 7-Zip 24.09 (güvenlik açıklı) → 25.00 (düzeltildi)
- İlgilendiğimiz dosya: `CPP/7zip/UI/Common/ArchiveExtractCallback.cpp`
- Yüksek sinyalli düzenlemeler: Windows'ta dönüştürülen WSL/Linux symlink'leri için absolute-path tespiti ve link-path doğrulaması.

##### Minimal güvenlikle ilgili diff (basitleştirilmiş):

```cpp
-bool IsSafePath(const UString &path)
+static bool IsSafePath(const UString &path, bool isWSL)
{
  CLinkLevelsInfo levelsInfo;
-  levelsInfo.Parse(path);
+  levelsInfo.Parse(path, isWSL);
  return !levelsInfo.IsAbsolute
      && levelsInfo.LowLevel >= 0
      && levelsInfo.FinalLevel > 0;
}

+bool IsSafePath(const UString &path);
+bool IsSafePath(const UString &path)
+{
+  return IsSafePath(path, false); // isWSL
+}

-void CLinkLevelsInfo::Parse(const UString &path)
+void CLinkLevelsInfo::Parse(const UString &path, bool isWSL)
{
-  IsAbsolute = NName::IsAbsolutePath(path);
+  IsAbsolute = isWSL ? IS_PATH_SEPAR(path[0]) : NName::IsAbsolutePath(path);
  LowLevel = 0;
  FinalLevel = 0;
}
```

##### Kök neden (mantık):

- Windows tarzı yol (örn. `C:\...`) içeren Linux/WSL symlink verisi, Linux absolute-path kontrolü tarafından göreceli (relative) sayıldı ve `linkInfo.isRelative = true` olarak ayarlandı.
- `SetFromLinkPath`, `relatPath` oluştururken symlink'in zip-içi dizinini önekliyordu; böylece `IsSafePath(relatPath)`, Windows'ta absolute bir hedef olmasına rağmen geçiyordu.
- Sonraki "tehlikeli link" kontrolü `_item.IsDir` sorguluyordu; dizin olmayan symlink'ler doğrulamayı atlıyordu.
- Sonuç: Rastgele absolute Windows yollarına symlink oluşturma; çıkarılan dosyalar link hedefine yazılıyordu.

##### Pratik triyaj kontrol listesi:

- Bu dosyada şunları arayın: `IsSafePath`, `CLinkLevelsInfo::Parse`, `SetFromLinkPath`, `CloseReparseAndFile`, `FillLinkData`, `CLinkInfo::Parse`, `_ntOptions.SymLinks_AllowDangerous`.
- Absolute-path tespitini OS anlamlarına göre (Linux vs Windows) doğrulayın ve relative/absolute durumunun karışık-stil yollarla desenkronize edilemediğini kontrol edin.
- "Tehlikeli link" kontrollerinin hem dosyalar hem dizinler için koştuğunu doğrulayın; `_item.IsDir`'in dosya symlink'lerinde doğrulamayı kısa devreye (short-circuit) sokmadığından emin olun.
- `IsSafePath`'in birleştirmelerden (concatenation) sonra son hedef yolu değerlendirdiğini teyit edin; doğrulamadan önce normalleştirin (normalize).

##### Hızlı repro (Windows, geliştirici modu veya yükseltilmiş):

- Zip yapısı oluşturun:
  - `data/link` → `C:\Users\<USER>\Desktop` için symlink
  - `data/link\calc.exe` → payload dosyası
- `link` önce çıkarılırsa, sonraki yazmalar symlink'i izleyip absolute hedef dizine yazılır.

#### Apple Patch Diffing

- İlgilenilen bir CVE belirle
- İlgili IPSW'yi (güncel ve N-1) indir
  - dosyaları indirmek için [ipsw.me](https://ipsw.me/) kullan
  - indirilen `.ipsw` dosyasını `.zip`e dönüştür
- Güncellemedeki değişiklikleri belirle
  - indirme ve diff için [IPSW tool](https://github.com/blacktop/ipsw) kullanabilirsin
- İkili dosyaları CVE ile eşleştir
- İlgili dosya(lar)ı çıkar
- İkili dosyaları diff'le
  - Ghidra'da Decompiler Parameter ID ayarını true yap
  - [IDAObjectTypes](https://github.com/PoomSmart/IDAObjcTypes) olanağından faydalan
- Güvenlik açığına kök neden tanımla

```bash
# Downloading the correct IPSWs
ipsw download --device Macmini9,1 -V -b 23A344
ipsw download --device Macmini9,1 -V -b 23B74

# Comparing two different IPSWs
ipsw diff UniversalMac_14.0_23A344.ipsw UniversalMac_14.1_23B74.ipsw

# What is inside the DSC
ipsw extract -d IPSW

# Extracting files
ipsw extract -f -p file

# Extracting specific architecture file
ipsw macho lipo Contacts
```

#### Windows 11 Patch Diffing

Bu kontrol listesi Apple IPSW iş akışını takip eder ama Microsoft araçlarını ve build numaralarını kullanır.

1. Hedef güncellemeyi belirle
   - **Ayarlar → Windows Update → Güncelleme geçmişi**ni açın veya Windows Release Health panosunu inceleyin ve **KB** ile **OS build** numaralarını not edin (örn. _KB5037778 → build 22631.3525_).
   - Diff'lemek istediğiniz önceki build'i kaydedin (örn. _22631.3447_).

2. İkili dosyaları toplayın

```bash
winbindex download tcpip.sys 10.0.22631.3447 10.0.22631.3525

mkdir pre,post
wget -Uri https://www.catalog.update.microsoft.com/Download.aspx?q=KB5037778 -OutFile kb.msu
expand -F:* .\kb.msu .\post
# repeat for the older KB into .\pre
# Download both *UUP* bundles, then run
uup_download_windows.cmd --extract
# and copy changed PE files to *pre* / *post*
```

3. Eşleşen sembolleri çekin

```powershell
# Requires Debugging Tools for Windows
foreach ($ver in '3447','3525') {
    symchk /r .\$ver /s SRV*https://msdl.microsoft.com/download/symbols
}
```

4. Ayrıştırıcıya (disassembler) yükle
   - **pre** ve **post** klasörlerinden _tcpip.sys_'yi **IDA 8+** veya **Ghidra 11** ile açın; PDB sembollerinin çözüldüğünden emin olun.
   - IDA veritabanlarını kaydedin (örn. `tcpip_3447.i64`, `tcpip_3525.i64`).

5. Diff'i çalıştır
   - **BinDiff 7**: _Tools → BinDiff → Diff Database…_ menüsünden iki IDB'yi seçip `.BinDiff` raporu üretin.
   - **Ghidriff** (headless):
     ```bash
     ghidriff diff pre/tcpip.sys post/tcpip.sys -o tcpip.diff
     ```

6. Sonuçları triyaj et
   - _Similarity %_'ye göre artan sıralayın; **%95** altındaki her şeye bakın.
   - `Validate`, `Parse`, `Copy`, `Check` gibi ada sahip fonksiyonlara ve protokole özgü handler'lara (`IppReceiveEsp`, `Ipv6pFragmentReassemble` vb.) odaklanın.
   - Değişikliklerin bounds check, boyut doğrulaması veya yetki kontrolü ekleyip eklemediğini belirleyin.

7. Laboratuvar VM'inde doğrulayın
   - İki Windows 11 VM'i snapshot'layın (build **3447** ve **3525**).
   - WinDbg'yi (kernel mod) `bcdedit /dbgsettings net hostip:<IP> port:<PORT>` ile bağlayın.
   - Sorunu **pre-patch** VM'de yeniden üretin; **post-patch** VM'de çökme veya breakpoint tetiklenmediğini onaylayın.

8. Aylık otomatikleştir
   - Her Patch Tuesday (ikinci Salı) son Cumulative Update'i indiren, değişen PE dosyalarını çıkaran, sembolleri alan ve headless **Diaphora** diff başlatan bir PowerShell script'i zamanlayın.
   - Üretilen HTML raporu e-postayla gönderin; yeni saldırı yüzeyini çabuk görmek için.

> [!TIP]
> **ntoskrnl.exe** gibi büyük modüllerde RAM'i korumak için yalnızca `.text` bölümünü diff'leyin:  
> bindiff --primary ntoskrnl_pre.i64 --secondary ntoskrnl_post.i64 --section .text

#### Linux Çekirdeği Patch Diffing

Linux çekirdeklerini patch-difflemek kaynak seviyesinde genellikle daha hızlıdır; ama yalnızca-ikili hedeflerde (vendor çekirdekleri, modüller) fonksiyon seviyesinde diffing hâlâ pratiktir.

1. Hedef build'leri belirleyin
   - Dağıtım ve çekirdek build'ini not edin (örn. Ubuntu `6.8.0-47-generic`, RHEL `5.14.0-503`).
   - Pre ve post sürümlerinin ikisini de edinin (paket changelog'ları veya CVE bültenleri yardımcı olur).

2. Çekirdek imajlarını ve hata ayıklama bilgisini çekin
   - Ubuntu/Debian:
     ```bash
     # Discover versions
     apt list -a linux-image-generic | cat
     # Download image + modules dirs (repeat for both versions)
     apt-get download linux-image-unsigned-<ver>-generic linux-modules-<ver>-generic
     # Debug symbols via debuginfod (preferred to ddebs)
     export DEBUGINFOD_URLS="https://debuginfod.ubuntu.com https://debuginfod.debian.net"
     ```
   - Fedora/RHEL/CentOS:
     ```bash
     dnf download kernel-core-<ver> kernel-debuginfo-<ver>
     rpm2cpio kernel-core-<ver>.rpm | cpio -idmv
     rpm2cpio kernel-debuginfo-<ver>.rpm | cpio -idmv
     ```

3. `vmlinux`'u çıkarın

   ```bash
   # If only vmlinuz is present, use the upstream helper
   /usr/src/linux-headers-<ver>/scripts/extract-vmlinux /boot/vmlinuz-<ver> > vmlinux-<ver>
   # Or take vmlinux directly from debuginfo package tree
   ```

4. Değişen modülleri çabuk belirleyin

   ```bash
   # Compare module trees (pre vs post)
   rsync -rcn --delete /lib/modules/<pre>/ /lib/modules/<post>/ | grep -E "\.ko$" | sed 's/^/chg: /'
   ```

5. Fonksiyon seviyesinde ikili diff
   - `vmlinux-<pre>` ve `vmlinux-<post>` dosyalarını Ghidra 11/IDA 8'de açıp Diaphora/BinDiff/Ghidriff çalıştırın.
   - Sıcak alt sistemler için (örn. `io_uring`, `net/ipv6`, `fs/overlayfs`) gürültüyü azaltmak için yalnızca ilgili `.ko` çiftlerini diff'leyin.

6. Kaynak seviyesinde triyaj (kaynaklar mevcutken)

   ```bash
   # Ubuntu example: unpack both source trees, then
   git diff --no-index -- function.c.orig function.c.patched | less
   # Or use diffoscope for enriched reports
   ```

7. Sembolleştirme ve çökme eşleme (cheat-sheet)

   ```bash
   # Decode kernel oops backtraces to lines
   ./scripts/decode_stacktrace.sh vmlinux /lib/modules/<ver>/build < dmesg.log
   # Map PC to file:line quickly
   addr2line -e vmlinux-<ver> 0xffffffff81234567
   ```

> [!TIP]
> Clang ile derlenmiş modern dağıtımlarda: KCFI ve ince taneli (fine-grained) CFI thunk'ları çok sayıda küçük stub değişikliği yaratır; güvenlikle ilgili mantığa odaklanmak için gerçek fonksiyon gövde farklarına göre filtreleyin.

> [!NOTE]
> Syzkaller düzenli olarak çekirdek hatalarını bisect eder; reproducer'lar ve düzeltme commit'leri için syzbot raporlarına bakın, derin ters mühendisliğe geçmeden önce diff'iniz aynı bölgeyi izole ettiğini onaylayın.

#### Çekirdek ağ parser'ı tanımlama sezgileri (SMB2'den esinli, geniş uygulanabilir)

##### Alan-ötesi değişmezler (length/offset/next)

- `(offset + length) <= remaining_buffer` ve `<= total_buffer` kontrollerini her zaman genişletilmiş bir tipla (örn. `u64`) aritmetikten önce doğrulayın; taşmada `check_add_overflow()`/`array_size()` yardımcılarıyla reddederek çıkın.
- `next` alanlı zincirli girdilerde şunu iddia edin: `next >= sizeof(entry_header)`, `next <= remaining_buffer` ve işaretçi ilerletimin gerçekten ilerleme kaydettiği. Alt uzunluk taşıyan girdilerde (örn. `name_len`, `value_len`) `header + name_len + value_len <= next` iddia edin.
- Tüm başlık mevcut ve hizalanmadan struct'a cast yapmayın; yeniden cast'leri önceden `buf_len` kontrolüyle sınırlayın (gate).

##### Sabit boyutlu tamponlar vs değişken uzunluklu payload'lar

- Sabit boyutlu dizilere sınırsız kopya/kripto/sıkıştırma yapılmasını yasaklayın (ban). Struct içindeki dizilere yazarken `len <= sizeof(array)` zorunluluğunu isteyin (veya `min_t()` ile kırpıp çıkın).
- Kripto dönüşümleri ekstra adımlı yazmalardır: `len` baytı sabit bir tampona kopyalayan ARC4/AES helper'ları kullanıyorsanız (örn. oturum anahtarları), `len`'i isimlendirilmiş bir maksimum sabitle sınırlayın ve tercihen doğrulanmış `len`'e göre boyutlandırılmış bir tampon tahsis edin.

##### Tip/genişlik tehlikeleri

- Parser matematiğini karşılaştırmalardan önce geniş bir işaretsiz tipe normalleştirin; boyut kontrolleri için `u32/u64` alanlarını `u16`ya kesmeyin. `offset+len` aritmetiği için `size_t/u64` tercih edin, sonra aynı genişlikteki `buf_len`'le karşılaştırın.

##### `next` etrafındaki döngü yapısı

- İşaretlenecek desen: öncesinde `buf_len`'i ve girişin iç alt uzunluklarını yeniden doğrulayan blok olmadan `e = (struct entry *)((char *)e + next);`
- Tükenme durumunda break koşulu olduğundan emin olun, sıfır/negatif ilerleme değerlerini reddedin ki sonsuz döngü veya işaretçi durgunlaşması olmasın.

##### Tahsis-boyutu korelasyonu

- Parser kontrollü `len`, sonraki yazmada sabit SLUB cache'inden (örn. `kmalloc-512`) bir nesneye etki ediyorsa, yazma uzunluğunun gelen uzunlukla değil, hedef nesnenin alanıyla sınırlı olduğundan emin olun.

##### Önceliklendirilecek patch-diff sinyalleri

- `if (len > CONST) return -EINVAL;`, `if (buf_len < sizeof(struct foo)) return -EINVAL;` gibi yeni eklenen guard'lar veya `min_t(size_t, len, sizeof(...))`e dönüşümler.
- Sıcak parse yollarına eklenen `check_add_overflow(offset, len, &sum)` veya `array_size(n, sz)` helper'ları.

##### Statik sorgu seed'leri (Semgrep/CodeQL), codebase'e göre ayarlanacak

- Struct alanlarına sınırsız kopya:
  ```yaml
  rules:
    - id: c-fixed-array-unbounded-copy
      languages: [c, cpp]
      patterns:
        - pattern: memcpy($DST, $SRC, $LEN)
        - pattern-inside: |
            struct $S { ... char $BUF[$N]; ... };
            ...
            $DST = &...->$BUF
        - pattern-not: memcpy($DST, $SRC, MIN($LEN, sizeof(*$DST)))
      message: Unbounded copy into fixed-size struct field
      severity: WARNING
  ```
- Bounds kontrolleri olmadan `next` güdümlü tehlikeli işaretçi aritmetiği:
  ```yaml
  - id: c-parser-next-missing-bounds
    languages: [c, cpp]
    pattern: |
      $E = (struct $T *)((char *)$E + $NEXT);
    message: Parser advances by user-controlled 'next' without prior buf_len/sizeof checks
    severity: WARNING
  ```
- Sabit dizilere kripto/sıkıştırma yazmaları (ağacınızda fonksiyon adlarıyla tohumlayın: örn. `*_crypt`, `*_decrypt`, `decompress_*`).

##### Dinamik doğrulama (ucuz)

- Küçük değişmezleri gramer fuzzing'iyle test edin: `next < header`, `next > remaining`, `name_len + value_len > next` ve `len > MAX_CONST` varyantları gönderin; `-EINVAL`/reddi bekleyin. Gelmezse inceleyin.
- Paket/SMB istek yollarını sürmek için TUN/TAP + KCOV kullanın; taşmaları/sızıntıları erken yüzeye çıkarmak için KASAN/KMSAN açın.

##### Referans (öncül örnek)

- NTLM auth'ta sabit tampon taşması ile bir EA `next` doğrulama sorunu kombine eden 2025 ksmbd uzaktan zincir yazısından damıtılmış dersler — Will's Root: Eternal-Tux: KSMBD 0-Click RCE (`https://www.willsroot.io/2025/09/ksmbd-0-click.html`).

#### Vaka Çalışması: EvilESP Güvenlik Açığı (CVE-2022-34718)

Bu vaka çalışması, Windows TCP/IP RCE güvenlik açığı belirlemek için gerçek dünya patch diffing'i gösterir.

##### Güvenlik Açığı Genel Bakış

- CVE-2022-34718: Eylül 2022'de keşfedilen `tcpip.sys` içindeki kritik RCE
- Kimlik doğrulamasız bir saldırgan, IPsec etkin Windows düğümlerine özel olarak üretilmiş IPv6 paketleri gönderebilmeli
- ESP (Encapsulating Security Payload) paketlerinin IPv6 fragmentasyonundaki işlenmesini etkiler

##### Patch Diffing Süreci

1. **İkili Edinim**
   - `tcpip.sys`'nin ardışık sürümlerini (pre-patch ve post-patch) edinmek için Winbindex kullanıldı
   - Her iki dosya da PDB sembolleriyle Ghidra'da yüklendi

2. **Diff Analizi**
   - İkili dosyaları karşılaştırmak için BinDiff kullanıldı
   - 100%'ün altında benzerliği olan yalnızca iki fonksiyon belirlendi: `IppReceiveEsp` ve `Ipv6pReassembleDatagram`

3. **Kod Analizi**
   - **Ipv6pReassembleDatagram**: `nextheader_offset` değerini başlık tamponu uzunluğuyla karşılaştıran bounds check eklendi
   - **IppReceiveEsp**: ESP paketlerinin Next Header alanı için doğrulama eklendi

4. **Kök Neden Belirleme**
   - 1-bayt sınır aşımı (out-of-bounds) yazma açığı bulundu
   - ESP Next Header alanı şifrelenmiş payload verisinin sonra yer alan bir konumda bulunuyor
   - Kötü niyetli bir paket, `nextheader_offset` değerinin tahsis edilen tampon boyutunu aşmasına neden olabilir

_(Güncelleme: Server 2022 build 20349.2300, Mayıs 2024, bu kod yolunu sıkılaştırdı; orijinal PoC çökmeyi yeniden üretmek için 2-baytlık pad düzenlemesi gerektirir.)_

##### İstismar

- Kurban üzerinde IPsec security association kurulması gerekti
- ESP içine gömülü fragmented IPv6 paketleri oluşturuldu
- Out-of-bounds yazmanın offset'i payload ve padding boyutuyla kontrol edildi
- Yazılan değer Next Header alanı aracılığıyla kontrol edilebiliyor
- Yazmanın 4n-1 hizalanmış (n bir tamsayı) adreslerde yapılabileceği sınırları var
- Başlangıçta DoS elde edildi; ek istismarla RCE olası

##### Dersler

- İkili patch diffing, güvenlik açığının konumunu ve yapısını etkili biçimde belirledi
- Protokol spesifikasyonlarını anlamak (ESP ve IPv6 fragmentasyonu) kritikti
- Basit tampon kontrolleri karmaşık ağ kodunda hâlâ atlanıyor
- Sınırlı primitive'lerle (kısıtlı offsetlerde tek baytlık üzerine yazma) bile tehlikeli olabilirler
- Modern istismar teknikleri için Modern Samples bölümüne bakın
- Azaltım atlama teknikleri için Modern Mitigations belgesine bakın

Ağ protokollerine patch diffing uygularken:

1. Protokol spesifikasyonlarını ayrıntılı olarak anla
2. Veri işlemede eksik bounds check'lerini ara
3. Tampon boyutu hesaplamalarına dikkat
4. Protokol alanı değerlerinin ve konumlarının düzgün doğrulanıp doğrulanmadığını kontrol et
5. Exploit dağıtımı için atlatma tekniklerini düşünün — örn. EDR
6. Spesifikasyonlar: ESP (RFC 4303) ve IPv6 (RFC 8200); başlık yerleşimi ve sınırlar hakkında akıl yürütürken esas referanslar bunlar

#### Yarı Otomatik Patch Diffing

- Değişen ikili dosyayı indirmek için [WinbIndex](https://winbindex.m417z.com/) kullanın, sonra diff'i görmek için [BinDiff](https://www.zynamics.com/bindiff.html) veya [Ghidriff](https://github.com/clearbluejar/ghidriff) kullanın
- BinDiff yerine [Diaphora](https://github.com/joxeankoret/diaphora) da kullanabilirsiniz

#### Manuel Patch Diffing

- Microsoft yamaları her ayın ikinci Salı günü yayımlar
- Windows için [güncelleme kataloğuna](https://www.catalog.update.microsoft.com/Search.aspx) gidip ürün sürümüyle arama yapabilirsiniz (örn. `2022-10 x64 "Windows 10" 22H2`)
- Daha küçük güncellemeleri aramaya çalışın

```shell
mkdir 2022-09
mv *.msu 2022-09
cd 2022-09
mkdir extract
mkdir patch
expand -F:* .\*.msu .\extract
expand -F:* .\extract\<largest>.cab .\patch
expand -F:* .\patch\<largest>.cab .\patch
expand -F:* .\patch\Cab_* .\patch\
```

Bunun yerine [Patch Extract](https://gist.github.com/abzcoding/f6191c3aa9ca6d019f360b429d6b510f) aracını kullanabilirsiniz

```shell
gci -Recurse c:\windows\WinSxS\ -Filter ntdll.dll
# copy the biggest file somewhere
.\delta_patch.py -i .\NTDLL\ntdll.dll -o ntdll.2020-10.dll .\NTDLL\r\ntdll.dll .\2020-10\x64\ntdll_<stuff>\f\ntdll.dll
.\delta_patch.py -i .\NTDLL\ntdll.dll -o ntdll.2020-11.dll .\NTDLL\r\ntdll.dll .\2020-11\x64\ntdll_<stuff>\f\ntdll.dll
```

Yamalanmamış sürümü IDA'da birincil (primary), ikincisini (secondary) sonra açın; ardından aralarındaki farkları bulmak için BinDiff eklentisini kullanın.
Eşleşen ve fark gösteren bir fonksiyona sağ tıklayıp BinDiff'teki görsel farkı inceleyin.
İşlevin tamamını görmek isterseniz proximity browsing'i işaretini kaldırabilirsiniz.
Önce kırmızı bloklara, sonra sarı bloklara bakın.

Patch clean script ile yalnızca gerçekten değişen dosyaları görebilirsiniz

### Statik Analiz Araçları

#### Güvenlik Araştırması için IDA Pro ve Rust Araçları

- [rhabdomancer](https://github.com/0xdea/rhabdomancer): ikili dosyalarda olası güvensiz API fonksiyon çağrılarını konumlandıran IDA Pro headless eklentisi
  - Denetçilere, güvenilmeyen girdiden erişim sağlayan yollari bulmak için aday noktalardan geriye doğru iz sürme konusunda yardımcı olur
  - Güvenlik açığı içeren fonksiyon çağrılarını ve detaylarını içeren JSON/SARIF raporları üretir
  - IDA Pro 9 idalib ve Binarly'nin idalib Rust bağlayıcılarıyla Rust dilinde yazılmıştır

- [haruspex](https://github.com/0xdea/haruspex): IDA Pro decompiler'ının ürettiği pseudo-code'u çıkaran headless IDA Pro eklentisi
  - Pseudo-code'u IDE'ler veya Semgrep/weggli gibi statik analiz araçları için uygun biçimde dışa aktarır
  - Her fonksiyon için kendi pseudo-code'uyla ayrı dosyalar oluşturur
  - Üçüncü parti crate'ler tarafından bir kütüphane olarak kullanılabilir

- [augur](https://github.com/0xdea/augur): ikili dosyalardan dizeleri (string) ve ilgili pseudo-code'u çıkaran headless IDA Pro eklentisi
  - Dizelere başvuran fonksiyonların pseudo-code'unu düzenli bir dizin ağacında saklar
  - Dizelerin uygulama içinde nasıl kullanıldığını izlemeye yardımcı olur
  - Diğer ters mühendislik araçlarını tamamlar

#### Modern Statik Analiz Araçları

- **Semgrep Pro** – özel kural paylaşımı, LLM destekli kural yazımı ile bulut-kolaylaştırılmış SAST
- **CodeQL** – GitHub'ın semantik kod analiz aracı, varyant analizinde üstün
- **Weggli** – C/C++ için hızlı semantik arama (kod desenlerinde grep'ten iyi)
- **Joern** – güvenlik açığı keşfi için kod property graph analizi
- **Ghidra 11.2+** – gömülü ML destekli fonksiyon imza tanıma
- **Binary Ninja 4.0** – bulut işbirliği, iyileştirilmiş HLIL dekompilasyonu
- **Cutter** – gömülü decompiler entegrasyonlu Rizin GUI

#### Terk Edilmiş Araçlar (Kaçının)

- **Intel Pin** → DynamoRIO veya Frida kullanın (Pin yalnızca bakım modunda)
- **WinAFL** → Use AFL++ 4.x (entegre Windows desteği)
- **Eski BinDiff** → BinDiff 8 veya Ghidriff kullanın

Bu araçlar hakkında daha fazla bilgi için: [Streamlining vulnerability research with IDA Pro and Rust](https://security.humanativaspa.it/streamlining-vulnerability-research-with-ida-pro-and-rust/)

## Dinamik Analiz Yöntemleri

Dinamik analiz, güvenlik açıklarını gerçek zamanlı işlem sırasında tespit etmek için kodu yürütme esnasında inceler.

### Hibrit Ters Mühendislik (dinamik)

Ters mühendislik; bir uygulamanın davranışını anlamak için çalışırken onu analiz etmeyi içerir.

#### Ağ Protokolü Analizi Örneği

- Bir programın kullandığı portları belirle
- WinDbg ile debug et
- `bp wsock32!recv` üzerinde breakpoint koy
- O porta veri gönderen bir python script'i yaz
- Breakpoint'iniz vurduğunda, `pt` ile devam edin, `rax`'ta sonucu ve `dd rsp L5` ile giriş tamponunu kontrol edin
- İkili dosyanın diskteki yerini öğrenmek için `lm m <exe_name>`
- O executable'ı IDA ile açın ve modülü rebase edin
- İncelemeniz gereken yeri bulmak için WinDbg'nin `k` komutunun yazdırdığı bilgiyi kullanın
- Giriş tamponunuza donanım (hardware) breakpoint koyun; yalnızca ona dokunan fonksiyonları inceleyin
- Breakpoint'iniz tetiklendiğinde callstack'i dump edin
- Doğru paket yapısını (structure) tanımlamaya çalışın
- Sonra onu çökertmek için düzgün biçimde hatalı (malformed) paketler göndermeyi deneyin

#### Hipervizör Debugging ve Analiz

- Windows Hipervizörünü (Hyper-V) hata ayıklamak özel kurulum ve bilgi gerektirir
- Kurulum gereksinimleri:
  - Host: WinDbg'li Windows 10/11
  - Guest: Sanallaştırmaya dayalı güvenlik (VBS) etkin Windows VM'i
  - `bcdedit /hypervisorsettings` komutlarıyla debugging'i yapılandırın

- Hipervizör bileşenlerini analiz et:
  - `hvix64.exe`i hedefle (Intel işlemci hipervizör çekirdeği)
  - Görüş için `winload.efi` ve eski `hvloader.dll` sürümleriyle bindiff kullanın
  - Hypervisor Top Level Functional Specification (TLFS) belgelerinden yararlanın

- Secure Kernel (SK) Calls'ı inceleme:
  - VTL çağrıları (VTL0'dan VTL1'e geçişler) izle
  - `nt!VslpEnterIumSecureMode` üzerinde conditional breakpoint kullanın
  - Secure service call numaralarını (SSCN) inceleyin
  - Guest sanal adreslerini çevirmek için hvext gibi araçları kullanın

- Bellek erişim teknikleri:
  - Guest Sanal Adresini (GVA) Guest Fiziksel Adresine (GPA) çevir
  - Gerektiğinde GPA'yı Host Fiziksel Adresine (HPA) çevir
  - Second Level Address Translation mekanizmalarını anla

- Azaltım teknikleri için Mitigation veya Modern Mitigations belgesine bakın

### İkili Enstrümantasyon (Binary Instrumentation)

İkili enstrümantasyon, gelişmiş dinamik analiz yöntemlerinin önşartıdır.

- [Intel Pin](https://www.intel.com/content/www/us/en/developer/articles/tool/pin-a-dynamic-binary-instrumentation-tool.html): dinamik ikili enstrümantasyon framework'idir
  - Bir programı çalıştırıp çalışma anında kodu içine enjekte eden izleme modülleri yazmanızı sağlar
  - Programdaki herhangi bir fonksiyonu kolayca hook edebilir, çalışma zamanı verisi toplayabilir
  - Ghidra/IDA ile birleştirilebilir
    > [!NOTE]
    > Intel Pin artık yalnızca-bakım modunda — yeni ISA uzantıları eklenmeyecek. Geleceğe dönük projeler için **DynamoRIO** veya **Frida-Stalker** tercih edin.
- [DynamoRIO](https://github.com/DynamoRIO/dynamorio): `Intel Pin`'e göre daha güçlü ve hızlı alternatif, ama kurulması zordur
- `Frida`: Daha yavaş, mobil uygulamalar için daha iyi

### Dinamik Taint Analizi

- Verinin program boyunca kirletilmiş (tainted) olarak aktığını ve durumunu nasıl etkilediğini belirleme tekniği
- Belleğin belirli byte'larını işaretliyoruz ve program yürütmesi boyunca nasıl aktığını takip ediyoruz
- Genellikle Intel Pin gibi dinamik ikili enstrümantasyon araçlarının üstüne uygulanır
- Adımlar:
  - Taint kaynakları tanımla: izlemek istediğiniz veriler
  - Taint sink'leri tanımla: taint kaynaklarındaki veriden etkilendiğini kontrol etmek istediğiniz program konumları
  - Girdi yayılımını izle: taint verisi işleyen tüm talimatlara enstrümantasyon verilmesi gerekir

### Sembolik Yürütme (Symbolic Execution)

- Programı çözülebilir bir matematiksel denkleme çevir
- Talimatlar, her yol için sağlanan koşulları tanımlayan ikili bir formülü korumak için simüle edilir
- Tarama tipleri:
  - `Static`: [S2E](https://github.com/S2E/s2e) — kaynak kod tabanlı, mimari ile sınırlı değildir, çekirdek/kütüphaneler hakkında akıl yürütmek çok zordur
  - `Dynamic`: somut (concrete) durum ile sembolik durumu kombine eder, daha iyi ölçeklenir
- Motor tipleri:
  - `Full System`: hipervizörlerle entegre olup tüm VM'i işletir; çok güçlü ama kullanması zordur
  - `Binary`: [Triton](https://github.com/JonathanSalwan/Triton) Pin/Taint Analysis tabanlı ve [Angr](https://github.com/angr/angr) `VEX-IR` tabanlı
  - `Source Code`: [Klee](https://github.com/klee/klee) LLVM tabanlı
- Fuzzer'ları sembolik yürütmeyle destekleyebilirsiniz; [driller](https://github.com/shellphish/driller) buna bir örnektir

#### Sembolik Yürütmenin Zorlukları

- Bellek
  - Karmaşık veri yapılarının sembolikleştirilmesi zordur
- Ortam
  - Kütüphane ve sistem çağrıları nasıl işlenir
  - Devasa kütüphane fonksiyonlarının sembolik yürütülmesi performansı etkiler
- Durum/Yol Patlaması (State/Path Explosion)
  - En büyük sorun; döngüler ve iç içe koşullar yürütme durumunu üstel olarak büyütür
  - Hangi yolların izleneceğini seçmek için sıkça sezgisel (heuristic) stratejiler kullanılır
- Kısıt Çözmesi (Constraint Solving)
  - Formül yeterince büyüdüğünde çözülmesi zorlaşır ve performansı etkiler

### eBPF Tabanlı Dinamik Tracing

- **bpftrace** / **BCC**: heap, syscall veya zamanlayıcı olaylarını minimal maliyetle toplamak için uprobes/kprobes ekler
- Çekirdek veya konteyner iş yüklerinde fuzz-öncesi triyaj ve canlı kapsam ölçümü için idealdir

### Kapsam Keşfi (hızlı)

```bash
# Collect light coverage then visualize
drrun -t drcov -- ./target @@
python3 drcov2lcov.py ./drcov.*.log > coverage.info
genhtml coverage.info -o cov_html
```

- Saldırgan girdisinden erişilebilen soğuk yolları belirlemek için Lighthouse (IDA) veya lcov HTML yükleyin
- Sonuçları fuzz hedeflerini seçmek ve minimal, representative bir seed corpus oluşturmak için kullanın

## Fuzzing

Fuzzing, uygulamaya hatalı biçimli girdiler verip çökmeleri veya istenmeyen davranışları izlediğiniz bir tekniktir. Ayrıntılı teknikler için ilgili Fuzzing belgesine bakın.

### Fuzzing Genel Bakış

#### Fuzzing nedir?

- Hedef yazılım kontrolü bizde olan (controllable) girdiyi parse eder
- Biz girdi oluşturur ve/veya mutasyon uygular, programa besler
- Çökmeler buluruz

#### Bir Fuzzer Ne Yapar

- Genel amaçlı ama platform/mimari bağımlı
- Girdi Üretimi/Mutasyon/Kaydetmeyi yönetir (Corpus denir)
- Hedef'i enstrümante eder (çalıştırma, sıfırlama, geri bildirim alma)
- Çökmeleri raporlar

#### Bir Harness Ne Yapar

- Hedefe özeldir
- Girdiyi hedefe beslemeyi yönetir

#### Fuzzer ve Harness İlişkisi

- Üst düzey callable fonksiyonları bulun
- O fonksiyonu çağırmak ve ona girdi beslemek için Harness kullanın
- Fuzzer girdiyi üretip Harness'e gönderir; kapsam toplar ve çökmeleri tespit eder

### Çökme Tespit Teknikleri

- Paged Heap (heap taşmalı, UAF)
  - Tahsisler arasında guard page'ler
- Address Sanitizer (taşmalar ve daha fazlası)
  - Shadow memory (stack nesnelerinin arasına red zone koyarak)
- Memory Sanitizer (başlatılmamış değişken okuma)
  - Memory Leak, ASLR'ı Kırmak İçin Kullanılır
- Manuel analizden önce çökmeleri token-bazlı Capstone-hash veya `gdb-script dedup.py` ile kümelere ayırın.

### Fuzzing Araçları

#### Modern Fuzzing Çerçeveleri

- **AFL++ 4.21+** – Windows desteği, CMPLOG, QEMU-modu olan birleşik çapraz platform fuzzer
- **LibAFL 0.13+** – Rust-native, yüksek özelleştirilebilir, in-process ve fork-server modları destekler
- **Honggfuzz** – Windows persistent-mode desteği, donanım-bazlı geri bildirim
- **Nyx** – KVM ivmesiyle tam VM snapshot fuzzing
- **ICICLE** – Hızlı Windows çekirdek fuzzing protokolü
- **Syzkaller** – LLM-güdümlü seed seçimli çekirdek fuzzer (2025)

#### Enstrümantasyon ve Kapsam

- **DynamoRIO** – AFL++ tarafından kullanılır, Intel Pin'den daha hızlı (Not: Intel Pin artık sustain-only)
- **Frida Stalker** – Çapraz platform dinamik enstrümantasyon
- **Intel PT** – Donanım-acelerasyonlu kapsam toplama
- **Emerald** – Kapsam görselleştirmesi için `drcov` verisi üretir

#### Özel Fuzzer'lar

- **ChatAFL / LLM-driller** – LLM-güdümlü corpus genişletme (karmaşık hedeflerde +%30 kapsam)
- **Reads-From Fuzzer (RFF)** – race/TOCTOU hataları için eşzamanlılık fuzzer'ı
- **LibFuzzer** – Kaynak kodu mevcut hedefler için in-process, kapsam-güdümlü fuzzer
- **Radamsa** → **LibAFL mutator'ları ile değiştirildi** (daha kapsam-farkında)

#### Sembolik Yürütme Motorları

- **Triton** – Dinamik ikili analiz framework'ü
- **Angr** – Sembolik yürütme içeren ikili analiz platformu
- **Manticore** – Dinamik sembolik yürütme aracı
- **S2E** – Seçici sembolik yürütme platformu

### Sürekli Entegrasyon (CI) Fuzzing

- **ClusterFuzzLite** – AFL++, libFuzzer veya honggfuzz'a corpus besleyip sorunları otomatik açan GitHub Actions/CI çalıştırıcısı.

### Snapshot Fuzzing

#### VMM Snapshot Fuzzing

- **QEMU Snapshots:** Durumlu (stateful) hedefler için hızlı restore
- **KVM Acceleration:** Verimli sıfırlamalar için kirli sayfa (dirty page) takibi
- **Persistent Mode:** Tam VM restore olmadan yalnızca bellekte sıfırlama

### Fuzzing Tipleri

#### Dumb Fuzzing

- Hedefe sadece rastgele veri gönderme

#### Smart Fuzzing

- _Mutation Based_: Test vakaları, geçerli bilinen iyi örnekleri mutasyona tabi tutarak elde edilir (örn. [Radamsa](https://gitlab.com/akihe/radamsa))
- _Generation(Grammar) Based_: Test vakaları, modeller, şablonlar, RFC'ler veya dokümantasyona dayanarak dosya/protokol spesifikasyonları modellemesiyle üretilir (örn. [Peach Fuzzer](https://peachtech.gitlab.io/peach-fuzzer-community/))
- _Model Based_: Hedef protokol/dosya formatı modelleyerek test vakaları üretme (hedefin geçersiz veri dizilimlerini kabul etme ve işleme yeteneğini test etmek istediğinizde)
- _Differential Fuzzing_: Aynı girdiyle farklı uygulamaların çıktılarını karşılaştırma

#### Evolutionary Fuzzing

- Test vakaları ve girdiler, programın yanıtına dayanarak üretilir
- `AFL` bir örnektir
- Ya da Google ClusterFuzz

#### Eşzamanlılık Fuzzing (Concurrency)

- Geleneksel kapsam-güdümlü fuzzer'ların gözden kaçırdığı yarış (data-race), atomiklik ve TOCTOU güvenlik açıklarını açığa çıkarmak için thread çizelgelemesini sistematik olarak permüte eder

#### LLM-Güdümlü Fuzzing

- **ChatAFL** – protokol-bilinçli mutasyon önerileri için LLM entegre eder; ağ daemon'larında durum kapsamını ~%40 artırır.
- **SyzAgent / SyzLLM (2025-02)** – Syzkaller corpus'uyla ince ayar yapılmış bir LLM'in önerdiği çekirdek `syz` programlarını çizelgeler.
- **NumSeed** – Yalnızca-ikili hedefler için seed üretiminde girdilerin doğal dil açıklamalarından yararlanır.

### Kombine Yöntem

En etkili yaklaşım genellikle birden çok tekniği kombine eder:

- Önce ters mühendislikle ilginç bölümleri belirleyin
- O bölümleri çökmeler bulmak için fuzz edin
- Çökmeleri exploitable güvenlik açığı bulmak için inceleyin
- Shellcode geliştirme için Shellcode belgesine bakın

## Yapay Zekâ/ML Destekli Güvenlik Açığı Keşfi

Modern güvenlik araştırması giderek keşfi ve analizi hızlandırmak için makine öğrenmesinden ve büyük dil modellerinden faydalanıyor.

### LLM Destekli Triyaj ve Analiz

- **Otomatik Çökme Analizi:**
  - Çökme dump'larını ve stack trace'leri yorumlamak için GPT-4/Claude
  - Fuzzer çıktısından otomatik kök neden hipotezi üretimi
  - Büyük kod tabanlarında güvenlik açığı desenleri için doğal dil sorguları
- **Dekompilasyon İyileştirmesi:**
  - Ghidra'nın ML destekli fonksiyon imza tanıması (11.2+)
  - Binary Ninja'nın daha temiz pseudo-code için HLIL AI iyileştirmeleri
  - Bağlama dayalı otomatik değişken ve fonksiyon yeniden adlandırma

### AI Güçlü Güvenlik Açığı Tarayıcıları

- **ZeroScan:** İkili dosyalardaki güvenlik açığı desenlerini tanımak için CVE veri kümeleriyle eğitilmiş derin öğrenme modeli
- **BigCode/StarCoder Modelleri:** Desen tanıma için güvenlikle ilgili kodla fine-tune edilmiş
- **CodeQL with ML:** GitHub'ın makine öğrenmesi sınıflandırıcılarıyla güçlendirilmiş semantik analizi

### LLM Destekli Fuzzing

- **ChatAFL:** Protokol belgelerine dayanarak girdi gramatikler (input grammars) ve seed corpus üretmek için LLM kullanır
- **HyLLFuzz:** GPT/Llama-3, ~1.3× edge kapsam artışı sağlayan dal-hedefli mutasyonlar üretir
- **Dilbilgisi Çıkarımı (Grammar Inference):** Örnek dosyalardan transformer modelleriyle girdi yapısını otomatik çıkart

### Pratik Entegrasyon

```python
# Example: Using local LLM for crash triage (OPSEC-safe)
from transformers import AutoTokenizer, AutoModelForCausalLM

def analyze_crash_local(crash_log, binary_info):
    model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3-8b")
    tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3-8b")

    prompt = f"""Analyze this crash and suggest root cause:

Binary: {binary_info}
Crash Log:
{crash_log}

Provide: 1) Root cause hypothesis 2) Exploitability assessment 3) Suggested exploit primitive"""

    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=1000)
    return tokenizer.decode(outputs[0])
```

### Sınırlamalar ve Dikkat Edilecekler

- **Yanlış Pozitifler:** AI modelleri güvenlik açığı halüsinasyonu üretebilir; manuel doğrulama şart
- **Eğitim Verisi Önyargısı:** Kamuya açık CVE'lerle eğitilen modeller yeni güvenlik açığı sınıflarını kaçırabilir
- **OPSEC:** Telifli kodu bulut LLM API'larına göndermeyin; yerel modelleri kullanın (Llama, Mistral)
- **Context Windows:** Çoğu model 4K-32K token limitine sahip; büyük ikili dosyaları/logları uygun biçimde parçalara (chunk) ayırın

## Hızlı Referans: Araç Seçim Rehberi

### Hedef tipine göre

| Hedef               | Birincil Araçlar     | İkincil Araçlar     |
| -------------------- | ----------------- | ------------------- |
| **Linux Çekirdeği**     | Syzkaller, AFL++  | KASAN, KCOV, ftrace |
| **Windows Çekirdeği**   | ICICLE, WinAFL    | Verifier, KFUZZ     |
| **Tarayıcılar**         | LibFuzzer, Domato | ClusterFuzz, Dharma |
| **Ağ Servisleri** | AFL++, Boofuzz    | Peach, Sulley       |
| **Mobil Uygulamalar**      | QARK, Frida       | MobSF, Objection    |
| **Web Uygulamaları**         | Burp Suite, FFUF  | Nuclei, Semgrep     |
| **Firmware**         | Binwalk, EMBA     | FACT, Firmwalker    |
| **Konteynerler**       | Trivy, Falco      | Grype, Syft         |

### Tekniğe göre

| Teknik               | Tavsiye Edilen Araçlar    | Notlar                          |
| ----------------------- | -------------------- | ------------------------------ |
| **Kapsam Fuzzing**    | AFL++ 4.21+          | Çapraz platform, CMPLOG desteği |
| **Snapshot Fuzzing**    | Nyx, QEMU+AFL++      | Durumlu hedef desteği        |
| **Eşzamanlılık Fuzzing** | RFF, ThreadSanitizer | Yarış koşulu tespiti       |
| **Sembolik Yürütme**  | Angr, Triton         | Yol keşfi               |
| **Taint Analiz**      | DynamoRIO, Triton    | Veri akışı izleme             |
| **İkili Diffing**      | BinDiff 8, Ghidriff  | Patch analizi                 |
| **Statik Analiz**     | CodeQL, Semgrep      | Desen eşleme               |
| **Dinamik Analiz**    | Frida, DynamoRIO     | Çalışma zamanı enstrümantasyonu        |

### Araç Göç Yolu

| Eski Araç  | Yeni Alternatif    | Göç Notları            |
| --------- | ------------------ | -------------------------- |
| Intel Pin | DynamoRIO          | Pin yalnızca bakım modunda        |
| WinAFL    | AFL++ 4.x          | Entegre Windows desteği |
| Radamsa   | LibAFL mutator'lar    | Daha iyi kapsam farkındalığı  |
| BinDiff 7 | BinDiff 8/Ghidriff | İyileştirilmiş algoritmalar        |
| IDA 7.x   | IDA 8.x/Ghidra 11  | Daha iyi dekompilasyon       |

