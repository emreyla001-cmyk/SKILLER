---
name: offensive-mitigations
description: "Güvenlik korumaları (mitigations) ve atlatma referans kataloğu: ASLR, DEP/NX, RELRO, stack canaries, CFI, korumalı alanlar (sandboxing), seccomp. Hem etkin korumaların tespit edilmesini hem de bilinen atlatma tekniklerini kapsar. Hedef sistemin sıkılaştırma seviyesini değerlendirirken veya exploit geliştirme süreçlerinde koruma atlatma planı yaparken kullanılır."
---

# Modern Çekirdek İstismar Korumaları (Modern Kernel Exploit Mitigations)

## Tetikleyici İfadeler
Bu beceriyi konuşma şunlardan herhangi birini içerdiğinde kullanın:
`mitigations, ASLR bypass, DEP bypass, NX bypass, RELRO, stack canary bypass, CFI bypass, sandbox bypass, seccomp bypass, mitigation detection, checksec, güvenlik korumaları, koruma atlatma`

## Claude İçin Yönergeler

Bu beceri etkinleştirildiğinde:
1. Aşağıdaki tam metodolojiyi operasyonel kontrol listeniz olarak yükleyin ve uygulayın
2. Kullanıcı aksini belirtmedikçe adımları sırasıyla takip edin
3. Her teknik için geçerli hedef ve bağlama uygulanabilirliğini değerlendirin
4. Hangi kontrol listesi maddelerinin tamamlandığını takip edin
5. Bulgulara dayanarak sonraki adımları önerin

---

## Tam Metodoloji

# Modern Çekirdek İstismar Korumaları (Modern Kernel Exploit Mitigations)

## Bellek Güvenliği ve İzolasyon (Memory-safety & Isolation)

### Çekirdek Adres Alanı Düzenini Rastgeleleştirme (KASLR)

- Çekirdeğin ve bileşenlerinin yüklendiği bellek adreslerini rastgeleleştirir.
- Saldırganların çekirdek kod ve veri konumlarını önceden tahmin etmesini zorlaştırır.

#### Atlatma Teknikleri (Bypass Techniques)

- **Bilgi Sızıntıları (Information Leaks):** Çekirdek işaretçilerini sızdırmak ve temel adresi hesaplamak için zafiyetleri (örneğin başlatılmamış bellek, yan kanallar) suistimal etme.
- **Yan Kanal Saldırıları (Side-Channel Attacks):** Bellek düzenini çıkarımlamak için zamanlama, önbellek veya diğer mikro-mimari yan kanalları kullanma.
  - **Prefetch Önbellek Zamanlaması (Prefetch Cache Timing):** KASLR aralığı boyunca (`0xfffff80000000000` ile `0xfffff80800000000` arası, `0x100000` hizalamasıyla yaklaşık `0x8000` yineleme) erişim hızını ölçer. En hızlı erişim önbelleğe alınmış adresi göstererek gerçek çekirdek tabanını açığa çıkarır. Zamanlama için `rdtscp`, bellek bariyerleri için `mfence` ve önbellek manipülasyonu için `prefetchnta`/`prefetcht2` kullanır.
- **Rastgeleleştirilmemiş Bölgeleri Hedefleme:** Tamamen rastgeleleştirilmemiş veri veya kod bölümlerini suistimal etme.
- **Kaba Kuvvet (Brute-Force):** Sınırlı entropiye sahip ortamlarda uygulanabilir (örneğin bazı 32-bit sistemler veya belirli yapılandırmalar).
- **Intel LAM:** Doğrusal Adres Maskeleme (Linear Address Masking) desteği yeni çekirdeklerde/CPU'larda mevcuttur ancak varsayılan olarak devre dışı olabilir. Hedefinizde çekirdek yapılandırması, önyükleme parametreleri ve CPU bayrakları ile doğrulayın.

### Çekirdek Sayfa Tablosu İzolasyonu (KPTI)

- Linux:
  - Kullanıcı alanı (user-space) ve çekirdek alanı (kernel-space) sayfa tablolarını birbirinden ayırır.
  - Kullanıcı alanının çekirdek belleğine erişmesini engelleyerek Meltdown zafiyetini hafifletir.

#### Atlatma Teknikleri

- **Yan Kanal Saldırıları:** İzolasyon sınırından bilgi sızdıran mikro-mimari yan kanalları (örneğin TLB zamanlaması, önbellek saldırıları) suistimal etme.
- **Donanım Zafiyetleri:** Sayfa tablosu ayrımını aşabilen işlemci açıklarını (örneğin L1TF, MDS) suistimal etme.
- **Uygulama Kusurları:** KPTI uygulamasının kendi içindeki yazılım hataları.

#### Uygulayıcı Notları

- Linux: Durumu `/sys/devices/system/cpu/vulnerabilities/*` ve `dmesg | grep -i kpti` komutlarıyla kontrol edin.
- Windows: Meltdown/KVA gölgelemesini Microsoft'un `Get-SpeculationControlSettings` PowerShell betiği ile doğrulayın.

### Süpervizör Modu Erişim Önleme (SMAP)

- Linux:
  - Çekirdeğin yanlışlıkla kullanıcı alanı belleğine erişmesini engelleyen donanım özelliğidir.
  - Uygunsuz bellek erişimlerini suistimal eden saldırılara karşı korur.

#### Atlatma Teknikleri

