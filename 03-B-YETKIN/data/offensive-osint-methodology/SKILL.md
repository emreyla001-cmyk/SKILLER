---
name: offensive-osint-methodology
description: "offensive-osint-methodology yetenek ve analiz rehberi."
---
## Tam Metodoloji

# OSINT Metodolojisi

## OpSec

### Sock Puppet Oluştur

- Sizinle ilişkilendirilemeyen sahte hesap
- Gönderi geçmişi oluşturun (içerik paylaşıp vb.)
- Kaynaklar
  - [Effective Sock Puppets](https://medium.com/@unseeable06/creating-an-effective-sock-puppet-for-your-osint-investigation-95fdbb8b075a)
  - [Ultimate Guide to Sock Puppets](https://osintteam.blog/the-ultimate-guide-to-sockpuppets-in-osint-how-to-create-and-utilize-them-effectively-d088c2ed6e36)
  - [Fake Name Generator](https://www.fakenamegenerator.com/)
  - [This Person does not Exist](https://thispersondoesnotexist.com/)
  - Tüm sock-puppet faaliyetleri için ayrı tarayıcı profilleri veya izolasyon araçları kullanın (örn. **Firefox Multi‑Account Containers**).
  - Gerçek telefon numaralarını açığa çıkarmadan platform doğrulamasını geçmek için tek kullanımlık VoIP/SMS numaraları edinin (örn. **Burner**, **Silent Link**).
  - Kurulumdan önce her tarayıcı uzantısını denetleyin; popüler eklentilere tedarik zinciri saldırıları 2024'ten beri araştırmacıları hedefliyor.
  - Vaka ve persona başına ayrılmış tarayıcı profilleri/kapsayıcıları kullanın; kişisel hesaplara giriş yapmaktan kaçının.
  - Kritik hesaplar için donanım destekli passkey'leri tercih edin; kurtarma kodlarını çevrimdışı saklayın.
  - Minimal bir zincir-işi (chain-of-custody) sürdürün: eylemleri zaman damgalayın, anahtar artefaktlarının hash'ini alın ve vaka başına araç sürümlerini kaydedin.

## Kriptopara Araştırması

### İşlem Analizi

- Cüzdanlar arası işlem akışlarını takip edin
- İlgili adres kümelerini (cluster) belirleyin
- Büyük transferleri ve balina faaliyetlerini izleyin
- Fon hareketlerini izlemek için block explorer'ları kullanın
- Araçlar:
  - Cielo: Çok zincirli cüzdan takibi (EVM, Bitcoin, Solana, Tron)
  - TRM: Adres/işlem için ilişki grafikleri oluşturma
  - Arkham: Varlık etiketleri, grafik oluşturma ve alarmlı çok zincirli explorer
  - MetaSleuth: Perakende kullanıcılar için işlem görselleştirme
  - Range: CCTP köprü (bridge) explorer'ı
  - Socketscan: EVM köprü explorer'ı
  - Pulsy: Köprü explorer toplayıcısı
  - Chainalysis: **Horizon 2.0** çapraz zincir izleme paketi (ücretli)
  - Elliptic: **Lens** görsel bağlantı explorer'ı (Aralık 2024'te yayınlandı)
  - Çoğu uyumluluk paketi artık **gerçek zamanlı köprü risk skorlama** panelleri sunuyor (örn. TRM, Chainalysis)

#### Katman 2 / Rollup Analizi

- **zkSync Era / Polygon zkEVM**: Sıfır bilgi kanıtları işlem detaylarını L2 üzerinde gizler; L1'de yalnızca para yatırma/çekme köprü olayları görünür. [zkSync Era Block Explorer](https://explorer.zksync.io/) ve [PolygonScan zkEVM](https://zkevm.polygonscan.com/) kullanın.
- **Arbitrum / Optimism**: İşlemler toplu (batch) hâle getirilip sıkıştırılır; L2 durumu L1 calldata'sından yeniden kurulur. [Arbiscan](https://arbiscan.io/) ve [Optimistic Etherscan](https://optimistic.etherscan.io/) kullanın. Risk çerçevesi ve teknoloji yığını için [L2Beat](https://l2beat.com/)'e bakın.
- **StarkNet**: STARK kanıtlarıyla Cairo VM; farklı adres türetimi. [Voyager](https://voyager.online/) veya [StarkScan](https://starkscan.co/) kullanın.
- **Base / Blast / Scroll**: OP Stack veya ZK-rollup'lar; yukarıdakilere benzer zorluklar.
- **L2 üzerindeki gizlilik protokolleri**:
  - Aztec Network: Noir devreleriyle programlanabilir gizlilik; sınırlı block explorer görünürlüğü.
  - Railgun: Ethereum/Polygon/BSC üzerinde DeFi için gizlilik sistemi; kalkanlı havuzlar gönderici/alıcı/miktarı gizler.
  - Privacy Pools: İlişki kümeleriyle (association sets) önerilen Tornado Cash halefi; henüz geniş ölçekte devreye alınmadı.
- **Zorluklar**:
  - Köprü karıştırıcıları (Hop Protocol, Across, Stargate), doğrudan izlemeyi kıran sentetik likidite havuzları oluşturur; fonlar havuz takaslarıyla girer/çıkar.
  - Rollup'lar arası transferler izleri daha da bulanıklaştırır; köprü sözleşmeleri ve relayer altyapısı üzerinden takip gerektirir.
  - Birçok L2 olgun analitik araçlarından yoksundur; explorer'lar işlemleri gösterir ama ilişki grafikleri seyrek kalır.
- **Metodoloji**:
  - L1 köprü olaylarıyla (para yatırma/çekme) başlayın; bunlar L2 faaliyetini bilinen adreslere sabitler.
  - Rollup içindeki faaliyeti izlemek için L2'ye özel explorer'ları kullanın.
  - Gizlilik protokolleri için zamanlama analizine, para yatırma/çekme kümelemesine ve zincir-dışı metaveriye (işlem notları, Tornado Cash tarzı makbuzlar) odaklanın.

#### Dikkat Edilecekler (köprüler ve sezgisel yöntemler)

- Köprüler/karıştırıcılar/sarmalayıcılar mint/burn anlambilim ekler; zincir-üzerinde kanıt olmadan 1:1 akış varsaymayın.
- MEV/kum-sandviç (sandwich) ve toplayıcı yollar yanlış "doğrudan" izler oluşturabilir; birden çok veri setiyle doğrulayın.
- Çapraz etiket sağlığı: satıcı etiketleri çelişebilir; etiketleri mutlak gerçek değil, hipotez olarak ele alın.
- **L2 kesinliği (finality)**: İyimser rollup'lar 7 günlük itiraz süresine sahiptir; zkRollup'lar daha hızlı kesinleşir ama kanıtlar toplu/gecikmeli olabilir.

### Cüzdan Profil Çıkarma

- Cüzdan yaşı ve faaliyet desenlerini analiz edin
- Bilinen varlıklarla bağlantıları kontrol edin
- Zaman içinde bakiye değişimlerini izleyin
- İlişkili borsa hesaplarını belirleyin

### Borsa Araştırması

- Para yatırma/çekmeleri takip edin
- İşlem desenlerini izleyin
- Bağlantılı hesapları belirleyin
- Mevzuat uyumluluğunu kontrol edin

### NFT Araştırması

- Sahiplik geçmişini takip edin
- Satışları ve transferleri izleyin
- Metaveriyi ve gizli içerikleri analiz edin
- Bağlantılı cüzdanları ve pazaryerlerini belirleyin

## Görsel Analiz

- Bağlamsal Analiz
  - Eşleşme veya benzer görseller bulmak için birden çok ters görsel arama motoru kullanın:
    - [Google Images](https://images.google.com/) / **Google Lens** (not: Google Lens artık bazı özellikler için kimlik doğrulaması istiyor; gizli pencere/sock-puppet hesabı kullanın)
    - [Yandex Images](https://yandex.com/images/)
    - [Bing Image Match](https://www.bing.com/images/)
    - [TinEye](https://tineye.com/)
    - [Copyseeker](https://copyseeker.com/) yapay zekâ destekli ters görsel arama motoru
    - [Perplexity Pro](https://www.perplexity.ai/) görsel yüklemeyle: yapay zekâ destekli bağlamsal analiz ve web araması
  - Hızlı aramalar için tarayıcı uzantılarını kullanın:
    - [RevEye Reverse Image Search](https://chrome.google.com/webstore/detail/reveye-reverse-image-sear/kejaocbebojdmebagkjghljkeefgimdj)
    - [Search by Image](https://chromewebstore.google.com/detail/search-by-image/cnojnbdhbhnkbcieeekonklommdnndci) (çok motorlu destek)
  - Muhtemel sonuçları daraltmak için arama terimlerini ve zamanı değiştirin
  - [FakeNews Debunker Extension](https://chromewebstore.google.com/detail/fake-news-debunker-by-inv/mhccpoafgdgbhnjfhkcmgknndkeenfhe) uzantısından da yararlanabilirsiniz
  - [Picarta](https://picarta.ai/) jeokonumlama konusunda da yardımcı olabilir
  - Jeokonumu veya cihaz bilgisi içerebilecek gömülü metaveriyi (EXIF verisi) kontrol edin:
    - [ExifTool](https://exiftool.org/)
    - [Jeffrey's Image Metadata Viewer](http://exif.regex.info/exif.cgi)
    - [EXIF Viewer Pro](https://chrome.google.com/webstore/detail/exif-viewer-pro/mmbhfeiddhndihdjeganjggkmjapkffm)
- Ön Plan (Foreground)
  - Tabelalar, plakalar, kıyafet biçimleri, bitki örtüsü ve hava koşulları.
- Arka Plan (Background)
  - Dönüm noktaları, kendine özgü binalar, dağlar, su kütleleri ve altyapı.
- Harita İşaretleri
  - Coğrafi bölgeyi gösterebilen flora ve fauna türleri.
  - Kar, yapraklar veya gündüz saatleri gibi mevsim göstergeleri.
- Deneme-Yanılma
  - Görseldeki özellikleri haritalar ve sokak görünümleriyle elle karşılaştırın.
  - Konumları sanal olarak gezinmek için `Google Street View`, `Bing Streetside` ve `Yandex Panorama` gibi platformları kullanın.
  - [Overpass Turbo](https://overpass-turbo.eu/) kullanın
  - Bölge tabanlı bağlam pivotları için Snap Map halka açık hikâyelerini kullanın.
  - Stabilize timelapse ve pusula yönü tahmini için Google Earth Studio'yu değerlendirin.
- Görselden Metin Çekme
  - görselden metin çekmek için Google veya Yandex OCR kullanabilirsiniz
  - daha iyi sonuçlar için o metni görselle birlikte arayabilirsiniz
  - Video için transkript çıkarma (YouTube): anahtar kelime ve varlık aramasını iyileştirmek için altyazıları çekin.

### Görsel Adli Bilişimi (Image Forensics)

- Görsellerde manipülasyon izlerini analiz edin veya gizli detayları ortaya çıkarın.
- Araçlar
  - [Forensically](https://29a.ch/photo-forensics/)
  - [FotoForensics](http://fotoforensics.com/)
  - [Bellingcat Photo Checker](https://photo-checker.bellingcat.com/)
  - [Sensity AI Deepfake Monitor](https://platform.sensity.ai/)
  - [Exposing.ai](https://exposing.ai/) yüz veri seti arama
  - C2PA doğrulama: [Adobe Content Credentials Verify](https://verify.contentauthenticity.org/) ve `c2patool`
- Teknikler
  - Hata Seviyesi Analizi (ELA)
  - Metaveri incelemesi
  - Klon tespiti
  - Gürültü analizi

### Dağ Jeokonumlama

- Dağ zirvelerini belirlemek ve görselle eşleştirmek için araçlar kullanın.
- Araçlar
  - [PeakVisor](https://peakvisor.com/)
  - [Peakfinder](https://www.peakfinder.org/)
  - [PeakLens](https://peaklens.com/) AR dağ tanıyıcı
- Metodoloji
  - Görseldeki dağ siluetini araçlardaki 3B modellerle hizalayın.
  - Bakış açısı ve elevation gibi parametreleri ayarlayın.

### Yangın Tespiti

- Yangınları, ormansızlaşmayı veya çevresel değişimleri belirleyin.
- Araçlar
  - [NASA FIRMS](https://earthdata.nasa.gov/earth-observation-data/near-real-time/firms)
  - [Sentinel Hub Playground](https://apps.sentinel-hub.com/sentinel-playground/)
  - [Global Forest Watch](https://www.globalforestwatch.org/)
  - [Copernicus EFFIS](https://effis.jrc.ec.europa.eu/) AB orman yangını izleme portalı

### Uçakları Takip Etme ve Bulma

- Uydu görüntüsünün kesin çekim zamanını bulmak için [Apollo Hunter](https://imagehunter.apollomapping.com/) kullanın
- Sonra bulduğunuz uçağı izlemek için [FlightRadar](https://www.flightradar24.com/) kullanın
- Boyutu ve uçak özelliklerini doğrulayın
- [ADS-B Exchange](https://www.adsbexchange.com/) -- süzülmemiş küresel uçuş verisi

## Video Analiz

- Videoyla ilgili bağlam bulun
  - Tabelalar, pankartlar ve reklam panoları.
  - Mimari biçimler ve yapı malzemeleri.
  - Yol işaretlemeleri ve trafik işaretleri.
  - Araç plakaları
  - Kıyafet biçimleri ve yerel âdetler.
  - YouTube, Twitter veya TikTok gibi platformlarda video kesitlerini arayın.
- Metaveri Çıkarma
  - [YouTube Data Viewer](https://citizenevidence.amnestyusa.org/)
  - ExifTool: İndirilen video dosyalarından metaveri çıkarma.
- Platforma Özel Teknikler
  - TikTok ve Instagram
    - API'ler sık değişir; mümkün olduğunda platform ihracatlarını (export) tercih edin
    - Örnekleme sıklığı: hızlı değişen konular için 1-4 saat; sabit bir persona koruyun ve logları kaydedin
    - Konum etiketleri için kullanıcı profillerini analiz edin; ipucu için yorumları ve hashtag'leri inceleyin
  - **Bluesky AT Protocol**
    - DID almak için takma adları çözün: `https://bsky.social/xrpc/com.atproto.identity.resolveHandle?handle=<handle>`
    - Tam kimlik belgesini çıkarın: `https://plc.directory/<did>` (PLC operasyonları, handle geçmişi, PDS ucu döner)
    - Gerçek zamanlı firehose: Tüm ağ üzerinde canlı anahtar kelime/hashtag izleme için [Firesky](https://firesky.tv/) kullanın
    - Analitik: Takipçi grafikleri, gönderi etkileşimi, ağ analizi için [SkyView](https://bsky.jazco.dev/)
    - Erken arşivleyin: AT Protocol gönderi silmeye ve handle göçüne izin verir; DID'leri ve gönderi CID'lerini yakalayın
    - Etiketleyiciler ve moderasyon: Kullanıcının seçtiği etiketleyicileri kontrol edin (içerik görünürlüğünü etkiler); merkezi moderasyondan farklıdır
    - PDS (Personal Data Server): Kullanıcılar kendi kendine barındırabilir; veri velayetini anlamak için DID belgesinden tespit edin
  - **Mastodon / Fediverse**
    - Sunucu (instance) önemlidir: `@user@mastodon.social` ile `@user@infosec.exchange` farklıdır -- farklı yargı bölgeleri, moderasyon politikaları, kayıt tutma uygulamaları
    - Keşif için WebFinger: `https://<sunucu>/.well-known/webfinger?resource=acct:<kullanıcı>@<sunucu>` ActivityPub aktör URL'sini döndürür
    - Sunucular arası arama: [FediSearch](https://fedisearch.skorpil.cz/) herkese açık gönderileri toplar; tüm sunucular indeksli değildir
    - Sunucu enumerasyonu: Sunucu listeleri, istatistikler, yazılım sürümleri için [Fediverse Observer](https://fediverse.observer/), [Fediverse.party](https://fediverse.party/)
    - Graf analizi: Takipçi/takip listeleri varsayılan olarak herkese açıktır; ağ haritalaması için API üzerinden dışa aktarın
    - Gizlilik değerlendirmeleri: Bazı sunucular (örn. Pixelfed, PeerTube) farklı federasyon kurar; sunucu yazılım türünü kontrol edin
    - API ile arşivleme: ActivityPub nesneleri JSON-LD'dir; `id`, `published`, `content`, `attributedTo` alanlarını yakalayın
    - Silinen içerik: Federasyon asenkron çalışır; silmeler anında yayılmayabilir; önbellekleri ve relay sunucularını kontrol edin
- İşitsel İpuçları
  - Konuşulan diller veya lehçeler.
  - Arka plan sesleri (tren düdükleri, ezan, doğa sesleri).
  - Araçlar
    - [Audacity](https://www.audacityteam.org/): Ses düzenleme yazılımı
    - [Sonic Visualiser](https://www.sonicvisualiser.org/): Ses verisini görselleştirme
    - [SoundCMD](https://soundcmd.com/) Kitle Kaynaklı ses eşleştirme motoru
  - Metodoloji
    - Özgün ses desenlerini belirlemek için spektrogram oluşturun.
    - Müzik parçalarını tanımak için **Shazam** veya **SoundHound** kullanın.
- Anahtar Kareleri Çıkarın
  - Kare yakalamak için [FFmpeg](https://ffmpeg.org/) veya [VLC Media Player](https://www.videolan.org/vlc/) gibi araçlar kullanın.
  - Düzenli aralıklarla veya önemli değişimler olduğunda kareleri çıkarın.
  - Kamera savrulursa (pan) kareleri birleştirin ve panorama görüntü oluşturun.
  - Kamera bir sahnenin üzerinden savruluyorsa panorama oluşturun.
  - Kareleri, görsel jeokonumlama teknikleriyle aynı yöntemlerle analiz edin.
- Mümkün olduğunda orijinal yüklemeyi edinin (yeniden kodlamalardan kaçının); metaveriyi ve ses netliğini korursunuz.
- Platformların snowflake kimliklerini (örn. Discord, Twitter/X) çözerek olayların sunucu taraflı zaman damgalarını çıkarın.
- **Threads by Instagram**: Instagram API sınırlamalarına benzer; mümkün olduğunda web kazıma veya resmi ihracatları kullanın.
- **Video stabilize etme**: Dönüm noktalarını (landmark) daha iyi belirlemek için FFmpeg `deshake` veya Blender VSE ile panning/sarsıntılı görüntüyü stabilize edin.

## Kronolokasyon ve Zaman Analizi

### Gölge Analizi

- Görsel veya videonun çekildiği günün saati ve tarihi için gölgelerden yararlanın.
- Metodoloji
  - Görseldeki gölgelerin uzunluğunu ve yönünü belirleyin.
  - Gölgeyi düşüren nesneleri belirleyin (örn. direkler, binalar).
- Güneş Konumu Hesaplama
  - Güneş'in yükselme açısını hesaplamak için nesnenin yüksekliğini ve gölge uzunluğunu kullanın.
  - Azimutu (güneşin pusula yönünü) belirleyin.
- Araçlar
  - [SunCalc](https://www.suncalc.org/)
  - [ShadeMap](https://shademap.app/) -- etkileşimli 3-B gölge simülatörü
  - Bellingcat **Shadow-Finder** mikro aracı
    - Konum koordinatlarını girin.
    - Tarihleri ve saatleri gölge uzunluklarına ve yönlerine uyacak şekilde ayarlayın.
  - **SunCalc.net**: Ek özelliklere sahip benzer araç.
  - Tarih/saate göre hassas güneş açıları için NOAA Solar Calculator.
  - Tüm notlarda ve ekran görüntülerinde tutarlı biçimde UTC kullanın.
  - Temel uydu görüntülerini çapraz kontrol için OSM map-compare sitelerini ve EOX Cloudless katmanlarını kullanın.

### Astronomik Hesaplamalar

- Gece görüntüleri için zamanı ve konumu belirlemek için göksel cisimleri kullanın.
- Araçlar
  - [Stellarium](https://stellarium.org/): Planetaryum yazılımı
  - SkyMap: Mobil stargazing uygulaması.
  - [MoonCalc](https://www.mooncalc.org/)
- Metodoloji
  - Görünür yıldızları, takımyıldızları veya ay fazını belirleyin.
  - Farklı zamanlarda ve konumlarda gökyüzünü simüle etmek için yazılım kullanın.
  - Görseldeki göksel dizilimi belirli bir tarih ve saate eşleştirin.

### Uydu Görüntüsünde Zaman

- Zamandaki değişimi belirlemek için tarihsel uydu görüntülerini kullanın.
- Araçlar
  - **Google Earth Pro**:
    - Farklı tarihlerdeki görüntüleri görmek için tarihsel görüntü kaydırıcısını kullanın.
  - [Sentinel Hub EO Browser](https://apps.sentinel-hub.com/eo-browser/)
    - Sentinel ve Landsat verilerine erişin.
    - TimeLapse animasyonları oluşturun.
- Metodoloji
  - Konum koordinatlarını girin.
  - Uygun uydu veri setlerini seçin (Sentinel-2, Landsat 8).
  - Tarihleri daraltmak için ortamdaki değişimleri analiz edin.
  - Tekrarlanabilirlik gereği mümkünse koordinatları WKT olarak kaydedin ve önbellekteki tileset'leri hash'leyin.

## Tehdit Aktörü Araştırması

### Aktör Merkezli İş Akışı

- Kapsam Belirleme
  - Aktör hipotezini tanımlayın (örn. APT28, APT29, Turla, Sandworm; APT10, APT41, Mustang Panda, Volt Typhoon).
  - CERT'lerden ve satıcılardan tohum raporları toplayın; göstergeleri ve TTP'leri (Tactics, Techniques, Procedures) çıkarın.
- Gösterge toplama
  - Advisory ve raporlardan IOC'leri (alan adları, IP'ler, hash'ler, JA3/JA4, user-agent'lar) ayrıştırın; normalize edin ve tekrarları ayıklayın.
  - IOC'leri pasif DNS, CT logları, sandbox gönderimleri ve mümkün olduğunda açık telemetri ile doğrulayın.
- Altyapı haritalama
  - CT logları (SAN'lar, issuer, serial'ler), paylaşılan hosting, name-server yeniden kullanımı, registrar hesapları ve HTML/sayfa parmak izlerinden pivotlar oluşturun.
  - ASN/WHOIS geçmişi, RPKI/ROA durumu, jeokonum ve hosting sağlayıcı ilişkileriyle zenginleştirin.
- Artefakt profil çıkarma
  - PE/ELF metaveri çıkarın (PDB yolları, derleme zaman damgaları, Rich headers, kaynak dilini, kod imzalama sertifikaları).
  - Bulanık hash'lerle (SSDEEP/TLSH) kümeleyin ve packer/loader'ları belirleyin; yakın eşleşmeler için YARA ve sandbox'larda arama yapın.
- Sosyal ve tedarik pivotları
  - Geliştirici takma adları, kod parçacıkları, akademik tezler, iş ilanları ve yetki veya görev tanımına işaret eden tedarik kayıtları üzerinde pivot yapın.
- Sahtecilik analizi ve raporlama
  - Her bağlantıyı tartın (zayıf/orta/güçlü); alternatifleri belgeleyin; tek kaynaklı atıflardan kaçının.
  - TTP'leri MITRE ATT&CK'e eşleyin ve kaynakları kesin bölüm/sayfa ile belirtin.

### Atıf Disiplini

- Yeteneği niyetten ve sponsorluktan ayırın; ayna-işleme (mirror-imaging) hatasından kaçının.
- Üç kuralına (rule-of-three) uyun: bağlantıyı iddia etmeden önce en az üç bağımsız zayıf sinyal veya bir güçlü + bir zayıf sinyal isteyin.
- Geçici pivotlar (çözümlenen IP'ler) yerine kalıcı pivotları (registrar hesapları, kod imzalama sertifikası yeniden kullanımı, derleme yolu deyimleri) tercih edin.
- Belirsizlik düzeylerini ve güveni (örn. düşük/orta/yüksek) net biçimde işaretleyin ve korelasyonu kontrolle karıştırmayın.

### Rusya'ya Özgü Pivotlar

- Şirket/kişiler
  - Kurum ve direktörler için EGRUL/EGRIP çıktıları (resmi sicil; captcha korumalı) ve Rusprofile/Kontur.Focus özetleri.
  - Kamu satın alması: `zakupki.gov.ru` (ihaleler, yükleniciler), bölgesel portallar ve hibe listeleri.
  - Rol gereklilikleri, teknoloji yığınları ve ofis konumları için iş panoları (örn. `hh.ru`).
- Altyapı
  - RU WHOIS: `whois.tcinet.ru`; registrar hesaplarını, nserver desenlerini ve RU-center kullanımını kontrol edin.
  - Telegram yaygın kullanılır; kanalları, yöneticileri, çapraz gönderileri ve bot ekosistemlerini analiz edin.
- Medya/platformlar
  - VKontakte, Odnoklassniki, Rutube ve bölgesel haber portalları; Rusça ve harf çevirileriyle arama yapın.

### Çin'e Özgü Pivotlar

- Şirket/kişiler
  - Kayıtlı kuruluşlar için National Enterprise Credit Info System (`gsxt.gov.cn`); Tianyancha/Qichacha ile çapraz kontrol (ücretli/freemium).
  - ICP kayıtları (`beian.miit.gov.cn`) alan adlarını Birleşik Sosyal Kredi Kodları (USCC) üzerinden tüzel kişiliklere bağlamak için.
- Altyapı
  - CNNIC WHOIS ve hosting izleri; yaygın iç bulutlar (Aliyun, Tencent Cloud, Huawei Cloud) ve registrar desenleri.
- Medya/platformlar
  - Weibo, WeChat Official Accounts (`weixin.sogou.com` üzerinden), Zhihu, Bilibili, Douyin, Xiaohongshu; Çince ve Pinyin ile arayın.

### Altyapı ve İnternet Ölçümü

- IP'leri ASN'lere eşleyin (HE BGP Toolkit, RIPEstat, BGPView); peering ve hosting ekosistemlerini gözlemleyin.
- Sertifika yeniden kullanımı ve tescil sıklığı için CT loglarını (crt.sh) kontrol edin; konular/issuerlar/serial numaraları üzerinden pivot yapın.
- HTML parmak izleri, favicon'lar (mmh3) ve betik hash'lerini yakalamak ve kümelemek için URLScan ve benzeri crawler'ları kullanın.
- DNS'i zaman içinde izleyin (SecurityTrails PDNS, DNSDB) alt alan adı devirleri (churn) ve hazırlık (staging) alan adlarını yakalamak için.

## Kişiler ve Sosyal Medya Araştırması

### Kullanıcı Adı Enumerasyonu

- Araçlar:
  - [WhatsMyName](https://whatsmyname.app/)
  - [NameCheckup](https://namecheckup.com/)
  - [Sherlock](https://github.com/sherlock-project/sherlock)

### Profil Fotoğrafı ve Yüz Arama

- Araçlar:
  - [PimEyes](https://pimeyes.com/)
  - [Exposing.ai](https://exposing.ai/)
  - Azure Face API (uyumluluk politikalarına tabi)

### Sosyal Grafik ve İçerik Analizi

- Araçlar:
  - [Maltego](https://www.maltego.com/)
  - [snscrape](https://github.com/snscrape/snscrape)
  - [SocialBlade](https://socialblade.com/)
  - Bluesky/Mastodon: sunucu explorer'ları ve handle çözücüleri kullanın; Fediverse üzerinden pivot yapın

## Altyapı OSINT

### IP ve Alan Adı Keşfi

- Araçlar:
  - [Shodan](https://www.shodan.io/)
  - [Censys](https://censys.io/)
  - [Onyphe](https://www.onyphe.io/)
  - [DNSDB](https://www.farsightsecurity.com/solutions/dnsdb/)

### Sertifika ve Pasif DNS

- Araçlar:
  - [crt.sh](https://crt.sh/)
  - [SecurityTrails](https://securitytrails.com/)

### Kötü Amaçlı Yazılım ve Artefakt Analiz İş Akışı

- Statik ön sınıflandırma (triage)
  - Hash (SHA‑256), strings, import tabloları, PDB yolu, Rich header, kaynaklar; VT/Malpedia aile ipuçlarını kontrol edin (yalnızca AV etiketlerine dayanmayın).
- Dinamik/sandbox
  - Ağ IOC'leri, mutex'ler, düşen dosyalar ve C2 desenlerini toplamak için sandbox'larda çalıştırın (ANY.RUN, Hybrid Analysis, CAPE, Tria.ge).
- Kümeleme
  - İlgili örnekleri bulmak için SSDEEP/TLSH ve YARA eşleşmelerini kullanın; yapılandırma şemalarını ve protokol tuhaflıklarını karşılaştırın.
- Raporlama
  - IOC'leri normalize edin (mümkünse STIX 2.1), ATT&CK teknik kimliklerini ekleyin ve yeniden üretim adımlarını verin.

### Telegram/WeChat Araştırması

- Telegram
  - Kanal büyümesi, kesişimler ve yönlendirme grafikleri için herkese açık analitikleri kullanın (TGStat, Telemetr, Combot).
  - Kanalları Telegram Desktop ile dışa aktarın; mesaj kimliklerini, zaman damgalarını (UTC) ve medya hash'lerini koruyun.
- WeChat
  - Official Accounts için `weixin.sogou.com` ile arama yapın; makaleleri arşivleyin (PNG + WARC); `__biz` kimliklerini ve yayıncı metaverisini yakalayın.
  - Link çürümesi ve içerik kaldırma bekleyin -- erken arşivleyin.

## Otomasyon ve Vaka Yönetimi

- Araçlar:
  - [Hunchly](https://www.hunch.ly/) (tarayıcı kanıt yakalama)
  - [Kasm Workspaces](https://kasmweb.com/) OSINT'e hazır çalışma alanı görüntüleri
  - [ArchiveBox](https://archivebox.io/) -- kendi kendine barındırılan web arşivleyici
  - [SingleFileZ](https://github.com/gildas-lormeau/SingleFileZ)

## Sentetik Medya Doğrulama

- Araçlar:
  - [Sensity AI](https://sensity.ai/)
  - [Hive Moderation](https://hivemoderation.com/)
  - [Reality Defender](https://realitydefender.com/)

