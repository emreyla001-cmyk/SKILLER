---
name: offensive-osint
description: "Saldırı güvenliği, red team istihbarat toplama ve bug bounty keşfi için kapsamlı OSINT metodolojisi skill'i. Alan adı keşfi (recon), e-posta toplama, sosyal medya profil çıkarma, GitHub/kod sızıntıları, Shodan/Censys enumerasyonu, ihlal verisi sorgulama, çalışan profili çıkarma, altyapı haritalama, kriptopara izleme, geo-uzamsal istihbarat ve yapay zekâ destekli analiz iş akışlarını kapsar. Bir hedef alan adı veya kuruluşa karşı keşif yaparken, bir kişiyi veya kuruluşu araştırırken, kriptopara akışlarını izlerken, görselleri veya olayları jeokonumlarken ya da bir saldırı yüzeyi haritası oluştururken kullanın."
---

# Saldırı Amaçlı OSINT Metodolojisi

## İş Akışı

1. Hedef kapsamını tanımlayın (alan adı, kuruluş, kişi, kripto adresi veya coğrafi konu)
2. Kapsama göre aşağıdaki geçerli kategorileri seçin
3. Her kategoride yukarıdan aşağıya çalışın; keşfedilen artefaktlar üzerinden pivot yapın
4. Her önemli artefaktı arşivleyin: URL + zaman damgası + ekran görüntüsü (PNG) + hash (SHA-256)
5. Tekrarlanabilirlik için `run_id` ve araç sürümleriyle bulguları JSONL olarak kaydedin
6. Her aracın döndürdüklerine göre sonraki adımları önerin

---

## Genel OSINT