- **ROP/JOP Gadget'ları:** Kullanıcı belleğine erişmeden önce SMAP'i geçici olarak devre dışı bırakan (örneğin `stac` talimatı aracılığıyla) çekirdek içi kod dizilerini (gadget'lar) bulma.
- **Yalnızca Veri Saldırıları (Data-Only Attacks):** Çekirdekten kullanıcı alanı verilerine uygunsuz erişim sağlamadan hedefe ulaşan saldırılar.
- **Çekirdek Bilgi Sızıntıları:** Uygun gadget'ları bulmak için KASLR atlatmalarıyla birleştirme.

#### Uygulayıcı Notları

- Linux: `grep smap /proc/cpuinfo` ve `cat /proc/cpuinfo | grep 'smep\|smap'` ile doğrulayın.
- Desteklenen sistemlerde CR4 yazmacını çalışma zamanında `rdmsr`/`wrmsr` araçlarıyla veya `lscpu -e` ile kontrol edin.

### Süpervizör Modu Yürütme Koruması (SMEP)

- Linux/Windows:
  - Süpervizör modundayken kullanıcı alanı kodunun yürütülmesini engelleyen donanım özelliğidir.
  - CR4 kontrol yazmacının 20. bitinde bulunur.
  - Kullanıcı kipi belleğinde kabuk kodu (shellcode) çalıştırmaya dayanan belirli ayrıcalık yükseltme saldırılarını engeller.

#### Atlatma Teknikleri

- **ROP/JOP Zincirleri:** Tamamen mevcut çekirdek kodlarından kod yeniden kullanım zincirleri oluşturarak kullanıcı alanı kodunun yürütülmesinden kaçınma.
- **Yalnızca Veri Saldırıları:** Shellcode çalıştırmaya ihtiyaç duymadan güvenlik açıklarını istismar etme (örneğin çekirdek veri yapılarını geçersiz kılma).
- **SMEP'i Devre Dışı Bırakma:** SMEP'i devre dışı bırakmak için CR4 kontrol yazmacını değiştiren gadget'lar veya teknikler bulma.
- **Tip Karışıklığı İstismarları:** Kontrol akışını ele geçirmek ve SMEP atlatması için ROP zincirleri oluşturmak üzere tip karışıklığı zafiyetlerini kullanma.
- **Sayfa Tablosu Manipülasyonu (PTE):** Kullanıcı sayfalarını süpervizör sayfalarına dönüştürmek için sayfa tablosu girişlerini (PTE) değiştirerek kullanıcı alanı kodunu çekirdek bağlamında yürütülebilir kılma.
- **Rastgele Konuma Yazma (Write-What-Where) İlkelleri:** CR4 yazmacını veya sayfa tablosu yapılarını değiştirmek için keyfi yazma zafiyetlerini kullanma.

#### Uygulayıcı Notları

- Linux: `grep smep /proc/cpuinfo`; etkin durumu `dmesg | grep -i smep` ile doğrulayın.
- Windows: Modern sistemlerde Bellek Bütünlüğü / HVCI etkinleştirildiğinde SMEP zorunlu kılınır.

### Çekirdek Veri Koruması (Kernel Data Protection - KDP)

- Windows:
  - Belirli çekirdek bellek bölgelerini salt okunur olarak işaretler.
  - Kritik çekirdek veri yapılarının yetkisiz şekilde değiştirilmesini engeller.

#### Uygulayıcı Notları

- KDP/HVCI/VBS durumunu `Get-CimInstance -ClassName Win32_DeviceGuard` ve `Sistem Bilgisi → Device Guard özellikleri` üzerinden kontrol edin.

### Bellek Bütünlüğü / Çekirdek Yalıtımı (Memory Integrity / Core Isolation)

- Windows:
  - Kötü amaçlı kod değişikliklerini önlemek için sanallaştırma ve HVCI kullanır.
  - Çekirdek modunda kod enjeksiyonuna veya kod yürütülmesine karşı korur.

#### Uygulayıcı Notları

- Etkinleştirme/doğrulama: Windows Güvenliği → Cihaz Güvenliği → Çekirdek yalıtımı ayrıntıları.
- PowerShell: `Get-ItemProperty -Path HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity | Select-Object Enabled`.

### Salt Okunur Veri Bölümleri (RODATA)

- Linux:
  - Belirli çekirdek bellek bölgelerini salt okunur olarak işaretler.
  - Kritik veri yapılarının ve kodların değiştirilmesini engeller.

### Güçlendirilmiş Kullanıcı Kopyalama (Hardened Usercopy)

- Linux:
  - Kullanıcı alanı ile çekirdek alanı arasındaki bellek kopyalama işlemlerine sınır denetimleri ekler.
  - Kopyalama işlemleri sırasında arabellek taşmalarını ve bellek bozulmalarını engeller.

### Bellek Etiketleme Eklentisi (Memory Tagging Extension - MTE)

- Linux (ARM):
  - Bellek bozulma hatalarını tespit etmek için donanım destekli bellek güvenliği özelliğidir.
  - Serbest bırakıldıktan sonra kullanım (UAF) ve arabellek taşmalarını donanım düzeyinde hafifletir.
  - **Android 16 (Mart 2025)** ile birlikte uygulamalar için hem eşzamansız (async) hem de eşzamanlı (sync) algılama modlarıyla bir üretim güvenlik özelliği olarak benimsenmiştir.

#### MTE Çalışma Prensibi

- **4-bitlik Etiketler:** Her 16 baytlık bellek ayırması rastgele 4-bitlik bir etiket alır (0-15 arası değerler).
- **İşaretçi Etiketleme:** İşaretçilerin üst bitleri ayırma etiketini saklar.
- **Etiket Denetimi:** Donanım, her bellek başvurusunda işaretçi etiketinin bellek etiketiyle eşleştiğini doğrular.
- **Uyuşmazlıkta Hata:** Geçersiz erişim senkron modda `SIGSEGV` tetikler veya asenkron modda günlüğe kaydeder.

#### Atlatma Teknikleri

- **Etiket Çakışması (Olasılıksal):** Yalnızca 4-bitlik etiketlerle (16 olası değer) çakışma olasılığı yüksektir.
  - Daha büyük ayırma havuzlarıyla entropiyi artırma; Android 16 etiket döndürme sezgiselleri kullanır.
- **Etiketlenmemiş Bellek Bölgeleri:** Tüm bellek alanları MTE korumalı değildir.
  - Yığında MTE'yi `prctl(PR_MTE_TCF_SYNC, PR_TAGGED_ADDR_ENABLE)` ile etkinleştirin.
- **Eşzamansız (Async) Mod İstismarı:** Android'in async modu performans için hata raporlamasını geciktirir.
  - Güvenlik açısından kritik uygulamalar için senkron modu (`MTE_mode=sync`) kullanın.
- **Etiket Hesaplamasında Tamsayı Taşması:** MTE etiketleri ayırma boyutundan türetilir; taşma etiketleri bozabilir.
- **Çekirdek Alanı Atlatması:** MTE varsayılan olarak yalnızca kullanıcı alanını korur.
  - Çekirdek ayırmaları (`kmalloc`, `vmalloc`) MTE kullanmaz (Android 16, Linux 6.8).
  - Çekirdek istismar ilkelleri (KASLR sızıntısı, rastgele yazma) etkilenmez.
  - Sistem çağrısı arabellek işlemesi etiketleri doğrulamayabilir.
- **JIT Kod Yürütme:** JIT ile derlenen kodlar MTE denetimlerini atlatabilir.

```asm
; Etiketlenmemiş işaretçi oluşturmak için montaj gadget'ı
mov x0, xzr          ; Etiket bitlerini sıfırla
orr x0, x0, #0x1000  ; Adresi etiketsiz olarak ayarla
ldr x1, [x0]         ; Etiketsiz işaretçiden yükle (MTE denetimi yok)
```

#### İstismar İş Akışı:

1. Etiketli bir işaretçiyi sızdırın.
2. Etiket bitlerini temizleyin (üst 8 biti maskeleyin).
3. Bellek işlemleri için etiketsiz işaretçiyi kullanın.
4. MTE bazı bağlamlarda etiketsiz erişimleri doğrulamaz.

#### Uygulayıcı Notları

- Android: Geliştirici Seçenekleri veya `adb shell setprop persist.device_config.runtime_native_boot.mte_mode sync` ile uygulama başına etkinleştirin.
- Linux: `CONFIG_ARM64_MTE` ile derleyin ve kullanıcı alanından `prctl(PR_SET_TAGGED_ADDR_CTRL, ...)` kullanın.
- MTE durumunu doğrulayın: `cat /proc/cpuinfo | grep mte` ve `getauxval(AT_HWCAP2)` içinde `HWCAP2_MTE` kontrolü yapın.
- Android 16+ uygulamaları: Manifest üzerinden katılım sağlayın: `<application android:memtagMode="sync">`.

### Intel Doğrusal Adres Maskeleme (LAM)

Intel, ARM'ın Top Byte Ignore (TBI) özelliğine benzer şekilde yazılımların üst adres bitlerini meta veriler için kullanmasına izin verir.

#### LAM Çalışma Prensibi

- **LAM57:** 5 düzeyli sayfalama sisteminde etiketler için 62:57 bitlerini (6 bit) kullanır.
- **LAM48:** 4 düzeyli sayfalama sisteminde etiketler için 62:48 bitlerini (15 bit) kullanır.
- **Donanım Maskelemesi:** CPU, adres çevirisi sırasında etiketli bitleri yok sayar.
- **Kullanım Alanları:** Bellek etiketleme, yetenek sistemleri, çöp toplayıcı (GC) meta verileri.
- **Zafiyet Sınıfları:**
  1. **İşaretçi Sahteciliği (Pointer Forge):** Saldırganlar doğrulama olmadan etiketli işaretçiler oluşturabilir.
  2. **Bilgi Sızıntısı Atlatması:** Bazı denetleyiciler yalnızca kurallı adresleri kontrol eder; LAM etiketli işaretçiler kontrolleri geçer.
  3. **Adres Karışıklığı:** Kurallı adresleri varsayan yazılımlar LAM işaretçilerini hatalı işleyebilir.

### Bellek Mühürleme (Memory Sealing - mseal)

- Linux:
  - `mseal()`, seçilen VMA'ları (Sanal Bellek Alanları) kalıcı olarak mühürler; böylece izinler/eşlemeler sahibi tarafından bile değiştirilemez (hedefinizdeki çekirdek sürümünü ve libc desteğini doğrulayın).
  - GOT/PLT ve eBPF JIT bölgelerini kilitlemek amacıyla JIT sayfalarını mühürlemek için Chrome/glibc/BPF araç zincirleri gibi projeler tarafından benimsenmiştir.

#### Atlatma Teknikleri

- **Kullanım Zamanı Penceresi (Time-of-use Window):** İstismarın mühürleme işleminden önce gerçekleşmesi gerekir.
- **Yalnızca Veri Suistimali (Data-only Abuse):** Eşleme yazılabilir kalırsa hâlâ mümkündür.
- **Çekirdek Kusurları:** `mseal()` yolundaki hatalar mühürlemeyi atlatabilir.

#### Uygulayıcı Notları

- `mseal` kullanılabilirliğini `grep -R sys_mseal /proc/kallsyms` veya çekirdek sembolleri üzerinden doğrulayın.
- Kullanıcı alanı: `prctl(PR_MSEAL, ...)` (glibc 2.41+ başlıkları); eski çekirdeklerde `ENOSYS` için errno kontrolü yapın.

### Ayrıcalıklı Erişime Asla İzin Verme (Privileged Access Never - PAN)

- Linux (ARM):
  - Çekirdeğin doğrudan kullanıcı alanı belleğine erişmesini engelleyen donanım özelliğidir.
  - x86'daki SMAP kavramına benzer; veri sızıntısı/bozulması hatalarını önler.

### Çekirdek DMA Koruması (Kernel DMA Protection)

- Windows:
  - DMA saldırıları gerçekleştiren kötü amaçlı çevre birimlerine karşı koruma sağlamak için IOMMU/VT-d kullanır.
  - Donanım aygıtları aracılığıyla yetkisiz bellek erişimini engeller.

### Pluton Güvenlik İşlemcisi (Pluton Security Processor)

- Windows:
  - Microsoft Pluton, bağımsız TPM 2.0 yongasını tamamlayarak veya onun yerini alarak BitLocker anahtarlarını, Secure Boot ve HVCI ilkelerini donanıma bağlar. Copilot+ gereksinimleri için OEM/SKU belgelerini kontrol edin.

#### Uygulayıcı Notları

- Aygıt Yöneticisi → Güvenlik aygıtları altından Pluton durumunu kontrol edin veya mevcutsa `tpm.msc` Pluton destekli TPM'i görüntüler.

### Bellek Koruma Anahtarları (Memory Protection Keys - MPK)

- Linux:
  - Donanım anahtarlarını kullanarak sayfa başına bellek izinleri sağlar.
  - Bellek erişim hakları üzerinde ayrıntılı kontrol sunar.

#### Atlatma Teknikleri

- **PKRU Yazmacı Manipülasyonu:** Koruma Anahtarı Hakları Yazmacını değiştirmek için gadget'lar kullanma.
- **Korumasız Bellek:** MPK tarafından korunmayan bellek bölgelerini hedefleme.
- **Uygulama Hataları:** MPK uygulamasındaki mantık kusurlarını suistimal etme.
- **Yan Kanal Saldırıları:** Korumalı bellek içeriğini çıkarımlamak için yan kanalları kullanma.

### Süpervizör İçin Koruma Anahtarları (Protection Keys for Supervisor - PKS)

- Linux/Intel:
  - PKU'yu süpervizör sayfalarına genişletir; çekirdek, TLB temizlemelerine gerek kalmadan `wrmsr PKS_MSC*` aracılığıyla sayfa izinlerini değiştirir (Sapphire-Rapids+).
  - Linux 6.12 ile ana hatta dahil edilmiştir.

#### Atlatma Teknikleri

- PKS bitlerini değiştiren **ROP/JOP `WRMSR` Gadget'ları**.
- PKS etki alanı dışındaki **Korumasız Bölgeler**.
- İzolasyonu zayıflatan **CPU Hataları (Errata)**.

#### Uygulayıcı Notları

- Linux: `CONFIG_X86_PKS` ile etkinleştirin; `dmesg | grep -i pks` ve `/proc/cpuinfo` bayrakları ile doğrulayın.

### Sıfır Sayfa Bellek Ayırma (Zero-Page Memory Allocation)

- Linux/Windows:
  - Bellek sayfalarının ayırmadan önce sıfırlanmasını sağlar.
  - Artık verilerin sızdırılmasını engeller.

### Sıfır Sayfa Eşlemesinin Kaldırılması (Zero-Page Mapping Removal)

- Linux:
  - NULL işaretçi başvurusu (null pointer dereference) istismarlarını önlemek için sıfır sayfası eşlemesini kaldırır.
  - Bellek güvenliğini artırır.

### Ayırmada/Serbest Bırakmada Sıfırlama (Init-On-Alloc, Init-On-Free, Init-Stack-All-Zero)

- Linux:
  - Bellek ayrıldığında veya serbest bırakıldığında otomatik olarak sıfırlanır.
  - Serbest bırakıldıktan sonra kullanım (UAF) ve bilgi sızıntılarını engeller.

### TPM Veri Yolu Şifrelemesi (TPM Bus Encryption)

- Linux:
  - Yeni çekirdekler, bazı platformlarda SPI/I²C üzerinden daha güçlü TPM aktarımları için destek eklemiştir. Özellik mevcudiyeti ve varsayılanlar değişebilir; aygıtınız için `dmesg` ve sürücü yapılandırmalarını doğrulayın.

#### Uygulayıcı Notları

- `dmesg | grep -i tpm` ve `CONFIG_TCG_TIS_SPI`/`_I2C` seçenekleriyle doğrulayın; donanım yazılımı desteklenen aktarımları sunmalıdır.

---

## Bellek Güvenliği Girişimleri (Memory Safety Initiatives)

### Linux Çekirdeğinde Rust

- Birinci sınıf Rust desteği Linux 6.1 (Aralık 2022) ile geldi ve Linux 6.6 (Ekim 2023) ile üretime hazır ilan edildi.
- Çekirdek içi Rust sürücüleri (örneğin NVMe, DRM basit ekran, Wi-Fi) sürekli fuzzing altında sıfır bellek güvenliği hatası sergileyerek bellek açısından güvenli dillerin pratik güvenlik avantajını kanıtlamıştır.
- Devam eden çalışmalar Rust kullanımını ağ bileşenlerine, Android GKI modüllerine ve zamanlayıcı alt sistemlerine genişleterek çekirdeğin saldırı yüzeyini daha da daraltmayı hedeflemektedir.

### C++20 ve Rust ile Daha Güvenli Windows Sürücüleri

- Windows 11 23H2'den itibaren Windows Sürücü Çerçevesi (WDF), KMDF/WDF API'lerini yaşam döngüsü güvenli soyutlamalarla saran hem modern C++20'yi hem de bir Rust projeksiyonunu (`windows-drivers-rs`) resmi olarak desteklemektedir.
- Donanım üreticileri artık performanstan ödün vermeden yaygın yaşam döngüsü ve IRQL hatalarını ortadan kaldıran C++20 veya Rust çekirdek sürücüleri için WHQL imzaları alabilmektedir.

### CHERI / Morello (Deneysel Yetenek Donanımı)

- Arm'ın Morello değerlendirme platformu (2022-2025), kullanıcı ve çekirdek alanında işaretçi yeteneklerini (capabilities) zorunlu kılan, donanım düzeyinde uzamsal ve zamansal bellek güvenliği sağlayan bir CHERI özellikli Linux çekirdeği çalıştırır.
- Deneysel olmasına rağmen CHERI, mimari destekle temelde daha güvenli C/C++ koduna yönelik uygulanabilir bir yol sunar.

### memfd_secret (Kullanıcı Alanı Gizli Belleği)

- Linux:
  - `memfd_secret` (Linux 5.14+), diğer işlemlerden ve çekirdeğin doğrudan eşlemelerinden gizlenen kullanıcı kipi sayfaları sağlar.
  - Kriptografik anahtarları ve ROP hazırlık alanlarını kazara açığa çıkmaktan korumak için kullanışlıdır; çekirdek yapılandırması ve `memfd_secret(2)` üzerinden desteği doğrulayın.

---

## Sanallaştırma Tabanlı Güvenlik Geliştirmeleri (VBS Enhancements)

### Sanallaştırma Tabanlı Güvenlik (VBS)

- Windows:
  - Donanım sanallaştırmasını kullanarak yalıtılmış, güvenli bir bellek bölgesi oluşturur.
  - Hassas sistem bileşenlerini ve verilerini kötü amaçlı yazılımlardan ve istismarlardan korur.

#### Atlatma Teknikleri

- **Hipervizör Zafiyetleri:** VBS kapsayıcısından kaçmak için temel hipervizördeki (Hyper-V) hataları suistimal etme.
- **Yanlış Yapılandırma:** VBS yapılandırması veya dağıtımındaki zayıflıklar.
- **Fiziksel Erişim:** Donanım düzeyinde saldırılar (örneğin Çekirdek DMA Koruması ile engellenmemişse DMA saldırıları).
- **Güvenliği Aşılmış İmzalı Bileşenler:** VBS içinde çalışan güvenilir bileşenlerdeki açıkları istismar etme.

#### Uygulayıcı Notları

- VBS/HVCI durumunu doğrulayın: `Çekirdek yalıtımı` ayarları veya PowerShell `Get-CimInstance -ClassName Win32_DeviceGuard` (`VirtualizationBasedSecurityStatus` ve `SecurityServicesConfigured` değerlerine bakın).

### AMD Güvenli Şifrelenmiş Sanallaştırma – Güvenli İç İçe Sayfalama (SEV-SNP)

- 6.11'den bu yana Linux konuk desteği; bir SVSM ile tam bellek şifrelemesi ve bütünlüğü sağlar.
- Büyük bulut sağlayıcılarının "confidential VM" (gizli sanal makine) paketlerinde aktif olarak sunulmaktadır.

### Intel Güven Etki Alanı Uzantıları (Intel TDX)

- Konuk sürücüsü 6.11'de eklendi; konak desteği 6.16 için hazırlanmaktadır.
- Konuk belleğini güvenliği aşılmış bir hipervizöre karşı korur.

#### Uygulayıcı Notları

- Bulut: TDX/SEV-SNP bulut örneği türünü doğrulayın (`Azure DCasv5/ECasv5`, `GCP C3`, `AWS C7g` varyantları); platforma özgü araçlarla (örneğin `az confcom attestation`) kanıtlayın.

### Arm Gizli Bilgi İşlem Mimarisi (CCA) Realms

- Arm v9 CPU'lar için şifrelenmiş, yalıtılmış konuk ortamları sunan Realm VM desteği Linux 6.13'te birleştirilmiştir.

### Hipervizör Korumalı Kod Bütünlüğü (HVCI)

- Windows:
  - Çekirdek modu sürücüleri ve ikili dosyalar üzerinde kod bütünlüğü kontrollerini zorunlu kılmak için VBS kullanır.
  - Çekirdek modunda yalnızca imzalanmış ve doğrulanmış kodun çalışabilmesini sağlar.

#### Atlatma Teknikleri

- **İmzalı Kötü Amaçlı Sürücüler:** Kötü amaçlı kodu imzalamak için imzalama sertifikaları (çalınmış veya yasadışı yollarla edinilmiş) elde etme.
- **İzin Verilen Savunmasız Sürücüleri Suistimal Etme:** Sistemde zaten çalışan meşru, imzalı sürücülerdeki güvenlik açıklarını bulma ("Bring Your Own Vulnerable Driver" - BYOVD).
- **Hipervizör Zafiyetleri:** Temel hipervizörü suistimal etme.
- **Yapılandırma Hataları:** Kod Bütünlüğü ilkelerindeki zayıflıklar.

### Mod Tabanlı Yürütme Denetimi (MBEC)

- Windows:
  - Sürücü kodunun yalnızca çekirdek modunda yürütülebilmesini sağlar.
  - Donanım ve yazılım (öykünmüş) biçimlerinde mevcuttur.
  - Çekirdek kodunun kullanıcı modunda çalıştırılmasını engeller.

### Çekirdek Kipi Kod Bütünlüğü (KMCI)

- Windows:
  - Çekirdek sayfalarının yalnızca uygun imzalama ile yürütülebilir hale gelmesini sağlar.
  - Sürücü imzalama zorunluluğunu ve savunmasız sürücü engelleme listelerini uygular.
  - Yazılımsal SMEP korumasını hayata geçirir.
  - `DriverSiPolicy.p7b` engelleme listesi artık Windows Update ve MEM Configuration Manager aracılığıyla **haftalık** olarak yenilenmekte ve BYOVD engelleme hızını artırmaktadır.

### Kullanıcı Kipi Kod Bütünlüğü (UMCI)

- Windows:
  - Kullanıcı kipi sayfalarının yalnızca uygun imzalama ile yürütülebilir olmasını sağlar.
  - Kod Bütünlüğü (CI), EXE ve DLL dosyalarının yüklenmesine izin vermeden önce imzalarını doğrular.
  - Korumalı süreçler ve korumalı süreç hafif (PPL) imza gereksinimlerini uygular.
  - Bireysel kullanıcılara _Smart App Control_, kurumlara _App Control for Business (WDAC)_ olarak sunulur.

### Windows Defender System Guard ve Application Guard

- System Guard: Önyükleme ve çalışma zamanı sırasında sistem bütünlüğünü izler; rootkit ve bootkit'lere karşı korur.
- Application Guard: Güvenilmeyen içerikleri yalıtılmış Hyper-V kapsayıcılarında çalıştırarak ana sistemi korur.

### Kimlik Bilgisi Koruması (Credential Guard)

- Windows:
  - Kimlik bilgilerini (LSASS bellek alanını) yalıtmak ve korumak için VBS kullanır.
  - Pass-the-Hash veya Pass-the-Ticket gibi kimlik hırsızlığı saldırılarını engeller.

### Cihaz Koruması (Device Guard)

- Windows:
  - Cihazları kilitlemek için WDAC ve sanallaştırma tabanlı güvenliği birleştirir.
  - Yalnızca güvenilir uygulamaların çalışabilmesini sağlar.

---

## İşletim Sistemi Yükleyici ve Hotpatch Değişiklikleri (Windows 11 24H2+)

- Yeni Windows sürümleri (24H2 ve sonrası), Process Hollowing (RunPE) gibi klasik işlem enjeksiyonu tekniklerini etkileyen köklü değişiklikler getirmiştir.
- Windows Server 2025, hotpatch hizmeti için bir Azure Arc aboneliği gerektirir.

### Process Hollowing (MEM_PRIVATE Yükleri) Üzerindeki Etkisi

- **Kök Neden 1 (`0xC0000141` Hatası):** Yerel Hotpatching desteği, işlem başlatma sırasında (`LdrpInitializeProcess -> LdrpProcessMappedModule`) yeni bir fonksiyon olan `RtlpInsertOrRemoveScpCfgFunctionTable`'ı eklemiştir. Bu fonksiyon, _yalnızca_ `MEM_IMAGE` bellek bölgelerinde çalışan yeni bir `MemoryImageExtensionInformation` sınıfıyla `ZwQueryVirtualMemory` çağrısı yapar.
  - Klasik Process Hollowing, yükü `MEM_PRIVATE` bellekte saklar (özgün PE'nin eşlemesini kaldırarak veya yeni bir bölge ayırarak).
  - `ZwQueryVirtualMemory` çağrısı `MEM_PRIVATE` yük bölgesi için `STATUS_INVALID_ADDRESS` ile başarısız olur ve işlemin yüklenmesi sonlandırılır.
- **Kök Neden 2 (`0xC00004AC` Hatası, Bellek Bütünlüğü Etkinse):** Bellek Bütünlüğü (HVCI) etkinleştirilmişse yükleme sürecinde daha sonra başka bir denetim gerçekleşir.
  - Yükün bellek bölgesinde `LdrpQueryCurrentPatch` çağrılır.
  - Bu, `NtManageHotPatch` çağrısına yol açar ve `MEM_PRIVATE` yükü için `STATUS_CONFLICTING_ADDRESSES` ile başarısız olur.
  - Bu hata da işlemin başlatılmasını sonlandırır.

### Çözümler ve Atlatma Yöntemleri

1. **Alternatif Teknikleri Kullanın (Önerilen):** Yükü `MEM_IMAGE` olarak eşleyen ve bu özel denetimlerden etkilenmeyen yöntemler kullanın:
   - Örnekler: Process Doppelganging, Process Ghosting, Process Herpaderping, Transacted Hollowing, Ghostly Hollowing, Herpaderply Hollowing, Process Overwriting.
   - Bu teknikler yükleyici ve yeni işletim sistemi özellikleriyle daha doğal bir şekilde etkileşime girer.
2. **NTDLL Kancalama (Klasik RunPE Kullanılıyorsa):**
   - **`0xC0000141` İçin:** `ZwQueryVirtualMemory` fonksiyonuna kanca (hook) takın.
     - İşletim sisteminin Win11 24H2+ (64-bit) olup olmadığını denetleyin.
     - Eğer `MemoryInformationClass` değeri `MemoryImageExtensionInformation` İSE VE sorgu `MEM_PRIVATE` yükünün temel adresini hedefliyorsa:
       - Orijinal fonksiyonu çağırmak yerine `STATUS_NOT_SUPPORTED` gibi zararsız bir hata kodu döndürün.
     - Aksi takdirde orijinal `ZwQueryVirtualMemory` fonksiyonunu çağırın.
   - **`0xC00004AC` İçin (Bellek Bütünlüğü):** `NtManageHotPatch` fonksiyonuna kanca takın.
     - Fonksiyonu hemen `STATUS_NOT_SUPPORTED` gibi zararsız bir hata döndürecek şekilde yamalayın.
     - Bu yamayı işlem oluşturmanın erken aşamasında hem 32-bit hem de 64-bit için uygulayın.
     - Fonksiyon önbelleğe alınmış olabileceğinden yamalamadan sonra `FlushInstructionCache` çağrıldığından emin olun.

---

## Kontrol Akışı Bütünlüğü ve Yürütme Korumaları (CFI & Execution Protections)

### Veri Yürütme Engellemesi (DEP / NX)

- Windows/Linux:
  - Belirli bellek bölgelerini yürütülemez (non-executable) olarak işaretler.
  - Veri sayfalarından kod çalıştırılmasını engelleyerek arabellek taşması saldırılarını hafifletir.

#### Atlatma Teknikleri

- **Dönüş Odaklı Programlama (ROP):** Kod enjekte etmeden saldırı zincirleri oluşturmak için mevcut kod parçalarını (gadget'lar) kullanma.
- **ret2libc / ret2data / ret2strcpy / ret2gets:** Standart C kütüphanesi fonksiyonlarına atlama veya shellcode'u yürütülebilir bir alana kopyalama.
- **VirtualProtect / VirtualAlloc:** Bellek izinlerini RWX'e çevirmek için bu API'leri çağırma.
- **JIT Spraying:** Yürütülebilir bellek elde etmek için JIT derlemesini manipüle etme.

#### Uygulayıcı Notları

- WinDbg içinde korumaları denetlemek için `!vprot rip` veya `!vprot rsp` kullanın.
- Hangi modüllerde DEP koruması olduğunu görmek için `.scriptload G:\Projects\narly.js; !nmod` komutunu çalıştırın.
- Modern Windows 10/11 sistemleri, klasik ROP'u bozan **CET (Gölge Yığını)** ve **XFG** korumalarını zorunlu kılar; başarılı zincirler önce CET'i devre dışı bırakmalı ya da JOP/SCS gadget'larına geçmelidir.
- [Ropper 2.0](https://github.com/sashs/Ropper) veya Rizin-ropper CET/XFG uyumlu gadget filtrelemeyi destekler.

### Kontrol Akışı Bütünlüğü (CFI)

- Windows:
  - Çekirdek ve uygulama yürütmesinin meşru yolları izlemesini sağlar.
  - Fonksiyon işaretçisi ezme gibi kontrol akışı ele geçirme saldırılarını engeller.

#### Atlatma Teknikleri

- **Benzer Fonksiyon Prototipleri:** XFG için benzer prototiplere sahip fonksiyonlar suistimal edilebilir.
- **Yalnızca Veri Saldırıları:** CFI kısıtlamalarını ihlal etmeden program durumunu manipüle etme.
- **Uygulama Zayıflıkları:** CFI uygulamasındaki boşlukları istismar etme.
- **JIT Derlemesi:** JIT ile derlenen kodlar CFI kontrollerini atlatabilir.

#### Uygulayıcı Notları

- Windows derleme: `/guard:cf /guard:xfg` ve `/Qspectre` bayraklarını etkinleştirin; PE `LoadConfig` içindeki CFG/XFG meta verilerini inceleyin.
- Linux derleme: Clang `-fsanitize=cfi` (kullanıcı alanı) veya `CONFIG_CFI_CLANG=y` (çekirdek); sembollerin CFI atlama tablolarını içerdiğini doğrulayın.

### kCFI (Kernel Control-Flow Integrity)

- Linux:
  - Çekirdekteki dolaylı fonksiyon çağrılarını çalışma zamanında doğrulayan Clang tabanlı ileri yönlü Kontrol Akışı Bütünlüğü.
  - Android GKI ve ChromeOS çekirdeklerinde varsayılan olarak etkindir; ana hatta `CONFIG_CFI_CLANG` ile sunulur.
  - Yazılımsal kontrol akışı sınırlarını koruyarak FineIBT ve donanımsal CET'i tamamlar.
  - **BHI Sertleştirmesi (Linux 6.9/6.10):** FineIBT, Dal Geçmişi Enjeksiyonunu (Branch History Injection) hafifletmek için dolaylı dal serileştirmesi içerir.

### Denetim Akışı Koruması (Control Flow Guard - CFG)

- Windows:
  - Dolaylı çağrıların yalnızca geçerli, önceden tanımlanmış hedeflere gitmesini sağlar.

#### Atlatma Teknikleri

- **JIT Kod Yürütme:** Düzgün korunmayan JIT derlemeli kodları kullanma.
- **İçe Aktarma Adres Tablosu (IAT) Manipülasyonu:** IAT girişleri denetlenmediğinden bu girişleri değiştirme.
- **Yalnızca Veri Saldırıları:** Yürütmeyi doğrudan yönlendirmeden kontrol akışını etkilemek için program verilerini değiştirme.
- **Tip Karışıklığı:** CFG kontrollerini aşmak için tip karışıklığını istismar etme.

#### Uygulayıcı Notları

- İşlem korumasını kontrol edin: PowerShell `Get-ProcessMitigation -Name process.exe` → CFG/strictCFG/XFG durumları.
- PE incelemesi: `dumpbin /loadconfig` GuardCFFunctionTable ve bayrakları görüntüler.

### Yığın Kanaryaları (Stack Canaries)

- Linux/Windows:
  - Yığında dönüş adresinden hemen önce rastgele değerler yerleştirir.
  - Dönüş adresi ezilmeden önce yığın arabellek taşmalarını tespit eder.

#### Atlatma Teknikleri

- **Kanarya Değerlerini Sızdırma:** Biçimlendirme dizisi veya diğer bilgi ifşası açıklarını kullanma.
- **Dönüş Dışı Değişkenlerin Üzerine Yazma:** Kanaryalar tarafından korunmayan fonksiyon işaretçilerini veya diğer kontrol akışı değişkenlerini hedefleme.
- **Kaba Kuvvet:** Düşük entropili veya öngörülebilir kanaryalara sahip sistemlerde deneme yapma.
- **Özel Durum İşleyici Saldırıları:** Korunmayan özel durum kayıtlarını (SEH) hedefleme.

### Yığın Çarpışma Koruması (Stack Clash Protection)

- Linux/GCC:
  - Büyük ayırmalar sırasında yığın sayfalarını yoklayarak (probing) yığın ve öbek çarpışmalarını engeller.
  - Derleyicide `-fstack-clash-protection` bayrağı ile etkinleştirilir.

### Donanım Destekli Yığın Koruması (KCET / Shadow Stack)

- Windows:
  - Intel CET (özellikle Gölge Yığını özelliği, Kernel Mode Hardware-enforced Stack Protection veya KCET) ve AMD Shadow Stack özelliklerini kullanır.
  - VBS / HVCI'nin etkinleştirilmesini gerektirir.
  - Dönüş adreslerini ROP/JOP saldırılarına karşı korumak için donanım destekli bir gölge yığın sağlar.
  - Windows 11 24H2'de uyumlu donanımlarda varsayılan olarak açıktır. PE başlığındaki `IMAGE_GUARD_SHADOW_STACK` bayrağı uyumluluğu gösterir.

#### Atlatma Zorlukları

- HVCI ile birleştirildiğinde gölge yığınının bütünlüğü Güvenli Çekirdek (VTL1) tarafından korunur; VTL0 çekirdek kodu bile gölge yığın işaretçisini doğrudan değiştiremez.
- `RET` talimatı yürütülmeden önce ana yığındaki dönüş adresi ile gölge yığındaki dönüş adresi karşılaştırılır; uyuşmazlık anında sistem çökertilir (BSOD).
- Atlatmalar, hipervizördeki açıkları istismar etmeyi veya yığındaki dönüş adreslerini bozmadan kontrol sağlayan gelişmiş veri odaklı (data-only) saldırıları gerektirir.

### İşaretçi Kimlik Doğrulaması (Pointer Authentication - PAC - ARM64)

- Linux/iOS:
  - İşaretçileri korumak için kriptografik imzalar kullanır.
  - ROP saldırılarını hafifletir.

#### Atlatma Teknikleri

- **Korumasız Montaj Kodu:** Montaj düzeyinde yazılmış kodlar sıklıkla PAC korumasından yoksundur.
- **Ham Fonksiyon İşaretçileri:** Ham işaretçi kullanan kurtarma işleyicileri.
- **İmzalama Gadget'ları:** İşaretçileri imzalayan mevcut çekirdek kod parçalarını kullanma.
- **Switch-Case Dalları:** Switch bloklarındaki korumasız dolaylı dallar.
- **Kimlik Doğrulama Hata Yönetimi:** Doğrulama başarısızlıklarının özel durum oluşturmadığı durumları suistimal etme.

### Intel Control-flow Enforcement Technology (CET)

- Gölge Yığını (Shadow Stack) ve Dolaylı Dal İzleme (Indirect Branch Tracking - IBT) bileşenlerini içerir.
- Windows 11 derleme 26100 (24H2+) ile varsayılan olarak etkindir. Geçerli bir gölge yığın belirteci olmadan yapılan herhangi bir yığın pivotu veya `ret`, `STATUS_STACK_BUFFER_OVERRUN` (`0xC0000409`) hatası üretir.
- **CET Tespiti:** PE başlığındaki `IMAGE_DLLCHARACTERISTICS_GUARD_CF` bayrağını veya `PEB→LdrDataTableEntry.GuardFlags` alanını okuyun.
  - Windows: `Get-ProcessMitigation -System` komutu `UserShadowStack` ve `UserCetEnabled` durumlarını gösterir.
  - Linux: `/proc/cpuinfo` içinde `cet_ss` kontrolü yapın ve `prctl(PR_SET_SHADOW_STACK_STATUS, ...)` kullanın.
- **Kabuk Kodunda CET Atlatma İpuçları:**
  1. Kabuk kodu girişini geçerli bir çağrı hedefine hizalayın ve ilk `ret` talimatından önce `ENDBR64`/`SETSSP` yayınlayın.
  2. İlk dönüşün çekirdek tarafından gerçekleştirilmesi için ROP'suz hazırlık (kuyruğa alınmış APC, `NtContinue` veya `NtTestAlert`) kullanın.

### Intel Dolaylı Dal İzleme (Indirect Branch Tracking - IBT)

- Linux/Windows:
  - Geçerli dolaylı dal hedeflerini zorunlu kılar.
  - Geçerli dolaylı çağrı/atlama noktalarında `ENDBR32` veya `ENDBR64` talimatlarının bulunmasını gerektirir.
  - Dal hedeflerini doğrulayarak JOP saldırılarını engeller.

#### Uygulayıcı Notları

- Durumu kontrol edin: `cat /proc/cpuinfo | grep cet_ibt` (Linux) veya `cr4.cet` bitini inceleyin.
- IBT ile derleyin: `-fcf-protection=branch` (GCC) veya `-mcet` bayrağı.
- İkili dosya analizi: `ENDBR64` (`0xF3 0x0F 0x1E 0xFA`) veya `ENDBR32` (`0xF3 0x0F 0x1E 0xFB`) talimatlarını arayın.

### Gölge Çağrı Yığını (Shadow Call Stack - SCS) ve Korunan Denetim Yığını (Guarded Control Stack - GCS)

- Linux (ARM64):
  - SCS: Dönüş adreslerini korumak için gölge yığın kullanan derleyici tabanlı CFI mekanizması.
  - GCS: Armv9-A CPU'larda donanımsal kullanıcı alanı gölge yığını (Linux 6.13 ve modern Android).
  - **Android 16 PAN-GCS İkili Zorunluluğu:** Armv9 Realms donanımında çalışan tüm Play-targetSdk 34+ uygulamaları için GCS ve PAN zorunlu kılınmıştır.

### FineIBT

- Linux:
  - Dolaylı dal hedefleri için gelişmiş CFI mekanizması.
  - Dal Geçmişi Enjeksiyonuna (BHI) karşı serileştirici `INT3` bariyerleri içeren sertleştirilmiş FineIBT, Linux 6.14 ile ana hatta sunulmuştur.

### Rastgele Kod Koruması (Arbitrary Code Guard - ACG)

- Windows:
  - İşlemlerin yürütülebilir bellek ayırmasını veya mevcut belleği yürütülebilir olarak değiştirmesini engeller.
  - Dinamik kod üretimine veya modifikasyonuna dayanan saldırıları engeller.
  - Denetim: `Get-ProcessMitigation -Name process.exe | Select-Object -ExpandProperty DynamicCode`.

### Kod Bütünlüğü Koruması (Code Integrity Guard - CIG)

- Windows:
  - DLL yüklemelerini yalnızca Microsoft veya WHQL tarafından imzalanmış olanlarla sınırlandırır.
  - Denetim: `Get-ProcessMitigation -Name process.exe | Select-Object -ExpandProperty BinarySignature`.

### Genişletilmiş Akış Koruması (eXtended Flow Guard - XFG)

- Windows 11 23H2 ile sunulmuştur. CFG'ye katı fonksiyon prototipi karmalaması ekleyerek tip karışıklığı kaçışlarını engeller.
- Atlatma: Prototip çakışmaları (son derece nadir) veya XFG içermeyen eski modüller.

### Yapılandırılmış Özel Durum İşleme Üzerine Yazma Koruması (SEHOP)

- Windows:
  - Yığındaki özel durum işleyici zincirlerinin bütünlüğünü korur.
  - Kontrol akışını ele geçirmek için özel durum işleyicilerini ezen istismarları engeller.
  - Atlatma: SafeSEH içermeyen tek bir modül tüm zinciri kırabilir; alternatif olarak ROP zincirleri kullanılabilir.

### Dışa/İçe Aktarma Adresi Filtreleme (EAF / IAF / EAF+)

- Windows:
  - `kernel32.dll` ve `ntdll.dll` gibi kritik DLL'lerin Dışa Aktarma Adres Tablolarına (EAT) erişimi kısıtlar.
  - EAF+, özellikle UAF hatalarını hedefleyerek EAT'ye erişmesine izin verilmeyen modüllerin belirlenmesini sağlar; erişim girişimlerini filtrelemek için donanım kesme noktalarını kullanır.
  - IAF: IAT girdilerinin geçerli yükleme adres aralığında olmasını doğrular.

### Sanal Tablo Koruması (Virtual Table Guard)

- Windows:
  - C++ sanal fonksiyon tablosu işaretçilerinin geçerli koruma sayfalarına işaret ettiğini doğrular; geçersiz `vptr` tespit edilirse işlemi sonlandırır.

### MemGC

- Windows:
  - MemProtect teknolojisinin yerini alan ve özellikle serbest bırakıldıktan sonra kullanım (UAF) istismarını engellemeyi hedefleyen bellek çöp toplayıcısıdır.

### Çekirdek Metni Salt Okunur Bölgesi (KTRR & KTRR-v2 / FastPAC)

- iOS:
  - iOS çekirdeğinin çalışma zamanında değiştirilmesini engeller; çekirdek kodu için donanım destekli salt okunur bellek uygular.
  - iOS 18 ve A18/A19 yongalarında donanım destekli önbellek renklendirmesi (cache-colouring) ile KTRR-v2 ve FastPAC devreye alınmıştır.

---

## Öbek Korumaları (Heap Protections)

### Öbek Tanımlama Bilgileri (Heap Cookies)

- Windows:
  - Öbek parçalarının (chunks) meta verilerine 1 baytlık bir değer yerleştirir.
  - İstismardan önce öbek meta veri bozulmasını tespit eder.

### AMSI Öbek Taraması (AMSI Heap Scanning - Ocak 2025)

- Windows:
  - AMSI, yeni ayrılmış **yazılabilir** öbek sayfalarını `PAGE_EXECUTE_READ` veya `PAGE_EXECUTE_WRITECOPY` izinlerine dönüştürülmeden _önce_ tarar.
  - **AMSI öbek taramasını önlemek için güvenli ayırma deseni:** Belleği `PAGE_NOACCESS` ile rezerve edin, yükü yerinde deşifre edin/çözün, ardından korumayı `PAGE_EXECUTE_READ` olarak değiştirin.
  - Klasik "amsi.dll içindeki AMSI etiketini yamalama" numarası artık güvenilir çalışmamaktadır; bunun yerine `IAmsiStream::QueryInterface` için COM VTable girdisini yamalamayı veya proxy-DLL kancası kullanmayı değerlendirin.

### Düşük Parçalanmalı Öbek (Low Fragmentation Heap - LFH)

- Windows:
  - Bütünlüğü sağlamak için meta verilerin ilk 32-biti bir kanarya değeri ile XOR işlemine tabi tutulur.
  - Blokları önceden belirlenmiş boyut aralıklarında kovalara (buckets) ayırarak tahsis eder; öbek öngörülebilirliğini azaltır.

### Güvenli Bağlantı Kesme (Safe Unlink)

- Windows/Linux:
  - Bellek parçalarını serbest bırakmadan önce işaretçilerin bütünlüğünü denetler; öbek yönetimindeki unlink istismarını engeller.

---

## Rastgeleleştirme Teknikleri (Randomization Techniques)

### Adres Alanı Düzenini Rastgeleleştirme (ASLR)

- Linux ve Windows:
  - Yürütülebilir dosyalar ve kütüphaneler tarafından kullanılan bellek adreslerini rastgeleleştirir.
  - Saldırganların hedef adresleri tahmin etmesini zorlaştırır.

#### Atlatma Teknikleri

- **Bilgi Sızıntıları (Information Leaks):** Yüklenen modüllerin adreslerini açığa çıkarmak için zafiyetleri suistimal etme.
- **PLT/GOT ile ROP:** Adresleri sızdırmak ve temel adresi hesaplamak için Yordam Bağlantı Tablosunu (PLT) kullanma.
- **Düşük Entropi:** Sınırlı rastgeleleştirme bitlerine sahip sistemleri suistimal etme.
- **Öbek Püskürtme (Heap Spraying):** İsabet olasılığını artırmak için belleği kabuk kodu kopyalarıyla doldurma.
- **Kısmi Üzerine Yazma (Partial Overwrite):** Hizalamayı korumak için adresin yalnızca alt baytlarını ezme.

#### Uygulayıcı Notları

- Genellikle önce doğru bellek adresini belirlemek için bir bilgi sızıntısına ihtiyaç duyulur, ardından ASLR ve DEP'i aşmak için ROP zincirleri kullanılır.
- Biçimlendirme dizisi hataları bilgi sızıntısını tetiklemek için idealdir.

### Konumdan Bağımsız Yürütülebilir Dosyalar (PIE)

- Linux/Windows:
  - Ana yürütülebilir dosyanın ASLR'den yararlanmasını sağlar.
  - PIE olmadan ana ikili dosya sabit bir temel adrese yüklenir ve güvenilir bir saldırı hedefi sunar.
  - Durumu denetleyin: `checksec --file=/path/to/binary` veya `readelf -h /path/to/binary | grep Type`.

### Zorunlu ASLR (MASLR) ve Aşağıdan Yukarıya ASLR (BASLR)

- Windows:
  - MASLR, ASLR desteği olmadan derlenmiş modülleri bile yeniden temellendirmeye (rebase) zorlar.
  - BASLR, MASLR ile birlikte çalışarak 64KB'lık ayırmaları rastgeleleştirir.

---

## Yan Kanal Saldırı Korumaları (Side-Channel Attack Mitigations)

### Spekülatif Yürütme Korumaları (Spectre & Meltdown)

- Linux/Windows:
  - Spectre ve Meltdown gibi zafiyetleri gidermek için mikro-kod güncellemeleri ve işletim sistemi yamaları.
- **IBPB (Indirect Branch Prediction Barrier):** Dolaylı dal tahminleyicilerini temizler (`MSR_IA32_PRED_CMD`).
- **IBRS (Indirect Branch Restricted Speculation):** Ayrıcalıklı düzeylerdeyken dolaylı dalların spekülasyonunu kısıtlar.
- **STIBP (Single Thread Indirect Branch Predictors):** Kardeş iş parçacıklarının birbirinin dal tahminini kontrol etmesini engeller (SMT ortamları).
- **SSBD (Speculative Store Bypass Disable):** Spectre v4'ü hafifletir; Linux'ta `prctl()` ile işlem başına kontrol edilebilir.

#### Uygulayıcı Notları

- Korumaları denetleyin: `cat /proc/cpuinfo | grep -E "(ibpb|ibrs|stibp|ssbd)"` ve `/sys/devices/system/cpu/vulnerabilities/`.

### Çekirdek Çalışma Zamanı Korumaları (KMSAN & LKRG)

- KMSAN: Linux çekirdeğinde başlatılmamış bellek kullanımını tespit eder.
- LKRG (Linux Kernel Runtime Guard): Kritik çekirdek yapıları üzerinde çalışma zamanı bütünlük kontrolleri gerçekleştiren yüklenebilir çekirdek modülü.

---

## Windows Defender Güvenlik Özellikleri

### Windows Defender Uygulama Denetimi (WDAC)

- Hangi sürücülerin ve uygulamaların çalışmasına izin verileceğini denetler.
- İlkeleri listeleyin: `Get-CIPolicy -Effective`. `DriverSiPolicy.p7b` dosyasının güncel olduğunu doğrulayın.

### Exploit Protection ve Saldırı Yüzeyini Azaltma (ASR)

- Exploit Protection: Sistem genelinde istismar engelleme ayarları (`Get-ProcessMitigation`).
- ASR Kuralları: Kötü amaçlı yazılımlarla ilişkili belirli davranışları (örneğin Office makro yürütme, betik gizleme) engeller (`Get-MpPreference`).
- SmartScreen ve Denetimli Klasör Erişimi (Controlled Folder Access): Fidye yazılımlarına ve yetkisiz değişikliklere karşı koruma.

---

## Dosya Sistemi ve Veri Korumaları

- **fs-verity ve fscrypt (Linux):** Salt okunur dosyalar için bütünlük koruması ve bekleyen veriler için dosya sistemi düzeyinde şifreleme.
- **BitLocker:** Bekleyen verileri korumak için tam disk şifrelemesi; TPM ve kullanıcı kimlik bilgilerini kullanır.
- **IMA / EVM (Linux):** Depolanan karmalara dayalı olarak dosyalar ve meta veriler için çalışma zamanı bütünlük doğrulaması sağlar.

---

## Erişim Denetimi ve Saldırı Yüzeyini Azaltma

### Katı Sistem Çağrısı Filtreleme (Seccomp)

- Linux uygulamalarının çağırabileceği sistem çağrılarını kısıtlamasına olanak tanır.
- Seccomp user-notifier: Kullanıcı alanında aracı (broker) tarzı kararlar sağlar; gecikme TOCTOU yarış durumlarına yol açabileceğinden politikalar asgari ve belirlenimci tutulmalıdır.
- İnceleme: `grep Seccomp /proc/<pid>/status` ve `seccomp-tools dump <pid>`.

### Konteyner Güvenlik Korumaları (Container Security Mitigations)

- **Kullanıcı Ad Alanları (User Namespaces):** Konteyner root kullanıcısını (UID 0) konak üzerindeki yetkisiz kullanıcıya eşler.
- **PID, Network, Mount Ad Alanları:** Süreç kimliklerini, ağ yığınını ve dosya sistemi görünümlerini yalıtır.
- **Yetenek Bırakma (Capability Dropping):** `CAP_SYS_ADMIN`, `CAP_NET_ADMIN`, `CAP_SYS_MODULE` gibi tehlikeli Linux yeteneklerini kaldırır.
- **Seccomp Profilleri:** Docker/Podman varsayılan profilleri tehlikeli sistem çağrılarını (~44 adet) engeller.
- **AppArmor / SELinux:** Zorunlu Erişim Kontrolü (MAC) uygular.

#### Hızlı Konteyner Sıkılaştırma Testi

```bash
docker inspect <ctr> | jq '.[0].HostConfig.SecurityOpt, .[0].HostConfig.CapDrop'
capsh --print
lsns | grep " $(cat /proc/self/ns/pid) \|net\|mnt\|user\|ipc\|uts"
grep Seccomp /proc/$$/status
id -Z 2>/dev/null || echo "SELinux baglami yok"
```

### Kilitleme Modu (Lockdown Mode) ve Güvenlik Bitleri (Linux 6.14)

- **Lockdown Mode:** Kod yürütülmesine izin verebilecek çekirdek özelliklerine erişimi kısıtlar; Secure Boot ile güçlendirilir.
- **Yürütme İlkesi Securebit'leri (Linux 6.14):** Yorumlayıcıların yürütme izni kontrollerini çekirdeğe devretmesine olanak tanıyan `SECBIT_EXEC_RESTRICT_FILE` ve `SECBIT_EXEC_DENY_INTERACTIVE` securebit'leri ve `AT_EXECVE_CHECK` bayrağı.
- **NTSYNC Sürücüsü:** Klasik futex ilkellerini saldırı yüzeyinden kaldıran `io_uring` tabanlı hızlı yol.
- **Landlock LSM:** Süreçlerin kendi erişim haklarını kısıtlamasına olanak tanıyan yetkisiz korumalı alan çatısı.

### Yama Koruması (PatchGuard / KPP)

- Windows x64: Çekirdeği kritik yapıların (IDT, GDT, SSDT, MSR, yığınlar) değiştirilmesine karşı periyodik ve asenkron olarak izler. Müdahale algılandığında `CRITICAL_STRUCTURE_CORRUPTION` (0x109) mavi ekranı (BSOD) tetikler.
- Atlatma: Önyükleme kitleri, önyükleme sırasında hata ayıklayıcı bağlama, zamanlama saldırıları veya EPT kullanan hipervizör tabanlı yöntemler.

### Ek Windows Korumaları

- **Uzak İkili Dosyaları Engelleme (Block Remote Images):** UNC yollarından (`\\evilsite\bad.dll`) DLL yüklenmesini engeller.
- **Güvenilmeyen Yazı Tiplerini Engelleme:** Çekirdek yazı tipi işleme açıklarını önler.
- **Tanıtıcı (Handle) Kullanım Doğrulaması:** Tanıtıcıların geçerliliğini denetler.
- **Uzantı Noktalarını Kapatma:** `AppInit_DLLs` gibi kayıt defteri kancalarını engeller.
- **Win32k Sistem Çağrılarını Kapatma:** Çekirdek saldırı yüzeyini daraltır.
- **Alt İşlem Oluşturmayı Engelleme (Child Process Restriction / Calc Killer):** `CreateProcess` çağrılarını engeller.
- **Görüntü Bağımlılığı Doğrulaması:** DLL yan yükleme (side-loading) saldırılarını engellemek için yüklenen DLL'lerin Microsoft imzalı olmasını zorunlu kılar.
- **SMB İmzalaması:** SMB paketlerine kriptografik imzalar ekleyerek ortadaki adam saldırılarını önler.

---

## Donanım Destekli Güvenlik Özellikleri

- **TPM 2.0:** Donanım tabanlı kriptografik anahtar koruması, güvenli önyükleme ve BitLocker entegrasyonu.
- **Güvenli Önyükleme (Secure Boot):** Yalnızca imzalanmış ve doğrulanmış önyükleme bileşenlerinin çalıştırılmasını zorunlu kılar.
- **UEFI Donanım Yazılımı Güvenliği:** İşletim sistemi öncesi ortamın bütünlüğünü denetler.

---

## Mimari Diyagramlar

### Modern Güvenlik Mimarisi

```mermaid
flowchart TB
    System["Sistem Güvenliği"]

    subgraph "Bellek Koruması"
        KASLR["Çekirdek ASLR"]
        KPTI["Çekirdek Sayfa Tablosu İzolasyonu"]
        SMAP["Süpervizör Modu Erişim Önleme"]
        SMEP["Süpervizör Modu Yürütme Koruması"]
        KDP["Çekirdek Veri Koruması"]
        RODATA["Salt Okunur Veri Bölümleri"]
    end

    subgraph "Sanallaştırma Güvenliği"
        VBS["Sanallaştırma Tabanlı Güvenlik"]
        HVCI["Hipervizör Korumalı Kod Bütünlüğü"]
        MBEC["Mod Tabanlı Yürütme Denetimi"]
        KMCI["Çekirdek Kipi Kod Bütünlüğü"]
    end

    subgraph "Kontrol Akışı Koruması"
        CFG["Denetim Akışı Koruması (CFG)"]
        CET["Kontrol Akışı Zorlama Teknolojisi (CET)"]
        KCFG["Çekirdek Kontrol Akışı Koruması"]
    end

    System --> KASLR
    System --> KPTI
    System --> SMAP
    System --> SMEP
    System --> KDP
    System --> RODATA
    System --> VBS
    System --> HVCI
    System --> MBEC
    System --> KMCI
    System --> CFG
    System --> CET
    System --> KCFG
```

### Sanallaştırma Tabanlı Güvenlik Yığını (VBS Stack)

```mermaid
flowchart TB
    Hardware["Donanım (Sanallaştırma Destekli CPU)"]
    Hypervisor["Hipervizör (Hyper-V)"]
    VTL1["VTL1 (Güvenli Çekirdek / Secure Kernel)"]
    VTL0["VTL0 (Normal Windows Çekirdeği)"]
    Apps["Kullanıcı Uygulamaları"]

    Hardware --> Hypervisor
    Hypervisor --> VTL1
    Hypervisor --> VTL0
    VTL0 --> Apps

    subgraph "Güvenli Dünya (Secure World)"
        VTL1
        SecureServices["Güvenli Hizmetler"]
        CredGuard["Credential Guard"]
        KMCI["Çekirdek Kipi Kod Bütünlüğü"]
    end

    VTL1 --> SecureServices
    VTL1 --> CredGuard
    VTL1 --> KMCI
```

### İstismar Korumalarının Tarihsel Gelişimi

```mermaid
flowchart LR
    ClassicMitigations["Klasik Korumalar"]
    ModernMitigations["Modern Korumalar"]
    FutureMitigations["Gelecek Nesil Korumalar"]

    subgraph "2000'ler"
        DEP["DEP/NX"]
        ASLR["ASLR"]
        Stack["Yığın Tanımlama Bilgileri (Stack Cookies)"]
        SafeSEH["SafeSEH"]
    end

    subgraph "2010'lar"
        CFG["Control Flow Guard"]
        VBS["Virtualization-Based Security"]
        HVCI["HVCI"]
        WDAC["WDAC"]
    end

    subgraph "2020'ler+"
        CET["CET Gölge Yığını"]
        MTE["Bellek Etiketleme (MTE)"]
        CFI["Tam CFI / FineIBT"]
    end

    ClassicMitigations --> DEP
    ClassicMitigations --> ASLR
    ClassicMitigations --> Stack
    ClassicMitigations --> SafeSEH

    ModernMitigations --> CFG
    ModernMitigations --> VBS
    ModernMitigations --> HVCI
    ModernMitigations --> WDAC

    FutureMitigations --> CET
    FutureMitigations --> MTE
    FutureMitigations --> CFI
```
