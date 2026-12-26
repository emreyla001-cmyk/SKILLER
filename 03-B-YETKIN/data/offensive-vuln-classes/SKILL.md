---
name: offensive-vuln-classes
description: "offensive-vuln-classes yetenek ve analiz rehberi."
---
## Tam Metodoloji

# Hafta 1: Gerçek Dünya Örnekleriyle Güvenlik Açığı Sınıfları

## Kurs Genel Bakışı

_@Pwn3rzs Telegram kanalından AnotherOne tarafından oluşturuldu_.

Bu belge, çok haftalık bir exploit geliştirme kursunun 1. haftasıdır; temel güvenlik açığı sınıflarına ve gerçek dünya istismar bağlamına odaklanır.

Önümüzdeki hafta yeni güvenlik açıkları tespit etmek için fuzzing kullanımına, 3. haftada ise n-day açıklarını bulmak için patch diffing'e odaklanacağız.

## Gün 1: Bellek Bozulması Temelleri

- **Hedef**: Temel bellek bozulması güvenlik açığı sınıflarını ve bunların gerçek dünyadaki etkilerini anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - Mark Dowd, John McDonald, Justin Schuh - "The Art of Software Security Assessment" - Bölüm 5: Memory Corruption
    - [Bellek Bozulması: Örnekler, Etki ve Önlemenin 4 Yolu](https://sternumiot.com/iot-blog/memory-corruption-examples-impact-and-4-ways-to-prevent-it/)
  - _Çevrimiçi Kaynaklar_:
    - [Microsoft Security Research: Memory Safety](https://www.microsoft.com/en-us/research/project/checked-c/)
    - [Google Project Zero Blog](https://googleprojectzero.blogspot.com/) - Son bellek bozulması bulgularını okuyun
  - _Kavramlar_:
    - Bellek bozulması nedir ve neden önemlidir?
    - Stack ve heap'i ve aralarındaki farkları anlamak
    - Belleğin yaşam döngüsü: tahsis → kullanım → serbest bırakma

### Stack Buffer Overflow

**Nedir**: Program, stack üzerindeki bir buffer'a tutabileceğinden fazla veri yazdığında stack overflow oluşur ve bitişik bellek ezilir. Bu, dönüş adresleri gibi önemli verileri bozabilir ve saldırganın program yürütmesini yönlendirmesini sağlar.

**Vaka Çalışması - CVE-2024-27130 (QNAP QTS/QuTS hero Stack Overflow)**:

- **Hata**: QNAP'ın QTS ve QuTS hero işletim sistemleri, `strcpy()` gibi güvensiz fonksiyonların kullanıcı girdisini herhangi bir boyut doğrulaması olmadan sabit boyutlu stack buffer'larına kopyaladığı birden fazla buffer kopyalama açığı içeriyordu. Açıklar, web yönetim arayüzünü ve dosya işleme bileşenlerini etkiliyordu. [POC](https://github.com/watchtowrlabs/CVE-2024-27130)
- **Saldırı**: Kimliği doğrulanmış uzak bir saldırgan, savunmasız uç noktalara aşırı büyük girdi içeren özel hazırlanmış istekler gönderebilirdi. Kontrolsüz veri stack buffer'larını taşar, dönüş adresleri ve kaydedilmiş frame pointer'lar dahil bitişik belleği bozardı.
- **Etki**: QNAP sistem servisinin ayrıcalıklarıyla uzaktan kod yürütme. Saldırgan NAS cihazı üzerinde tam denetim elde edebilir; depolanan verilere erişebilir, diğer ağ kaynaklarına pivot yapabilir veya kalıcı arka kapılar kurabilirdi.
- **Düzeltme**: QNAP, Mayıs 2024'te yayımladığı QTS 5.1.7.2770 build 20240520 ve QuTS hero h5.1.7.2770 build 20240520 sürümleriyle güvensiz string kopyalama fonksiyonlarını sınır kontrollü alternatiflerle değiştirdi ve ek girdi doğrulaması uyguladı.
- **Neden Önemli**: Stack overflow'lar, eski C/C++ kodu çalıştıran gömülü cihazlarda ve NAS sistemlerinde yaygın olmaya devam ediyor. İnternete açık yönetim arayüzlerinde özellikle tehlikelidirler ve sıklıkla kurumsal altyapıya karşı yürütülen sofistike saldırı zincirlerinin ilk tutunma noktasını sağlarlar.

### Use-After-Free (UAF)

**Nedir**: Bir program, işaret ettiği bellek serbest bırakıldıktan sonra işaretçiyi kullanmaya devam ettiğinde use-after-free açığı oluşur. Bu, "dangling pointer" (sarkan işaretçi) yaratır; saldırgan heap tahsislerini dikkatlice kontrol ederek saldırgan kontrollü veriyi serbest bırakılan nesnenin eskiden bulunduğu yere yerleştirerek bu durumu istismar edebilir.

**Vaka Çalışması - CVE-2024-2883 (Chrome ANGLE Use-After-Free)**:

- **Hata**: Google Chrome'ın, OpenGL ES API çağrılarını DirectX, Vulkan veya yerel OpenGL'e çeviren ANGLE (Almost Native Graphics Layer Engine) bileşeninde bir use-after-free açığı vardı. Hata, WebGL bağlamları hâlâ bekleyen grafik işlemleri tarafından referans gösterilirken yok edildiğinde ortaya çıkıyordu; bu da serbest bırakılmış grafik nesnelerine sarkan işaretçiler bırakıyordu.
- **Saldırı**: Saldırgan, grafik bağlamlarının hızlı oluşturulmasını ve yok edilmesini tetikleyen özel hazırlanmış WebGL JavaScript kodu içeren kötücül bir HTML sayfası oluşturabilirdi. Bu işlemlerin zamanlamasını dikkatlice ayarlayarak ANGLE'ın zaten serbest bırakılmış belleğe referans vermesini sağlayabilirdi. Heap spray ve heap feng-shui tekniklerini kullanarak saldırgan, serbest bölgenin içeriğini kontrol edebilirdi.
- **Etki**: Sayfayı ziyaret etmenin ötesinde kullanıcı etkileşimi gerektirmeyen, hazırlanmış bir web sayfası üzerinden uzaktan kod yürütme. Saldırgan, serbest bellek konumuna sahte bir nesne yerleştirerek kontrol akışını ele geçirebilir ve renderer sürecinde rastgele kod çalıştırabilirdi. Bu, tam sistem ele geçirme için sandbox kaçış açıklarıyla zincirlenebilirdi.
- **Düzeltme**: Google Chrome 123.0.6312.86 (Mart 2024'te yayımlandı), grafik nesneleri için düzgün yaşam süresi yönetimi uygulayarak ve hâlâ kullanımda olan nesnelerin erken yok edilmesini önlemek üzere referans sayımı ekleyerek açığı kapattı.
- **Neden Önemli**: UAF açıkları, nesne yaşam sürelerinin izlenmesinin zor olduğu tarayıcılarda ve karmaşık C++ uygulamalarında özellikle tehlikelidir. ANGLE gibi grafik altyapıları, güvenilmeyen içerikle uğraştıkları ve karmaşık durum yönetimine sahip oldukları için cazip hedeflerdir. Program yürütme üzerinde ince taneli kontrol sağladıkları için ileri düzey saldırganların gözde hedefleridir.

### Heap Buffer Overflow

**Nedir**: Stack taşmalarına benzer şekilde, heap taşmaları da programın heap üzerinde dinamik olarak tahsis edilmiş bir buffer'ın sınırlarının ötesine yazmasıyla oluşur. Stack yerleşimini değil heap meta verisini veya bitişik nesneleri bozarlar; bozulmuş yapılar heap tahsisçisi daha sonra işlediğinde bellek bozulmasına yol açarlar.

**Vaka Çalışması - CVE-2023-4863 (libWebP Heap Buffer Overflow)**:

- **Hata**: Chrome, Firefox, Edge ve diğer birçok uygulamanın WebP resimlerini işlemek için kullandığı libWebP kütüphanesinde, `BuildHuffmanTable()` fonksiyonunda bir heap buffer overflow vardı. Bozuk Huffman kodlama verisi içeren özel hazırlanmış WebP resimleri ayrıştırılırken fonksiyon, tahsis edilen buffer sınırlarının ötesine yazıyordu. [POC](https://github.com/mistymntncop/CVE-2023-4863)
- **Saldırı**: Saldırgan, bir web sayfasına kötücül bir WebP resmi gömebilir veya mesajlaşma uygulamalarıyla gönderebilirdi. Kurbanın tarayıcısı veya uygulaması resmi çözmeye çalıştığında taşma gerçekleşirdi. Saldırgan taşma verisini kontrol ederek heap meta verisini ve bitişik nesneleri bozabilirdi.
- **Etki**: Bir web sayfasını görüntülemenin veya bir resim açmanın ötesinde kullanıcı etkileşimi gerektirmeyen uzaktan kod yürütme. Kamuya açıklanmadan önce sıfırıncı gün (zero-day) olarak vahşi doğada istismar edildi. Açık, birden fazla platformda (Windows, macOS, Linux, Android, iOS) milyarlarca cihazı etkiliyordu.
- **Düzeltme**: libWebP 1.3.2 (Eylül 2023), `BuildHuffmanTable()` içindeki sınır kontrolünü düzeltti. Chrome 116.0.5845.187, Firefox 117.0.1 ve diğer etkilenen yazılımlar acil yamalar yayımladı.
- **Neden Önemli**: Resim ayrıştırıcılardaki heap buffer taşmaları özellikle tehlikelidir çünkü resimler her yerdedir ve otomatik olarak işlenir. Bu açık, yaygın kullanılan kütüphanelerin tedarik zinciri riskini gösterdi: libWebP'deki tek bir açık, düzinelerce önemli uygulamayı etkiledi. Modern heap istismar teknikleri, bilgi sızıntılarıyla birleştirildiğinde ASLR ve diğer korumaları aşabilir.

### Out-of-Bounds Read (Bilgi Sızıntısı)

**Nedir**: Belleği değiştirmeden buffer sınırlarının ötesini okumak. İşaretçileri, nesne meta verisini ve çekirdek bellek yerleşimini sızdırmak için sık kullanılır; KASLR'yi aşar ve rastgele okuma/yazma (arbitrary read/write) yapıları inşa etmeyi sağlar.

**Vaka Çalışması - CVE-2024-53108 (Linux AMDGPU Display Driver OOB Read)**:

- **Hata**: AMD görüntü sürücüsünün EDID/VSDB ayrıştırma yolunda yetersiz sınır kontrolü, tanımlayıcılar çıkarılırken buffer dışı (out-of-bounds) okumalara izin veriyordu; KASAN altında slab-out-of-bounds erişimine yol açıyordu.
- **Saldırı**: Hazırlanmış bir görüntü/EDID veri akışı, çekirdek (kernel) alanında OOB okuma tetikleyebilirdi. Doğrudan yazma yapıları sağlamasa da bilgi sızıntısı, çekirdek bellek içeriğini açığa çıkarabilir ve KASLR'nin aşılmasına yardımcı olabilirdi.
- **Etki**: Bilgi ifşası ve olası sistem kararsızlığı.
- **Düzeltme**: Çekirdek güncellemeleri, AMD görüntü yetenek ayrıştırma mantığındaki uzunluk doğrulamasını sıkılaştırdı ve tüm okumaların EDID buffer sınırları içinde kalmasını sağladı. [DIFF](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/diff/?id=16dd2825c23530f2259fc671960a3a65d2af69bd)
- **Neden Önemli**: Saf OOB okumalar, güvenilir istismar zincirleri kurmak için değerlidir (örneğin ayrı bir yazma yapısıyla eşleştirmek); özellikle KASLR'nin aşılmasının belirleyici olduğu çekirdek bağlamlarında bu geçerlidir.

### Uninitialized Memory Use (Başlatılmamış Bellek Kullanımı)

**Nedir**: Stack/heap/pool belleğini başlatılmadan önce kullanmak. İçerik bayat işaretçiler, yetenek bayrakları veya yapı alanları içerebilir.

**Vaka Çalışması - CVE-2024-26581 (Linux çekirdeği Netfilter Başlatılmamış Değişken)**:

- **Hata**: Linux çekirdeğinin netfilter alt sisteminde, `nf_tables` bileşeninde bir başlatılmamış değişken açığı vardı. Güvenlik duvarı kurallarını yapılandırmak için netlink mesajları işlenirken `nft_pipapo_walk()` fonksiyonu, bir yerel değişkeni kullanmadan önce başlatmadı. Başlatılmamış stack değişkeni, önceki fonksiyon çağrılarından kalan verileri — çekirdek işaretçileri ve hassas bellek adresleri dahil — içerebilirdi. [POC](https://sploitus.com/exploit?id=A4D521EE-225F-57D5-8C31-9F1C86D066B6)
- **Saldırı**: `CAP_NET_ADMIN` yeteneğine sahip bir saldırgan (birçok dağıtımda ayrıcalıksız kullanıcı namespace'leri yoluyla edinilebilir), başlatılmamış değişkenin okunmasına ve netlink yanıtları yoluyla kullanıcı alanına kopyalanmasına yol açan belirli netfilter işlemlerini tetikleyebilirdi. Savunmasız kod yolunu tekrar tekrar tetikleyip dönen verileri analiz ederek saldırgan, heap/stack adresleri dahil çekirdek bellek içeriğini çıkarabilirdi.
- **Etki**: KASLR (Kernel Address Space Layout Randomization) bypass'ına götüren bilgi ifşası. Sızan çekirdek adresleri, diğer çekirdek açıklarının güvenilir şekilde istismar edilmesinde kullanılabilir; potansiyel hizmet reddi (DoS) açıklarını ayrıcalık yükseltmeye veya kod yürütmeye dönüştürür. Bu açık, tam LPE zincirleri için diğer netfilter açıklarıyla birleştirildiğinde özellikle tehlikeliydi.
- **Düzeltme**: Linux çekirdeği 6.8-rc1 (Şubat 2024), belirlenmiş başlatıcılarla (designated initializers) değişkenin düzgün başlatılmasını ekledi: `struct nft_pipapo_match *m = NULL;` ve stack yapıları için açık sıfır başlatması ekledi. Ayrıca yama, netfilter alt sistemi için daha sıkı derleyici uyarılarını (`-Wuninitialized`) etkinleştirdi.
- **Neden Önemli**: Başlatılmamış bellek okumaları, sık sık istismar zincirlerinin ilk aşaması olur; KASLR gibi modern hafifletmeleri aşmak için gereken entropi indirgemesini sağlar. Güvenilir istismar için ASLR'nin aşılmasının şart olduğu çekirdek istismarında özellikle değerlidirler. Ayrıcalıksız kullanıcı namespace'lerinin `CAP_NET_ADMIN` vermesi ile netfilter'daki başlatılmamış bellek sızıntılarının birleşimi, bu açık sınıfını root ayrıcalığı gerektirmeden yerel saldırganlara açar.

### Reference Counting Bugs (Referans Sayımı Hataları)

**Nedir**: Nesne yaşam süresini kontrol eden referans sayaçlarındaki hatalı artırma/azaltma işlemleri veya taşmalar (dosya sistemleri, ağ, sürücüler).

**Vaka Çalışması - CVE-2022-32250 (Linux Netfilter nf_tables Use-After-Free)**:

- **Hata**: Linux çekirdeğinin netfilter alt sisteminde (`net/netfilter/nf_tables_api.c`) nf_tables bileşeninde bir referans sayımı hatası vardı. Hatalı `NFT_STATEFUL_EXPR` kontrolü, kural güncellemeleri sırasında ifade nesnelerinin yaşam sürelerini düzgün izlemedi; referanslar hâlâ varken nesnelerin erken yok edilmesine yol açıyordu.
- **Saldırı**: Kullanıcı/ağ namespace'i oluşturabilen bir yerel saldırgan (birçok dağıtımda ayrıcalıksız), nf_tables güvenlik duvarı kurallarını manipüle ederek referans sayımı hatasını tetikleyebilirdi. Durumlu (stateful) ifadeleri belirli dizilerde oluşturup değiştirerek, saldırgan bir nesne hâlâ referans gösterilirken çekirdeğin onu serbest bırakmasına ve use-after-free koşullarına yol açabilirdi.
- **Etki**: Ayrıcalıksız namespace'lere izin veren sistemlerde (Ubuntu, Debian ve diğerlerinde varsayılan) herhangi bir kullanıcıdan root'a yerel ayrıcalık yükseltme. UAF yapısı, rastgele çekirdek bellek okuma/yazma için istismar edilebilirdi; tipik olarak kimlik bilgilerini değiştirmek veya fonksiyon işaretçilerinin üzerine yazmak için kullanılır. 4.1 (2015) ile 5.18.1 (2022) arasındaki Linux çekirdeklerini etkiledi. [Genel exploit mevcut](https://github.com/theori-io/CVE-2022-32250-exploit).
- **Düzeltme**: Linux çekirdeği 5.18.2+ durumlu ifadeler için referans sayımı mantığını düzeltti ve kural işlemleri sırasında yaşam süresinin düzgün izlenmesini sağladı. Yama, kod yolundaki uygun noktalara açık referans sayımı artırma/azaltmaları ekledi.
- **Neden Önemli**: Referans sayımı hataları incedir ve erken serbest bırakma → use-after-free koşullarına veya refcount taşması → referanslar sürerken serbest bırakmaya yol açabilir. Nesne yaşam süresi yönetiminin kritik olduğu çekirdek kodunda özellikle tehlikelidirler. Ayrıcalıksız kullanıcı namespace'leriyle erişilebilir olması, bu açığı yerel ayrıcalık yükseltme için özellikle etkili kılıyordu.

### NULL Pointer Dereference

**Nedir**: Ayrıcalıklı koddaki NULL işaretçiye başvurmak. Modern sistemler tipik olarak kullanıcı alanının NULL sayfalarını haritalamasını engellesin de çekirdekta NULL işaretçi başvuruları, hizmet reddi açıklarının önemli bir kaynağı olmaya devam eder ve belirli bağlamlarda ara sıra ayrıcalık yükseltmesine izin verebilir.

**Vaka Çalışması - CVE-2023-52434 (Linux SMB İstemcisi NULL Pointer Dereference)**:

- **Hata**: Linux çekirdeğinin SMB (CIFS) istemci uygulamasında, `smb2_parse_contexts()` fonksiyonunda bir NULL pointer dereference açığı vardı. SMB2/SMB3 bağlantı kurulumu sırasında sunucu yanıtları ayrıştırılırken kod, işaretçilere başvurmadan önce createcontext yapılarının ofset ve uzunluklarını düzgün doğrulamadı. Geçersiz ofsetlerle bozuk create context'ler, çekirdeğin haritalanmamış bellek adreslerine erişmesine ve NULL pointer dereference tetiklemesine yol açabilirdi.
- **Saldırı**: Kötücül veya ele geçirilmiş bir SMB sunucusu, geçersiz create context yapıları içeren hazırlanmış SMB2_CREATE yanıtları gönderebilirdi. Bir Linux istemcisi paylaşımı bağlamaya veya dosyalara erişmeye çalıştığında, çekirdek bu bozuk bağlamları düzgün sınır kontrolleri olmadan ayrıştırırdı. Açık, bağlantı veya dosya erişimi sırasında tetiklenirdi; tek gereken, kullanıcının kötücül sunucuya bağlanmaya çalışmasıydı.
- **Etki**: 5.3 ile 6.7-rc5 arasındaki Linux çekirdeklerini etkileyen hizmet reddi. NULL pointer dereference, `smb2_parse_contexts()` fonksiyonunda "unable to handle page fault for address: ffff8881178d8cc3" hatasıyla anında çekirdek panikine (kernel panic) yol açtı. SMB paylaşımı bağlama izni olan herhangi bir kullanıcı açığı tetikleyebilirdi; bu da çok kullanıcılı ortamlarda istismar edilebilir yapardı. CVSS puanı: 8.0 (Yüksek); saldırı vektörü: Bitişik Ağ, düşük ayrıcalık gerektirir, kullanıcı etkileşimi yoktur.
- **Düzeltme**: Linux çekirdeği yamaları (5.4.277, 5.10.211, 5.15.150, 6.1.80 ve 6.6.8+ sürümleri), başvurudan önce create context ofset ve uzunluklarının kapsamlı doğrulamasını ekledi. Yamalar, SMB protokol ayrıştırması sırasında tüm işaretçi aritmetiğinin tahsis edilen buffer sınırları içinde kalmasını sağlıyor.
- **Neden Önemli**: Ağ protokol ayrıştırıcılardaki NULL pointer dereference'lar özellikle tehlikelidir çünkü kötücül sunucular veya ortadaki adam (man-in-the-middle) saldırıları yoluyla uzaktan tetiklenebilirler. Modern çekirdek korumaları NULL sayfa haritalamayı engellesin de (tarihi ayrıcalık yükseltme tekniklerini hafifletir), kullanılabilirlik için DoS etkisi kritik kalır.

### Önemli Çıkarımlar

1. **Bellek bozulması yaygın kalmaya devam ediyor**: Onlarca yıllık güvenlik araştırmasına rağmen bellek bozulması açıkları yazılımı — özellikle C/C++ kod tabanlarını — rahatsız etmeye devam ediyor.
2. **Katmanlı savunma şarttır**: Her gerçek dünya örneği, saldırganların birden fazla koruma mekanizmasını (DEP, ASLR, CET, XFG, safe-linking) aşmasını gösteriyor.
3. **Modern hafifletmeler çubuğu yükseltir ama riski ortadan kaldırmaz**: CET shadow stack ve safe-linking gibi teknolojiler istismarı zorlaştırsa da kararlı saldırganlar bypass bulmaya devam ediyor.
4. **Kök nedenler benzer, bağlamlar farklıdır**: Stack, heap ve UAF açıkları ortak kök nedenleri paylaşır (yetersiz sınır kontrolü, yaşam süresi yönetimi) ama farklı istismar teknikleri gerektirirler.
5. **Eski bileşenler savunmasız kalmaya devam ediyor**: Ofis ayrıştırıcıları ve arşiv işleyicilerdeki yıllar önceki açıklar, yavaş yamalama nedeniyle istismar edilmeye devam ediyor.

### Tartışma Soruları

1. Bugün ele alınan bellek bozulması açık sınıfları arasında hangi ortaklıkları görüyorsunuz?
2. Bellek güvenli dilleri üzerine onlarca yıllık araştırmaya rağmen bellek bozulması açıkları neden varlığını sürdürüyor?
3. Stack, heap ve UAF açıklarının istismar teknikleri arasında nasıl farklar var?
4. Her örnekte hangi savunma mekanizmaları aşıldı ve bu, istismar hafifletmelerinin mevcut durumu hakkında bize ne söylüyor?
5. Referans sayımı hataları use-after-free koşullarına nasıl yol açar ve neden özellikle tespit etmeleri zordur?
6. Bilgi sızıntıları (OOB okumaları ve başlatılmamış bellek gibi) modern istismar zincirlerinde hangi rolü oynar?

## Gün 2: Mantık Açıkları ve Yarış Koşulları

- **Hedef**: Bellek bozulması gerektirmeyen ama aynı derecede tehlikeli olabilen mantık açıklarını anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - Andrew Hoffman - "Web Application Security, 2nd Edition" - Bölüm 18: "Business Logic Vulnerabilities"
    - [PortSwigger Logic Flaws](https://portswigger.net/web-security/logic-flaws)
  - _Çevrimiçi Kaynaklar_:
    - [Time-of-check Time-of-use (TOCTOU) Açıkları](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use)
    - [Microsoft: Yarış Koşullarından Kaçınma](https://learn.microsoft.com/en-us/windows/win32/sync/synchronization-and-multiprocessor-issues)
  - _Kavramlar_:
    - Yarış koşulları ve nedenleri
    - TOCTOU (Time-of-Check Time-of-Use) açıkları
    - Double-fetch açıkları
    - Kimlik doğrulama ve yetkilendirmedeki mantık açıkları

### Yarış Koşulları (Race Conditions)

**Nedir**: Yazılımın davranışı, olayların — örneğin iş parçacıklarının yürütülme sırasının — göreli zamanlamasına bağlı olduğunda yarış koşulu oluşur. Birden fazla iş parçacığı veya süreç paylaşılan kaynaklara uygun senkronizasyon olmadan eriştiğinde saldırgan, zamanlamayı manipüle ederek beklenmedik davranış yaratabilir.

**Yaygın Desenler**:

1. **Dosya Sistemi Yarış Koşulları**: Bir dosyanın izinlerini kontrol et, sonra aç (saldırgan kontrol ile açma arasında dosyayı değiştirir).
2. **Double-Fetch**: Çekirdek kullanıcı modu belleğini iki kez okur; saldırgan iki okuma arasında onu değiştirir.
3. **Senkronizasyon Yapıları**: Kilitlerin, mutex'lerin veya atomik işlemlerin eksik ya da hatalı kullanımı.

**Gerçek Dünya Bağlamı - Windows TOCTOU Yarış Koşulu (CVE-2024-26218)**:

- **Hata Deseni**: Windows çekirdeğindeki bir TOCTOU (Time-of-Check Time-of-Use) yarış koşulu, saldırganın çekirdek kaynaklarının doğrulanması ile kullanılması arasındaki zamanlamada bir aralık istismar etmesine izin veriyordu. Açık, çekirdeğin izinleri veya kaynak durumlarını kontrol edip sonraki işlemi atomik olarak gerçekleştirmemesiyle oluşuyordu; yarışan bir iş parçacığı, kontrol ile kullanım arasında kaynak durumunu değiştirebiliyordu.
- **Saldırı**:
  1. **Kontrol Aşaması**: Çekirdek kaynak izinlerini/durumunu doğrular (örn. dosya erişim hakları, nesne sahipliği).
  2. **Yarış Aralığı**: Saldırganın iş parçacığı kaynak durumunu değiştirir (örn. nesneyi değiştirir, izinleri değiştirir).
  3. **Kullanım Aşaması**: Çekirdek, artık değişmiş kaynak üzerine özgün doğrulanmış durumu varsayarak işlem yapar.
  4. **Sonuç**: Yüksek ayrıcalıklı kaynaklar üzerinde işlem yaparak ayrıcalık yükseltme.
- **Etki**: Düşük ayrıcalıklı kullanıcıdan SYSTEM'e yerel ayrıcalık yükseltme. CVSS puanı: 7.7 (YÜKSEK). Windows 10, Windows 11 ve Windows Server 2019/2022 sistemlerini etkiledi. Nisan 2024'te yamalandı (Microsoft Patch Tuesday).
- **Neden Düzeltmesi Zor**: Atomik kontrol-ve-kullanım işlemleri, karmaşık çekirdek alt sistemlerinde uygun kilitleme mekanizmaları veya kontrol edilen durumun kullanılan durumla eşleşmesini sağlamak için savunmacı kopyalama gerektirir. Birçok çekirdek işlemi, eşzamanlı değişikliği hiç düşünmeden sıralı yürütme varsayar.

### Time-of-Check Time-of-Use (TOCTOU)

**Nedir**: TOCTOU, bir koşulun kontrol edilmesi ile sonucun kullanılması arasında boşluk olan belirli bir yarış koşulu türüdür. Bu boşluk sırasında koşul değişebilir ve kontrolü geçersiz kılabilir.

**Klasik Örnek - Sembolik Bağlantı (Symlink) Saldırıları**:

```
1. Program /tmp/important_file yazmak için güvenli mi diye kontrol eder
2. [YARIŞ ARALIĞI] Saldırgan sembolik bağlantı oluşturur: /tmp/important_file -> /etc/passwd
3. Program /tmp/important_file üzerine yazar (artık gerçekte /etc/passwd)
```

**Gerçek Dünya Etkisi**:

- **Ayrıcalık Yükseltme**: Ayrıcalıklı programlardaki TOCTOU açıkları, ayrıcalıksız kullanıcıların korumalı dosyaları değiştirmesine izin verebilir.
- **Güvenlik Kontrollerini Aşma**: Kimlik doğrulama veya yetkilendirme kontrolleri, kaynak kontrol ile kullanım arasında değişirse aşılabilir.
- **Veri Bozulması**: Beklenmedik dosya değişiklikleri sistem durumunu bozabilir.

**Yeni Örnek - 7-Zip Symlink Path Traversal (CVE-2025-11001/11002)**:

- **Hata**: ZIP çıkarma işleminde sembolik bağlantı hedeflerinin hatalı doğrulanması, hazırlanmış sembolik bağlantılar yoluyla dizin geçişine (directory traversal) izin veriyordu; amaçlanan çıkarma dizininin dışına yazma sağlıyordu.
- **Saldırı**: Kötücül bir arşiv, hassas yollara çözümlenen sembolik bağlantılar gömer; çıkarıldığında dosyalar rastgele konumlara yazılır ve hedef yola bağlı olarak kod yürütme senaryolarını mümkün kılar.
- **Etki**: Rastgele dosya yazma; kullanıcı bağlamında potansiyel RCE'ye götürür.
- **Düzeltme**: Güncellemeler, hedef dizinin dışına geçişi önlemek için çıkarma sırasındaki sembolik bağlantı dönüşümünü ve doğrulama mantığını düzeltti.

### Double-Fetch Açıkları

**Nedir**: Çekirdek kodu, kullanıcı modu belleğini iki okuma arasında değişmeyeceğini varsayarak iki kez okuduğunda double-fetch oluşur. Birden fazla iş parçacığıyla çalışan bir saldırgan, belleği ilk okumadan sonra ama ikinci okumadan önce değiştirerek çekirdek kodunun tutarsız veri üzerinde işlem yapmasına yol açabilir.

**Vaka Çalışması - CVE-2023-4155 (Linux KVM AMD SEV Double-Fetch)**:

- **Hata**: Linux çekirdeğinin KVM (Kernel-based Virtual Machine) AMD Secure Encrypted Virtualization (SEV) uygulamasındaki bir double-fetch yarış koşulu. Birden fazla vCPU'ya sahip, SEV-ES veya SEV-SNP kullanan KVM misafirleri (guest), hipervizörün uygun senkronizasyon olmadan iki kez okuduğu paylaşılan misafir belleğini manipüle ederek açığı tetikleyebiliyordu.
- **Hata Deseni**: Hipervizördeki `VMGEXIT` işleyicisi, hangi işlemin gerçekleştirileceğini belirlemek için misafir kontrollü belleği okuyordu. Saldırgan, bu belleği ilk okuma (doğrulama) ile ikinci okuma (kullanım) arasında değiştirerek tutarsız davranış yaratabiliyordu.
- **Saldırı**:
  1. **İlk Okuma**: Hipervizör, VMGEXIT neden kodunu doğrulamak için misafir belleğini okur.
  2. **Yarış Aralığı**: Saldırganın vCPU iş parçacığı, neden kodunu içeren misafir belleğini değiştirir.
  3. **İkinci Okuma**: Hipervizör değiştirilmiş değeri okur ve doğrulanandan farklı bir işlemi yürütür.
  4. **Sonuç**: `VMGEXIT` işleyicisinin özyinelemeli çağrılması, stack taşmasına götürür.
- **Etki**: Hipervizörde stack taşması yoluyla hizmet reddi (DoS). Stack koruma sayfalarının olmadan (`CONFIG_VMAP_STACK`) çekirdek yapılandırmalarında potansiyel misafirden-makineye (guest-to-host) kaçış.
- **Düzeltme**: Linux çekirdeği yamaları, VMGEXIT neden kodunun bir kez okunup yerel bir değişkende saklanmasını sağlayarak uygun senkronizasyon ekledi ve double-fetch koşulunu önlendi. Özyinelemeli işleyici çağrısını önleyen kontroller eklendi.
- **Neden Düzeltmesi Zor**: Hipervizör kodunun misafir belleğini birden fazla kez okuduğu tüm konumların tespit edilmesi, misafir verisinin hipervizör belleğine bir kez kopyalanması ve sabit kopya üzerinde işlem yapılması gerektirir. Performans kaygıları, savunmacı kopyalamayı sanallaştırma sıcak yollarında pahalı kılar.

### Kimlik Doğrulama ve Yetkilendirmedeki Mantık Açıkları

**Nedir**: Kimlik doğrulama veya yetkilendirme kontrollerinin mantıksal akışındaki hatalar; saldırganın bellek bozulması istismar etmeden güvenlik sınırlarını aşmasına izin verir.

**Vaka Çalışması - CVE-2024-0012 (Palo Alto PAN-OS Kimlik Doğrulama Bypass'ı)**:

- **Hata**: Palo Alto Networks PAN-OS yazılımı, yönetim web arayüzünde bir kimlik doğrulama bypass açığı içeriyordu. Açık, kimliği doğrulanmamış bir saldırganın kimlik doğrulama kontrollerini tümüyle aşmasına ve hiçbir kimlik bilgisi vermeden yönetici ayrıcalıkları kazanmasına izin veriyordu. [POC](https://github.com/0xjessie21/CVE-2024-0012)
- **Saldırı**: PAN-OS yönetim web arayüzüne ağ erişimi olan bir saldırgan, kimlik doğrulama mantığını aşan özel hazırlanmış istekler gönderebilirdi. Kimlik bilgisi veya kullanıcı etkileşimi gerekmiyordu — saldırgan, kimlik doğrulama kodundaki açığı istismar ederek doğrudan yönetici erişimi kazanabilirdi.
- **Etki**: Kimliği doğrulanmamış uzak saldırganların PAN-OS yönetici ayrıcalıkları kazanmasını sağlayan tam kimlik doğrulama bypass'ı. Bu, saldırganlara yönetimsel işlemler yapma, güvenlik duvarı yapılandırmasını bozma, hassas verileri çekme veya daha fazla istismar için CVE-2024-9474 gibi diğer açıklarla zincirleme fırsatı sağladı.
- **Düzeltme**: Palo Alto, 10.2.12, 11.0.6, 11.1.5 ve 11.2.4 sürümlerinde (Kasım 2024) kimlik doğrulama doğrulama mantığını düzelten yamalar yayımladı. Ayrıca Palo Alto, katmanlı savunma önlemi olarak yönetim arayüzü erişiminin yalnızca güvenilir iç IP adresleriyle sınırlandırılmasını önerdi.
- **Neden Önemli**: Kimlik doğrulama ve yetkilendirmedeki mantık açıkları; ayrıcalık yükseltmeye (kullanıcının admin olması), yatay ayrıcalık yükseltmeye (A kullanıcısının B kullanıcısının verilerine erişmesi) veya kimlik doğrulama bypass'ına (kimlik bilgisi olmadan erişim) götürebilir — hiçbiri bellek bozulması gerektirmez. Eksik kontroller, durum karışıklığı, parametre kurcalama ve oturum yönetimi hataları yaygın desenlerdir. Bu açık, ağ cihazlarındaki kimlik doğrulama mantığı açıklarının bellek bozulması istismarı olmadan tam sistem ele geçirmeyi nasıl sağlayabileceğini gösteriyor.

### Arbitrary Write (Write-What-Where)

**Nedir**: Saldırgan, kontrol edilmiş bir değeri kontrol edilmiş bir adrese yazabilir.

**Vaka Çalışması - CVE-2024-21338 (Windows AppLocker Sürücüsü Rastgele Fonksiyon Çağrısı → Arbitrary Write)**:

- **Hata**: Windows AppLocker sürücüsünde (appid.sys), kontrol kodu `0x22A018` olan IOCTL işleyicisinde bir açık vardı; yerel servis ayrıcalıklarına sahip bir saldırganın kontrol edilmiş argümanlarla rastgele çekirdek fonksiyon işaretçilerini çağırmasına izin veriyordu. IOCTL, çekirdek fonksiyon işaretçilerini dosya işlemleri için kabul edecek şekilde tasarlanmıştı ama uygun doğrulama olmadan kullanıcı alanından erişilebilir kalmıştı. [POC](https://github.com/hakaioffsec/CVE-2024-21338)
- **Saldırı**: Saldırgan, yerel servis hesabını taklit edip `\Device\AppId` cihazına kötücül fonksiyon işaretçileri içeren özel hazırlanmış bir IOCTL isteği gönderebilirdi. Doğru gadget fonksiyonunu seçerek belli bir rastgele çekirdek adresine 64 bitlik kopyalama yapabilirdi — özellikle geçerli iş parçacığının `KTHREAD` yapısındaki `PreviousMode` alanını hedefliyordu. `PreviousMode`'u `KernelMode` (0) yaparak `NtReadVirtualMemory` ve `NtWriteVirtualMemory` gibi syscall'lerdeki çekirdek modu kontrollerini aşıyor ve kullanıcı modundan rastgele çekirdek okuma/yazma yetisi kazanabiliyordu.
- **Etki**: Yerel servis (veya taklit yoluyla admin) ayrıcalığından çekirdek seviyesinde rastgele okuma/yazmaya yerel ayrıcalık yükseltme. Bu yapı, sofistike FudModule rootkit'ine çekirdek nesnelerini doğrudan manipüle etmeyi (DKOM), güvenlik callback'lerini devre dışı bırakmayı, ETW telemetrisini körleştirmeyi ve PPL korumalı güvenlik süreçlerini askıya almayı sağladı.
- **Düzeltme**: Microsoft, Şubat 2024'te (Patch Tuesday) yayımladığı yamalarla IOCTL işleyicisine bir `ExGetPreviousMode` kontrolü ekledi ve kullanıcı modundan başlatılan IOCTL'lerin rastgele callback çağrısını tetiklemesini önlendi.
- **Neden Önemli**: Bu, geleneksel BYOVD (Bring Your Own Vulnerable Driver) tekniklerinin ötesinde sofistike bir evrimi temsil ediyor. Windows'un yerleşik sürücüsündeki bir sıfırıncı gün açığını istismar ederek saldırganlar, özel sürücü bırakmaya veya yüklemeye gerek duymayan gerçekten dosyasız (fileless) bir çekirdek saldırısı gerçekleştirdi. Arbitrary write yapısı (PreviousMode bozmasıyla elde edilen), ayrıcalık bitlerini çevirmek, fonksiyon işaretçilerini ezmeden veya güvenlik politikası verisini değiştirmek için kanonik bir tekniktir. Bu vaka, yetersiz girdi doğrulaması olan IOCTL işleyicilerinin — özellikle fonksiyon işaretçisi kabul edenler veya nesne karışıklığına izin verenler — çekirdek istismarı için güçlü yapılar sağlayabildiğini gösteriyor.

### Locking/RCU Yanlış Kullanımı

**Nedir**: Hatalı kilit sıralaması, eksik kilitler veya RCU'nun yanlış kullanımı; serbest bırakılmış nesneler üzerinde yarışlara götürür.

**Vaka Çalışması - CVE-2023-32629 (Linux Netfilter nf_tables Yarış Koşulu)**:

- **Hata**: Linux çekirdeğinin netfilter nf_tables alt sisteminde, toplu (batch) işlemler sırasında uygun kilitlenme olmamasından kaynaklanan bir yarış koşulu açığı vardı. Açık, işlem işleme kodunda oluşuyordu; nf_tables nesnelerine eşzamanlı erişim düzgün senkronize edilmediği için use-after-free koşullarına izin veriyordu. [POC](https://github.com/ThrynSec/CVE-2023-32629-CVE-2023-2640---POC-Escalation)
- **Saldırı**: `CAP_NET_ADMIN` yeteneğine sahip bir saldırgan (birçok dağıtımda ayrıcalıksız kullanıcı namespace'leri yoluyla edinilebilir), nf_tables kurallarını manipüle etmek için eşzamanlı netlink mesajları gönderip yarışı istismar edebiliyordu. Bu işlemlerin zamanlamasını birden fazla iş parçacığı arasında dikkatlice ayarlayarak, bir iş parçacığının bir nesneyi serbest bıraktığı sırada diğerinin hâlâ ona referans tuttuğu bir aralık yaratabiliyordu.
- **Etki**: Ayrıcalıksız kullanıcı namespace'lerinin etkin olduğu sistemlerde (Ubuntu, Debian, Fedora ve diğerlerinde varsayılan) ayrıcalıksız kullanıcıdan root'a yerel ayrıcalık yükseltme. Use-after-free yapısı, rastgele çekirdek okuma/yazma yetisi kazanmak için istismar edilebilirdi; tipik olarak süreç kimlik bilgilerini değiştirmek veya çekirdek fonksiyon işaretçilerini ezmek için kullanılır. 6.3.1'den (Mayıs 2023) önceki Linux çekirdeklerini etkiledi.
- **Düzeltme**: Linux çekirdeği 6.3.1, nf_tables toplu işlem işleme etrafına uygun kilit mekanizmaları ekledi, nesne yaşam sürelerini doğru izlemek için referans sayımı uyguladı ve paylaşılan netfilter veri yapılarına eşzamanlı erişim için atomik operasyonlar sağladı.
- **Neden Önemli**: Kilit ve RCU yanlış kullanımı, dosya sistemleri, ağ ve zamanlayıcılar gibi sıcak yollarda tekrarlanabilir UAF'ye ve bellek bozulmasına götürür. Hatalı kilit sıralaması, eksik kilitler ve RCU ihlalleri; eşzamanlılığın her yerde olduğu çekirdek kodunda özellikle tehlikelidir. Netfilter alt sistemi, karmaşıklığı ve eşzamanlı veri yapılarının yoğun kullanımı nedeniyle bu tür açıkların tekrar eden bir kaynağı olmaya devam ediyor.

### Önemli Çıkarımlar

1. **Mantık açıkları bellek bozulması gerektirmez**: Kimlik doğrulama bypass'ları, TOCTOU açıkları ve arbitrary write yapıları, geleneksel bellek bozulması kadar etkili olabilir.
2. **Eşzamanlılık hataları sofistike istismarları mümkün kılar**: Double-fetch, yarış koşulları ve kilit yanlış kullanımı; yeniden üretmeleri zor olsa da zamanlama kontrol edildiğinde güvenilir istismar sağlar.
3. **Arbitrary write en üst düzey yapıdır**: IOCTL işleyicileri, PreviousMode bozması veya RCU yanlış kullanımı yoluyla elde edilirse; rastgele çekirdek yazması ayrıcalık yükseltmeyi, güvenlik callback'lerinin devre dışı bırakılmasını ve rootkit kurulumunu mümkün kılar.
4. **Kullanıcı namespace'leri saldırı yüzeyini genişletir**: Birçok çekirdek açığı (netfilter, io_uring), kullanıcı namespace'leri `CAP_NET_ADMIN` gibi yetenekler verdiğinde ayrıcalıksız bağlamlardan istismar edilebilir.
5. **Savunma atomik işlemler gerektirir**: TOCTOU açıkları, kontrol-et-sonra-kullan desenlerinin zorunlu olarak yarışlı olduğunu gösteriyor; atomik kontrol-ve-kullanım işlemleri, uygun kilitleme ve savunmacı kopyalama şarttır.

### Tartışma Soruları

1. Double-fetch açıkları geleneksel TOCTOU yarış koşullarından nasıl farklıdır ve hipervizör bağlamlarında özellikle tehlikeli yapan nedir?
2. Kimlik doğrulama mantık açıklarının istismar karmaşıklığını çekirdek yarış koşullarıyla karşılaştırın. Hangisi daha güvenilir istismar sağlar ve neden?
3. CVE-2024-21338'te (PreviousMode bozması yoluyla) elde edilen arbitrary write yapısı, geleneksel buffer overflow tabanlı arbitrary write'tan nasıl farklıdır ve saldırganlara ne avantaj sağlar?
4. Kullanıcı namespace'leri CVE-2023-32629 gibi çekirdek açıklarının istismar edilebilirliğinde hangi role sahiptir ve dağıtımlar varsayılan ayrıcalıksız namespace politikalarını gözden geçirmeli midir?

## Gün 3: Tip Karışıklığı, Integer ve Ayrıştırıcı Açıkları

- **Hedef**: Tip uyuşmazlıklarının ve integer aritmetik hatalarının istismar edilebilir koşullara nasıl götürdüğünü anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - Enrico Perla ve Massimiliano Oldani - "A Guide to Kernel Exploitation" - Bölüm 2: "a Taxonomy of Kernel Vulnerabilities"
    - [CWE-190: Integer Overflow or Wraparound](https://cwe.mitre.org/data/definitions/190.html)
    - [CWE-843: Type Confusion](https://cwe.mitre.org/data/definitions/843.html)
  - _Çevrimiçi Kaynaklar_:
    - [Understanding Type Confusion Vulnerabilities](https://hackingportal.github.io/Type_Confusion/type_confusion.html)
    - [Type Confusion in Kernel Driver](https://whiteknightlabs.com/2025/07/08/understanding-type-confusion-in-kernel-driver/)
  - _Kavramlar_:
    - Tip sistemleri ve tip güvenliği
    - JIT derleme ve tip karışıklığı
    - Integer taşma (overflow), eksilme (underflow) ve kesme (truncation)
    - Signed/unsigned karışıklığı

### Tip Karışıklığı (Type Confusion) Açıkları

**Nedir**: Tip karışıklığı, bir programın bir nesneyi beklenenden farklı bir tip olarak işlemesiyle oluşur. Dinamik tipli dillerde, güvensiz tip dönüşümlerinde (cast) veya nesne tipleri hakkında yanlış varsayımlar yapan JIT derleyicilerinde olabilir.

**Neden Tehlikelidirler**:

- Farklı tipteki nesnelerin bellek yerleşimleri farklıdır
- A tipini B tipi gibi işlemek dahili işaretçileri açığa çıkarabilir, meta veriyi bozabilir veya rastgele okuma/yazma yapıları sağlayabilir
- JIT derleyicilerinde tip karışıklığı, sandbox korumalarını aşabilir

**Gerçek Dünya Örneği - CVE-2024-7971 (V8 TurboFan Tip Karışıklığı)**:

**Arka plan**: V8, Chrome, Edge ve Node.js'i güçlendiren JavaScript motorudur. TurboFan, V8'in optimize eden JIT derleyicisidir; çalışma zamanı tip bilgisine dayanarak JavaScript'i yüksek düzeyde optimize edilmiş makine koduna dönüştürür.

**Hata**: TurboFan'ın `CheckBounds` eleme optimizasyonu, JIT derlemesi sırasında dizi eleman tipleri hakkında yanlış varsayımda bulunuyordu. Polimorfik inline cache (birden fazla tipi işleyen kod için bir optimizasyon) ile karşılaştığında TurboFan, bazen etiketli işaretçileri (Heap nesneleri) SMI ile (Küçük Tam Sayılar, V8'in doğrudan integer temsili) karıştırıyordu. [POC](https://github.com/mistymntncop/CVE-2024-7971)

**Saldırı**:

1. **Tip Karışıklığı Kurulumu**: Karışık `SMI`/`HeapNumber` dizisi üzerinde spekülatif optimizasyon tetikleyen polimorfik inline cache içeren JavaScript hazırla.

   ```javascript
   // Simplified concept (not actual exploit):
   let arr = [1, 2, 3]; // SMI array
   arr[0] = 1.5; // Now mixed SMI and HeapNumber
   // TurboFan optimizes assuming one type, confusion occurs
   ```

2. **Yapı İnşası**: Tip karışıklığı, kontrol edilmiş bir backing store işaretçisiyle sahte bir JSArray oluşturmayı mümkün kıldı.

3. **Bellek Bozulması**: Sahte dizinin `length` alanını bozarak saldırgan, buffer dışı okuma/yazma yetisi kazandı.

4. **Sandbox Kaçışı**: Kod yürütmeyi WASM RWX (okuma-yazma-yürütme) sayfasına pivot yaparak shellcode çalıştırın; böylece V8'in sandbox'ı aşılır.

**Aşılan Hafifletmeler**:

- **V8 Sandbox (Pointer Compression)**: V8 sandbox'ı, JavaScript nesnelerini yerel (native) bellekten izole eder. Saldırgan bunu pointer compression yapılarını kullanarak aştı.
- **CFI (Control-Flow Integrity)**: JIT ile üretilen kod genellikle CFI kontrollerinden muaftır; saldırganın rastgele kod çalıştırmasına izin verir.

**Düzeltme**: V8, optimizasyon geçişleri sırasında tip bilgisini doğru izlemek için `CheckBounds` eleme mantığını yamaladı.

**Neden Önemli**: Tarayıcı istismarı, saldırganlar için yüksek değerli bir hedeftir. JIT derleyicilerindeki tip karışıklığı yaygın bir açık sınıfıdır ve yeni varyantları düzenli olarak bulunur.

### JIT Derleyicisi İstismarı Kavramları

**JIT Derlemesi Hakkında Arka Plan**:

- JIT derleyicileri çalışma zamanı davranışını gözlemler ve optimize edilmiş makine kodu üretir
- Tip çıkarımı ve profilleme temelinde varsayımlarda bulunurlar
- Varsayımlar bozulduğunda ama derleyici bunu düzgün işleyemediğinde hatalar ortaya çıkar

**Yaygın JIT Açık Desenleri**:

1. **Tip Karışıklığı**: Yanlış optimizasyonlara götüren hatalı tip çıkarımı
2. **Sınır Kontrolü Eleme**: Yanlış varsayımlara dayanarak güvenlik kontrollerinin kaldırılması
3. **Kayıt Tahsisi (Register Allocation) Hataları**: Veri bozulmasına götüren hatalı kayıt kullanımı
4. **Inline Cache Zehirlenmesi**: Önbelleğe alınmış tip bilgisinin manipüle edilmesi

**Tip Karışıklığından İnşa Edilen İstismar Yapıları**:

- **addrof**: Nesne adreslerini sızdır (ASLR bypass için bilgi sızıntısı)
- **fakeobj**: Kontrol edilmiş yapıya sahip sahte nesneler oluştur (tip karışıklığı)
- **rastgele okuma/yazma**: Herhangi bir bellek konumuna buffer dışı erişim
- **kod yürütme**: RWX sayfalarına pivot yap veya kod işaretçilerini boz

### Integer Taşma, Eksilme ve Kesme

**Nedirler**:

- **Taşma (Overflow)**: Maksimum değeri aşmak (örn. `INT_MAX + 1`, `INT_MIN`'e döner)
- **Eksilme (Underflow)**: Minimum değerin altına düşmek (örn. işaretsizde `0 - 1`, `UINT_MAX` olur)
- **Kesme (Truncation)**: Büyük tip'ten küçük tipe dönüştürmede veri kaybetmek (örn. `(uint32_t)0x100000000`, `0` olur)

**Neden Tehlikelidirler**:
Integer hataları sık sık bellek bozulmasına götürür çünkü integer'lar şunlar için kullanılır:

- Bellek tahsisinde buffer boyutları
- Döngü sayaçları ve dizi indeksleri
- Uzunluk kontrolleri ve sınır doğrulaması

**Yaygın İstismar Deseni**:

```c
// Vulnerable code pattern:
size_t size = user_controlled_value1 + user_controlled_value2;  // Overflow!
char *buf = malloc(size);  // Allocates small buffer due to wrap-around
memcpy(buf, user_data, original_large_size);  // Heap overflow
```

**Vaka Çalışması - CVE-2024-38063 (Windows TCP/IP Integer Underflow RCE)**:

- **Hata**: Windows TCP/IP yığını, IPv6 paket işleme kodunda kritik bir integer underflow açığı içeriyordu. Bozuk uzantı başlıkları içeren özel hazırlanmış IPv6 paketleri işlerken TCP/IP sürücüsü (tcpip.sys), integer eksilmeye götürebilen aritmetik işlemler yapıyordu; bu da buffer dışı bellek erişimine yol açıyordu. Açık, paket parçaları için buffer boyutları hesaplanırken IPv6 paket yeniden birleştirmesi (reassembly) sırasında oluşuyordu.
- **Saldırı**: Kimliği doğrulanmamış uzak bir saldırgan, ağ üzerinden savunmasız bir Windows sistemine özel hazırlanmış IPv6 paketleri gönderebilirdi. Bozuk paketler, paket yeniden birleştirmesi veya uzantı başlığı işlenmesi sırasında integer eksilme tetikler, çekirdek belleğinde buffer taşması yaratırdı. Saldırı dizisi:
  1. Belirli uzantı başlığı yapılandırmalarıyla IPv6 paketleri hazırla
  2. Boyut hesaplarında eksilmeyi tetikle (örn. `size = header_length - offset` burada `offset > header_length`)
  3. Eksilen değer, büyük bir işaretsiz tam sayıya döner (örn. -1, 0xFFFFFFFF olur)
  4. Çekirdek, sarılmış değerin bir sınıra modülüsüne dayanarak küçük bir buffer ayırır
  5. Sonraki kopyalama işlemi özgün büyük boyutu kullanır, heap taşması yaratır
  6. Heap taşması, çekirdek bellek bozulmasına ve RCE'ye götürür
- **Etki**: Etkilenen Windows sistemlerinde SYSTEM ayrıcalıklarıyla Uzaktan Kod Yürütme. CVSS puanı: 9.8 (Kritik). Windows 10 (1507'den 22H2'ye kadar tüm sürümler), Windows 11 (21H2, 22H2, 23H2, 24H2) ve Windows Server 2008'den 2022'ye kadar olan sürümleri etkiledi. Açık özellikle tehlikeliydi çünkü:
  - Ağ üzerinden kimlik doğrulamasız erişilebilir
  - Kullanıcı etkileşimi gerektirmiyor
  - Çekirdek seviyesinde kod yürütme
  - IPv6 etkin olan varsayılan Windows yapılandırmalarını etkiliyor
  - Potansiyel olarak solucanlaşabilir (SMBGhost gibi otomatik yayılabilir)
- **Düzeltme**: Microsoft, Ağustos 2024'te (KB5041580, KB5041585, KB5041587 içeren Patch Tuesday KB güncellemeleri) IPv6 paket işlemeye uygun sınır kontrolleri ekledi ve TCP/IP yığınındaki integer aritmetik işlemleri eksilme koşullarını önlemek üzere düzeltti. Düzeltme, tüm çıkarma işlemlerinin kullanımdan önce eksilmeyi kontrol etmesini sağladı.
- **Neden Önemli**: Bu, ağ protokol ayrıştırıcılardaki integer eksilmenin kritik RCE açıklarına nasıl götürebileceğini gösteriyor. Açık, güvenilmeyen ağ girdisini işleyen temel ağ kodunu etkiledi; SMBGhost (CVE-2020-0796) ve EternalBlue'ya benzer solucanlaşabilir exploitler için başlıca hedef oldu. Sınır kontrol yükünün çoğu zaman minimize edildiği performans kritik çekirdek kodunda güvenli integer aritmetiğinin sürdürülen zorluğunu vurguluyor. Açık ayrıca, integer eksilmenin taşma kadar tehlikeli olduğunun kanıtıdır: işaretsiz bir hesaplama eksilere gittiğinde devasa bir pozitif değere döner (örn. 32 bit'te 0 - 1 = 0xFFFFFFFF), boyut sınırlarını geçersiz kılar ve aşırı tahsis veya buffer taşmasına yol açar.

### Signed vs. Unsigned Integer Açıkları

**Sorun**: C/C++, signed ve unsigned integer'lar arasında geliştiricileri şaşırtabilecek karmaşık kurallara uyarak örtülü dönüşümler yapar.

**Vaka Çalışması - CVE-2024-47606 (GStreamer Signed-to-Unsigned Integer Underflow)**:

- **Hata**: GStreamer çoklu ortam çerçevesinde, `qtdemux.c` içindeki `qtdemux_parse_theora_extension` fonksiyonunda bir signed-to-unsigned integer dönüşüm açığı vardı. Açık, bir `gint` (signed integer) boyut değişkeninin negatife eksilmesiyle (örn. -6; 32 bit temsilde 0xFFFFFFFA) oluşuyordu; bu değer daha sonra örtülü olarak işaretsiz 64 bit integer'a dönüştürülüyordu ve 0xFFFFFFFFFFFFFFFA oluyordu. Bu devasa değer, bellek tahsisi için `gst_buffer_new_and_alloc` fonksiyonuna gönderiliyordu.
- **Saldırı**: Saldırgan, signed integer eksilme tetiklemek için tasarlanmış özel yapılandırılmış Theora uzantı verisi içeren kötücül bir MP4/MOV medya dosyası hazırlayabilirdi. Saldırı akışı:
  1. Kötücül medya dosyası, kurcalanmış boyut alanları içeren Theora uzantısı barındırır
  2. `qtdemux_parse_theora_extension`, boyutu signed aritmetikle hesaplar
  3. Hesaplama eksilir: `size = field1 - field2` burada `field2 > field1`, sonuç negatif değer (örn. -6)
  4. Negatif 32 bit değer (0xFFFFFFFA), 64 bit işaretsiz değere dönüştürülür (0xFFFFFFFFFFFFFFFA)
  5. `gst_buffer_new_allocate` → `_sysmem_new_block`, bu devasa boyuta hizalama/başlık ekler
  6. Ekleme, `slice_size` değişkeninin taşmasına yol açar ve küçük bir değere geri döner (0x89 bayt)
  7. Devasa istenen boyuta rağmen yalnızca 0x89 bayt tahsis edilir
  8. `gst_buffer_fill` içindeki sonraki `memcpy`, büyük veriyi minicik buffer'a kopyalar
  9. Buffer taşması, `GstMapInfo` yapısını ezer ve fonksiyon işaretçilerini bozar
  10. `gst_memory_unmap`, bozulan `mem->allocator->mem_unmap_full` fonksiyon işaretçisini çağırır
  11. Fonksiyon işaretçisi ele geçirme ile rastgele kod yürütme sağlanır
- **Etki**: Kötücül medya dosyalarını işlerken uzaktan kod yürütme.
  - GStreamer sayısız uygulama tarafından kullanılır (GNOME, KDE, Firefox, Chrome, VLC türevleri)
  - Medya dosyaları yaygın paylaşılır ve otomatik işlenir
  - İstismar, güvenilir bir fonksiyon işaretçisi ele geçirme yapısı sağlar
  - Hem masaüstünü hem gömülü sistemleri (akıllı TV'ler, IoT cihazları) etkiler
- **Düzeltme**: GStreamer 1.24.10 (Aralık 2024), şunları yaparak açığı kapattı:
  - Signed değerleri unsigned'a dönüştürmeden önce negatif değerler için açık kontroller ekledi
  - Eksilmeyi algılayan güvenli integer aritmetik kullandı
  - Bellek tahsisinden önce boyut hesaplarını doğruladı
  - Tüm Theora uzantı ayrıştırmada sınır kontrolü uyguladı
- **Neden Önemli**: Bu, signed-to-unsigned dönüşüm açıklarından (CWE-195) ders kitabı örneğidir. C/C++'ta signed ve unsigned integer'lar arasındaki örtülü dönüşümler, geliştiricilerin sık sık yanlış anladığı karmaşık kurallara uyar:
  - Negatif signed integer'lar, dönüştürüldüklerinde devasa pozitif unsigned değerlere dönerler
  - Bit deseni korunur ama yorumlanması değişir
  - Derleyiciler, bu tehlikeli dönüşümler hakkında sık sık uyarı üretmezler
  - Sorun, çıkarma işleminin negatiflere gidebildiği boyut hesaplarında özellikle yaygındır

  Açık, integer hatasından kod yürütmeye tam exploit zincirini gösteriyor: eksilme → tip karışıklığı → tahsis uyumsuzluğu → heap taşması → yapı bozması → fonksiyon işaretçisi ele geçirme. Güvenlik kritik kodda signed ve unsigned aritmetiğini karıştırmanın neden tehlikeli olduğunun etkili bir öğretici örneğidir.

### Ayrıştırıcı (Parser) Açıkları

**Nedir**: Ayrıştırıcılar, yapılandırılmış veriyi (dosyalar, ağ protokolleri vb.) programın dahili temsiline dönüştürür. Karmaşıklıkları, onları fuzzing ve istismar için başlıca hedef yapar.

**Ayrıştırıcılar Neden Savunmasızdır**:

1. **Karmaşıklık**: Çok sayıda uç durum, isteğe bağlı alan, iç içe yapıyı işlemek
2. **Performans ve Güvenlik Takasları**: Optimizasyonlar sık sık güvenlik kontrollerini atlar
3. **Eksik Şartnameler**: Gerçek dünya verisi her zaman RFC şartnameleriyle eşleşmez
4. **Eski Uyumluluk**: Eski, bozuk uygulamaları desteklemek hatalar getirir

**Yaygın Ayrıştırıcı Açık Sınıfları**:

**Ağ Protokol Ayrıştırıcıları**:

**QUIC / HTTP/3**:

- **Saldırı Yüzeyi**: Birleştirilmiş çerçeveler (frames), sıra dışı/zamanlama uç durumları
- **Açık Tipleri**: Çerçeve uzunluğu ayrıştırmada integer taşmaları, durum makinesi karışıklığı
- **Referans**: RFC 9000 (QUIC), RFC 9114 (HTTP/3)

**HTTP/2**:

- **Saldırı Yüzeyi**: Akış (stream) durum makinesi, akış kontrolü
- **Açık Tipleri**: Akış kontrolünde integer uç durumları, akış desenkronizasyonu
- **Yaygın Hatalar**: Eksik max-stream kontrolleri, hatalı GOAWAY işleme
- **Referans**: RFC 7540

**gRPC / Protobuf**:

- **Saldırı Yüzeyi**: Uzunluk kodlaması, tip zorlaması (coercion), FFI sınırları
- **Açık Tipleri**: Diller arası FFI'da uzunluk kesilmesi, map/liste zorlaması
- **Yaygın Hatalar**: Varint ayrıştırma hataları, özyinelemeli mesaj işleme

**GraphQL**:

- **Saldırı Yüzeyi**: Sorgu karmaşıklığı, girdi zorlaması, resolver özyinelemesi
- **Açık Tipleri**: Karmaşık sorgularla DoS, tip zorlama bypass'ı
- **Yaygın Hatalar**: Eksik derinlik sınırları, değişkenler yoluyla enjeksiyon

**Dosya Formatı Ayrıştırıcıları**:

**Resim Formatları** (PNG, JPEG, GIF, WebP):

- **Karmaşıklık**: Sıkıştırma algoritmaları, renk uzayları, meta veri yığınları (chunks)
- **Yaygın Hatalar**: Boyut hesaplarında integer taşmaları, açma (decompression) işleminde heap taşmaları
- **Tarihi Örnekler**: libpng chunk işleme, libjpeg progresif (progressive) kod çözme

**Belge Formatları** (PDF, Office, RTF):

- **Karmaşıklık**: Gömülü nesneler, makrolar, fontlar, şifreleme
- **Yaygın Hatalar**: Font ayrıştırıcı taşmaları, nesne akışı (object stream) işleme, makro yürütme
- **Saldırı Değeri**: Yüksek — kullanıcılar çoğu zaman şüphelenmeden açar

**Arşiv Formatları** (ZIP, RAR, 7z):

- **Karmaşıklık**: Sıkıştırma algoritmaları, şifreleme, dosya meta verisi
- **Yaygın Hatalar**: Path traversal, sembolik bağlantı saldırıları, açılmaya zorlama bombaları (decompression bomb)
- **Yeni Örnek**: 7-Zip sembolik bağlantı açığı (Gün 2'de ele alındı)

**Çoklu Ortam Ayrıştırıcıları** (MP4, AVI, MKV):

- **Karmaşıklık**: Çoklu codec desteği, konteyner formatları, altyazı işleme
- **Yaygın Hatalar**: Çerçeve boyutu hesaplarında integer taşmaları, codec'e özgü hatalar
- **Saldırı Vektörü**: Mesajlaşma platformlarında paylaşılan kötücül medya dosyaları

**Ağ Protokol Ayrıştırıcı Örneği:**

**Vaka Çalışması - CVE-2024-27316 (nghttp2 HTTP/2 CONTINUATION Frame DoS)**:

- **Hata**: nghttp2 HTTP/2 kütüphanesi (Apache httpd, nginx ve birçok sunucu tarafından kullanılır), CONTINUATION çerçevelerinin işlenmesinde bir açık içeriyordu. HTTP/2 şartnamesine (RFC 7540) göre HEADERS çerçeveleri, başlık verisi çok büyüdüğünde birden fazla CONTINUATION çerçevesine bölünebilir. Ancak nghttp2, CONTINUATION çerçeveleri boyunca birikmiş toplam başlık verisi boyutunu sınırlamadı. Saldırgan sınırsız sayıda CONTINUATION çerçevesi gönderebilirdi; her biri üst sınırı olmayan başlık buffer'ına veri ekleyerek sınırsız bellek tüketimine yol açardı.

- **Saldırı**: Saldırgan, savunmasız bir sunucuya HTTP/2 bağlantısı kurup şu saldırıyı yürütebilirdi:
  1. Yeni bir akış başlatmak için geçerli bir HEADERS çerçevesi gönder
  2. END_HEADERS bayrağını ayarlamadan durmadan CONTINUATION çerçeveleri gönder
  3. Her CONTINUATION çerçevesi, birikmiş başlık buffer'ına veri ekler
  4. Sunucu, alınan her CONTINUATION çerçevesi için daha fazla bellek ayırır
  5. Süreç, sunucu belleği tükene kadar tekrar eder
  6. Sunucu, OOM (Out of Memory) nedeniyle yanıt vermez olur veya çöker

  Saldırı çok verimliydi çünkü:
  - Tek bir TCP bağlantısı, sunucunun gigabaytlarca belleğini tükeltebilirdi
  - Saldırgandan çok düşük bant genişliği gerekirdi (küçük CONTINUATION çerçeveleri)
  - Kimlik doğrulaması veya özel yetki gerekmezdi
  - Saldırı birçok hız sınırlama mekanizmasını aşabilirdi

- **Etki**: Bellek tükenmesi yoluyla Hizmet Reddi. CVSS puanı: 7.5 (Yüksek). Etkilenenler:
  - 1.61.0'dan önceki nghttp2 kütüphanesi sürümleri
  - Apache HTTP Server 2.4.17 - 2.4.58 (HTTP/2 etkin olduğunda)
  - nghttp2 modülüyle nginx
  - nghttp2 kullanan büyük CDN'ler ve bulut yük dengeleyiciler
  - HTTP/2 kullanan sayısız web servisi ve API

  Gerçek dünya etkisi, açık Nisan 2024'te açıklandığında büyük web mülklerinde hizmet kesintilerini içeriyordu. Saldırganlar sunucuları asgari kaynaklarla çökertebilir veya yanıt vermez hale getirebilirdi; bu da DDoS saldırıları için cazip kılıyordu.

- **Düzeltme**: Birden fazla düzeltme dağıtıldı:
  - **nghttp2 v1.61.0** (Nisan 2024): Tüm CONTINUATION çerçeveleri boyunca birikmiş toplam başlık boyutu için `NGHTTP2_DEFAULT_MAX_HEADER_LIST_SIZE` sınırı ekledi (varsayılan 64 KB)
  - **Apache httpd 2.4.59** (Nisan 2024): Toplam başlık boyutunu sınırlamak için `H2MaxHeaderListSize` yönergesini uyguladı
  - Sunucular artık makul başlık birikme eşiklerini aşan bağlantıları reddediyor
  - Her HEADERS için CONTINUATION çerçevesi sayısını izleyen sayaçlar eklendi

- **Neden Önemli**: Bu açık, 2024'te keşfedilen daha geniş bir HTTP/2 protokol uygulama hatası sınıfının parçasıdır; örneğin:
  - **CVE-2023-44487** (HTTP/2 Rapid Reset): Akış oluşturma/iptal DoS'u
  - **CVE-2024-27316** (bu açık): CONTINUATION çerçevesi bellek tükenmesi
  - Farklı HTTP/2 uygulamaları genelinde birden fazla benzer sorun

  Açık, birkaç önemli güvenlik ilkesini gösteriyor:
  1. **Protokol Karmaşıklığı**: HTTP/2'nin akış çoğullamasıyla (multiplexing) çerçeve tabanlı tasarımı, kaynak tükenmesi açıklarına açık, karmaşık durum makineleri yaratır
  2. **Şartname Boşlukları**: RFC 7540, CONTINUATION çerçevesi birikiminde sınırlar öngörmedi; uygulamaları savunmasız bıraktı
  3. **Katmanlı Savunma**: Düzgün ayrıştırıcı uygulaması şunları gerektirir:
     - Çerçeve başına boyut sınırları (vardı)
     - Toplam birikmiş boyut sınırları (yoktu)
     - Çerçeve sayısı sınırları
     - Zamana dayalı sınırlar
  4. **Kaynak Muhasebesi**: Ayrıştırıcılar, ilgili işlemler genelinde yalnızca tekil işlemleri değil kaynak tüketimini izlemelidir
  5. **Fuzzing Sınırlılıkları**: Bu açık, yıllarca fuzzing'e dayandı çünkü geleneksel fuzzer'lar çökmelere odaklanır, kademeli kaynak tükenmesine değil

  Saldırı, meşru protokol mekanizmasını (CONTINUATION çerçeveleri) bozuk veriden ziyade istismar ettiği için özellikle etkilidir; bu da meşru büyük başlık kullanım senaryolarını bozmadan tespit etmeyi ve engellemeyi zorlaştırır.

### WebAssembly Çalışma Zamanı (Runtime) Açıkları

**Nedir**: WebAssembly (WASM) çalışma zamanları, tarayıcılarda ve bağımsız ortamlarda taşınabilir bytecode çalıştırır. Özünde, WASM bytecode'unu yer makine koduna çeviren ama sandboxing garantilerini sürdüren sofistike ayrıştırıcılardır ve JIT derleyicileriyle birlikte çalışır.

**Saldırı Yüzeyi**:

- **WASM JIT Optimizasyon Açıkları**: JavaScript JIT açıklarına benzer şekilde Wasmtime, Wasmer'da tip karışıklığı
- **WASI Sandbox Kaçışları**: Kaçış yolları sağlayan ana bilgisayar (host) çağrı arayüzleri
- **Bellek Modeli Açıkları**: Saldırı yüzeyini genişleten Typed-Func-Refs, GC, Tail-calls, Memory64 özellikleri
- **Kayıt Tahsisi Hataları**: Hatalı kod üretimine götüren derleyici backend hataları
- **Stack Map Üretimi**: Çöp toplama (garbage collection) için eksik veya hatalı meta veri

**Vaka Çalışması - CVE-2022-31146 (Wasmtime Eksik Stack Map Nedeniyle Use-After-Free)**:

- **Hata**: Wasmtime'ın kod üreteci (Cranelift), WebAssembly referans tiplerini (`externref`) kullanan fonksiyonlarda çalışma zamanı çöp toplamı için gerekli meta verinin (stack map) eksik kaldığı kritik bir hata içeriyordu. Cranelift'in 0.37.0 sürümünde `regalloc2` kayıt tahsiscisine geçişi sırasında, verimliliğin artırılması için "takma adlı sanal kayıtlar" (aliased virtual registers) kavramı tanıtıldı. Ancak takma ad çözümü, referans değerleri tutan sanal kayıt listesine yanlışlıkla uygulanmadı. Bu, `regalloc2`'nun referans tipli, canlı değerler içeren kayıtların aslında ölü olduğuna inanmasına yol açtı ve bu değerler için stack map'lerin üretilmemesiyle sonuçlandı. Çöp toplama gerçekleştiğinde toplayıcı, Wasm stack yerleşimlerinin GC yönetimli nesnelere canlı referansları olmadığını sanıp bunları erken geri alır ve serbest bırakırdı.

- **Saldırı**: Açığı tetiklemek için:
  1. Bir Wasmtime ana bilgisayarı, WebAssembly modülüne `null` olmayan bir `externref` değeri geçirir
  2. Wasm modülü referans tipi işlemlerini kullanır (örn. x86_64 üzerinde `table.get` veya `table.set`)
  3. Aktif Wasm yerleşimleri stack'teyken bir çöp toplama tetiklenir (yeterli `externref` etkinliği veya ana bilgisayardan açık bir GC isteği yoluyla)
  4. Eksik stack map'ler nedeniyle GC, canlı `externref` nesnelerini hatalı biçimde geri alır
  5. Fonksiyon çalışmaya devam eder ve serbest bırakılmış belleğe erişir
  6. Sonuç: Potansiyel rastgele kod yürütmeye izin veren use-after-free koşulu

- **Etki**: Wasmtime 0.37.0 - 0.38.1 sürümlerini (Mayıs-Temmuz 2022) etkileyen use-after-free açığı. Referans tipleriyle WebAssembly modülleri çalıştıran her gömülme (embedding) savunmasız olabilir. Hata şunlara yol açabilirdi:
  - Serbest bırakılmış GC nesnelerine erişirken bellek bozulması
  - Saldırgan, serbest belleğin içeriğini kontrol edebilirse rastgele kod yürütme
  - Tarayıcı bağlamlarında veya sunucu tarafı WASM ortamlarında sandbox kaçışı
  - Üretim WASM uygulamalarında çökme veya tanımsız davranış

  Açık özellikle sinsiydi çünkü bir performans optimizasyonu (kayıt tahsisci geçişi) sırasında tanıtıldı ve Wasmtime'ın GC ve stack map'ler için fuzz hedefi (`table_ops`) yanlışlıkla gerçek iş yapmadığı için fark edilmedi.

- **Düzeltme**: Wasmtime 0.38.2 (Temmuz 2022), takma ad çözümünü tüm sanal kayıtlara — referans değerleri tutanlar dahil — doğru biçimde uygulanacak şekilde düzeltti. Bu, `regalloc2`'nun doğru canlılık (liveness) bilgisi almasını ve referans tipleri kullanan tüm yerleşimler için doğru stack map'ler üretmesini sağladı. GC fuzz hedefinin gerçekten çöp toplama yürüteceğinden emin olmak için ek fuzzing iyileştirmeleri uygulandı.

- **Geçici Çözümler**: Hemen yükseltemeyen kullanıcılar şunları yapabilirdi:
  - `wasmtime::Config::wasm_reference_types(false)` yoluyla referans tipleri teklifini devre dışı bırakmak
  - Wasmtime 0.36.0 veya öncesine (regalloc2 öncesi) düşürmek

- **Neden Önemli**: Bu açık, WebAssembly çalışma zamanı güvenliğinin birkaç önemli yönünü gösteriyor:
  1. **Derleyici Backend Karmaşıklığı**: Modern JIT derleyicileri, ince hataların ciddi güvenlik sonuçları olabildiği girift kayıt tahsisi ve kod üretim mantığına sahiptir
  2. **GC Entegrasyon Çetrefilliği**: Referans tipleri ve çöp toplama, WASM çalışma zamanlarına önemli karmaşıklık ekler; üretilen kod ile çalışma zamanı arasında hassas koordinasyon gerektirir
  3. **Performans ve Güvenlik Takasları**: Kayıt takma adı gibi optimizasyonlar, dikkatle uygulanmazsa güvenlik açıkları getirebilir
  4. **Fuzzing Etkinliği Doğrulamaya Bağlıdır**: Fuzzing altyapısı olsa bile, fuzzer gerçekten hedeflenen kod yollarını yürütmezse açıklar varlığını sürdürebilir
  5. **Stack Map Doğruluğu Kritiktir**: Eksik veya hatalı stack map'ler, birçok dil çalışma zamanında (yalnızca WASM değil) GC ile ilgili açıkların yaygın bir kaynağıdır

### Önemli Çıkarımlar

1. **Tip güvenliği kritiktir**: Güçlü tip sistemleri olmayan veya güvensiz tip dönüşümü içeren diller tip karışıklığına yatkındır. Tarayıcılardaki JIT derleyicileri ve WASM çalışma zamanları tip varsayımları yapar; bu varsayımlar bozulduğunda istismar edilebilir koşullar doğar.
2. **JIT derleyicileri karmaşık saldırı yüzeyleridir**: Optimize eden derleyiciler (V8 TurboFan, Cranelift) tipler ve kayıt tahsisi hakkında varsayımlar yapar; bunlar yanlışsa istismar edilebilir koşullar doğar. Kayıt tahsisci geçişi gibi performans optimizasyonları bile ince güvenlik açıkları getirebilir.
3. **Integer hataları incedir ve her yerdedir**: Kod incelemesinde gözden kaçmaları kolaydır; çoğu zaman tetiklenmeleri için belirli girdi aralıkları gerekir ve boyut hesaplarında kullanıldıklarında bellek bozulmasına götürürler. Signed/unsigned karışıklığı özellikle tehlikelidir.
4. **Ayrıştırıcı karmaşıklığı açıklar üretir**: Ağ protokol ayrıştırıcıları (HTTP/2, QUIC), dosya formatı ayrıştırıcıları (resimler, belgeler, arşivler) ve medya ayrıştırıcıları güvenilmeyen girdiyi işler; integer taşmalara, sınır kontrolü başarısızlıklarına ve durum makinesi karışıklığına yatkındırlar.
5. **WASM çalışma zamanları özgün çetrefilliklerle karşı karşıya**: JIT derleme, çöp toplama ve sandboxing'in birleşimi karmaşık etkileşimler yaratır; kayıt tahsisindeki hatalar, stack map üretimi veya bellek modeli işleme, use-after-free ve sandbox kaçışlarına götürür.
6. **Savunma çok sayıda katman gerektirir**:
   - Güvenli integer kütüphaneleri (örn. C++ için SafeInt) ve sınır kontrollü işlemler
   - Derleyici uyarıları (`-Wformat-security`, `-Wuninitialized`) ve statik analiz
   - Çalışma zamanı kontrolleri ve sanitizer'lar (performans maliyetleri olsa da)
   - Dil düzeyinde çözümler (örn. Rust'ın tip sistemi ve integer taşma algılaması)
   - Ayrıştırıcıların ve JIT derleyicilerinin sürekli fuzzing'i
   - Tüm girdilerin düzgün doğrulanması, özellikle ayrıştırıcı durum makinelerinde

### Tartışma Soruları

1. Neden JIT derleyicileri (hem JavaScript motorları hem WASM çalışma zamanları) tip karışıklığına ve kayıt tahsisi açıklarına özellikle yatkındır? Optimize eden derleyicileri yorumlayıcılardan (interpreter) daha savunmasız yapan nedir?
2. Geliştiriciler güvenlik kritik kodda — özellikle buffer boyutları veya dizi indeksleri hesaplarken — integer aritmetiği nasıl güvenli yapabilir? Signed ve unsigned integer'ları karıştırmanın tuzakları nelerdir?
3. Integer işlemleri ve ayrıştırıcı doğrulamasını ele alırken performans ve güvenlik arasındaki takaslar nelerdir? Üretim sistemleri bu kaygıları nasıl dengeler?
4. Rust gibi modern diller integer taşması ve tip güvenliği sorunlarını nasıl çözer? Bu sorunlar onlarca yıllık farkındalığa rağmen C/C++'ta neden varlığını sürdürüyor?
5. Ayrıştırıcı açıkları neden farklı alanlarda (ağ protokolleri, dosya formatları, medya codec'leri) bu kadar yaygındır? Ayrıştırıcı hatalarına götüren ortak desenler nelerdir?
6. WebAssembly çalışma zamanı güvenliği, geleneksel yerel koda veya yorumlanan dillere göre neden özellikle çetrefillidir? Referans tipleri ve çöp toplama, WASM JIT derlemesini nasıl zorlaştırır?
7. Fuzzing, bugün ele alınan açık tiplerini (tip karışıklığı, integer hataları, ayrıştırıcı kusurları) keşfetmede ne kadar etkilidir? Bu açık sınıflarını bulmak için fuzzing'in sınırları nelerdir?

## Gün 4: Format String ve Enjeksiyon Açıkları

- **Hedef**: Kod ile verinin karışmasından doğan — özellikle format string hataları ve karmaşık ayrıştırıcılar — açıkları anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - Jon Erickson - "Hacking: The Art of Exploitation, 2nd Edition" - Bölüm 0x350: "Format Strings"
    - James Forshaw - "Attacking Network Protocols" - Bölüm 3: "Network Protocol Structures"
    - [OWASP Format String Vulnerability](https://owasp.org/www-community/attacks/Format_string_attack)
  - _Çevrimiçi Kaynaklar_:
    - [Exploiting Format String Vulnerabilities](https://cs155.stanford.edu/papers/formatstring-1.2.pdf)
    - [Use of Externally-Controlled Format String](https://cwe.mitre.org/data/definitions/134.html)
    - [The Fuzzing Book](https://www.fuzzingbook.org/)
  - _Kavramlar_:
    - Format string fonksiyonları ve tehlikeleri
    - Rastgele okuma ve yazma yapıları
    - Ayrıştırıcı karmaşıklığı ve açık yüzeyi
    - Protokol uygulama açıkları

### Format String Açıkları

**Nedir**: Format string açıkları, kullanıcı kontrollü verinin `printf`, `sprintf`, `fprintf`, `syslog` ve benzeri C/C++ fonksiyonlarına format string argümanı olarak geçilmesiyle oluşur.

**Temel Sorun**: Format fonksiyonları, sonraki argümanları yorumlamak için özel belirleyiciler (örn. `%s`, `%x`, `%n`) kullanır. Saldırgan format string'i kontrol ettiğinde şunları yapabilir:

1. `%s` ve `%x` belirleyicilerini kullanarak **rastgele bellek okuma**
2. `%n` belirleyicisini kullanarak **rastgele bellek yazma** (o ana kadar çıkarılan bayt sayısını bir işaretçiye yazar)
3. Geçersiz bellek erişimine yol açarak **programı çökertme**

**Nasıl Çalışırlar**:

**Güvenli Kullanım**:

```c
printf("%s", user_input);  // user_input is data, not format string
```

**Savunmasız Kullanım**:

```c
printf(user_input);  // user_input IS the format string - DANGEROUS!
```

**Gerçek Dünya Örneği - CVE-2023-35086 (ASUS Router Format String RCE)**:

**Arka plan**: ASUS RT-AX56U V2 ve RT-AC86U yönlendiriciler, web yönetim arayüzlerinde (httpd daemon) bir format string açığı içeriyordu.

**Hata**: `do_detwan_cgi` modülünün `logmessage_normal` fonksiyonu, kullanıcı kontrollü girdiyi herhangi bir sanitizasyon yapmadan `syslog()` çağrısında doğrudan format string olarak kullanıyordu:

```c
void logmessage_normal(char *user_input) {
    syslog(LOG_INFO, user_input);  // VULNERABLE!
}
```

**Saldırı** (Çok Aşamalı):

_Aşama 1 - Bilgi Sızıntısı_:

```
1. Attacker authenticates to router admin interface (or exploits auth bypass)
2. Sends HTTP request with format string: %p.%p.%p.%p
3. Router logs this to syslog, leaking stack addresses
4. %p directives reveal stack layout and defeat ASLR
5. Attacker maps out memory layout for reliable exploitation
```

_Aşama 2 - Rastgele Yazma_:

```
6. Attacker crafts format string with %n directive
7. Sends: %<offset>$<width>x%<target>$n
8. Overwrites function pointer or return address on stack
9. Redirects execution to attacker-controlled shellcode
10. Result: Remote Code Execution with root privileges
```

**Aşılan Hafifletmeler**:

- **ASLR**: Format string bilgi sızıntısıyla aşılır (%p belirleyicileri)
- **Stack Canaries**: Format string yazması, canary'ye dokunmadan dönüş adresini doğrudan ezebilir
- **Kimlik Doğrulama**: Başlangıçta yönetici erişimi gerekse de sonradan kimlik doğrulamasız istismar edilebileceği görüldü

**Düzeltme**: ASUS donanım yazılımı (firmware) güncellemeleri

```c
void logmessage_normal(char *user_input) {
    syslog(LOG_INFO, "%s", user_input);  // Safe - user input is data, not format
}
```

Ayrıca girdi doğrulaması uygulandı ve `-Wformat-security` derleyici uyarıları etkinleştirildi.

**Neden Önemli**: Gömülü cihazlardaki ve yönlendiricilerdeki format string açıkları özellikle tehlikelidir çünkü:

- Cihazlar çoğu zaman eski firmware çalıştırır
- Birçoğu internete açıktır (UPnP, uzak yönetim)
- Ele geçirme kalıcı ağ erişimi sağlar
- Cihazın tümüyle ele geçirilmesi için diğer açıklarla zincirlenebilir

### Uygulamaya Özgü Ayrıştırıcı ve Dosya İşleme

**Nedir**: Arşiv formatları, ofis belgeleri ve diğer web dışı dosya tipleri için ayrıştırıcılardaki açıklar. Bunlar, kötücül dosya paylaşımı yoluyla ilk erişim vektörleri sağlarlar.

**Vaka Çalışması - CVE-2023-38831 (WinRAR Arşiv Ayrıştırma RCE)**:

- **Hata**: WinRAR'ın arşiv işleme kodu, aynı adda bir klasör ve bir dosya içeren arşivleri hatalı biçimde işliyordu. Çıkarma sırasında WinRAR, kullanıcı arşivdeki klasör gibi görünen bir girişe çift tıkladığında bir dosyayı yürütmekle kandırılabiliyordu.
- **Saldırı**: Saldırgan, şu içeriğe sahip özel hazırlanmış bir RAR arşivi oluşturdu:
  1. Adı "document.pdf" olan ve kötücül yürütülebilir dosya barındıran bir klasör
  2. Adı "document.pdf" olan ve zararsız bir PDF barındıran bir dosya

  Kullanıcı WinRAR'daki girişe çift tıkladığında, PDF'i açmak yerine kötücül yürütülebilir dosya çıkarılıp çalıştırılırdı.

- **Etki**: Hazırlanmış arşivleri açarken kullanıcı ayrıcalıklarıyla uzaktan kod yürütme. Birden fazla tehdit aktörü grubu (ticaret firmaları, kripto para hedefleri) tarafından yaygın şekilde istismar edildi. 6.23 öncesi WinRAR sürümlerini etkiledi.
- **Düzeltme**: WinRAR 6.23, belirsiz dosya adı işlemeyi önleyen işleme mantığını düzeltti ve şüpheli arşiv yapıları için uyarılar ekledi.
- **Neden Önemli**: Arşiv ayrıştırıcıları (ZIP, RAR, 7z), e-posta ekleri ve dosya paylaşımı yoluyla ilk erişim için yaygın saldırı vektörleridir. Çıkarma işlemesindeki mantık hataları, geleneksel bellek bozulması hatalarını tamamlarlar.

**Belge/Formül Ayrıştırıcı Sorunları**:

**Vaka Çalışması Bağlamı - CVE-2023-21716 (Microsoft Word RTF Uzaktan Kod Yürütme)**:

- **Hata**: Microsoft Word'ün Zengin Metin Formatı (RTF) ayrıştırıcısında heap tabanlı bir buffer taşması açığı vardı. Özel hazırlanmış RTF belgelerini işlerken ayrıştırıcı, veriyi heap buffer'ına kopyalamadan önce font tablosu girişlerinin boyutunu düzgün doğrulamadı.
- **Saldırı**: Saldırgan, aşırı büyük font tablosu girişleriyle kötücül bir RTF belgesi hazırlayabilirdi. Kurban belgeyi Microsoft Word'de açtığında ayrıştırıcı, font işlenirken heap buffer'ını taşır ve bitişik bellek yapılarını bozardı.
- **Etki**: Kötücül bir RTF dosyası açarken kullanıcı ayrıcalıklarıyla uzaktan kod yürütme. Belgeyi açmak dışında kullanıcı etkileşimi gerekmiyordu.
- **Düzeltme**: Microsoft, Şubat 2023'te (KB5002289 ve ilgili güncellemeler) yayımladığı yamalarla RTF font tablosu ayrıştırıcısına uygun sınır kontrolleri ekledi ve güvenli buffer kopyalama işlemleri uyguladı.
- **Savunma**: Yamaları hemen uygulayın, güvenilmeyen belgeler için Office'i korumalı görünümde (Protected View) kullanın, e-posta eki filtreleme uygulayın ve mümkünse Microsoft Defender Application Guard'i etkinleştirin.
- **Neden Önemli**: Ofis takımlarındaki eski ayrıştırıcı bileşenleri, yaygın dağıtım ve yavaş yamalama döngüleri nedeniyle değerli hedefler olarak kalıyor. Belgelere dayalı exploitler, kurumsal ortamlarda ilk erişim için etkilidir. RTF ayrıştırıcıları özellikle caziptir çünkü RTF dosyaları makrolardan daha çok güvenilir ve bazı güvenlik kontrollerini aşabilir.

### Önemli Çıkarımlar

1. **Kod/veri ayrımı temeldir**: Format string açıkları, kullanıcı girdisine veri yerine format belirleyici gibi davranmanın tehlikesini gösterir. Kod ve veri karıştığında (kullanıcı girdisi format string olduğunda) saldırganlar güçlü yapılar kazanır.
2. **Format string'ler çift yapı sağlar**: `%x` ve `%s` belirleyicileri rastgele bellek okuma (ASLR bypass için bilgi ifşası), `%n` ise rastgele bellek yazma (dönüş adreslerini, fonksiyon işaretçilerini ezmek) sağlar.
3. **Arşiv ve belge ayrıştırıcıları yüksek değerli hedeflerdir**: Dosya formatları e-posta ve mesajlaşmayla paylaşılır, otomatik işlenir ve kullanıcılar tarafından çoğu zaman güvenilir bulunur. Mantık hataları (WinRAR dosya adı karışıklığı) ve bellek bozulması (Word RTF heap taşması) ikisi de RCE'ye götürür.
4. **Ayrıştırıcı karmaşıklığı açıklar üretir**: Arşiv formatları (ZIP, RAR, 7z) ve belge formatları (RTF, PDF, Office) karmaşık şartnamelere, eski uyumluluk gereksinimlerine ve güvenlik açıkları getiren performans optimizasyonlarına sahiptir.
5. **Gömülü cihazlar riski büyütür**: Router firmware'indeki (ASUS) format string hataları özellikle tehlikelidir; çünkü cihazlar eski yazılım çalıştırır, internete açıktır ve ele geçirildiklerinde kalıcı ağ erişimi sağlarlar.
6. **Savunma güvenli API'ler ve doğrulama gerektirir**: `printf(user_input)` yerine `printf("%s", user_input)` kullanmak, derleyici uyarılarını (`-Wformat-security`) etkinleştirmek, girdi doğrulaması uygulamak ve ayrıştırıcıları sandbox'a koymak temel savunma katmanlarıdır.

### Tartışma Soruları

1. Format string açıkları neden hem bilgi ifşası hem rastgele yazma yetisi sağlar? `%n` belirleyicisi bellek yazmasını nasıl mümkün kılar ve neden geleneksel buffer taşmalarından daha güçlüdür?
2. Format string exploitleri, 32 bit ve 64 bit mimariler arasında stack yerleşimi, argüman aktarım gelenekleri ve istismar teknikleri açısından nasıl farklılaşır?
3. WinRAR dosya adı karışıklığı açığını (mantık hatası) Word RTF heap taşmasıyla (bellek bozulması) karşılaştırın. Hangisi güvenilir istismar için daha kolayıdır ve neden her iki saldırı vektörü de yaygın kalmaya devam ediyor?
4. Güvenli ayrıştırma üzerine onlarca yıllık araştırmaya rağmen arşive ve belge formatlarına yönelik ayrıştırıcı açıkları neden yaygın kalmaya devam ediyor? RTF, PDF ve ZIP gibi formatları güvenlik hatalarına özellikle yatkın yapan nedir?
5. Kuruluşlar kötücül belge ve arşiv saldırılarına karşı nasıl savunabilir? Sandbox'ın (Protected View, konteynerler), statik analizin ve kullanıcı eğitiminin rolü nedir?
6. Hangi derleyici bayrakları, statik analiz araçları ve çalışma zamanı korumaları C/C++ kodunda format string açıklarını önlemeye yardımcı olabilir? Bu hatalar gömülü cihaz firmware'inde neden hâlâ ortaya çıkıyor?

## Gün 5: Sürücüler, Dosya Sistemleri ve Boot Açıkları

- **Hedef**: Çekirdek sürücülerindeki, dosya sistemi uygulamalarındaki ve boot güvenlik mekanizmalarındaki açıkları anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - [The Linux Kernel Module Programming Guide](https://sysprog21.github.io/lkmpg/#character-device-drivers)
    - [Linux Driver Verification Project](http://linuxtesting.org/ldv)
    - [Windows Driver Security Checklist](https://learn.microsoft.com/en-us/windows-hardware/drivers/driversecurity/)
  - _Çevrimiçi Kaynaklar_:
    - [UEFI Secure Boot](https://uefi.org/specs/UEFI/2.10/32_Secure_Boot_and_Driver_Signing.html)
    - [Dirty Pipe Açıklaması](https://dirtypipe.cm4all.com/)
  - _Kavramlar_:
    - Sürücü IOCTL saldırı yüzeyleri
    - Dosya sistemi mantık hataları ve izin bypass'ları
    - BYOVD (Bring Your Own Vulnerable Driver) tekniği
    - Secure Boot bypass açıkları
    - Pipe ve splice işlem güvenliği

### IOCTL/Syscall İşleyici Açıkları

**Nedir**: Sistem çağrılarında veya cihaz denetim yollarında (örn. Windows'ta `DeviceIoControl`, Linux'ta `ioctl`) hatalı kullanıcı↔çekirdek serileştirmesi (marshalling) ve doğrulama.

**Vaka Çalışması - CVE-2023-21768 (Windows AFD.sys Buffer Boyutu Karışıklığı)**:

- **Hata**: Soket işlemlerini yöneten Windows Ancillary Function Driver (AFD.sys), IOCTL işleyicisinde buffer boyutu karışıklığına sahipti. `IOCTL_AFD_SELECT` isteklerini işlerken sürücü, kullanıcı tarafından sağlanan buffer boyutu ile gerçek yapı boyutu arasındaki ilişkiyi düzgün doğrulamadı.
- **Saldırı**: Saldırgan, bildirilen boyutun gerçek veri boyutuyla eşleşmediği özel hazırlanmış bir girdi buffer'ıyla `DeviceIoControl()` çağırabilirdi. Sürücü, bir boyut değerine göre buffer ayırıp veriyi başka bir boyuta göre kopyalayarak çekirdek pool belleğinde buffer dışı yazmaya yol açardı.
- **Etki**: Standart kullanıcıdan SYSTEM'e yerel ayrıcalık yükseltme. OOB yazma yapısı, pool içindeki bitişik çekirdek nesnelerini bozarak kontrol akışını ele geçirmekte kullanıldı. Yamalanmadan önce vahşi doğada istismar edildi.
- **Düzeltme**: Microsoft KB5022845, kullanıcı tarafından sağlanan uzunluğun beklenen yapı boyutuyla eşleşmesini sağlayan sıkı doğrulama ekledi, kullanıcı işaretçilerini doğrulamak için `ProbeForRead()` kullandı ve bellek işlemlerinden önce ek sınır kontrolleri uyguladı.
- **Neden Önemli**: IOCTL/syscall işleyicileri; boyut/sınır karışıklığı, işaretçilere probe yapmadan güvenme, double-fetch sorunları ve eksik işaretçi izleme nedeniyle yaygın saldırı vektörleridir. Bunlar, UAF/OOB/rastgele yazma yoluyla LPE'ye ve sandbox kaçışlarına götürür.

### Sürücü ve Çevre Birim Arayüzü Açıkları

**Nedir**: USB, HID, ses/görüntü, ağ arayüzleri ve eski donanımı işleyen cihaz sürücülerindeki doğrulama başarısızlıkları ve bellek bozulması. Sürücüler; karmaşık durum makineleri, yetersiz girdi doğrulaması ve üçüncü parti kod kalitesi sorunları nedeniyle dev bir saldırı yüzeyi temsil eder.

**Vaka Çalışması - CVE-2024-53150 (Linux ALSA USB-Audio OOB Read)**:

- **Hata**: Advanced Linux Sound Architecture (ALSA) USB ses sürücüsü, saat (clock) tanımlayıcılarını dolaşırken USB cihaz tanımlayıcılarının bLength alanını düzgün doğrulamadı. Beklenenden kısa bLength değerlerine sahip, bozuk ses akışı arayüz tanımlayıcılarını ayrıştırırken sürücü, tahsis edilen buffer sınırlarının ötesini okuyabilirdi.
- **Saldırı**: Fiziksel erişime veya USB taklit yeteneğine (örn. BadUSB, kötücül USB cihazı veya ele geçirilmiş USB hub) sahip bir saldırgan, kısaltılmış bLength alanları içeren sahte tanımlayıcılarla bir USB ses cihazı hazırlayabilirdi. Cihaz numaralandırıldığında çekirdek sürücüsü, uygun sınır kontrolü olmadan bu tanımlayıcıları dolaşır ve buffer dışı okumalara yol açardı.
- **Etki**: Yerel bilgi ifşası ve kullanıcıdan root'a potansiyel ayrıcalık yükseltme. Buffer dışı okuma yapısı, KASLR'yi aşmak için adresler dahil hassas çekirdek bellek içeriğini sızdırabilirdi. Nisan 2025'te CISA'nın Known Exploited Vulnerabilities kataloğuna eklendi.
- **Düzeltme**: Linux çekirdeği 6.12.2 (Aralık 2024), kapsamlı tanımlayıcı doğrulaması ekledi; saat kaynağı ve saat çoğaltıcı tanımlayıcıları için bLength'i sizeof() ile karşılaştırdı ve saat seçici tanımlayıcılar için dizinin sonuna dolaşmadan önce sınır doğrulaması yaptı.
- **Neden Önemli**: Sürücü açıkları Windows exploitlerine hâkimdir (2022'den beri RasMan gibi sürücülerde 20+ açık) ve Linux'ta giderek artan şekilde hedeflenmektedir. USB/HID/ses/görüntü sürücüleri karmaşık ayrıştırma gereksinimleri nedeniyle özellikle savunmasızdır ve fiziksel erişim ya da taklit edilmiş cihazlarla istismar edilebilir.

**Bring Your Own Vulnerable Driver (BYOVD)**:

**Nedir**: Saldırganların Windows sistemlerinde çekirdek düzeyinde erişim kazanmak için meşru ama savunmasız, imzalı sürücüleri kötüye kullanma tekniği. Kendi başına bir açık olmasa da BYOVD, exploit zincirlerinde yaygın kullanılır.

**Vaka Çalışması Bağlamı - Lazarus Grubunun Sürücü Suistimali**:

- **Teknik**: Saldırganlar, geçerli imzası nedeniyle Windows'un yükleyeceği meşru ama savunmasız imzalı bir sürücüyü (örn. ASUS, Gigabyte veya MSI sürücülerinin eski sürümleri) sisteme bırakır.
- **Saldırı**: Yüklendiğinde savunmasız sürücü, IOCTL arayüzü üzerinden rastgele çekirdek okuma/yazma yapıları sunar. Saldırganlar bunu güvenlik özelliklerini (PatchGuard, AV/EDR) devre dışı bırakmak, imzasız sürücüler yüklemek veya ayrıcalıkları yükseltmek için kullanır.
- **Evrim**: Microsoft'un yanıtı, Driver Blocklist genişletilmesini ve Vulnerable Driver Blocklist'i içeriyordu. Lazarus gibi ileri gruplar, artan tespit nedeniyle 2023'ten sonra BYOVD'den doğrudan sıfırıncı gün çekirdek exploitlerine geçti.
- **Savunma**: Vulnerable Driver Blocklist'i etkinleştirin (HVCI/Bellek Bütünlüğü), alışılmadık sürücü yüklemelerini izleyin, uygulama denetim politikaları uygulayın.

**Win32k.sys Grafik/Pencere Yöneticisi Sorunları**:

**Vaka Çalışması - CVE-2025-24983 (Win32k Use-After-Free EoP)**:

- **Hata**: Windows Win32k çekirdek alt sistemindeki bir use-after-free, ayrıcalıklı bir yerel saldırganın ayrıcalık yükseltmesine izin veriyordu. CWE‑416 altında sınıflandırıldı ve Mart 2025'te CISA'nın KEV'sine eklendi.
- **Saldırı**: Win32k API'ları yoluyla pencere/GUI nesnelerini manipüle ederek yerel bir saldırgan UAF'yi tetikleyebilir ve SYSTEM'e ulaşmak için çekirdek belleğini bozabilirdi.
- **Etki**: SYSTEM'e yerel ayrıcalık yükseltme.
- **Düzeltme**: Microsoft, Win32k'yı nesne yaşam süresi işlemini sıkılaştırmak ve UAF koşulunu hafifletmek için güncelledi.
- **Neden Önemli**: Win32k, karmaşık GUI durumu ve ayrıcalıksız koda geniş maruz kalma nedeniyle sık hedef olmaya devam ediyor.

### Dosya Sistemi ve Bağlama (Mounting) Açıkları

**Nedir**: Dosya sistemi işleme, bağlama (mount) işlemleri ve dosya meta verisi işlemesindeki mantık hataları. Çok kullanıcılı ve konteyner ortamlarında ayrıcalık yükseltme için giderek artan şekilde istismar edilir.

**Vaka Çalışması - CVE-2023-0386 (OverlayFS Ayrıcalık Yükseltme)**:

- **Hata**: Linux OverlayFS uygulaması, dosyaları alt katmandan üst katmana kopyalarken dosya yeteneklerini (file capabilities) düzgün doğrulamadı. Açık, setuid/setgid ikili dosyaları için kullanıcı namespace UID/GID eşlemesinin aşılmasına izin veriyordu.
- **Saldırı**: Ayrıcalıksız bir konteynerdeki saldırgan, alt katmandaki setuid ikili dosyaların üst katmana kopyalandığında — kullanıcı namespace'i içinde olsalar bile — yüksek ayrıcalıkları korudukları özel hazırlanmış bir OverlayFS bağlama yapısı oluşturabilirdi.
- **Etki**: Konteyner kaçışı ve ayrıcalıksız kullanıcıdan ana bilgisayarda root'a ayrıcalık yükseltme. Kubernetes kümelerini, Docker ortamlarını ve konteyner depolaması için OverlayFS kullanan sistemleri etkiledi.
- **Düzeltme**: Linux çekirdeği 6.2+, dosya kopyalama işlemleri sırasında Uygun yetenek doğrulaması ekledi; kullanıcı namespace eşlemelerine saygı gösterilmesini ve setuid/setgid bitlerinin düzgün biçimde sıyrılmasını sağladı.
- **Neden Önemli**: Dosya sistemi mantık hataları Linux'ta yaygındır (OverlayFS, FUSE, NFS) ve konteynerize ortamlarda güvenilir ayrıcalık yükseltme yolları sağlar. Hatalı sahiplik kalıtımı ve izin kontrolleri tekrarlayıcı desenlerdir.

**Pipe/Akış Splice Sorunları**:

**Vaka Çalışması - CVE-2022-0847 (Dirty Pipe)**:

- **Hata**: Linux çekirdeğinin pipe uygulaması, sayfa önbelleğinden (page cache) pipe'lara sayfa splice ederken `PIPE_BUF_FLAG_CAN_MERGE` bayrağını düzgün başlatmadı. Bu, değiştirilmiş sayfaların geri splice edilmesiyle yalnızca okunabilir (read-only) dosyalardaki verilerin ezilmasine izin veriyordu.
- **Saldırı**: Saldırgan yalnızca okunabilir bir dosyayı açabilirdi (örn. `/etc/passwd`), `splice()` ile o dosyadan sayfalar içeren bir pipe oluşturabilir, pipe buffer'ını değiştirebilir, sonra içeriği geri splice ederek özgün dosya içeriğini ezebilirdi.
- **Etki**: `/etc/passwd` veya diğer ayrıcalıklı dosyalara yazarak herhangi bir kullanıcıdan root'a yerel ayrıcalık yükseltme. Son derece güvenilir istismar, asgari izin gerektirir. 5.8+ ile 5.16.11 arasındaki Linux çekirdeklerini etkiledi.
- **Düzeltme**: Linux çekirdeği 5.16.11+, pipe buffer bayraklarını düzgün başlatır ve yalnızca okunabilir dosyalara geri splice etmeyi önler.
- **Neden Önemli**: Pipe ve splice işlemleri, ince durum yönetimi gereksinimleriyle karmaşık çekirdek mekanizmalarıdır. Dirty Pipe, başlatma hatalarının güçlü rastgele dosya yazma yapılarına nasıl götürebileceğini gösterdi.

**Kötücül Dosya/Bağlama İşleme**:

**Vaka Çalışması - CVE-2025-24071 (Windows File Explorer Kimlik Bilgisi Sızıntısı)**:

- **Hata**: Windows File Explorer, XML tabanlı kütüphane tanım dosyaları olan `.library-ms` dosyalarını hatalı işliyordu. Kurcalanmış UNC yolları içeren kötücül `.library-ms` dosyalarını ayrıştırırken Explorer, uzak SMB paylaşımlarına otomatik olarak kimlik doğrulama denemesi yapardı.
- **Saldırı**: Saldırgan, `\\attacker-server\share` için `.library-ms` dosyası oluşturabilirdi. Kullanıcı bu dosyayı içeren bir klasöre göz attığında (açmadan bile), Explorer NTLMv2 kimlik doğrulama kimlik bilgilerini saldırganın sunucusuna gönderirdi.
- **Etki**: Otomatik NTLM kimlik doğrulaması yoluyla kimlik bilgisi hasadı (credential harvesting). Saldırgan, çevrimdışı kırma (offline cracking) veya relay saldırıları için NTLMv2 özetlerini (hash) yakalar. NTFS özellikleriyle zincirlenebilen RCE'ye izin veren benzer sorunlar da vardır (CVE-2025-24993).
- **Düzeltme**: Windows yamaları, dosya ayrıştırma sırasında otomatik ağ kimlik doğrulamasını kısıtlar ve kütüphane dosyalarındaki UNC yolları için uyarılar ekler.
- **Neden Önemli**: GUI bileşenlerindeki dosya formatı ayrıştırıcıları çoğu zaman ağ erişim yeteneklerine sahiptir. Otomatik kimlik doğrulama yoluyla kimlik bilgisi sızıntıları, kurumsal ortamlarda yan hareket (lateral movement) için değerlidir.

### Boot ve Güvenlik Özelliği Bypass Açıkları

**Nedir**: Boot zamanı güvenlik korumalarını veya çekirdek sıkılaştırma özelliklerini aşan açıklar. Kalıcılık (persistence) ve rootkit kurulumu için 2024-2025 exploitlerinde belirgin biçimde ortaya çıkıyor.

**Vaka Çalışması - CVE-2025-47827 (Secure Boot Bypass)**:

- **Hata**: v11 öncesi IGEL OS'ta `igel-flash-driver` modülü, kriptografik imzaları hatalı doğruluyordu; hazırlanmış bir SquashFS root dosya sisteminin bağlanmasına ve Secure Boot korumalarının aşılmasına izin veriyordu.
- **Saldırı**: Fiziksel erişim veya yönetici denetimine sahip bir saldırgan, boot sırasındaki imza doğrulama hatasından yararlanarak güvenilmeyen çekirdek kodu yükleyebilirdi.
- **Etki**: Çekirdek düzeyinde kalıcılıkla sistem tamamen ele geçirilir. Evil-maid saldırılarını mümkün kılar, BitLocker'ı, Windows Defender'ı ve EDR çözümlerini aşar. Firmware yeniden flaşlanmadıysa rootkit, işletim sistemi yeniden yüklense bile hayatta kalır.
- **Düzeltme**: IGEL OS v10 için üretici rehberliği, desteğin sona ermesi nedeniyle sınırlıdır; hafifletme rehberliğini iptal/DBX güncellemelerine ve katı imza doğrulaması yürüten desteklenen sürümlere yükseltmeye odaklanır.
- **Neden Önemli**: Secure Boot bypass'ları, işletim sistemi altındaki kalıcı ele geçirmeyi mümkün kılar. Fiziksel erişim senaryoları (çalınan dizüstü bilgisayarlar, araya girme/interdiction) ve tedarik zinciri saldırıları, uzun vadeli kalıcılık için bu açıklardan yararlanır.

**Çekirdek Sıkılaştırma Kaçışı**:

**Vaka Çalışması - CVE-2025-53136 (Windows Çekirdek İşaretçi Sızıntısı)**:

- **Hata**: Birden fazla Windows çekirdek fonksiyonu, bilgi ifşası açıklarıyla çekirdek bellek adreslerini ortaya çıkarıyordu. Özellikle NtQuerySystemInformation ve ilgili API'lar, çekirdek heap ve pool adreslerini sızdırıyordu.
- **Saldırı**: Saldırgan, çekirdek adreslerini sızdırmak için belirli sistem bilgi sorgu API'larını çağırabilir, böylece Çekirdek Adres Alanı Yerleşim Rastgeleleştirmesini (KASLR) aşabilirdi. Bu sızıntılar, çekirdek hatalarını güvenilir biçimde istismar etmek için diğer açıklarla (UAF, OOB yazması) zincirlenir.
- **Etki**: Çekirdek açıklarının istismarını mümkün kılan bilgi ifşası. KASLR bypass'ı, modern çekirdek istismarı için önceden koşuldur. Sık sık tam ayrıcalık yükseltme zincirleri için CVE-2023-21768 (AFD.sys) gibi açıklarla birleştirilir.
- **Düzeltme**: Microsoft, bilgi sorgu API'larına kısıtlamalar ekledi; dönen bilginin hassasiyetini azaltan ya da hassas sorgular için yüksek ayrıcalık gerektiren düzenlemeler uygulandı.
- **Neden Önemli**: Çekirdek sıkılaştırma özellikleri (KASLR, SMEP, SMAP, Control Flow Guard) aşılması için bilgi sızıntıları gerektirir. İşaretçi sızıntıları, exploit zincirlerinde kritik yapılar ve saldırganlar tarafından aktif olarak hedeflenir.

### Önemli Çıkarımlar

1. **Sürücüler yüksek risklidir**: Geniş IOCTL yüzeyleri ve karmaşık tanımlayıcı (descriptor) ayrıştırma, bellek bozulması ve rastgele okuma/yazma yaratır.
2. **IOCTL/syscall işleyicileri yüksek değerli hedeflerdir**: Boyut karışıklığı ve fonksiyon işaretçi doğrulama başarısızlıkları, geleneksel buffer taşmaları gerektirmeden güçlü LPE yapıları sağlar.
3. **Eşzamanlılık hataları sofistike istismarları mümkün kılar**: Double-fetch, yarış koşulları ve kilit suistimali; yeniden üretilmeleri zor olsa da zamanlama kontrol edildiğinde güvenilir istismar sağlar.
4. **Arbitrary write en üst düzey yapıdır**: IOCTL işleyicileri, PreviousMode bozması veya RCU suistimali yoluyla elde edilirse; rastgele çekirdek yazması ayrıcalık yükseltmeyi, güvenlik callback'lerinin devre dışı bırakılmasını ve rootkit kurulumunu mümkün kılar.
5. **Kullanıcı namespace'leri saldırı yüzeyini genişletir**: Birçok çekirdek açığı (netfilter, io_uring), kullanıcı namespace'leri `CAP_NET_ADMIN` gibi yetenekler verdiğinde ayrıcalıksız bağlamlardan istismar edilebilir.
6. **Savunma atomik operasyonlar gerektirir**: TOCTOU açıkları, kontrol-et-sonra-kullan desenlerinin zorunlu olarak yarışlı olduğunu gösterir; atomik kontrol-ve-kullanım işlemleri, uygun kilitleme ve savunmacı kopyalama şarttır.
7. **Fiziksel/çevre vektörleri önemlidir**: USB/Thunderbolt/taklit edilmiş cihazlar saldırgan kontrollü girdilerdir.

### Tartışma Soruları

1. Hangi test stratejileri IOCTL işleyici hatalarını karmaşık sürücülerde en etkili biçimde yüzeye çıkarır?
2. IOCTL işleyiciler neden çekirdek açıklarının bu kadar yaygın kaynağıdır ve hangi doğrulama desenleri tüm IOCTL uygulamaları için zorunlu kılınmalıdır?
3. Geliştiriciler performans ve esnekliği korurken IOCTL arayüzleriyle boyut karışıklığı ve rastgele fonksiyon çağrısı açıklarını nasıl önleyebilir?
4. Secure Boot kurcalamasını ve beklenmedik çekirdek modülü yüklemelerini en iyi hangi izleme tespit eder?
5. Hangi konteyner çalışma zamanı ayarları OverlayFS ve bağlama saldırısı uygulanabilirliğini en çok azaltır?
6. Kuruluşlar sürücü maruz kalma riskini en aza indirmek için çıkarılabilir ve taklit edilmiş cihazlarla nasıl davranmalıdır?

## Gün 6: Etki Değerlendirmesi ve Güvenlik Açığı Sınıflandırması

- **Hedef**: Güvenlik açıklarını gerçek dünya etkilerine ve istismar edilebilirliğe göre değerlendirmeyi ve sınıflandırmayı öğrenmek.
- **Etkinlikler**:
  - _Okuma_:
    - [CVSS v4.0 Specification](https://www.first.org/cvss/v4.0/specification-document)
    - [CVSS v3.1 Specification (eski, hâlâ yaygın kullanılıyor)](https://www.first.org/cvss/v3.1/specification-document)
    - [Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
  - _Çevrimiçi Kaynaklar_:
    - [MITRE ATT&CK Framework](https://attack.mitre.org/)
    - [Common Weakness Enumeration (CWE)](https://cwe.mitre.org/)
    - [National Vulnerability Database](https://nvd.nist.gov/)
  - _Alıştırma_: 10 gerçek CVE'yi tip, etki ve istismar edilebilirliğe göre sınıflandır

### Etki Kategorilerini Anlamak

**Uzaktan Kod Yürütme (Remote Code Execution, RCE)**:

- **Tanım**: Saldırgan, hedef sistem üzerinde fiziksel erişim olmadan rastgele kodu uzaktan çalıştırabilir.
- **Etki**: En yüksek ciddiyet — tam sistem ele geçirme mümkündür.
- **Bu Haftadan Örnekler**:
  - CVE-2024-27130 (QNAP): Stack taşması → RCE
  - CVE-2024-2883 (Chrome ANGLE): UAF → heap bozması yoluyla RCE
  - CVE-2023-4863 (libWebP): Heap taşması → RCE
  - CVE-2024-7971 (V8): Tip karışıklığı → rastgele okuma/yazma yoluyla RCE
  - CVE-2023-35086 (ASUS Router): Format string → stack ezilmesi yoluyla RCE

**Yerel Ayrıcalık Yükseltme (Local Privilege Escalation, LPE)**:

- **Tanım**: Sınırlı erişimi olan saldırgan daha yüksek ayrıcalıklar kazanabilir (kullanıcı → root/SYSTEM).
- **Etki**: Yüksek ciddiyet — kalıcılık, savunma aşımı (defense evasion) ve yan harekete izin verir.
- **Örnekler**:
  - Windows Çekirdeği TOCTOU (CVE-2024-26218): Yarış koşulu istismarıyla Kullanıcı → SYSTEM
  - Sürücü IOCTL hataları: Standart kullanıcı → Administrator/SYSTEM

**Bilgi İfşası / Bilgi Sızıntısı**:

- **Tanım**: Saldırgan, erişmemesi gereken veriyi okuyabilir.
- **Etki**: Orta-Yüksek — sık sık ASLR'yi aşmak için diğer hatalarla zincirlenir.
- **Örnekler**:
  - Format string sızıntıları: libc adreslerini sızdırarak ASLR'yi aşar
  - Spekülatif yürütme (Spectre): Çekirdek belleğini kullanıcı alanından sızdırır
  - Başlatılmamış bellek okumaları: Heap/stack içeriklerini sızdırır

**Hizmet Reddi (Denial of Service, DoS)**:

- **Tanım**: Saldırgan, kod yürütme kazanmadan bir servisin kullanılamaz olmasını sağlayabilir.
- **Etki**: Düşük-Orta — kullanılabilirliği kesintiye uğratır ama gizlilik/bütünlüğü tehlikeye atmaz.
- **Örnekler**:
  - Açılmaya zorlama bombaları (decompression bombs): Bellek/CPU'yu tükenir
  - Algoritmik karmaşıklık saldırıları: En kötü durum performansını tetikler
  - İstismar edilebilir yapı sunmayan çökme hataları

### İstismar Edilebilirlik Faktörleri

**Saldırı Karmaşıklığı**:

- **Düşük**: Saldırgan asgari çabayla tekrar tekrar istismar edebilir.
- **Yüksek**: Karmaşık hazırlık, nadir koşullar veya kullanıcı etkileşimi gerektirir.

**Örnek Karşılaştırma**:

- **Düşük Karmaşıklık**: Ağ daemon'ında buffer taşması (CVE-2024-27130)
- **Yüksek Karmaşıklık**: Belirli bir JavaScript yürütme sırası gerektiren tarayıcı tip karışıklığı (CVE-2024-7971)

**Saldırı Vektörü**:

- **Ağ**: Ağ üzerinden uzaktan istismar edilebilir (en yüksek tehdit)
- **Bitişik**: Yerel ağ erişimi gerektirir
- **Yerel**: Sisteme yerel erişim gerektirir
- **Fiziksel**: Fiziksel erişim gerektirir

**Gerekli Ayrıcalıklar**:

- **Yok**: Kimlik doğrulama gerekmez
- **Düşük**: Standart kullanıcı erişimi gerekir
- **Yüksek**: Yönetici erişimi gerekir

**Kullanıcı Etkileşimi**:

- **Yok**: Tamamen otomatik istismar
- **Gerekiyor**: Kurbanın işlem yapması gerekir (bağlantıya tıklamak, dosya açmak)

### CVSS Puanlama Sistemi

**Temel Puan Bileşenleri** (Doğal özellikler, tanıma bağlı):

- **Saldırı Vektörü** (AV): Ağ/Bitişik/Yerel/Fiziksel
- **Saldırı Karmaşıklığı** (AC): Düşük/Yüksek
- **Gerekli Ayrıcalıklar** (PR): Yok/Düşük/Yüksek
- **Kullanıcı Etkileşimi** (UI): Yok/Gerekiyor
- **Kapsam** (S): Değişmedi/Değişti (istismar, savunmasız bileşenin ötesindeki kaynakları etkiliyor mu?)
- **Şuna Etki**: Gizlilik (C), Bütünlük (I), Kullanılabilirlik (A): Yok/Düşük/Yüksek

**Geçici Puan Bileşenleri** (Zamanla değişen):

- **Exploit Kodu Olgunluğu**: Tanımsız/Kanıt-of-Konsept/İşlevsel/Yüksek
- **Hafifletme Düzeyi**: Resmî Düzeltme/Geçici Düzeltme/Geçici Çözüm/Mevcut Değil
- **Rapor Güveni**: Bilinmiyor/Makul/Doğrulanmış

**Çevresel Puan** (Kuruluşa özgü):

- Yerel ortama göre değiştirilmiş Temel Metrikler
- Kuruluş güvenlik gereksinimlerini göz önünde bulundurur

**Puan Aralıkları**:

- 0.0: Yok
- 0.1-3.9: Düşük
- 4.0-6.9: Orta
- 7.0-8.9: Yüksek
- 9.0-10.0: Kritik

### Alıştırma: 10 Gerçek CVE'yi Sınıflandır

Aşağıdaki her CVE için belirle:

1. **Açık Sınıfı** (Stack taşması, UAF, Tip karışıklığı vb.)
2. **Etki Tipi** (RCE, LPE, Bilgi Sızıntısı, DoS)
3. **CVSS Puan Tahmini** (Düşük/Orta/Yüksek/Kritik)
4. **İstismar Edilebilirlik** (Düşük/Orta/Yüksek karmaşıklık)
5. **Öncelik** (Bu ne kadar acilen yamalanmalı?)

**Sınıflandırma Vakaları**:

1. **CVE-2024-27130** (QNAP Stack Overflow)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

2. **CVE-2024-2883** (Chrome ANGLE UAF)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

3. **CVE-2023-4863** (libWebP Heap Overflow)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

4. **CVE-2024-7971** (V8 TurboFan Tip Karışıklığı)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

5. **CVE-2023-35086** (ASUS Router Format String)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

6. **CVE-2022-34718** (Windows tcpip.sys EvilESP)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

7. **7-Zip Symlink Path Traversal** (CVE-2025-11001/11002)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

8. **CVE-2023-4155** (Linux KVM AMD SEV Double-Fetch)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

9. **CVE-2021-24105** (Bağımlılık Karışıklığı Saldırısı)
   - Sınıf: ?
   - Etki: ?
   - CVSS: ?
   - İstismar Edilebilirlik: ?
   - Öncelik: ?

10. **CVE-2023-44487** (HTTP/2 Rapid Reset)
    - Sınıf: ?
    - Etki: ?
    - CVSS: ?
    - İstismar Edilebilirlik: ?
    - Öncelik: ?

### Sınıflandırmada Yaygın Hata Desenleri

1. **Etki ile İstismar Edilebilirliği Karıştırmak**:
   - Yüksek etki, kolay istismar anlamına gelmez
   - Kritik bir CVE yüksek karmaşıklığa sahip olabilir

2. **Gerçek Dünya Bağlamını Yoksaymak**:
   - Laboratuvar exploit'i != Üretim ortamında istismar
   - Hafifletmeler gerçek dünyadaki istismar edilebilirliği etkiler

3. **CVSS'ye Aşırı Güvenmek**:
   - CVSS standartlaştırılmıştır ama kusurludur
   - Bağlam önemlidir: Yönetici panelindeki SQL enjeksiyonu halka açık olandan farklıdır

4. **Zincirlemeyi Yoksaymak**:
   - Tek başına bilgi sızıntısı: Orta ciddiyet
   - Bilgi sızıntısı + RCE yapısı: Kritik
   - Tam saldırı zincirini düşün

### Sektör Standartları ve Raporlama

**Sorumlu Açıklama (Responsible Disclosure)**:

1. Açığı uygun kanal yoluyla üreticiye bildir (security@, bug bounty)
2. Düzeltme için makul süre tanı (tipik olarak 90 gün)
3. Kamu açıklaması koordine et
4. Düzeltme yayımlandıktan sonra teknik detayları yayımla

**Raporlama Şablonları**:

1. **Özet**: Tek cümlelik açıklama
2. **Etki**: Saldırgan neyi başarabilir?
3. **Etkilenen Sürümler**: Sürümleri kesin olarak listele
4. **Ön Koşullar**: Kimlik doğrulama gerekir mi? Kullanıcı etkileşimi?
5. **Tekrarlama Adımları**: Ayrıntılı, tekrarlanabilir
6. **Kanıt-of-Konsept (PoC)**: Göstermek için kod/komutlar
7. **Önerilen Düzeltme**: Uygunsa
8. **Referanslar**: İlgili CVE'ler, makaleler

### Önemli Çıkarımlar

1. **Etki != İstismar Edilebilirlik**: Kritik hataların istismar edilmesi zor olabilir; kolay exploitler sınırlı etkiye sahip olabilir.
2. **Bağlam belirleyicidir**: Aynı açık sınıfı farklı bağlamlarda farklı ciddiyete sahiptir.
3. **Standardizasyon yardımcı olur**: CVSS ortak bir dil sunar ama mükemmemdir.
4. **Zincirleme etkiyi büyütür**: Birden fazla orta hata, kritik bir exploit zinciri yaratabilir.
5. **Raporlama önemli**: Net ve ayrıntılı raporlar, üreticilerin açıkları daha hızlı düzeltmesine yardımcı olur.

### Tartışma Soruları

1. Kuruluşlar yüzlerce açıkla karşı karşıya kaldıklarında yamalamayı nasıl önceliklendirmelidir?
2. CVSS puanlamanın sınırları nelerdir ve bu sınırlar nasıl giderilebilir?
3. Bir yama mevcut olmadan önce bir güvenlik açığını kamuya açıklamanın ne zaman etik olur?
4. Bug bounty programları, güvenlik açığı araştırması ve açıklama ekonomisini nasıl etkiler?

## Gün 7: Bitirme Projesi — Güncel Güvenlik Açıkları Triyajı ve PoC Doğrulaması

- **Hedef**: Haftanın kavramlarını uygulayarak 2024–2025'ten birkaç güvenlik açığı seçmek, bunları doğru biçimde sınıflandırmak ve anlamak, PoC'ları bulup güvenle test etmek ve açığın ne olduğunu, nasıl çalıştığını ve nasıl zincirlenebileceğini açıklamak.
- **Etkinlikler**:
  - **Hedefleri Seç (4–6 CVE)**:
    - 2024–2025'ten, en az 3 kategoriye yayılan son CVE'ler seç: bellek bozulması, mantık/kimlik doğrulama, ayrıştırıcı/medya, çekirdek/sürücüler, ağ/protokol, boot/tedarik zinciri.
    - Kamuya açık advisories (danışma bültenleri) ve PoC'ları ya da ayrıntılı teknik analizleri olan maddeleri yeğle.
  - **Her CVE İçin Şunları Tamamla**:
    1. **Belirle**: Ürün/bileşen, etkilenen sürümler, açık sınıfı (CWE), birincil etki (RCE/LPE/Bilgi Sızıntısı/DoS). Üretici advisory'sine, NVD'ye ve (listelenmişse) KEV'e bağlantı topla.
    2. **Anla**: Kök nedeni ve savunmasız kod yolunu ya da durum makinesini özetle. Önemli ön koşulları ve güven sınırlarını (trust boundaries) yakala.
    3. **PoC Bulma ve Test**: Kamuya açık bir PoC bul; orijinalliğini doğrula; bir commit'e veya sürüm etiketine sabitle (pin); tüm ön koşulları not et. PoC yoksa bunu daha sonra ele alacağız; o poc'un nasıl çalıştığını anlamaya çalış.
    4. **Açıkla (ne/nasıl/zincir)**: ~150–250 kelimeyle açıkla:
       - Açığın ne olduğu (sınıf, bileşen, sürümler, etki)
       - Nasıl çalıştığı (kök neden ve exploit yolu)
       - Nasıl zincirlenebileceği (örn. bilgi sızıntısı → ASLR bypass → RCE; sandbox kaçışı → LPE)
    5. **Risk ve Öncelik**: CVSS v3.1/v4 tahmini, EPSS (varsa), KEV durumu ve gerçekçi bir kurumsal bağlamda hafifletme önceliği ver.
  - **Zincirleme Alıştırması (En az 1 zincir)**:
    - İki ya da daha fazla seçili CVE (veya bir CVE artı genel bir yapı) kullanarak, ön koşulları, sınır geçişlerini ve nihai etkiyi tanımlayan makul bir çok adımlı zincir tasarla.

### Teslim Edilecekler

- Her CVE için kısa bir rapor (“Güvenlik Açığı Kartı”) ve bir zincirleme yazısı.
- Commit SHA'sına/etiketine sabitlenmiş PoC referansları; yaptığınız değişiklikleri not edin.

### Rapor Şablonu (her CVE için kullan)

```markdown
# CVE-YYYY-NNNNN – Title

- Class / CWE:
- Impact (RCE/LPE/Info Leak/DoS):
- Affected product & versions:
- Sources: [Vendor advisory], [NVD], [KEV], [PoC link]
- Lab environment:
  - Host OS / kernel / packages:
  - Target build/version:
  - Isolation controls (snapshot, no outbound):
- Reproduction steps:

1. ...
2. ...

- How it works (root cause and exploitation path):
- Chaining opportunities (with what and why it works):
- Risk rating: CVSS v3.1/v4 (your calc), EPSS, KEV status
```

### Önerilen Kaynaklar

- NVD, CISA KEV, üretici advisories ve güvenlik bültenleri
- Google Project Zero, ZDI, ICS-CERT advisories
- Exploit-DB, GitHub kod arama (örn. `CVE-2025 poc`, `proof-of-concept`)
- Teknik yazıları olan akademik/sektör blogları

### Teslim Kontrol Listesi

- Her CVE için bir Güvenlik Açığı Kartı ve bir zincirleme yazısı içeren `report.md`
- Advisory/NVD/KEV bağlantıları, commit SHA'ları/etiketleriyle PoC URL'leri
- Ortam detayları ve kesin tekrarlama adımları
- Kanıt artefaktları (log'lar/PCAP'lar/çökme izleri/ekran görüntüleri)
- Hafifletme/tespit rehberliği ve hafifletme önceliği

<!-- @Pwn3rzs Telegram kanalından AnotherOne tarafından yazıldı -->

