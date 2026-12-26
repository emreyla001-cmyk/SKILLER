---
name: offensive-keylogger-arch
description: "offensive-keylogger-arch yetenek ve analiz rehberi."
---
## Tam Metodoloji



Farklı keylogger uygulamalarının vaka çalışması, nasıl uygulanacakları ve her birine ait IOC'ler.

---
## SetWindowHookEx
Malware'in çoğu global bir hook olayı oluşturmak için user32.dll!SetWindowHookEx kullanır. Bu, `win32k.sys` içindeki bir dahili yapıyı değiştirir.
Dahilinde, `SetWindowsHookEx` sadece `win32k.sys` içindeki `NtUserSetWindowsHookEx`'nin (ki kendisi `zzzzNtUserSetWindowsHookEx`'yi sarmalar) bir user-mode sarmalayıcısıdır. Çağrıdan sonra ne olacağı, talep ettiğiniz **hook tipine** bağlıdır fakat dizilim her zaman aynı dört adımdır:

1. **Hook kaydını doğrula ve tahsis et**  
   `win32k.sys` dahili bir `HOOK` yapısı oluşturur, filtre tipini, modül handle'ını, thread/desktop ID'lerini doldurur ve yapıyı o tip için **global hook zincirinin başına** ekler
2. **Hook prosedürünün hedef süreçte kalması gerekip gerekmediğine karar ver**  
   - **Düşük seviyeli hook'lar (`WH_KEYBOARD_LL`, `WH_MOUSE_LL`)**  
      – **HAYIR** injection.  
      – Sistem hook DLL'ini **orijinal çağıranın adres alanında** bırakır ve olayı o sürece, gizli "ghost" penceresine gönderilen bir dahili `WM_*` mesajı ile iletir.  
   - **Diğer tüm global hook'lar (`WH_KEYBOARD`, `WH_CBT`, `WH_GETMESSAGE`, …)**  
      – **EVET** injection gerekli.  
      – Filtreyi sağlayan her süreç için (aynı desktop, eşleşen bitness),
	  - Vista ve öncesinde: `win32k`, `csrss.exe`'ye **asenkron bir yükleme talebi** kuyruğa alır; csrss de hedef süreç içinde `LoadLibraryEx` çağırarak hook DLL'ini map eder ve entry point'ini düzeltir.
	  - Vista sonrası: Hedef süreç `win32k` içindeki bir **bekleyen yükleme listesine** eklenir; çekirdekten o sürece ilk **user-mode çıkışında** APC alınır ve `LdrLoadDll` doğrudan çağrılır.
     – Hedef thread user moduna dönmek üzere iken çekirdek loader'ı **APC**'ler, DLL'in `DllMain`'i kurban sürecin bağlamında çalışır.

3. **Çalışma boyunca olay yönlendirme**  
   İzlenen olay gerçekleştiğinde (tuş basımı, pencere aktivasyonu vb.), `win32k` **girdi kuyruğuna sahip thread'in içinde** hook zincirini yürür.  
   - Hook prosedürü o süreçte kalıyorsa, çekirdek injected DLL içindeki adrese doğrudan **çağrı yapar**.  
   - Prosedür başka bir süreçte kalıyorsa (low-level durumda), çekirdek ham parametreleri (`KBDLLHOOKSTRUCT` / `MSLLHOOKSTRUCT`) bir dahili mesaja paketler (marshal) ve **kurulum thread'inin mesaj kuyruğuna** gönderir.  
    Bu thread mesajları sürekli pompalamalıdır (pumping); aksi halde sistem **tüm desktop için bir sonraki tüm girdiyi engeller** — düşük seviyeli hook'ların bu kadar kolay tespit edilmesinin nedeni, sistem yanıt verme kapasitesine yönelik bu yan etkidir.

4. **Zorunlu `CallNextHookEx`**  
   Her hook handler zincirde kontrolü bir sonrakiye devretmek için **mutlaka** `CallNextHookEx`'i çağırmalıdır.  
   Dahilinde, `CallNextHookEx` `win32k`'ya geri yapılan ve zincir yürüyüşünü sürdüren bir çağrıdır; herhangi bir handler bu çağrıyı yapmazsa zincir kırılır ve sonraki handler'lar hiçbir zaman çalışmaz. Bu, tüm oturum için girdi akışını bozabilir.
#### TLDR
- **Düşük seviyeli hook'lar**, **yabancı kod map edilmediği** için gizli görünür, fakat **kurulum thread'ini sabitlerler (pin)** ve **message-queue izi** ile bariz biçimde tespit edilirler.  
- **Normal global hook'lar** `WriteProcessMemory` veya `CreateRemoteThread` olmadan **gerçek kod injection** gerçekleştirirler, fakat her hook'lanmış süreçte **map edilmiş bir DLL** bırakırlar. EDR'lar için kolay bir VAD artefaktı.
	- Çoğu EDR, her olay için her süreçte kapsamlı VAD yürüyüşü yapmayı performans nedeniyle önler, fakat çoğu şüpheli olaylarda (64 kB üzeri tahsis, RWX vb.) hedefli taramalar yapar.