- [Bookmarks](https://tools.myosint.training/) — Kapsamlı OSINT yer imleri
- [OSINT Framework](https://osintframework.com/) — Araç/kaynak dizini
- [IntelTechniques Tools](https://inteltechniques.com/tools/) — Araştırma araçları paketi
- [Bellingcat Toolkit](https://www.bellingcat.com/resources/2024/09/24/bellingcat-online-investigations-toolkit/) — Araştırmacı gazetecilik araçları
- [CyberSudo OSINT Toolkit](https://docs.google.com/spreadsheets/d/1EC0sKA_W9znzsxUt0wye9UYtyATXw5m8) — OSINT web siteleri listesi
- [Google Dorks](https://dorksearch.com/) — Verimli Google araması
- [Distributed Denial of Secrets](https://ddosecrets.com/) — Sızmış veriler
- [Country-Specific Resources](https://digitaldigging.org/osint/) — Ülke hedefli OSINT kaynağı

### Arama Motorları

| Araç | Notlar |
|------|-------|
| [Carrot2](https://search.carrot2.org/#/search/web) | Sonuçları konuya göre kümeleyen (cluster) arama |
| [etools](https://www.etools.ch/) | Meta arama motoru |
| [Kagi](https://kagi.com/) | Gizlilik öncelikli, kişiselleştirilmemiş sonuçlar |
| [Brave Search](https://search.brave.com/) | Bağımsız indeks; özel sıralama için Goggles |
| [PDF Search](https://www.pdfsearch.io/) | PDF dosyalarını arama ve içindekiler tablosunu görüntüleme |
| [Google Fact Check Explorer](https://toolbox.google.com/factcheck/explorer) | Siteler arası doğrulama (fact-check) araması |

---

## Kullanıcı Adı ve E-posta Araştırması

| Araç | Amaç |
|------|---------|
| [Sherlock](https://github.com/sherlock-project/sherlock) | Sosyal ağlarda kullanıcı adı araması |
| [Maigret](https://github.com/soxoj/maigret) | Birçok siteden kullanıcı adına göre profil toplama |
| [What's My Name](https://whatsmyname.app/) | Platformlar arası kullanıcı adı araması |
| [Holehe](https://github.com/megadose/holehe) | E-postanın platformlarda kayıtlı olup olmadığını kontrol etme |
| [Epieos](https://epieos.com/) | E-posta adresi pivotları ve metaverisi |
| [OSINT Industries](https://osint.industries/) | E-posta/kullanıcı adı/telefon sorguları |
| [Hunter.io](https://hunter.io/) | Bir alan adı için e-posta adresi bulma |
| [EmailRep](https://emailrep.io/) | E-posta itibarı ve ilişkili veriler |
| [Emailable](https://emailable.com/) | E-postanın varlığını doğrulama |
| [Mugetsu](https://mugetsu.io/) | X/Twitter kullanıcı adı geçmişi |
| [RocketReach](https://rocketreach.co/) / [Apollo](https://www.apollo.io/) | E-posta zenginleştirme ve desen tahmini |
| [PhoneInfoga](https://github.com/sundowndev/phoneinfoga) | Telefon numarası istihbaratı çerçevesi |

**Tarayıcı uzantıları:** [GetProspect](https://chromewebstore.google.com/detail/email-finder-getprospect/bhbcbkonalnjkflmdkdodieehnmmeknp), [SignalHire](https://chrome.google.com/webstore/detail/signalhire-find-email-or/aeidadjdhppdffggfgjpanbafaedankd)

---

## Kişi Arama

- [TruePeopleSearch](https://www.truepeoplesearch.com/) — Ücretsiz ABD kişi arama
- [WhitePages](https://www.whitepages.com/) — İletişim bilgileri
- [Spokeo](https://www.spokeo.com/) — Kişi arama motoru
- [Webmii](https://webmii.com/) — Kişi arama
- [Pipl](https://pipl.com/) — Derin web kişi araması (ücretli)
- [Clearbit](https://clearbit.com/) — Şirket/kişi veri zenginleştirme
- [FaceCheck](https://facecheck.id/) / [FaceSeek](https://faceseek.online/) — Ters yüz araması

---

## Telefon Numarası OSINT

- [TrueCaller](https://www.truecaller.com/) — Arayan kimliği ve spam engelleme
- [ThatsThem](https://thatsthem.com/) — Ters telefon araması
- [Infobel](https://infobel.com/) — ABD dışı telefon araması
- [FreeCarrierLookup](https://freecarrierlookup.com/) — Operatör/tür sorgusu (ABD)
- [NumlookupAPI](https://numlookupapi.com/) [Freemium] — Programatik operatör/hat türü kontrolleri
- [CallerIDTest](https://calleridtest.com/) — Telefon araması
- [Advanced Background Checks](https://www.advancedbackgroundchecks.com/) — Bir numaraya bağlı tüm kişiler

---

## Sosyal Medya

| Platform | Araç |
|----------|------|
| Instagram | [Picuki](https://www.picuki.com/) — hesapsız profil görüntüleme |
| X/Twitter | [snscrape](https://github.com/snscrape/snscrape) — tercih edilen CLI kazıyıcı (scraper); Twint yalnızca yedek olarak |
| Facebook | [Graph Search](https://inteltechniques.com/tools/Facebook.html), [sowsearch.info](https://sowsearch.info/), [lookup-id.com](https://lookup-id.com/), [whopostedwhat.com](https://whopostedwhat.com/) |
| Facebook (araştırma) | [Meta Content Library](https://transparency.meta.com/researcher) — CrowdTangle halefi (araştırmacı onaylı) |
| YouTube/Twitch | [Social Blade](https://socialblade.com/) — analitik |
| TikTok | [Tokboard](https://tokboard.com/) — trend ve profil analitiği |
| Reddit | [Reveddit](https://www.reveddit.com/) — silinmış içerik; [RedTrack.social](https://redtrack.social/) — kullanıcı geçmişi |
| Bluesky | [Firesky](https://firesky.tv/) — gerçek zamanlı firehose; [SkyView](https://bsky.jazco.dev/) — takipçi grafikleri |
| Mastodon | [FediSearch](https://fedisearch.skorpil.cz/) — sunucular arası arama; [Fedifinder](https://fedifinder.glitch.me/) — Mastodon'daki Twitter kullanıcılarını bulma |
| Yüzler | [Search4Faces](https://search4faces.com/) |

---

## Kamu Kayıtları ve Şirket Bilgileri

- [OpenCorporates](https://opencorporates.com/) — Dünyanın en büyük açık şirket veritabanı
- [SEC EDGAR](https://www.sec.gov/edgar.shtml) — ABD şirket beyanları
- [OpenOwnership Register](https://register.openownership.org/) — Fiili yararlanıcı sahiplik (beneficial ownership) veri setleri
- [MuckRock](https://www.muckrock.com/) — FOIA arşivi ve talep takibi
- [EU Tenders (TED)](https://ted.europa.eu/) — AB satın alma duyuruları
- [World Bank Projects](https://projects.worldbank.org/) — Proje ve satın alma kayıtları

### RU/CN Kayıt Sistemleri

**Rusya:** [Rusprofile](https://www.rusprofile.ru/), [Kontur.Focus](https://focus.kontur.ru/) (freemium), [zakupki.gov.ru](https://zakupki.gov.ru/) (satın alma), EGRUL/EGRIP (resmi, captcha korumalı)

**Çin:** [GSXT](https://www.gsxt.gov.cn/) (National Enterprise Credit), [Qichacha](https://www.qcc.com/)/[Tianyancha](https://www.tianyancha.com/) (freemium), [MIIT ICP/Beian](https://beian.miit.gov.cn/) (ICP beyanları)

### Yaptırımlar ve Uyumluluk

- [OFAC SDN List](https://sanctionssearch.ofac.treas.gov/)
- [EU Sanctions Map](https://www.sanctionsmap.eu/)
- [OpenSanctions](https://www.opensanctions.org/) — Toplanmış kişi/varlık veri setleri
- [OCCRP Aleph](https://aleph.occrp.org/) — Araştırma belgeleri, sızıntılar, şirket kayıtları

---

## İhlal ve Sızıntı Verileri

- [Have I Been Pwned](https://haveibeenpwned.com/) — İhlal sorgusu; Pwned Passwords API (k-anonymity)
- [Dehashed](https://dehashed.com/) — Kimlik bilgisi arama
- [IntelX](https://intelx.io/) — Veri istihbaratı
- [LeakCheck](https://leakcheck.io/) — İhlal sorguları
- [Snusbase](https://snusbase.com/) — Veritabanı ihlal sorguları
- [BreachDirectory](https://breachdirectory.org/) — Son ihlal kimlik bilgileri
- [Scattered Secrets](https://scatteredsecrets.com/)
- [Cavalier (Hudson Rock)](https://cavalier.hudsonrock.com/) — Infostealer sorguları
- [Phonebook](https://phonebook.cz/)
- [LeakPeek](https://leakpeek.com/)

---

## Altyapı ve Saldırı Yüzeyi OSINT

- [Shodan](https://www.shodan.io/) — İnternete bağlı cihaz/servis arama
- [Censys](https://search.censys.io/) — Host ve sertifika enumerasyonu
- [GreyNoise](https://viz.greynoise.io/) — Arka plan gürültüsünü hedefli taramalardan ayırma
- [SecurityTrails](https://securitytrails.com/) — Pasif DNS ve varlık keşfi
- [SpiderFoot](https://www.spiderfoot.net/) — Otomatik keşif ve korelasyon
- [theHarvester](https://github.com/laramies/theHarvester) — Alt alan adı, e-posta, metaveri toplama
- [Recon-ng](https://github.com/lanmaster53/recon-ng) — Web keşif çerçevesi
- [Amass](https://github.com/owasp-amass/amass) / [Subfinder](https://github.com/projectdiscovery/subfinder) — Pasif alt alan adı keşfi
- [BuiltWith](https://builtwith.com/) — Teknoloji yığını (tech stack) enumerasyonu
- [Netlas](https://netlas.io/) — Ölçekli HTTP/DNS/sertifika pivotları
- [BinaryEdge](https://www.binaryedge.io/) / [FOFA](https://fofa.so/) / [ZoomEye](https://www.zoomeye.org/) — Shodan/Censys'i tamamlayan altyapı pivotları
- [RiskIQ PassiveTotal](https://community.riskiq.com/) — Pasif DNS/sertifika/host pivotları
- [Spur](https://spur.us/) — IP sorguları ve izleme
- [Robtex](https://www.robtex.com/) — Pasif DNS ve altyapı pivotları

### ASN/BGP ve İnternet Ölçümü

- [Hurricane Electric BGP Toolkit](https://bgp.he.net/) — ASN, önek (prefix), komşu (peer), IRR verileri
- [RIPEstat](https://stat.ripe.net/) — IP/ASN geçmişi, yönlendirme, jeokonum, kötüye kullanım iletişimleri
- [BGPView](https://bgpview.io/) — ASN ve önek explorer'ı
- [bgp.tools](https://bgp.tools/) — Temiz ASN/IX görünümleri, yönlendirme detayları
- [PeeringDB](https://www.peeringdb.com/) — Tesis ve peering bilgileri

### Sertifikalar ve CT İzleme

- [crt.sh](https://crt.sh/) — Certificate Transparency loglarında arama
- [Censys Certificates](https://search.censys.io/certificates) — CT ve x509 öznitelik pivotları
- [CertStream](https://certstream.calidog.io/) — WebSocket üzerinden gerçek zamanlı CT beslemesi
- [Rapid7 Open Data](https://opendata.rapid7.com/) — Sonar DNS/HTTP/SSL veri setleri
- [Cert Spotter](https://sslmate.com/certspotter) [Freemium] — CT izleme ve alarmlar
- Favicon hash'i (mmh3): altyapıyı kümeleme; Shodan/Censys favicon aramasıyla birlikte kullanın

---

## Tehdit İstihbaratı ve IOC'ler

- Satıcı/CERT uyarıları: CISA/NSA/CSA ortak uyarıları, CERT-EU, NCSC-UK, JPCERT/CC, CERT-UA
- [MISP Project](https://www.misp-project.org/) ve herkese açık MISP beslemeleri
- [OpenCTI](https://www.opencti.io/) — CTI bilgi grafiği
- [Malpedia](https://malpedia.caad.fkie.fraunhofer.de/) — Kötücül yazılım aileleri, YARA, referanslar
- [ThreatFox](https://threatfox.abuse.ch/) / [URLHaus](https://urlhaus.abuse.ch/) / [SSLBL](https://sslbl.abuse.ch/)
- [MalwareBazaar](https://bazaar.abuse.ch/) — Hash tabanlı örnek paylaşımı
- [PhishTank](https://www.phishtank.com/) / [OpenPhish](https://openphish.com/)

### Kötücül Yazılım Analizi ve Sandbox'lar

- Statik analiz: [pefile](https://github.com/erocarrera/pefile), [FLOSS](https://github.com/mandiant/flare-floss), [capa](https://github.com/mandiant/capa)
- Benzerlik: SSDEEP, TLSH
- Sandbox'lar: [ANY.RUN](https://any.run/), [Hybrid Analysis](https://www.hybrid-analysis.com/), [CAPE](https://capesandbox.com/), [Tria.ge](https://tria.ge/)
- İstihbarat: [Intezer](https://analyze.intezer.com/) (kod yeniden kullanımı), [VirusTotal](https://www.virustotal.com/) (**dikkat**: yüklemeler herkese açık hale gelir)
- TLS parmak izleri: [JA3](https://github.com/salesforce/ja3), [JA4](https://github.com/FingerprinTLS/ja4)

---

## Kriptopara OSINT

### Blockchain Explorer'ları

| Zincir | Explorer |
|-------|---------|
| Bitcoin | [Blockchain.com](https://www.blockchain.com/explorer), [Blockchair](https://blockchair.com/) |
| Ethereum | [Etherscan](https://etherscan.io/) |
| BNB Chain | [BSCScan](https://bscscan.com/) |
| Polygon PoS | [PolygonScan](https://polygonscan.com/) |
| Solana | [Solscan](https://solscan.io/) |
| Çok zincirli | [OKLink](https://www.oklink.com/) [Freemium], [Cielo](https://cielo.io/) |

**L2 Explorer'ları:** [Arbiscan](https://arbiscan.io/), [Optimistic Etherscan](https://optimistic.etherscan.io/), [BaseScan](https://basescan.org/), [zkSync Era](https://explorer.zksync.io/), [L2Beat](https://l2beat.com/) (risk/TVL karşılaştırması)

### İşlem Takibi ve Analitik

- [Arkham](https://www.arkhamintelligence.com/) — Çok zincirli explorer, varlık etiketleri, grafikler, alarmlar
- [TRM](https://www.trmlabs.com/) — Adres/işlem grafikleri
- [MetaSleuth](https://metasleuth.io/) — Görsel kripto akış analizi
- [Breadcrumbs](https://www.breadcrumbs.app/) [Freemium] — Görsel grafikleme ve etiketleme
- [Bubblemaps](https://bubblemaps.io/) — Sahip yoğunlaşması görselleştirme
- [Whale Alert](https://whale-alert.io/) — Büyük işlem izleme
- [Chainalysis](https://www.chainalysis.com/) / [Crystal Blockchain](https://crystalblockchain.com/) — Profesyonel analitik
- [GraphSense](https://graphsense.info/) — Kriptopara analitik platformu
- [Nansen](https://www.nansen.ai/) — Smart Money etiketleri (ücretli)
- [Dune](https://dune.com/) — Özel blockchain veri sorguları
- [Token Sniffer](https://tokensniffer.com/) — Honeyedilmiş (honeypot) ve dolandırıcı token tespiti

### NFT ve Borsa İstihbaratı

- [OpenSea](https://opensea.io/) / [NFTScan](https://www.nftscan.com/) — NFT pazaryeri/explorer
- [DappRadar](https://dappradar.com/) — NFT satışları ve pazaryeri faaliyetleri
- [CoinGecko](https://www.coingecko.com/) / [CoinMarketCap](https://coinmarketcap.com/) — Piyasa verisi
- [Glassnode](https://glassnode.com/) — Zincir-üzerinde piyasa istihbaratı

### Köprü (Bridge) İzleme

- [Socketscan](https://socketscan.io/) — EVM köprü explorer'ı
- [L2Beat Bridges](https://l2beat.com/bridges) — Köprü risk analizi
- [Pulsy](https://pulsy.io/) — Köprü explorer toplayıcısı

---

## Medya İstihbaratı

### Ters Görsel ve Yüz Arama

- [Google Images](https://images.google.com/) — Genel ters görsel arama
- [TinEye](https://tineye.com/) — Ters görsel arama
- [Yandex Images](https://yandex.com/images/) — Rusça/Doğu Avrupa içerikleri için etkili
- [PimEyes](https://pimeyes.com/en) — Yüz tabanlı görsel arama
- [FaceCheck](https://facecheck.id/) — Fotoğrafla kişi bulma

### Görsel Adli Bilişimi

- [Forensically](https://29a.ch/photo-forensics/) — Dijital görsel adli bilişim araç seti
- [ExifTool](https://exiftool.org/) — Metaveri okuma/yazma/düzenleme
- [Jimpl](https://jimpl.com/) — Çevrimiçi EXIF görüntüleyici
- [Metadata Viewer](https://metadataremover.ai/metadata-viewer) — Tarayıcıda yerel EXIF, IPTC, XMP ve desteklenen C2PA incelemesi
- [FOCA](https://www.elevenpaths.com/labstools/foca) — Belgelerdeki metaveri
- [Metagoofil](https://www.edge-security.com/metagoofil.php) — Kamu belgelerinden metaveri çıkarma
- [C2PA Verify](https://verify.contentauthenticity.org/) — İçerik kimlik bilgilerini ve AI kökenini (provenance) doğrulama

Orijinal artefaktı koruyun ve karar vermeden önce önemli metaveri değerlerini ikinci bir ayrıştırıcıla doğrulayın.

### Video Analizi

- [YouTube Data Viewer](https://citizenevidence.amnestyusa.org/) — YouTube metaverisi çıkarma
- [InVID & WeVerify](https://www.invid-project.eu/tools-and-services/invid-verification-plugin/) — Video doğrulama tarayıcı uzantısı
- [YouTube Geo Tag](https://mattw.io/youtube-geofind/location) — Geo etiketlerle video jeokonumlama
- [MediaInfo](https://mediaarea.net/en/MediaInfo) — Video/ses için teknik/etiket bilgisi
- Snap Map (herkese açık hikâyeler) — Bölge/olay bağlamı

### Medya için Tarayıcı Uzantıları

- [Fake News Debunker by InVID & WeVerify](https://chrome.google.com/webstore/detail/fake-news-debunker-by-inv/mhccpoafgdgbhnjfhkcmgknndkeenfhe)
- [RevEye Reverse Image Search](https://chrome.google.com/webstore/detail/reveye-reverse-image-sear/kejaocbebojdmebagkjghljkeefgimdj)
- [EXIF Viewer Pro](https://chrome.google.com/webstore/detail/exif-viewer-pro/mmbhfeiddhndihdjeganjggkmjapkffm)
- [Wayback Machine Extension](https://chrome.google.com/webstore/detail/wayback-machine/fpnmgdkabkmnadcjpehmlllkndpkmiak)
- [Search by Image](https://chromewebstore.google.com/detail/search-by-image/cnojnbdhbhnkbcieeekonklommdnndci)

---

## Coğrafi Uzamsal İstihbarat (Geospatial Intelligence)

### Uydu Görüntüleri ve Haritalama

- [Google Maps](https://www.google.com/maps) / [Bing Maps](https://www.bing.com/maps/) — Genel haritalama
- [Sentinel Hub EO Browser](https://apps.sentinel-hub.com/eo-browser/) — Sentinel/Landsat uydu görüntüleri
- [NASA Worldview](https://worldview.earthdata.nasa.gov/) — NASA uydu görüntüleri
- [Zoom Earth](https://zoom.earth/) — Canlı uydu görüntüleri ve hava durumu
- [Wayback Imagery](https://livingatlas.arcgis.com/wayback/) — Tarihsel uydu görüntüleri
- [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/map/) — Yangın/ateş noktası verileri
- [Open Infrastructure Map](https://openinframap.org/) — Küresel altyapı ağları
- [Windy](https://www.windy.com/) — Canlı hava durumu haritası

### Jeokonumlama Araçları

- [Mapillary](https://www.mapillary.com/app) — Kitle kaynaklı sokak düzeyi görüntüler
- [KartaView](https://kartaview.org/) — Açık kaynak sokak düzeyi görüntüler
- [Overpass Turbo](https://overpass-turbo.eu/) — İleri OpenStreetMap sorguları
- [SunCalc](https://www.suncalc.org/) — Kronolokasyon için güneş konumu
- [GeoNames](https://www.geonames.org/) — Coğrafi veritabanı
- [PeakVisor](https://peakvisor.com/) — Dağ zirvelerini belirleme
- [GeoGuesser tips](https://somerandomstuff1.wordpress.com/2019/02/08/geoguessr-the-top-tips-tricks-and-techniques/) — Jeokonumlama metodolojisi

**Sokak Görünümü:** Google Street View, [Apple Maps](https://maps.apple.com/), [Yandex Maps](https://yandex.com/maps/), [Baidu Maps](https://map.baidu.com/)

### Uçuş OSINT

- [FlightRadar24](https://www.flightradar24.com/) / [FlightAware](https://www.flightaware.com/) / [RadarBox](https://www.radarbox.com/)
- [ADSBExchange](https://www.adsbexchange.com/) — Toplum kaynaklı süzülmemiş ADS-B beslemesi
- [Planespotters](https://www.planespotters.net/) — Kuyruk numarasına göre filo/gövde geçmişi
- [AirFrames](https://www.airframes.org/) / [JetPhotos](https://www.jetphotos.com/) — Görsel doğrulama

### Denizcilik OSINT

- [MarineTraffic](https://www.marinetraffic.com/) — Canlı AIS gemi takibi
- [VesselFinder](https://www.vesselfinder.com/) — Küresel gemi hareketleri ve liman çağrıları
- [FleetMon](https://www.fleetmon.com/) — Tarihsel AIS verisi ve analitik
- [Global Fishing Watch](https://globalfishingwatch.org/map/) — Balıkçı gemisi davranışı ve AIS boşluk analizi

---

## Yapay Zekâ Destekli OSINT

> **Uyarı:** Hiçbir zaman PII, hassas IOC'ler veya özgün pivotları bulut tabanlı LLM'lere yapıştırmayın. Girdileri kayıt ederler ve eğitim için kullanabilirler. Hassas analiz için yerel modelleri (Ollama, LM Studio) kullanın.

| Araç | Güçlü Yönü |
|------|---------|
| [ChatGPT](https://chat.openai.com/) (ücretli) | Log ayrıştırma, veri seti analizi, CSV/JSON için Code Interpreter, görsel OCR için GPT-4 Vision |
| [Claude](https://claude.ai/) (ücretli) | Büyük belge yığınları ve rapor sentezi için 200K token bağlam |
| [Gemini 1.5 Pro](https://gemini.google.com/) | 2M token bağlam; atıflı Deep Research modu |
| [Perplexity Pro](https://www.perplexity.ai/) (ücretli) | Gerçek zamanlı web araması + akıl yürütme; çok sorgulu sentez |

**Yerel/gizlilik koruyan:** [Ollama](https://ollama.com/) (Llama 3, Mistral), [LM Studio](https://lmstudio.ai/), [GPT4All](https://gpt4all.io/)

### Ticari Yapay Zekâ OSINT Platformları

- [Cylect](https://www.cylect.io/) — Yapay zekâ varlık çıkarma ve bağlantı analizi
- [Fivecast Matrix](https://www.fivecast.com/products/matrix/) — Sosyal medya veri setleri için üretici yapay zekâ ön sınıflandırması (triage)
- [Recorded Future](https://www.recordedfuture.com/) — Yapay zekâ destekli tehdit istihbaratı
- [DarkOwl Vision](https://www.darkowl.com/) — Yapay zekâ destekli darknet veri analizi

### Deepfake ve Sentetik Medya Tespiti

- [Sensity AI](https://sensity.ai/) — Deepfake tespiti
- [Reality Defender](https://realitydefender.com/) — Yapay zekâ üretimi içerik tespiti
- [Adobe Content Credentials Verify](https://contentcredentials.org/verify) — C2PA doğrulayıcı
- [CarNet](https://carnet.ai/) — Yapay zekâ araç modeli tanıma (jeokonumlama için kullanışlı)

---

## Arşivleme ve Kanıt Koruma

- [archive.today](https://archive.today/) — Ekran görüntülü tek sayfa içerik arşivleyici
- [URLScan.io](https://urlscan.io/) — Kaynak haritalı, talep üzerine web sayfası taraması
- [ArchiveBox](https://archivebox.io/) — Kendi kendine barındırılan arşivleme (HTML, PDF, ekran görüntüleri, medya)
- [Hunchly](https://www.hunch.ly/) — Araştırmacılar için kanıt yakalama (ücretli)
- Wayback SavePageNow API v3 — İş kimlikli (job ID) talep üzerine arşivleme
- [SingleFileZ](https://github.com/gildas-lormeau/SingleFileZ) — Çevrimdışı HTML arşivleri için tarayıcı uzantısı
- [Kasm Workspaces](https://kasmweb.com/) — Kapsayıcılaşmış OSINT çalışma alanı/tarayıcı izolasyonu

**Kanıt işleme:**
- Yakalama: URL + zaman damgası + PNG ekran görüntüsü + WARC/SingleFileZ arşivi
- İndirilen tüm dosyaların hash'ini al (SHA-256) ve vaka notlarına kaydet
- Vaka başına ayrı iş profilleri/kapsayıcılar kullanın; kanıtları salt-okunan saklayın
- Tekrarlanabilirlik için `run_id` ve araç sürümleriyle JSONL (NDJSON) logları kullanın

---

## Otomasyon ve İş Akışları

- [n8n](https://n8n.io/) — Kendi kendine barındırılan iş akışı otomasyonu (örn. RSS → kazıma → alarm hatları)
- [Huginn](https://github.com/huginn/huginn) — Ajan tabanlı izleme, kazıma, uyarma
- [Playwright](https://playwright.dev/) — Gizlilik eklentileriyle headless tarayıcı otomasyonu
- [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler) — WARC ihraçlı arşiv kazıması
- [Prefect](https://www.prefect.io/) / [Apache Airflow](https://airflow.apache.org/) — Veri hatları için iş akışı orkestrasyonu

---

## Bölgeye Özel Arama Motorları

- Rusya/BDT: [Yandex](https://yandex.com/), [Mail.ru Search](https://go.mail.ru/)
- Çin: [Baidu](https://www.baidu.com/), [Sogou](https://www.sogou.com/), [360 Search](https://www.so.com/)
- Rusya sosyal: [VK](https://vk.com/), [OK.ru](https://ok.ru/)
- Çin sosyal: [Weibo](https://weibo.com/), [Bilibili](https://www.bilibili.com/), [Zhihu](https://www.zhihu.com/), [Douyin](https://www.douyin.com/)

---

## Telegram ve Mesajlaşma İstihbaratı

- [TGStat](https://tgstat.com/) — Kanal analitikleri ve arama
- [Telemetr](https://telemetr.io/) — Kanal büyümesi, kesişimler, yönlendirmeler
- [Combot](https://combot.org/) — Grup analitiği (kısmen ücretli)
- [TelegramDB Search Bot](https://t.me/TGdb_bot) — Temel Telegram OSINT
- [Discord ID](https://discord.id/) — Temel Discord hesap bilgileri
- Sogou Weixin araması — WeChat Official Accounts içerik araması
- Herkese açık Telegram kanallarını görüntüleme: `https://t.me/s/<channel>`
