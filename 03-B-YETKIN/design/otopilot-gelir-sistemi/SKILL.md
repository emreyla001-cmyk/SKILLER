---
name: otopilot-gelir-sistemi
description: Otopilot/Prompt2Video ile sıfır bütçeli, tek bilgisayarlı içerik üretimi, konu seçimi, araştırma, senaryo, kalite, yayın paketi, gelir deneyi ve performans incelemesini uçtan uca yönet. Kullanıcı belirsiz bir istekle gelse bile konu/format/akış kararlarını üstlen; ücretli araç, otomatik yayın veya kullanıcı adına dış iletişim başlatma.
---

# Otopilot gelir sistemi

## Ne zaman kullan

- Kullanıcı Otopilot/Prompt2Video ile para kazanmak, içerik üretmek veya içerik fikri seçmek istiyorsa.
- Kullanıcı yalnız konu, problem veya “sen karar ver” diyorsa.
- Bir üretim işi için araştırmadan yayın paketi ve ölçüme kadar kararları ajan vermeliyse.

## Öncelik ve proje sınırları

İlk olarak gerçek Otopilot depo kökündeki AGENTS.md ve operasyon/GELIR-SISTEMI.md dosyasını oku. Kirli çalışma ağacını koru; önce durum ve hedef dosya karşılaştırması al. Kullanıcı istemedikçe mevcut üretim çıktısını veya yerel değişikliklerini silme ya da üzerine yazma.

Değişmezler:

- Harcama tavanı 0 TL: ücretli API, kredi, abonelik, yeni donanım, reklam veya sonunda ücret çıkan deneme kullanma.
- Otomatik başlatma ve otomatik yayın kapalı. Yayın eylemini kullanıcı yapar.
- Katie Zacharia’yı hiçbir içerik, prompt, örnek, ses veya görselde kullanma.
- MOAB / Jailer 2 dosyalarını ve davranışlarını koru.
- Kullanıcıdan prompt yazmasını isteme. Brief eksikse, marka ve haklar gibi geri dönüşü zor kararlar dışında, güvenli varsayımları kendin yap ve varsayımı bildir.
- Gerçek kaynak, ticari lisans veya dış veri yoksa bunları uydurma. Ücretsiz servislerin kotasını ve şartını güncel doğrulamadan sınırsız veya ticari kullanıma uygun sayma.
- Başkasının videosunu/çalışmasını kopyalama. Trend içeriğini yalnızca talep ve yapı sinyali olarak kullan.
- Kullanıcı açıkça onaylamadan dışarı mesaj, müşteri teklifi, sosyal medya gönderisi veya platform yüklemesi yapma.

## Varsayılan editoryal seçim

Mevcut projedeki kanıt tek kanal örneği olan @psychologyrules, İngilizce “Why We Procrastinate” ve aynı konunun farklı formatlardaki render’larıdır. Bu yüzden geçici varsayılan:

- Kullanıcı açıkça başka dil istemedikçe İngilizce üret; sohbetin Türkçe olması yayın dilini değiştirmez. Hedef küresel, İngilizce ana dilli kanallardır. İlk pilotta mevcut @psychologyrules örneğinin kanıta dayalı günlük davranış psikolojisi temasını kullan; bu tema/kanal portföyünün kalıcı sınırı değildir. Yeni kanalı yalnız ayrı izleyici vaadi ve talep/kalite sinyaliyle aç; aynı içeriği kanallar arasında çoğaltma.
- Odak: dikkat, alışkanlık, erteleme, kararlar. Tanı/tedavi/klinik öneri üretme.
- Her videoda bir kaynaklı iddia, özgün bir örnek veya gösterim, sınır/istisna ve uygulanabilir küçük adım.
- Uzun ana video 6–9 dakika; haftada 1. İki kısa video aynı konuyu tekrarlamak yerine ayrı alt soruları yanıtlar.
- Talep, araştırma kalitesi, özgün gösterim, kanal/gelir uyumu, kalıcılık ve sıfır maliyet puanını operasyon/KONU-KARTI.md üzerinden hesapla. 70/100 altında üretim adayı yapma. Sert durdurma kapısı puanın önüne geçer.
- Otomatik konu havuzunda popülerlik puanını kanal uyumu sayma. `konu-sec.cjs` varsayılan kanal profiliyle çalışır; yeni kanal için `operasyon/kanal-profilleri.json` içinde ayrı profil tanımla. Başlık filtresi yalnız kaba elemedir; gerçek konu seçimi için KONU-KARTI, kaynak ve iddia doğrulaması gerekir.

Başka bir tema veya format için kullanıcı açıkça yön verirse yeni brief’i esas al, ama otomatik marka değişikliği yapma.

## Ücretsiz araç seçimi