- **Hook zinciri desktop başına globaldir**: kurulduğu an, prosedürünüz o desktop'ta **her uygun olayı** görür — tek bir çağrının tüm kullanıcı oturumunu loglamasının nedeni budur.
### IOCs:
- user32'de bir hook tarafından yakalanabilir
- VAD'da ek kayıt (EDR'lar DLL'in imzalı olup olmadığını kontrol edebilir),
- Map edilmiş veya diskteki DLL
	- İmzalı mı?
		- Bellek tarayıcıları, diskte karşılığı olmayan (non-backed) yürütülebilir belleği tespit edebilir.
	- Burada yapacak bir şey var mı?
	- Mevcut, map edilmiş bir DLL'in ezilmesiyle (overwrite) bypass edilebilir mi?
		- Bu olurken kullanıcının klavyeyle etkileşimini engellemek gerekirdi.


---
## NtUserSetWindowsHookEx / zzzzNtUserSetWindowsHookEx
Aynı şey ancak daha düşük seviyeli fonksiyonu doğrudan çağırıyorsunuz. Aslında aynı IOC'ler. Yalnızca user32.dll'deki olası hook'lardan kaçınıyorsunuz.
Bu fonksiyonların tam mantığı, harici modüllere zıplamaksızın tamamen yeniden uygulanabilir ama yapılmaya değmeyecek kadar çok IOC var ve uygulanması çok karmaşık.

**Oturum sınırı**: raw-input kaydı **masa başına değil, oturum başınadır**.  
Session-0'daki bir servis **keyboard raw-input kaydı yapamaz** ve session-1 tuşlarını görmeyi bekleyemez — HID paketleri **hedef HWND'ye sahip oturuma yönlendirilir**.  
(**Fiziksel klavye cihazı nesnesini** doğrudan açıp HID ayrıştırabilirsiniz ama bu **bambaşka bir saldırı yüzeyi** — admin gerektirir, win32k'yı bypass eder.)

### IOCs:
- VAD'da ek kayıt (EDR'lar DLL'in imzalı olup olmadığını kontrol edebilir),
	- ^ yalnızca teorik. Bildiğim kadarıyla hiçbir EDR bunu uygulamıyor
- Map edilmiş veya diskteki DLL
	- İmzalı mı?
		- Bellek tarayıcıları disk backed>\_decimal olmayan yürütülebilir belleği tespit edebilir.
	- Burada yapacak bir şey var mı?

---
### NtUserRegisterRawInputDevices / RegisterRawInputDevices

Pencere yöneticisine **ham HID paketlerini** **tek bir spesifik HWND'ye** (veya pencerenin bağlı olduğu thread'in kuyruğuna) **iletilmesini söyler**

Pratik istismar senaryosu
1. Sürecimizde bir **arka-plan thread'i** başlayın veya bir `PeekMessage` / `GetMessage` döngüsü uygulayın.
2. **Sıfır boyutlu message-only pencere** oluşturun (`HWND_MESSAGE`).
3. `RIDEV_INPUTSINK` ile keyboard raw-input kaydedin – > bu, **tüm keyboard trafiğini** **ön planda olmasa bile** pencereye yönlendirir.
4. Thread'in mesaj kuyruğunu sürekli pompalayın (pumping); `WM_INPUT` handler'ında `GetRawInputData` çağrın ve `RAWKEYBOARD` payload'unu loglayın.
5. exfil
6. Kâr?

Herhangi bir hook kurulmadığı için bu teknik:
- `WinDbg`'in `!hook` listesinde **görünmez**
- **süreçler-arası DLL mapping** bırakmaz
- Çoğu EDR'nin "hook chain" sensörlerine **görünmez**

bu **yine de sürecinizin canlı kalmasını ve mesaj pompalamasını gerektirir**, ve **içinde çalışmadığı oturumların tuşlarını key-log edemez**.

Kernel-mode uygulaması:
1. Race koşullarını önlemek için bir oplock ayarlar
2. Parametreleri doğrular
3. `Win32AllocPoolWithQuotaZInit`  
    Dizininin bir **kernel kopyasını** tahsis eder
4. `RegisterRawInputDevices(v9, a2, 0)`  
    **DAHİLİ worker'ı** çağırır (altta).  
    Dizide yürür, **thread başına raw-input hook listesini** günceller,  
    hangi üst-seviye pencerelerin raw HID trafiği istediğini **hidclass**'a söyler vb.
5. `EtwTraceAuditApiRegisterRawInputDevices`  
    Savunmacıların hangi sürecin yeni ham keyboard verisi istediğini görebilmesi için **Audit/Threat-Intelligence** için bir **ETW** olayı üretir (keylogger-benzeri faaliyet).
