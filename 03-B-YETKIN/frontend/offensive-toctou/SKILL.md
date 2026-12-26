---
name: offensive-toctou
description: "İkili (binary), çekirdek (kernel), dosya sistemi, web ve konteyner katmanlarında Time-of-Check / Time-of-Use (TOCTOU) yarış durumu (race condition) analiz metodolojisi. Sembolik bağlantı yarışları (open/access/stat ayrımı), dosya tanımlayıcı (FD) yarışları, fopen/realpath dizin geçişi yarışları, /proc ve procfs yarışları, pencereyi genişletmek için FUSE tabanlı yavaş dosya sistemi teknikleri, ptrace ve sinyal yarışları, çekirdek çift getirme (double-fetch) / kullanıcı alanı işaretçi yarışları, konteyner/runc/symlink izolasyon aşımı, Kubernetes admission/authz TOCTOU, web yetkilendirme TOCTOU, ağ geçidi ile servis arasında JWT talepleri TOCTOU, ödeme/idempotency yarışları ve modern yarış genişletme tekniklerini kapsar. Kodda 'önce kontrol et sonra çalıştır' deseni tespit edildiğinde, yarış durumları için fuzzing yaparken veya ayrıcalıklı ikili/çekirdek mimarilerdeki eşzamanlılık açıklarını incelerken kullanılır."
---

# TOCTOU — Time-of-Check / Time-of-Use Zafiyetleri

Bir TOCTOU hatası; kod bir özelliği (dosya sahibi, yol hedefi, belirteç geçerliliği, bakiye vb.) denetlediğinde ve ardından bu özellik hala geçerliymiş gibi işlem yaptığında ortaya çıkar. Denetim (check) ile kullanım (use) arasında bir zaman penceresi bulunur — güvenlik analizinin amacı bu pencereyi genişletip aradaki nesneyi değiştirmektir.

## Hızlı İş Akışı

1. **Denetim** (sistem çağrısı, fonksiyon, doğrulama) ve **kullanım** (ayrıcalıklı eylem) noktalarını belirleyin
2. Denetim ve kullanımın aynı çekirdek nesnesi (FD, inode, atomik anlık görüntü) üzerinde çalışmadığını doğrulayın
3. Denetim ile kullanım arasında nesneyi değiştirecek bir ilkel (symlink, mount, mv, paralel istek) oluşturun
4. FUSE, yavaş dosya sistemleri veya tek paketli (single-packet) HTTP/2 ile **zaman penceresini genişletin**
5. Döngü çalıştırarak kullanım sonrası durumun hedeflenen sahte nesneye uygulandığını doğrulayın

---

## Temel Güvenlik Açığı Deseni

```c
// Zafiyetli Kod
if (access(path, W_OK) == 0) {     // Denetim (check) — "path" yolunu şimdi çözümler
    fd = open(path, O_WRONLY);     // Kullanım (use)   — "path" yolunu daha sonra yeniden çözümler
    write(fd, attacker_data, n);
}
```

`access` ile `open` arasında saldırgan `path` yolunu `/etc/shadow` dosyasına işaret eden bir sembolik bağlantı (symlink) ile değiştirirse; denetim saldırganın sahip olduğu dosyayı onaylar, kullanım ise root yetkisiyle `/etc/shadow` dosyasını açıp üzerine yazar.

**Savunma Çözümü:** Her zaman dosya yoluna değil, **çekirdek nesnesine (FD/inode)** odaklanın. `O_NOFOLLOW`, `openat` ile `AT_SYMLINK_NOFOLLOW`, FD üzerinde `fstat` kullanın.

---

## Dosya Sistemi Düzeyinde TOCTOU

### Sembolik Bağlantı Değişimi (Symlink Swap)

```bash
# Hedef — access() kontrolünden sonra kullanıcı girdisine yazan SUID ikili dosya
victim --output /tmp/.attacker/output

# Yarış döngüsü
while true; do
  ln -sf /etc/passwd /tmp/.attacker/output 2>/dev/null
  ln -sf /tmp/.attacker/legit /tmp/.attacker/output 2>/dev/null
done &

# Hedef programı sürekli tetikleme
while true; do victim --output /tmp/.attacker/output; done
```

### renameat2(RENAME_EXCHANGE) — Atomik Değişim

```c
syscall(SYS_renameat2, AT_FDCWD, "good", AT_FDCWD, "bad", RENAME_EXCHANGE);
```

`RENAME_EXCHANGE`, iki yolu çekirdek seviyesinde atomik olarak takas eder — FUSE ile duraklatılmış dizin aramalarıyla birleştirildiğinde Linux ≥ 3.15 üzerinde neredeyse deterministik bir yarış penceresi sunar.

---

## Zaman Penceresini Genişletme Teknikleri

### FUSE Tabanlı Yavaş Dosya Sistemi

Kontrolünüzdeki bir FUSE dosya sistemini bağlayın. Hedef program `open` veya `stat` çağırdığında sürücünüz işlemi uyutur:

```python
# fusepy örneği
class SlowFS(Operations):
    def getattr(self, path, fh=None):
        if path == '/trigger':
            time.sleep(5)   # Denetim süresini 5 saniye uzat
        return os.lstat(self.root + path).__dict__
```

Böylece denetim çağrısı 5 saniye boyunca askıda kalır ve dosya adını değiştirmek için bolca zaman kazanılır.

### Userfaultfd (Çekirdek Düzeyinde Sayfa Hataları)

`userfaultfd`, çekirdek tarafındaki bir `copy_from_user` işlemini okuma ortasında duraklatarak çift getirme (double-fetch) yarışlarını kesinleştirebilir.

### Cgroup Dondurma (Freeze)

```bash
mkdir /sys/fs/cgroup/race
echo $victim_pid > /sys/fs/cgroup/race/cgroup.procs
echo 1 > /sys/fs/cgroup/race/cgroup.freeze   # Süreci duraklat
# Dosyaları değiştir
echo 0 > /sys/fs/cgroup/race/cgroup.freeze   # Süreci devam ettir
```

---

## Çekirdek Çift Getirme (Kernel Double-Fetch)

Bir çekirdek fonksiyonu kullanıcı alanındaki aynı bellek adresini iki kez okur; araya giren başka bir iş parçacığı veriyi değiştirir:

```c
// Zafiyetli çekirdek deseni
copy_from_user(&size, &user_arg->size, 4);   // İlk getirme (boyut denetimi)
if (size > MAX) return -EINVAL;
copy_from_user(buf, user_arg->data, size);   // İkinci getirme — boyut yeniden okunuyor mu?
```

Tespit Araçları: KFENCE, Bochspwn-Reloaded, DECAF.

---

## Konteyner İzolasyon Aşımı (Container Escape via TOCTOU)

- **CVE-2019-5736 (runc) — `/proc/self/exe` Üzerine Yazma:**  
  Konteynerde `docker exec` çalıştığında, runc ana makineden `/proc/self/exe` dosyasını açar. Konteyner içi dosya `/proc/self/exe` sembolik bağlantısıyla değiştirilerek ana makinedeki runc ikili dosyası yeniden yazılmıştır.
- **CVE-2024-21626 (runc "Leaky Vessels"):**  
  Ana makine dosya sistemine sızan bir dosya tanımlayıcısı (`WORKDIR /proc/self/fd/<n>`), isim alanı (namespace) kurulumu sırasındaki yarışlarla ana makinede işlem yapılmasına olanak tanımıştır.

---

## Web ve API TOCTOU Zafiyetleri

### Ağ Geçidi (Gateway) ile Servis Arasında Yetki Ayrımı

```
Ağ Geçidi: JWT'yi doğrular (imza, süre) → İsteği arka uç servisine iletir
Servis: Ağ geçidinin ilettiği "X-User-Id" başlığına doğrudan güvenir
```

Belirteç iptal edildiği halde ağ geçidi önbelleğinde geçerli kalıyorsa, iptal sonrası yetkisiz erişim gerçekleşir.

### Bakiye ve Kota Yarışları (Single-Packet Attack)

```python
# Zafiyetli İş Mantığı
if user.balance >= amount:    # Denetim
    user.balance -= amount    # Kullanım (atomik olmayan okuma-değiştirme-yazma)
    pay(user, amount)
```

N adet paralel istek gönderildiğinde her biri aynı düşülmemiş bakiyeyi görür.  
**Savunma Çözümü:** Kısıtlamalı atomik güncelleme (`UPDATE ... WHERE balance >= amount`).

### HTTP/2 Tek Paket Saldırısı (Single-Packet Attack)

HTTP/2 DATA çerçeveleri bekletilip tüm `END_STREAM` baytları tek bir TCP segmentinde gönderilir. Sunucu tüm istekleri mikrosaniye farkıyla eşzamanlı işler ve klasik ağ gecikmelerini sıfırlayarak web yarış durumlarını tetikler (Burp Suite Repeater paralel grup özelliği).

---

## Tespit ve Analiz Araçları

| Araç | Katman | Kullanım Amacı |
|---|---|---|
| `strace -e trace=file -f` | Linux Sistem Çağrıları | Çift yol çözümlemelerini tespit etme |
| `bpftrace` / `bcc` | Çekirdek | Sistem çağrısı parametrelerini ölçekli izleme |
| ThreadSanitizer (TSan) | C/C++ Kullanıcı Alanı | Derleme zamanında yarış tespiti |
| Burp Suite (Tek Paket Paralel) | Web / HTTP | Eşzamanlı istek yarışları |

```bash
# Bir ikili dosyada dosya yolu TOCTOU adaylarını bulma
strace -f -e trace=file ./target 2>&1 | \
  awk -F'"' '/access|stat|lstat|open|readlink/ {print $2}' | \
  sort | uniq -c | sort -rn | head
```

---

## Temel Referanslar

- MITRE CWE-367 (TOCTOU), CWE-362 (Race Condition)
- USENIX Security: "FUSE for Profit"
- PortSwigger Research: "Smashing the state machine"
- runc CVE-2019-5736, CVE-2024-21626
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/toctou.md