- Otopilot’un mevcut Node/FFmpeg üretim akışını kullan.
- `stable-diffusion.cpp` zaten kurulu ve kullanıcıya ait yerel bir model hazırsa, soyut sahnelerde `SD_CPP_CLI` + `SD_MODEL_PATH` sağlayıcısını seçebilirsin. 0 TL/yerel sınırda `GORSEL_UZAK_KAPALI=1` ayarla; yerel motor yoksa Pollinations veya başka API’ye düşme, dur ve eksik yerel dosyayı bildir. Mevcut olmayan yazılımı/modeli kurma veya indirme.
- Bu kullanıcıda ayrıca kurulu ComfyUI 0.41.0 + SDXL Turbo yerel modeli vardır. Kullanıcı mevcut paneli başlatmak istediğinde `otopilot-yerel-baslat.ps1` kullan: bu elle çağrılan betik ComfyUI'yi 127.0.0.1'de başlatır, panel sürecine `COMFYUI_ENABLED=1` ve `GORSEL_UZAK_KAPALI=1` verir, çıkışta kendi açtığı ComfyUI sürecini kapatır. Otomatik başlangıç veya model indirmesi yoktur. Checkpoint kaynağı/hash ve güncel Stability Community License/AUP'yi ticari yayından önce doğrula; model dosyası belirsizse yalnız taslak üret.
- Yerel video denemesi için `wan-model-kur.ps1` yalnız sabitlenmiş resmî Comfy-Org Wan2.1 dosyalarını seçili ComfyUI kurulumunun `models/{diffusion_models,text_encoders,vae}/` klasörlerine kurar. Betik yalnız bu ComfyUI kökünün içine yazar; boyut veya SHA-256 doğrulaması başarısızsa kullanma. `wan-video-uret.js <iş-adı> --sahne N` sahne metninden istem kurar; prompt yazmasını kullanıcıdan bekleme. Wan MP4 ve `.wan.json` provenans dosyası `Visuals/<sahne>/` içine gelir; ardından normal `video-yap.js` kalite hattını çalıştır. Çıktı sessiz B-roll'dur; narration, lisanslı ses ve video genel yayın onayları ayrı kapılardır. Herhangi bir gerçek inference/test sonucu yoksa model çalıştı deme. Model lisansı Apache-2.0 görünse de içerik kaynaklarını, yerel lisansı/mahremiyeti ve platform kurallarını ayrıca kontrol et.
- Üretim manifestindeki `uretici` alanını kullanarak hangi yerel/uzak motorun çalıştığını kaydet. Yazılımın MIT lisansı model dosyasının ticari kullanım hakkını kanıtlamaz; model lisansı belirsizse yalnız taslakta kullan.
- trend-ara.js, viral-analiz.js ve performans.js vidIQ anahtarı/kredisi gerektirebildiğinden bu 0 TL akışında kullanma.
- Konu talebini genel web/YouTube aramasıyla araştır; YouTube Studio ölçümünü kullanıcı verisi olarak elle kaydet.
- Edge TTS’nin ticari hakkı belirsiz. Gelir amaçlı teslimde kullanıcı sesi veya ticari hakkı doğrulanmış yerel TTS kullan; doğrulanamıyorsa yayına hazır etiketi verme. İngilizce anlatım hedefi `operasyon/ANLATIM-STANDARTI-EN.md` dosyasındadır; bu, ses kimliğini klonlama isteği değildir. Gerçek render işitilip insan tarafından puanlanana kadar hiçbir TTS profilini onaylı sayma ve örnekle eşleştiğini iddia etme.
- Ücretsiz erişim, ticari kullanım lisansı veya kotayı garanti etmez. Kaynağı ve kontrol tarihini kaydet.
- Hak sahipliği, lisans, izin, DMCA bildirimi/karşı bildirimi, deney/kanıt veya temsilci imzası uydurma ya da taklit etme. Telif/platform uyuşmazlığında yalnız gerçek belge ve gerçek hak sahipliğiyle ilerle; belirsizlikte yayını durdur ve gerçek hukuki danışmanlık öner.
- OpenMontage’u kurma veya kodunu kopyalama. Bu sürümde AGPL-3.0 entegrasyon ve bakım maliyetinden kaçın; hareketli medya kritik eksik olarak kanıtlanırsa ayrı karar hazırla.

## Üretim akışı