6. Temizlik

Dahili worker, sürecimizin EPROCESS yapısını değiştirir. Bu, bunu user-mode'dan yeniden uygulamaya imkân vermez.

### IOCs:
- Kernel-mode win32kfull.sys driver'ından ETW olayı üretir.
	- **BU KAÇINILAMAZ DEĞİLDİR!**
	- Peki AV'ler/EDR'lar gerçekten izliyor mu?
		- Dedikodulara göre Defender 20H1'den beri yapıyor.
	- ETW payload'u **PID, TID, UsagePage, Usage, Flags** içerir – "etkileşimsiz bir süreçten keyboard raw-input" bilgisini **suspicious** olarak **kolayca puanlamak** için yeterlidir.
	- Kanal **varsayılan olarak açıktır ve kernel yamalanmadan kapatılamaz**.  
		→ **Bu, bu tekniğin en güçlü IOC'sidir; küçümsemeyin.**
- **Raw-input, bir window station ve desktop gerektirir** – thread **bir desktop'a bağlı değilse çağrı başarısız** (`ERROR_INVALID_WINDOW_HANDLE`) olur.  Session-0'da **desktop'u olmayan** servisler bu yolu **kullanamaz**; ya şunları yapmak zorundadırlar:  
		– bir **gizli desktop oluşturmak** (**Object Manager auditing** tarafından loglanır), veya
		– **\Device\KeyboardClass0** cihazını doğrudan açmak (**IRP_MJ_READ** telemetry oluşturur).
		- Belki daha az gürültülü?
	Her ikisi de **kolayca alarm üretilebilir**.

---

## Mevcut pencerenin adını yakalama

İlginç tuş vuruşlarını filtrelemek için yalnızca Chrome.exe \ firefox.exe vb. süreçlerden gelen tuş vuruşlarını izleyebilirsiniz.

Bunu yapmanın farklı yöntemleri:
### GetWindowTextA
- Şimdiye kadar en çok tespit edilen fonksiyon; her skid keylogger bu fonksiyonu çağırır.
- Sonuçta `NtUserInternalGetWindowText`'i sarmalar.
- Başka söylenecek pek bir şey yok.

### NtUserInternalGetWindowText
- Çok daha az tespit edilir çünkü çok düşük-seviyeli bir fonksiyon
- **GetWindowTextW** ile aynı imza
- `Win32kFull.sys` içinde tanımlı.
	- DLL: `win32u.dll`

Bunu tersine mühendislik yapmak çok yorucuydu çünkü çevrimiçi tek referanslar şu gibiydi:
```C
BOOL InternalGetWindowText(HWND hwnd, LPWSTR pString, int cchMaxCount) {
	DWORD retval = (DWORD)NtUserInternalGetWindowText(hwnd, pString, cchMaxCount);
	if (!retval) {
        *pString = (WCHAR)0;
    }
	return retval
}
```

Daha fazla bilgi için [1](https://dl.malwarewatch.org/software/features/ntvdmx64/build/nt5docs/d0/d0/ntuser_8h.html), [2](https://dl.malwarewatch.org/software/features/ntvdmx64/build/nt5docs/d9/d8/client_2ntstubs_8c-source.html#l00926) kaynaklarına bakın

bu bir syscall'dır, yani üzerine favori \*gate tekniğinizi uygulayabilirsiniz

---

# Yeni araştırma

Şimdi... bütün bunlar azimli herkesin bulup keşfedeceği şeyler
benzersiz araştırma için... tg'de lovestrangekz ile iletişime geçin, her şeye bir fiyat var :] 


---
Terkedilen fikirler:
- `NtUserBuildHwndList`/`EnumWindows` kullanın ve z-order heuristic'ini yeniden uygulayın; tüm pencerelerin handle'larının listesini üretin, IsWindowVisible çağırın ve foreground olup olmadıklarını anlamak için başka bazı işlemler yapın?
		- Terkedildi çünkü bu çalışsa da uygulanması çok karmaşık ve user-mode'dan foreground olup olmadığını güvenilir biçimde bilmenin yolu yok (bir sonraki noktaya bakın)

- `_K_USER_SHARED_DATA` üzerinde ilerleyip `ConsoleSessionForegroundProcessId` üyesini sorgulayın, sonra sisteme o PID'nin pencerelerini sorup yalnızca tek penceresi olduğunu umun
	- Terkedildi çünkü yukarıdakine benzer bir durum: gerçekten bilemeyiz bu pencerenin foreground'da olup olmadığını,
		- hedef PID birden fazla pencere handle'ına sahipse pek yardımcı olmaz

---

lovestrange @ [TeamKavkaz](https://t.me/teamkavkaz25)
daha fazlası için kanalımıza katılın
hackerz 4 lyfe