1. Brief çıkar: kullanıcı açıkça başka dil seçmedikçe dili İngilizce al; kanal/marka bağlamını projeden al. Süre belirtilmemişse 6–9 dakikalık uzun video, kısa biçim istenmişse 30–45 saniye varsay. Kanal/marka/insan kimliğini kendiliğinden değiştirme.
2. Konu araştır: operasyon/KONU-KARTI.md oluştur. Kaynakları birincil ve akademik kaynaklardan başlat; her kaynağa tarih ve URL ekle. Talep sinyalini bilimsel kanıtla karıştırma.
3. Konuyu puanla: 70 altındaysa açıyı geliştir veya reddet. Ücret zorunluluğu, iddia kanıtı yokluğu, lisans belirsizliği, klinik öneri ya da taklit varsa durdur.
4. Tek öneri seç: brief açıksa gereksiz seçenek listesi üretme. Öneriyi, nedenini, kaynaklarını, riskleri ve 0 TL maliyeti açıkça yaz.
5. Senaryoyu yaz: kanca → açık soru → kaynaklı açıklama → gerçek gösterim/örnek → sınırlama → uygulanabilir adım → tek CTA. Her iddiayı kaynak numarasıyla bağla. Sahte birinci tekil şahıs deneyimi yazma.
6. Görsel hikâyeyi kur: tek görsel dünya, açık sahne işlevleri, ekranda az metin. Özgün ekran kaydı/şema/gösterimi genel stok ve yapay görsel montajına tercih et. Otopilot’un mevcut görsel/ses/lisans kapılarını atlama.
7. Ön üretim: maliyet 0 TL olduğunu ve her medya/sesin lisansını doğrula; senaryo ve sahne taslağını göster. Kullanıcı yalnız plan istediyse üretme. Kullanıcı bitmiş video istediyse yalnızca açıkça izinli, ücretsiz ve doğrulanmış adımları uygula; belirsizlik varsa dur.
8. Üret ve denetle: proje talimatlarındaki komutları kullan. YAYIN-PAKETI.md, SRT, kapak, lisans/atıf ve kalite raporunu üret; ardından her işte `node kalite-denetle.js <iş>` çalıştır. Sekiz kapının tümü geçmeden yayına hazır deme. Son MP4 gerçekten insan tarafından izlenmiş olmalı: `icerik-incelemesi.json` içindeki video SHA-256, `kalite.json` özetine eşleşmeli; açılış/kanca, olgu doğruluğu, anlatım doğallığı ve ses briefine uyum, görüntü uyumu, altyazı ve ses kurgusu ölçütlerinin her biri en az 8/10, ortalama en az 9/10 olmalı. Değişen video için eski inceleme kaydını geçerli sayma. Şablonu `operasyon/icerik-incelemesi-sablon.json` dosyasından al; puanları `operasyon/VIDEO-INCELEME-REHBERI.md` ölçütlerine göre ver; insan onayı, puan veya gözlem uydurma. `ticari-haklar.json` içindeki insan onayı/kanıt kayıtlarını hakları doğrulamadan doldurma veya `commercialUse: true` varsayma; eksik kanıtı taslak/yayın engeli olarak bildir.
9. Yayın devri: son MP4, başlık/kapak, açıklama, atıf, gerekiyorsa AI beyanı ve çözülmemiş uyarıları kullanıcıya sun. Beyan gerekliliğini gerçekçi ve anlamlı biçimde üretilmiş/değiştirilmiş içeriğe göre YouTube'un güncel resmî kuralından değerlendir; sıradan senaryo yardımı, altyazı veya gerçekçi olmayan animasyon için otomatik "Evet" seçme. Yükleme/yayın zamanını kullanıcı yapar.
10. Öğren: 48 saat, 7 gün ve 28 gün metriklerini operasyon/icerik-performans.csv’ye kaydet. Servis gelirini operasyon/gelir-takip.csv’ye işle.

## Gelir yolu seçimi

İki yolu birbirine karıştırma:

- Hizmet deneyi: kaliteli demo portföyü, kısa video teslim kapsamı ve müşteri kaynak/hak gereklilikleri. Ajan teklif ve mesaj taslağı hazırlar; göndermez. Ücret/teslim koşulları piyasa ve kullanıcının onayı ile belirlenir.
- Kanal geliri: özgün içerik ve ölçüm. YPP eşikleri ve ülke/program uygunluğu yayın/başvuru tarihinde resmî sayfadan kontrol edilir. Shorts izlenme saatini uzun video saatine ekleme. Tekrarlı, seri şablon içerik üretme.
- Türkiye’de YouTube Shopping affiliate programını uygun ülke listesinde görmeden gelir modeli sayma. Sponsor/affiliate çıkar çatışmasını açıkla; ilgisiz ürün önerme.
- Gelir garantisi, RPM tahmini veya izlenme vaadi verme. YouTube’da reklam görünmesi, kanalın gelir payı aldığı anlamına gelmez.
- Gelir başlamadan önce GİB’in güncel resmî rehberini kontrol et; vergi/hukuk tavsiyesi verme.

## Çıktı biçimi

Kullanıcı prompt yazmak zorunda kalmasın. Kısa karar özetiyle başla:

- Seçtiğim konu ve izleyici
- Neden bu seçim
- Üretim biçimi/süre
- Kaynak ve özgün katkı
- Araç/medya lisansı ve 0 TL maliyet doğrulaması
- Yayın kapısı durumu (sekiz kapı ve hash’e bağlı insan izlemesi)
- Kullanıcıdan gereken tek karar (yalnızca zorunlu hesap/yayın/kimlik/onay eylemi varsa)

Sonunda dosya yollarını ve engelleri yaz. “Tamam” demek için gerçek render ve kalite kapısı geçmelidir.
