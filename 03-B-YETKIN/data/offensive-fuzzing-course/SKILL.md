---
name: offensive-fuzzing-course
description: "offensive-fuzzing-course yetenek ve analiz rehberi."
---
## Tam Metodoloji

# Hafta 2: Fuzzing ile Güvenlik Açıkları Bulmak

## Genel Bakış

_@Pwn3rzs Telegram kanalından AnotherOne tarafından hazırlandı_.

Bu belge, çok haftalı bir exploit geliştirme kursunun 2. haftasıdır; güvenlik açıklarını fuzzing teknikleriyle keşfetmeye ve çökmeleri analiz ederek istismar edilebilirliğini belirlemeye odaklanır.

Geçen hafta güvenlik açığı sınıflarını gerçek dünya örnekleriyle inceledik. Bu hafta bu açıkları kendimiz bulmayı öğreneceğiz — üretim yazılımlarında binlerce kritik güvenlik hatası keşfetmiş otomatik teknikle: fuzzing.

Fuzzing başta emek isteyebilir: harness'ları bağlamaya ve kampanyalar çalıştırmaya zaman ayırıp hemen heyecan verici yeni hatalar bulamayabilirsiniz, özellikle sertleştirilmiş veya iyi test edilmiş hedeflerde. Bu normaldir ve bir sonraki haftanın (patch diffing) daha doğrudan "pratik" hissettirmesinin nedenlerinden biridir — bir çok şirket zaten büyük ölçekli fuzzing kurulumları çalıştırıyor ve bu sistemlerin ortaya çıkardığı hataları anlayıp istismar edebilecek kişilere ihtiyaç duyuyor. Yine de bu haftayı çalışmanız önemli: fuzzing'in gerçekten nasıl güvenlik açığı bulduğunu öğretir; böylece ileride çökme triyajı yaparken veya yama incelemesi okurken bu hataların nasıl bulunduğuna ve yeniden üretileceğine dair sağlam bir sezgiye sahip olursunuz.

### Ön Koşullar

Bu haftaya başlamadan önce şunlara sahip olduğunuzdan emin olun:

- En az 8 GB RAM ve 8 çekirdekli bir Linux sanal makinesi (Ubuntu 24.04 önerilir)
- C/C++ programlamanın temel anlayışı
- Komut satırı araçları ve hata ayıklama aşinalığı (GDB temelleri)
- Bellek bozulma güvenlik açıklarının anlaşılması (1. haftadan)

## Gün 1: Fuzzing'e Giriş

- **Hedef**: Fuzzing'in temellerini anlamak ve `AFL++` ile pratik deneyim kazanmak.
- **Etkinlikler**:
  - _Okuma_: `Ari Takanen`'in "Fuzzing for Software Security Testing and Quality Assurance" kitabı (1.3.2'den 1.3.8'e ve 2.4.1'den 2.7.5'e).
  - _Çevrimiçi Kaynak_:
    - [`Andreas Zeller`'in Fuzzing Kitabı](https://www.fuzzingbook.org/) - "Introduction" ve "Fuzzing Basics" bölümlerini okuyun.
    - [`AFL++` Dokümantasyonu](https://aflplus.plus/docs/) - Hızlı başlangıç rehberini izleyin.
    - [Fuzzing Öğrenmek İçin Etkileşimli Modül](https://github.com/alex-maleno/Fuzzing-Module.git)
  - _Gerçek Dünya Bağlamı_:
    - [Google OSS-Fuzz: 1.000+ projede 36.000'den fazla hata bulundu](https://google.github.io/oss-fuzz/)
    - [AFL Başarı Hikâyeleri](https://lcamtuf.blogspot.com/2014/11/afl-fuzz-nobody-expects-cdata-sections.html) - AFL'nin bulduğu gerçek güvenlik açıkları
  - _Alıştırma_:
    - Derleyiciler ve hata ayıklayıcılar dahil gerekli araçların kurulu olduğu bir Linux sanal makinesi (VM) kurun
    - Bir C programında `AFL++` çalıştırın
    - Mümkünse, 1. haftadaki güvenlik açığı sınıflarından birinin basit bir sürümünü içeren küçük bir C programı kullanın veya yazın (örneğin yığın tampon taşması veya tamsayı taşması); böylece fuzzing'in bu hatayı yeniden keşfettiğini görebilirsiniz.

```bash
# Setting up AFL++

# Install build dependencies
sudo apt update
sudo apt install -y build-essential gcc-13-plugin-dev cpio python3-dev libcapstone-dev \
    pkg-config libglib2.0-dev libpixman-1-dev automake autoconf python3-pip \
    ninja-build cmake git wget python3.12-venv meson

# Install LLVM (check latest version at https://apt.llvm.org/)
wget https://apt.llvm.org/llvm.sh
chmod +x llvm.sh
sudo ./llvm.sh 19 all

# Verify LLVM installation
clang-19 --version
llvm-config-19 --version

# Install Rust (required for some AFL++ components)
curl --proto '=https' --tlsv1.2 -sSf "https://sh.rustup.rs" | sh
source ~/.cargo/env

# Build and install AFL++
mkdir -p ~/soft && cd ~/soft
git clone --depth 1 https://github.com/AFLplusplus/AFLplusplus.git
cd AFLplusplus
# NOTE: unicorn support might fail(you need to add the env or run ./build_unicorn_support.py and fix issues yourself)
make distrib
sudo make install

# Verify installation
which afl-fuzz
afl-fuzz --version

# Phase 1: Simple crash example
cd ~/ && mkdir -p tuts && cd tuts
git clone --branch main --depth 1 https://github.com/alex-maleno/Fuzzing-Module.git
cd Fuzzing-Module/exercise1 && mkdir -p build && cd build

# Compile with AFL++ instrumentation
CC=/usr/local/bin/afl-clang-fast CXX=/usr/local/bin/afl-clang-fast++ cmake ..
make

# Create seed inputs
cd .. && mkdir -p seeds && cd seeds
for i in {0..4}; do
    dd if=/dev/urandom of=seed_$i bs=64 count=10 2>/dev/null
done

# Run AFL++ fuzzer
cd ../build
echo core | sudo tee /proc/sys/kernel/core_pattern
afl-fuzz -i ../seeds/ -o out -m none -d -- ./simple_crash

# Expected output: AFL++ interface showing coverage, crashes, etc.
# Look for crashes in out/crashes/ directory

# Phase 2: Medium complexity example
cd ~/tuts/Fuzzing-Module/exercise2 && mkdir -p build && cd build
CC=/usr/local/bin/afl-clang-lto CXX=/usr/local/bin/afl-clang-lto++ cmake ..
make

cd .. && mkdir -p seeds && cd seeds
for i in {0..4}; do
    dd if=/dev/urandom of=seed_$i bs=64 count=10 2>/dev/null
done

cd ../build
afl-fuzz -i ../seeds/ -o out -m none -d -- ./medium
```

**Başarı Ölçütleri**:

- AFL++ hatasız derlenir ve kurulur
- Her iki fuzzing oturumu da başarıyla başlar
- AFL++ durum ekranında bulunan yollar, çökmeler vs. görülür
- Keşfedilen çökmeler için `out/crashes/` dizinini kontrol edin

**Sorun Giderme**:

- `afl-clang-fast` bulunamazsa: `/usr/local/bin/` yolunun PATH'te olduğunu kontrol edin
- Derleme başarısız olursa: LLVM 19'un düzgün kurulduğunu doğrulayın (`clang-19 --version`)
- Fuzzer başlamazsa: CPU ölçekleme yöneticisini kontrol edin (`echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor`)

### Gerçek Dünya Etkisi: AFL++ ile CVE-2024-47606 Bulunması (GStreamer)

**Arka Plan**: AFL++ ve benzeri fuzzer'lar, üretim yazılımındaki güvenlik açıklarını bulmak için etkin biçimde kullanılıyor. 1. haftadan gerçek bir vakayı inceleyelim.

**Vaka Çalışması - CVE-2024-47606 (GStreamer İşaretli-to-İşaretsiz Tamsayı Alt Taşması)**:

- **Keşif Yöntemi**: Güvenlik araştırmacılarının AFL++ ile medya parser'larında yürüttüğü sürekli fuzz kampanyaları
- **Hata**: GStreamer'ın `qtdemux_parse_theora_extension` fonksiyonunda işaretli tamsayı alt taşması (underflow), kocaman bir işaretsiz değere dönüşüyordu
- **Saldırı Yüzeyi**: Tarayıcılar, medya oynatıcılar ve mesajlaşma uygulamaları tarafından otomatik işlenen MP4/MOV dosyaları
- **Fuzzing Yaklaşımı**:
  1. Hedef: GStreamer'ın QuickTime demuxer'ı (`qtdemux`)
  2. Seed corpus: Kamu_datasetlerinden geçerli MP4 dosyaları
  3. Enstrümantasyon: AFL++ ve AddressSanitizer ile derleme
  4. Mutasyon stratejisi: Yapı-farkında (MP4 atomlarını anlayan)
  5. Sonuç: ~48 saat fuzzing sonrası heap tampon taşması çökmesi

**Neden Fuzzing Buldu**:

- **Nadir Girdi Kombinasyonu**: Alt taşmayı tetikleyen belirli Theora uzantı boyut değerleri gerekiyordu
- **Statik Analiz Sınırı**: İşaretli-to-işaretsiz dönüşüm karmaşık parse mantığının içinde gömülüydü
- **Kod İncelemesi Kaçması**: Negatif değerler hesaba katılmadığında tamsayı aritmetiği doğru görünüyordu
- **Otomatik Test Boşluğu**: Birim testleri hatalı biçimli Theora uzantılarını kapsamıyordu

**Keşif Süreci**:

```bash
# 1) Generate a structured MP4 seed corpus (GitHub Security Lab generator)
cd ~/tuts && git clone --depth 1 https://github.com/github/securitylab.git
cd ~/tuts/securitylab/Fuzzing/GStreamer
make
mkdir -p corpus/mp4
./generator -o corpus/mp4

# 2) Build a vulnerable GStreamer (< 1.24.10) with AFL++ + ASan
cd ~/tuts
git clone --branch 1.24.9 --depth 1 https://gitlab.freedesktop.org/gstreamer/gstreamer.git
cd gstreamer
export CC=afl-clang-fast
export CXX=afl-clang-fast++
export CFLAGS="-O1 -g"
export CXXFLAGS="-O1 -g"
sudo apt-get install -y flex bison
# NOTE: this might take a while so you can just build parts of it, not all
meson setup build-afl --buildtype=debug -Db_sanitize=address
ninja -C build-afl -j"$(nproc)"

# 3) Fuzz the QuickTime demuxer pipeline with AFL++
mkdir -p findings
# NOTE: you can fuzz other binaries as well to find bugs
echo core | sudo tee /proc/sys/kernel/core_pattern
afl-fuzz -i ~/tuts/securitylab/Fuzzing/GStreamer/corpus/mp4 \
         -o findings -m none -- \
         ./build-afl/subprojects/gstreamer/tools/gst-launch-1.0 \
         filesrc location=@@ ! qtdemux ! fakesink

# Typical outcome after hours of fuzzing:
#   - ASan crash inside qtdemux_parse_theora_extension()
#   - heap-buffer-overflow in gst_buffer_fill() when copying attacker-controlled data
# Root cause (CVE-2024-47606 / GHSL-2024-166, fixed in 1.24.10):
#   - 32-bit signed 'size' underflows → huge unsigned value
#   - _sysmem_new_block() overflows when adding alignment/header → tiny (0x89-byte) allocation
#   - memcpy() writes the huge size, corrupting GstMapInfo and allocator function pointers
```

**Önemli Mesaj**: Fuzzing, insanların elle asla test etmeyeceği karmaşık parser'lardaki uç durumları bulmakta oldukça etkilidir. Şu kombinasyon:

- Kapsam-güdümlü mutasyon (AFL++ yeni kod yollarını keşfeder)
- AddressSanitizer (bellek bozulmasını anında tespit eder)
- Kalıcı (persistent) fuzzing (günler/haftalarca çalışır)

...bu güvenlik açığı sınıfı için manuel testten daha etkili hale getirir.

### Önemli Çıkarımlar

1. **Fuzzing gerçek güvenlik açıkları bulur**: Yalnızca teorik çökmeler değil, üretim yazılımında istismar edilebilir hatalar
2. **Kapsam-güdümlü fuzzing güçlüdür**: AFL++ rastgele mutasyon yerine akıllı biçimde kod yollarını keşfeder
3. **Sanitizer'lar şarttır**: ASAN, UBSAN ince hataları anında çökmeye çevirir
4. **Zaman önemlidir**: Birçok hata saatler/günler süren fuzzing gerektirir
5. **Seed corpus kalitesi sonuçları etkiler**: Geçerli girdilerle başlamak daha derin kod yollarına ulaşmayı sağlar

### Tartışma Soruları

1. Fuzzing, `CVE-2024-47606`'yı neden kod incelemesi ve birim testi bulamadığında buldu?
2. Kapsam-güdümlü fuzzing'in tamamen rastgele fuzzing'e karşı avantajları nelerdir?
3. Sanitizer'lar (ASAN, UBSAN) fuzzing'i nasıl daha etkili yapar?
4. Hangi güvenlik açığı tipleri fuzzing için en uygundur? Hangileri kaçırılır?
5. Seed corpus seçimi fuzzing etkinliğini nasıl etkiler?

## Gün 2: `AFL++` ile Fuzzing'i Sürdürme

- **Hedef**: İleri düzey fuzzing tekniklerini anlamak ve uygulamak.
- **Etkinlikler**:
  - _Okuma_: "Fuzzing for Software Security Testing and Quality Assurance" kitabına devam edin (3.3'ten 3.9.8'e).
  - _Gerçek Dünya Örnekleri_:
    - [AFL++'ın ZINT Barkod Üreteci'nde Bulduğu CVE-2020-9385](https://www.code-intelligence.com/blog/5-cves-found-with-feedback-based-fuzzing) - Fuzzing ile keşfedilen yığın tampon taşması
    - [AFL++ Fuzzing Derinlemesine](https://aflplus.plus/docs/fuzzing_in_depth/) - AFL++'ı etkin kullanmak
    - [Suricata IDS CVE-2019-16411](https://www.code-intelligence.com/blog/5-cves-found-with-feedback-based-fuzzing) - Fuzzing ile bulunan out-of-bounds okuma
  - _Alıştırma_:
    - Farklı `AFL++` seçenekleriyle deneyin (örneğin sözlük tabanlı fuzzing, persistent mod).
    - Gerçek dünya senaryolarını taklit etmek için `AFL++`'ı dosya formatı parser'ı gibi gerçek bir uygulamayla çalıştırın.
    - İndirebilirseniz, 1. haftadaki libWebP ve GStreamer hatalarına benzer heap taşmaları ve out-of-bounds okumalar pratik etmek için bir görüntü veya medya parser'ını hedefleyin.

```bash
# Fuzzing a image parser (dlib imglab)
# NOTE: you can pull older versions to guarantee vulnerable code paths
cd ~/tuts && git clone --depth 1 --branch v19.24.6 https://github.com/davisking/dlib.git
cd dlib/tools/imglab && mkdir -p build && cd build

# Configure sanitizers for better crash detection
export AFL_USE_UBSAN=1
export AFL_USE_ASAN=1
export ASAN_OPTIONS="detect_leaks=1:abort_on_error=1:allow_user_segv_handler=0:handle_abort=1:symbolize=0"

# Install dependencies
sudo apt install -y libx11-dev libavdevice-dev libavfilter-dev libavformat-dev libavcodec-dev \
libswresample-dev libswscale-dev libavutil-dev libjxl-dev libjxl-tools

# Compile with AFL++ and sanitizers
cmake -DCMAKE_C_COMPILER=afl-clang-fast \
      -DDLIB_NO_GUI_SUPPORT=0 \
      -DCMAKE_CXX_COMPILER=afl-clang-fast++ \
      -DCMAKE_CXX_FLAGS="-fsanitize=address,leak,undefined -g" \
      -DCMAKE_C_FLAGS="-fsanitize=address,leak,undefined -g" ..
make -j$(nproc)

# Prepare seed corpus
mkdir -p fuzz/image/in
cp ../../../examples/faces/testing.xml fuzz/image/in/

# TODO: try to improve the fuzzing speed using https://aflplus.plus/docs/fuzzing_in_depth/#i-improve-the-speed
# Run AFL++ in parallel mode (Master + Slave instances)
# Terminal 1: Master instance
echo core | sudo tee /proc/sys/kernel/core_pattern
afl-fuzz -i fuzz/image/in -o fuzz/image/out -M Master -- ./imglab --stats @@

# Terminal 2: Slave instance (for parallel fuzzing)
afl-fuzz -i fuzz/image/in -o fuzz/image/out -S Slave1 -- ./imglab --stats @@

# Install crash analysis tools
sudo apt install -y gdb python3-pip valgrind
wget -O ~/.gdbinit-gef.py -q https://gef.blah.cat/py
echo "source ~/.gdbinit-gef.py" >> ~/.gdbinit

# Minimize a crashing input while preserving the crashing behavior (afl-tmin)
# NOTE: there might be no crashes, either fuzz longer or go back to an older tag
CRASH=$(ls ~/tuts/dlib/tools/imglab/build/fuzz/image/out/Master/crashes/id* 2>/dev/null | head -n1)
afl-tmin -i "$CRASH" -o ~/tuts/dlib/tools/imglab/build/fuzz/image/out/Master/crashes/minimized_crash -- ./imglab --stats @@

# Cluster and triage crashes with casr-afl (from CASR tools)
# NOTE: there might be no crashes, either fuzz longer or go back to an older tag
CASR_URL="https://github.com/ispras/casr/releases/latest/download/casr-x86_64-unknown-linux-gnu.tar.xz"
INSTALL_DIR="$HOME/.local"
mkdir -p "$INSTALL_DIR"
wget -O "$INSTALL_DIR/casr-x86_64-unknown-linux-gnu.tar.xz" "$CASR_URL"
tar -xJf "$INSTALL_DIR/casr-x86_64-unknown-linux-gnu.tar.xz" -C "$INSTALL_DIR"
export PATH="$INSTALL_DIR/casr-x86_64-unknown-linux-gnu/bin:$PATH"  # provides casr-afl

# Now run casr-afl on the AFL++ output directory
casr-afl -i ~/tuts/dlib/tools/imglab/build/fuzz/image/out/Master -o ~/tuts/dlib/tools/imglab/build/fuzz/image/out/Master_casr_reports
```

**Beklenen Çıktılar**:

- Artan kapsamı gösteren AFL++ durum ekranı
- `fuzz/image/out/Master/crashes/` veya `fuzz/image/out/Slave1/crashes/` altında beliren çökmeler
- Bellek bozulma hataları için AddressSanitizer raporları

**Neye Bakılmalı**:

- `SIGSEGV` veya `SIGABRT` sinyalli çökmeler
- Heap tampon taşması, use-after-free vs. gösteren AddressSanitizer raporları
- Benzersiz çökme imzaları (farklı stack trace'ler)

**Sorun Giderme**:

- Derleme başarısız olursa: Tüm bağımlılıkların kurulduğunu kontrol edin
- Çökme bulunamazsa: Fuzzer'ın daha uzun çalışmasına izin verin (gerçek hedefler için saatler/günler)
- Çökmeler yanlış pozitifse: ASAN seçeneklerini gözden geçirip ayarlayın

### Gerçek Dünya Kampanyası: Görüntü Parser'larını Fuzz Etmek

**Vaka Çalışması - CVE-2023-4863 (libWebP Heap Tampon Taşması)**:

1. haftada bu kritik güvenlik açığını öğrendiniz. Şimdi fuzzing'in benzer hataları nasıl (ve nasıl bulduğu) keşfedebileceğini anlayalım.

- **Hedef**: libWebP görüntü çözücü; Chrome, Firefox ve sayısız uygulama tarafından kullanılıyor
- **Neden Fuzzing'e Uygun**:
  - Saf girdi-çıktı: dosya baytlarını alır, görüntü üretir
  - Ağ/dosya sistemi bağımlılığı yok
  - Belirleyici (deterministik) yürütme
  - Çok sayıda uç durumlu karmaşık parse mantığı

**Fuzzing Kampanya Stratejisi**:

```bash
# Real-world fuzzing setup for image parsers
cd ~/tuts && git clone --depth 1 --branch 1.0.0 https://chromium.googlesource.com/webm/libwebp

cd libwebp && sudo apt-get -y install gcc make autoconf automake libtool

# Compile with AFL++ and all sanitizers
export CC=afl-clang-fast
export CXX=afl-clang-fast++
export AFL_USE_ASAN=1
export AFL_USE_UBSAN=1
export CFLAGS="-fsanitize=address,undefined -g"
export CXXFLAGS="-fsanitize=address,undefined -g"

./autogen.sh
./configure
make -j$(nproc)

# Create fuzzing harness
cat > fuzz_webp.c << 'EOF'
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <webp/decode.h>
#include <webp/types.h>

int main(int argc, char **argv) {
    if (argc < 2) return 1;

    FILE *f = fopen(argv[1], "rb");
    if (!f) return 1;

    fseek(f, 0, SEEK_END);
    size_t size = ftell(f);
    fseek(f, 0, SEEK_SET);

    uint8_t *data = malloc(size);
    fread(data, 1, size, f);
    fclose(f);

    // Fuzz target: decode WebP image
    int width, height;
    uint8_t *output = WebPDecodeRGBA(data, size, &width, &height);

    if (output) free(output);
    free(data);
    return 0;
}
EOF

# Compile fuzzing harness
afl-clang-fast -I./src -o fuzz_webp fuzz_webp.c \
    -L./src/.libs -lwebp -fsanitize=address,undefined -g

# Collect seed corpus (valid WebP images)
mkdir -p ~/tuts/libwebp/seeds
# Download some WebP test images
wget -q -O ~/tuts/libwebp/seeds/test1.webp https://www.gstatic.com/webp/gallery/1.webp
wget -q -O ~/tuts/libwebp/O seeds/test2.webp https://www.gstatic.com/webp/gallery/2.webp
wget -q -O ~/tuts/libwebp/O seeds/test3.webp https://www.gstatic.com/webp/gallery/3.webp

# Run AFL++ fuzzer
export LD_LIBRARY_PATH=./src/.libs:$LD_LIBRARY_PATH
afl-fuzz -i seeds/ -o findings/ -m none -d -- ./fuzz_webp @@

# Real campaigns run for weeks. OSS-Fuzz runs 24/7.
# Expected: Crashes in findings/crashes/ directory
# Analysis: ASAN reports showing heap buffer overflows
```

**Fuzzing'in Keşfettikleri**:

Gerçek CVE-2023-4863 vakasında:

1. **İlk çökme**: `BuildHuffmanTable()` içinde heap tampon taşması
2. **Kök neden**: Hatalı biçimli Huffman kodlama verisi out-of-bounds yazmaya yol açtı
3. **ASAN çıktısı**: Bozulmanın tam konumuyla anında tespiti
4. **İstismar edilebilirlik**: Heap bozulmasıyla fonksiyon işaretçi ele geçirme mümkün

**Bu Hata Testlerden Nasıl Kaçtı**:

- **Birim testleri**: Geçerli WebP dosyalarını kapsıyordu, hatalı biçimli Huffman tablolarını değil
- **Statik analiz**: Karmaşık işaretçi aritmetiğini doğrulamak zor
- **Kod incelemesi**: Sınır kontrolü izole bakıldığında doğru görünüyordu
- **Fuzzing avantajı**: Milyonlarca mutasyona uğramış WebP dosyası üretti, uç durumlar dahil

**Hız İçin Paralel Fuzzing**:

```bash
# Real campaigns use multiple CPU cores
# Master instance
afl-fuzz -i seeds/ -o findings/ -M master -m none -- ./fuzz_webp @@

# Slave instances (in separate terminals or tmux)
for i in {1..5}; do
    afl-fuzz -i seeds/ -o findings/ -S slave$i -m none -- ./fuzz_webp @@ &
done

# Check status
afl-whatsup findings/

# Expected output:
# Master: 1234 paths, 5 crashes
# Slave1: 987 paths, 2 crashes
# Slave2: 1056 paths, 3 crashes
# ... (instances share corpus and findings)
```

### Corpus Yönetimi ve Seed Seçimi

**Neden Seed Kalitesi Önemli**:

```bash
# Bad seed corpus: random bytes
dd if=/dev/urandom of=bad_seed.webp bs=1024 count=10

# Result: AFL++ spends time on invalid inputs that fail early parsing
# Coverage: Only reaches format validation code

# Good seed corpus: valid WebP files
# Result: AFL++ mutates valid structure, reaches deep parsing logic
# Coverage: Explores Huffman decoding, color space conversion, filters
```

**Etkili Seed Corpus Oluşturma**:

```bash
# 1. Collect diverse valid inputs
mkdir -p corpus
# - Different sizes (small, medium, large)
# - Different features (lossy, lossless, animated)
# - Different color spaces (RGB, YUV, alpha channel)
wget -r -l1 -A webp https://www.gstatic.com/webp/gallery/ -P corpus/

# 2. Minimize corpus (remove redundant files)
afl-cmin -i corpus/ -o corpus_min/ -- ./fuzz_webp @@

# 3. Minimize individual files (shrink while preserving coverage)
mkdir -p corpus_tmin
for f in corpus_min/*; do
    afl-tmin -i "$f" -o "corpus_tmin/$(basename $f)" -- ./fuzz_webp @@
done

# Result: Smaller corpus = faster fuzzing iterations
# Original: 50 files, 5MB total
# Minimized: 15 files, 500KB total (same coverage)
```

### Önemli Çıkarımlar

1. **Görüntü parser'ları fuzzing için başlıca hedeflerdir**: Karmaşık, yaygın-dağıtılan, güvenilmeyen girdileri işler
2. **OSS-Fuzz 0-day'leri önler**: Sürekli fuzzing, hataları saldırganlardan önce bulur
3. **Paralel fuzzing doğrusal ölçeklenir**: 8 çekirdek = ~8 kat verim
4. **Corpus kalitesi > corpus boyutu**: Küçültülmüş, çeşitli seed'ler büyük rastgele corpus'u geçer
5. **Sözlükler keşfi hızlandırır**: Format-farkında token'lar daha derin kod yollarına daha hızlı ulaşır

### Tartışma Soruları

1. Görüntü/medya parser'ları diğer yazılımlara kıyasla neden fuzzing'e özellikle uygundur?
2. Corpus küçültme, kapsam kaybetmeden fuzzing verimliliğini nasıl artırır?
3. Fuzzing hızı (hafif enstrümantasyon) ile hata tespiti (ağır sanitizer'lar) arasındaki takas nedir?
4. OSS-Fuzz, libwebp'deki hataları yıllarca süren üretim kullanımının neden ortaya çıkarmadığını bulabildi?
5. Bir fuzz kampanyasının azalan kazanç noktasına ulaştığını ve farklı bir bileşene yönelmesi gerektiğini nasıl belirlersiniz?
6. Fuzzing hızını [nasıl](https://aflplus.plus/docs/fuzzing_in_depth/#i-improve-the-speed) artırabilirsiniz?

## Gün 3: Google FuzzTest'e Giriş

- **Hedef**: FuzzTest ile in-process fuzzing'i anlamak ve birim testlerini gerçekten bellek bozulma hataları bulan kapsam-güdümlü fuzzer'lara nasıl çevireceğinizi öğrenmek.
- **Etkinlikler**:
  - _Okuma_: "Fuzzing for Software Security Testing and Quality Assurance" kitabına devam edin (4.2.1'den 4.4'e).
  - _Çevrimiçi Kaynaklar_:
    - [Google FuzzTest](https://github.com/google/fuzztest) - README'yi ve "Getting Started" bölümünü okuyun.
    - [Property tabanlı fuzzing vs örnek tabanlı test](https://github.com/google/fuzztest#what-is-fuzztest) - FuzzTest için kısa motivasyon.
  - _Alıştırmalar_:
    1. Küçük bir CMake projesinde FuzzTest'i kurun ve önemsiz bir property tabanlı test çalıştırın.
    2. FuzzTest + AddressSanitizer kullanarak basit bir heap tampon taşmasını (1. hafta güvenlik açığı sınıfı) yeniden keşfedin.
    3. Fuzz hedefini, Gün 1-2'deki görüntü/format parser'larına benzer küçük bir parser tarzı fonksiyonu kapsayacak şekilde genişletin.

### Güvenlik açığı odaklı bir kurste neden FuzzTest?

FuzzTest, Google'dan gelen ve şu özellikleri taşıyan **birim-test-stili, in-process fuzzing framework'üdür**:

- **GoogleTest ile bütünleşir**: `TEST` ve `FUZZ_TEST`'i aynı dosyada yan yana yazarsınız.
- **Perde arkasında kapsam-güdümlü fuzzing kullanır** (libFuzzer tarzı) ama boilerplate harness kodunu gizler.
- **Kütüphaneler ve çekirdek mantık için oldukça etkilidir** (parser'lar, decoder'lar, kripto yardımcıları) — birim testlerinizin zaten olduğu yerler.
- **CI için idealdir**: Aynı ikili, bayraklara göre hızlı deterministik testler veya uzun süreli fuzz kampanyaları çalıştırabilir.

AFL++/Honggfuzz bütün programlara ve kara-kutub ikili dosyalara uygunken, **FuzzTest kaynak kodunuz olduğunda ve tek tek C++ fonksiyonlarını doğrudan fuzz etmek istediğinizde parlar**.

### Lab 1: FuzzTest'i kurun ve temel bir property çalıştırın

```bash
mkdir -p ~/tuts/first_fuzz_project && cd ~/tuts/first_fuzz_project
git clone --branch main --depth 1 https://github.com/google/fuzztest.git

cat <<EOT > CMakeLists.txt
# GoogleTest requires at least C++17
set(CMAKE_CXX_STANDARD 17)

add_subdirectory(fuzztest)

enable_testing()

include(GoogleTest)
fuzztest_setup_fuzzing_flags()
add_executable(
  first_fuzz_test
  first_fuzz_test.cc
)

link_fuzztest(first_fuzz_test)
gtest_discover_tests(first_fuzz_test)
EOT
cat <<EOT > first_fuzz_test.cc
#include "fuzztest/fuzztest.h"
#include "gtest/gtest.h"

TEST(MyTestSuite, OnePlusTwoIsTwoPlusOne) {
  EXPECT_EQ(1 + 2, 2 + 1);
}

void IntegerAdditionCommutes(int a, int b) {
  EXPECT_EQ(a + b, b + a);
}
FUZZ_TEST(MyTestSuite, IntegerAdditionCommutes);
EOT
mkdir -p build && cd build

# configure with fuzztest
cc=clang-19 cxx=clang++-19 cmake -dcmake_build_type=relwithdebug -dfuzztest_fuzzing_mode=on ..

# Build the project
cmake --build . --parallel $(nproc)

# Run the fuzz test (short sanity run)
./first_fuzz_test --fuzz=MyTestSuite.IntegerAdditionCommutes --max_total_time=10
```

FuzzTest/libFuzzer tarzı istatistikler (saniyedeki yürütme sayısı, kapsam vs.) görmeniz gerekir.
Tamsayı değiş mevziliği gibi doğru bir property için fuzzer **çökme bulmamalıdır**.

### Lab 2: Heap tampon taşması bulmak için FuzzTest

Şimdi FuzzTest'i 1. haftadaki klasik **yığın/heap tampon taşmasını** taklit eden bilerek savunmasız bir fonksiyona çevirin.

```bash
cd ~/tuts/first_fuzz_project

cat <<'EOT' > first_fuzz_test.cc
#include <cstring>
#include <string>
#include "fuzztest/fuzztest.h"
#include "gtest/gtest.h"

TEST(ArithmeticSuite, OnePlusTwoIsTwoPlusOne) {
  EXPECT_EQ(1 + 2, 2 + 1);
}

void IntegerAdditionCommutes(int a, int b) {
  EXPECT_EQ(a + b, b + a);
}
FUZZ_TEST(ArithmeticSuite, IntegerAdditionCommutes);

void VulnerableHeaderCopy(const std::string& input) {
  char header[32];

  // When input.size() > 32 and ASAN is enabled, this becomes a detectable overflow.
  std::memcpy(header, input.data(), input.size());
}

FUZZ_TEST(OverflowSuite, VulnerableHeaderCopy);
EOT

cd build

# Build the project
cmake --build . --parallel $(nproc)

# Run only the overflow fuzz test to focus on the bug
./first_fuzz_test --fuzz=OverflowSuite.VulnerableHeaderCopy --max_total_time=20
```

**Beklenen sonuç**: Kısa bir süre sonra FuzzTest, şuna benzer bir AddressSanitizer mesajıyla çökme raporlayacak:

```text
==1066==ERROR: AddressSanitizer: stack-buffer-overflow on address 0x76f8218731c0 at pc 0x60a5060193a2 bp 0x7ffc65c1fd10 sp 0x7ffc65c1f4d0
```

Bu noktada:

- `first_fuzz_test.cc`'yi açıp uzunluk kontrolü ekleyerek **hatayı düzeltebilirsiniz** (örneğin yalnızca `sizeof(header)` kadar kopyalamak).
- Yeniden derleyip fuzz hedefini tekrar çalıştırarak çökmenin gittiğini doğrulayın.

Bu, AFL++ lab'larında gördüğümüz desenin ta kendisi: **fuzzer + sanitizer → çökme → kök neden → düzeltme**, ama şimdi tamamen bir birim test ikili dosyasının içinde.

### Lab 3: Küçük bir parser tarzı fonksiyonu fuzz etmek

FuzzTest'i Gün 1-2'nin gerçek dünya parser'larına bağlamak için, tamsayı aritmetiği yanlış işlenirse kolayca bozulan minik bir uzunluk-önekli parser'ı fuzz edin.

```bash
cd ~/tuts/first_fuzz_project

cat <<'EOT' >> first_fuzz_test.cc

struct Message {
  uint8_t len;
  std::string payload;
};

Message ParseMessage(const std::string& input) {
  Message m{0, ""};
  if (input.empty()) return m;

  uint8_t len = static_cast<uint8_t>(input[0]);

  // BUG -> commenting this would cause fuzzer to find vuln
  // - If len > input.size() - 1, this will either truncate or read garbage.
  // - Here we clamp len to avoid UB, but real code often forgets this check.
  if (static_cast<size_t>(len) > input.size() - 1) {
      len = static_cast<uint8_t>(input.size() - 1);
  }

  m.len = len;
  m.payload.assign(input.data() + 1, input.data() + 1 + m.len);
  return m;
}

void ParseDoesNotCrash(const std::string& input) {
  (void)ParseMessage(input);
}

void LengthFieldRespected(const std::string& input) {
  if (input.size() < 2) return;

  uint8_t claimed_len = static_cast<uint8_t>(input[0]);
  if (static_cast<size_t>(claimed_len) > input.size() - 1) return;

  Message m = ParseMessage(input);
  EXPECT_EQ(m.len, claimed_len);
  EXPECT_EQ(m.payload.size(), claimed_len);
}

FUZZ_TEST(ParserSuite, ParseDoesNotCrash);
FUZZ_TEST(ParserSuite, LengthFieldRespected);
EOT

cd build && cmake --build . --parallel $(nproc)

# Run parser fuzz tests for a short time
./first_fuzz_test --fuzz=ParserSuite.ParseDoesNotCrash --max_total_time=15
./first_fuzz_test --fuzz=ParserSuite.LengthFieldRespected --max_total_time=15
```

**Neye dikkat edilmeli**:

- `ParseMessage` içindeki uzunluk kontrolünü bilerek bozarsanız (örneğin `if (len > input.size() - 1)` guard'ını — 3 satırı — kaldırırsanız), FuzzTest + ASAN/UBSAN çökmeleri veya tanımsız davranışı çabucak bulmalı.
- Parser'a daha fazla alan eklemeyi deneyin (bayraklar, tip baytları, iç içe uzunluk alanları) ve FuzzTest'in sizin gün düşürmediğiniz uç durumları nasıl bulduğunu görün.

### Önemli Çıkarımlar

1. **FuzzTest fuzzing'i birim testlerinize taşır**: GoogleTest tarzı testleri `FUZZ_TEST` ile kapsam-güdümlü fuzzer'lara çevirebilirsiniz, aynı derleme sistemi ve test çalıştırıcısıyla.
2. **Sanitizer'lar kritiktir**: FuzzTest'i ASAN/UBSAN ile birleştirmek bellek hatalarını (taşmalar, UAF'ler, tamsayı sorunları) anında, yeniden üretilebilir çökmelere çevirir.
3. **Parser'lar ve çekirdek mantık için etkili uyum**: Kısa, saf C++ fonksiyonları (parser'lar, decoder'lar, protokol handler'ları) ideal FuzzTest hedefleridir; Gün 1-2'nin gerçek dünya parser'larına benzer.
4. **Property'ler > örnekler**: "asla çökmemeli" veya "uzunluk alanı payload'a uymalı" gibi değişmezleri (invariant) ifade etmek fuzzer'ın sizin elle yazmayacağınız girdileri keşfetmesini sağlar.
5. **Diğer fuzzer'larla aynı iş akışı**: Araçtan bağımsız (AFL++, Honggfuzz, FuzzTest), temel döngü hâlâ _fuzz → çökme → triyaj → istismar edilebilirlik → düzeltme_dır.

### Tartışma Soruları

1. Hangi durumlarda **AFL++** veya **Honggfuzz** gibi süreç-düzeyi bir fuzzer yerine **FuzzTest**'i tercih ederdiniz, neden?
2. Var olan bir **GoogleTest** regresyon testini yalnızca regresyonları değil yeni hatalar da bulan etkili bir `FUZZ_TEST`'e nasıl çevirirdiniz?
3. 1. haftadaki hangi güvenlik açığı sınıfları (örn. tampon taşmaları, tamsayı taşmaları, UAF) FuzzTest'e özellikle uygundur ve hangileri bu in-process tarzı ile zor ulaşılır?
4. Kısa, süre-sınırlı FuzzTest çalıştırmalarını derlemeleri fazla yavaşlatmadan bir **CI hattına** nasıl entegre edersiniz; ayrılmış fuzzing makinelerindeki uzun kampanyaları koruyarak?
5. `LengthFieldRespected` gibi property'ler yazarken, property'nin kendisindeki hatalar **gerçek hataları kaçırma** mı veya çok sayıda yanlış pozitif raporlama ile mi sonuçlanabilir?

## Gün 4: `Honggfuzz`'a Giriş

- **Hedef**: Farklı fuzzing yöntemlerini ve Honggfuzz ile AFL++ arasında ne zaman hangisini kullanacağını anlamak.
- **Etkinlikler**:
  - _Okuma_: "Fuzzing for Software Security Testing and Quality Assurance" kitabına devam edin (5.1.2'den 5.3.7'ye).
  - _Çevrimiçi Kaynak_: [Honggfuzz](https://github.com/google/honggfuzz.git)
  - _Gerçek Dünya Bağlamı_:
    - Honggfuzz, Google'ın sürekli fuzzing altyapısında kullanılır
    - [OSS-Fuzz birçok projede Honggfuzz kullanır](https://google.github.io/oss-fuzz/getting-started/new-project-guide/)
    - OpenSSL kapsamlı fuzzing kapsamına sahip - [fuzzing dokümantasyonuna bakın](https://docs.openssl.org/3.2/man7/ossl-guide-introduction/)
  - _Alıştırma_: OpenSSL sunucusu ve özel anahtar parse'ını fuzz edin

```bash
# Install Honggfuzz
cd ~/soft && git clone --branch master --depth 1 https://github.com/google/honggfuzz.git
#sudo apt-get install -y binutils-dev libunwind-dev libblocksruntime-dev clang libssl-dev
sudo apt-get install -y binutils-dev libunwind-dev libblocksruntime-dev libssl-dev
cd honggfuzz && make -j$(nproc) && sudo make install

# Verify installation
which honggfuzz
honggfuzz --version

# Clone OpenSSL source
cd ~/tuts && git clone --branch openssl-3.1.2 --depth=1 https://github.com/openssl/openssl.git
cd openssl

# Configure OpenSSL for fuzzing (with all legacy protocols enabled for broader attack surface)
CC=/usr/local/bin/hfuzz-clang CXX="$CC"++ ./config \
  -DPEDANTIC no-shared -DFUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION -O0 \
  -fno-sanitize=alignment -lm -ggdb -gdwarf-4 --debug -fno-omit-frame-pointer \
  enable-asan enable-tls1_3 enable-weak-ssl-ciphers enable-rc5 enable-md2 \
  enable-ssl3 enable-ssl3-method enable-nextprotoneg enable-heartbeats \
  enable-aria enable-zlib enable-egd

# Build OpenSSL
make -j$(nproc)

# Build Honggfuzz fuzzers for OpenSSL
# Note: This uses Honggfuzz's example OpenSSL fuzzers
cat > build_fuzzers.sh << 'EOT'
#!/bin/bash
set -x
set -e
echo "Building honggfuzz fuzzers for OpenSSL"
for x in x509 privkey client server; do
    hfuzz-clang \
        -DBORINGSSL_UNSAFE_DETERMINISTIC_MODE \
        -DBORINGSSL_UNSAFE_FUZZER_MODE \
        -DFUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION \
        -DBN_DEBUG \
        -DLIBRESSL_HAS_TLS1_3 \
        -O3 -g \
        -DFuzzerInitialize=LLVMFuzzerInitialize \
        -DFuzzerTestOneInput=LLVMFuzzerTestOneInput \
        -I$(pwd)/include \
        -I"$HOME"/soft/honggfuzz/examples/openssl \
        -I"$HOME"/soft/honggfuzz \
        -g "$HOME/soft/honggfuzz/examples/openssl/$x.c" \
        -o "libfuzzer.openssl-memory.$x" \
        ./libssl.a ./libcrypto.a -lpthread -lz -ldl -fsanitize=address
done
EOT

chmod +x build_fuzzers.sh
./build_fuzzers.sh

# Run Honggfuzz on OpenSSL server parser
honggfuzz --input ~/soft/honggfuzz/examples/openssl/corpus_server/ \
          -- ./libfuzzer.openssl-memory.server

# Run Honggfuzz on OpenSSL private key parser
honggfuzz --input ~/soft/honggfuzz/examples/openssl/corpus_privkey/ \
          -- ./libfuzzer.openssl-memory.privkey
```

**Başarı Ölçütleri**:

- Honggfuzz başarıyla derlenir ve kurulur
- OpenSSL fuzzing desteğiyle derlenir
- Fuzzer'lar hatasız derlenir
- Honggfuzz başlar ve kapsam istatistiklerini gösterir

**Neye Bakılmalı**:

- Zamanla artan kapsam metrikleri
- Çalışma dizininde beliren çökmeler
- Farklı çökme tipleri (heap taşması, use-after-free vs.)

**Not**: Gerçek OpenSSL fuzzing çoğu zaman günler/haftalar sürer. Bu alıştırmada en az 30 dakika çalıştırıp ilk sonuçları görmeniz yeterli.

### Gerçek Dünya Etkisi: Honggfuzz ile TLS Güvenlik Açıklarının Bulunması

**Vaka Çalışması - TLS Uygulamalarında Heartbleed Sınıfı Hatalar**:

Heartbleed (CVE-2014-0160) modern fuzzing araçlarından önce olsa da, benzer güvenlik açıkları sürekli fuzz kampanyalarıyla bulunmaya devam ediyor.

**TLS'i Fuzz Etmek Neden Zor**:

- **Durumlu protokol**: Derin mantığa ulaşmadan handshake tamamlanmalı
- **Kriptografik işlemler**: Rastgele değerler, imzalar, MAC'ler
- **Birden çok sürüm**: Farklı kod yollu TLS 1.0, 1.1, 1.2, 1.3
- **Uzantılar**: ALPN, SNI, oturum biletleri, erken veri vs.

**Honggfuzz'un Ağ Protokolleri için Avantajları**:

```bash
# Example: Fuzzing TLS 1.3 handshake
cat > fuzz_tls13_handshake.c << 'EOF'
#include <openssl/ssl.h>
#include <openssl/err.h>
#include <stdint.h>
#include <stddef.h>

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    SSL_CTX *ctx = SSL_CTX_new(TLS_server_method());
    if (!ctx) return 0;

    SSL_CTX_set_min_proto_version(ctx, TLS1_3_VERSION);
    SSL_CTX_set_max_proto_version(ctx, TLS1_3_VERSION);

    BIO *in_bio = BIO_new(BIO_s_mem());
    BIO *out_bio = BIO_new(BIO_s_mem());

    SSL *ssl = SSL_new(ctx);
    SSL_set_bio(ssl, in_bio, out_bio);
    SSL_set_accept_state(ssl);

    BIO_write(in_bio, data, size);
    SSL_do_handshake(ssl);

    SSL_free(ssl);
    SSL_CTX_free(ctx);
    return 0;
}
EOF

# Compile with Honggfuzz
hfuzz-clang fuzz_tls13_handshake.c \
    -I"$HOME"/tuts/openssl/include \
    -L"$HOME"/tuts/openssl/lib \
    -lssl -lcrypto \
    -fsanitize=address,undefined \
    -o fuzz_tls13

# Run with Honggfuzz
# TODO: use a better corpus to actually find the vulnerabilities in that code
honggfuzz --input ~/soft/honggfuzz/examples/openssl/corpus_server/ \
          --threads 8 \
          --timeout 5 \
          -- ./fuzz_tls13
```

**Protokol Fuzzing'in Bulduğu Gerçek Hatalar**:

OpenSSL ve diğer TLS uygulamalarından:

- **Sertifika parse'ında tampon taşmaları**: X.509 uzantı işleme
- **Oturum devamında use-after-free**: Bilet yaşam süresi yönetimi
- **Kayıt katmanında tamsayı taşmaları**: Uzunluk hesaplamaları
- **Durum karışıklığı hataları**: Beklenmedik mesaj sıralaması

**Örnek: CVE-2022-0778 (OpenSSL Sonsuz Döngü)**:

```bash
# Bug: Infinite loop in BN_mod_sqrt() when parsing elliptic curve points
# Discovery: Fuzzing certificate parsing with malformed EC parameters
# Impact: DoS via crafted certificate
# Fixed: OpenSSL 3.0.2, 1.1.1n

# Fuzzing campaign that found similar bugs:
honggfuzz --input certs/ \
          --dict openssl.dict \
          --threads 16 \
          --timeout 10 \
          --rlimit_rss 2048 \
          -- ./openssl x509 -in ___FILE___ -text

# Result: Timeout on malformed EC point → DoS vulnerability
```

**Fuzzing vs Gerçek Dünya Maruziyeti**:

| Metrik               | Üretim Kullanımı (10 yıl) | OSS-Fuzz (1 yıl)   |
| -------------------- | ------------------------- | ------------------ |
| Toplam bağlantı      | Milyarlar                 | 0 (saf fuzzing)    |
| Test edilen benzersiz girdi | ~1.000 (tipik siteler) | Trilyonlar      |
| Kapsanan uç durumlar | <%1                       | >%90               |
| Bulunan hata         | ~5 (exploit yoluyla)      | ~50                |

**Önemli Mesaj**: Fuzzing, üretim trafiğinin asla ulaşmadığı girdi uzayı genişliğini keşfeder.

### Önemli Çıkarımlar

1. **Honggfuzz karmaşık hedeflerde oldukça etkilidir**: Çok iş parçacıklı, persistent mod, donanım-destekli kapsam
2. **Protokol fuzzing duruml harness'lar gerektirir**: Başlangıç parse'ının ötesine geçip derin kod yollarına ulaşmak şart
3. **Sürekli fuzzing regresyonları önler**: OSS-Fuzz 7/24 çalışır, kod değişikliklerinde yeni hataları yakalar
4. **Kriptografik kod kırılgandır**: ASN.1, X.509, PEM parser'ları sık hatalıdır
5. **Timeout tespiti DoS hataları bulur**: Sonsuz döngüler, algoritmik karmaşıklık sorunları

### Tartışma Soruları

1. Fuzzing, yıllar süren üretim kullanımının neden ortaya çıkarmadığı TLS hatalarını nasıl bulur?
2. Protokol fuzzing'ini (TLS, HTTP/2, DNS) dosya formatı fuzzing'inden daha zor yapan nedir?
3. Donanım-destekli kapsam (Intel PT) fuzzing etkinliğini nasıl artırır?
4. Kriptografik güvenlik açıklarını bulmakta fuzzing'in sınırları nelerdir; uygulama hatalarına kıyasla?

## Gün 5: `Syzkaller`'a Giriş

- **Hedef**: `Syzkaller` ile çekirdek fuzzing'ine başlamak.
- **Etkinlikler**:
  - _Araç_: Bir Linux VM'e `Syzkaller` kurun.
  - _Çevrimiçi Kaynak_: [`Syzkaller` Dokümantasyonu](https://github.com/google/syzkaller/blob/master/docs/linux/setup_ubuntu-host_qemu-vm_x86-64-kernel.md)
  - _Gerçek Dünya Etkisi_:
    - [Syzkaller Panosu](https://syzkaller.appspot.com/) - Syzkaller'ın bulduğu binlerce hatayı gösterir
    - [syzkaller: Linux Çekirdeğinde Hata Bulmak](https://lwn.net/Articles/677764/) - Syzkaller'ın etkisine genel bakış
    - Birçok CVE keşfedildi: Gerçek örnekler için [syzkaller hata raporlarına](https://syzkaller.appspot.com/upstream) bakın
  - _Alıştırma_: Linux çekirdeğini `Syzkaller` ile fuzz etmeye başlayın.

```bash
# Install kernel build dependencies
sudo apt update
sudo apt install -y make gcc flex bison libncurses-dev libelf-dev libssl-dev

# Clone Linux kernel (use a recent stable version)
# Check available tags: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/refs/tags
cd ~/soft && git clone --branch v6.8 --depth 1 git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git kernel

# Verify kernel version
cd kernel && git describe --tags

# Configure kernel for syzkaller
make defconfig
make kvm_guest.config

# Edit .config to enable syzkaller requirements
# Use sed or manually edit .config
sed -i 's/# CONFIG_KCOV is not set/CONFIG_KCOV=y/' .config
sed -i 's/# CONFIG_DEBUG_INFO_DWARF4 is not set/CONFIG_DEBUG_INFO_DWARF4=y/' .config
sed -i 's/# CONFIG_KASAN is not set/CONFIG_KASAN=y/' .config
sed -i 's/# CONFIG_KASAN_INLINE is not set/CONFIG_KASAN_INLINE=y/' .config
sed -i 's/# CONFIG_CONFIGFS_FS is not set/CONFIG_CONFIGFS_FS=y/' .config
sed -i 's/# CONFIG_SECURITYFS is not set/CONFIG_SECURITYFS=y/' .config
echo 'CONFIG_CMDLINE_BOOL=y' >> .config
echo 'CONFIG_CMDLINE="net.ifnames=0"' >> .config

make olddefconfig
make -j$(nproc)

# Create VM image
sudo apt install -y debootstrap
mkdir -p ~/soft/image && cd ~/soft/image
wget https://raw.githubusercontent.com/google/syzkaller/master/tools/create-image.sh -O create-image.sh
chmod +x create-image.sh
./create-image.sh --distribution trixie --feature full

# Install QEMU
sudo apt install -y qemu-system-x86

# Test VM boot (optional - verify image works)
# NOTE: You might need to run this outside of the vm, you might need to change net to e1000
cd /tmp/
sudo qemu-system-x86_64 \
    -m 2G -smp 2 \
    -kernel ~/soft/kernel/arch/x86/boot/bzImage \
    -append "console=ttyS0 root=/dev/sda earlyprintk=serial net.ifnames=0" \
    -drive file=~/soft/image/trixie.img,format=raw \
    -net user,hostfwd=tcp:127.0.0.1:10021-:22 \
    -net nic,model=virtio -enable-kvm -nographic \
    -pidfile vm.pid 2>&1 | tee vm.log

# In another terminal, test SSH access
ssh -i ~/soft/image/trixie.id_rsa -p 10021 -o "StrictHostKeyChecking no" root@localhost

# Install Go
cd ~/soft
GO_VERSION="1.25.4"
wget "https://go.dev/dl/go${GO_VERSION}.linux-amd64.tar.gz"
sudo tar -C /usr/local -xzf "go${GO_VERSION}.linux-amd64.tar.gz"
export PATH=$PATH:/usr/local/go/bin

# Add to ~/.bashrc for persistence
echo 'export PATH=$PATH:/usr/local/go/bin' >> ~/.bashrc

# Verify Go installation
go version

# Clone and build syzkaller
cd ~/soft && git clone --branch master --depth 1 https://github.com/google/syzkaller.git
cd syzkaller && make -j$(nproc)

# Create syzkaller configuration
# NOTE: If you are in the vm with e1000 then you don't need network_device line
cat > my.cfg << 'EOT'
{
    "target": "linux/amd64",
    "http": "127.0.0.1:56741",
    "workdir": "/home/USER/soft/syzkaller/workdir",
    "kernel_src": "/home/USER/soft/kernel",
    "image": "/home/USER/soft/image/trixie.img",
    "sshkey": "/home/USER/soft/image/trixie.id_rsa",
    "ssh_user": "root",
    "syzkaller": "/home/USER/soft/syzkaller",
    "procs": 8,
    "type": "qemu",
    "vm": {
        "count": 3,
        "kernel": "/home/USER/soft/kernel/arch/x86/boot/bzImage",
        "cmdline": "net.ifnames=0",
        "cpu": 2,
        "mem": 2048,
        "network_device": "virtio-net-pci"
    }
}
EOT

# Replace $USER with actual username
sed -i "s/USER/$USER/g" my.cfg

# Create workdir and start syzkaller
mkdir -p workdir
# NOTE: this might take a while, run with -debug to to identify issues
sudo ./bin/syz-manager -config=my.cfg

# Access web interface
# Install text-based browser or use your regular browser
sudo apt install -y w3m w3m-img
w3m http://127.0.0.1:56741

# Or open in regular browser: http://127.0.0.1:56741
```

**Başarı Ölçütleri**:

- Çekirdek KASAN ve KCOV etkin biçimde başarıyla derlenir
- VM imajı hatasız oluşturulur
- VM açılır ve SSH ile erişilebilir
- Syzkaller yöneticisi başlar ve web arayüzünü gösterir
- Web arayüzü fuzzing istatistiklerini gösterir

**Beklenen Çıktılar**:

- Şunları gösteren web arayüzü: toplam yürütme, çökmeler, kapsam vs.
- `workdir/crashes/` dizininde beliren çökmeler
- VM loglarında çekirdek oops mesajları

**Sorun Giderme**:

- Çekirdek açılmıyorsa: QEMU/KVM'ın etkin olduğunu kontrol edin (`lsmod | grep kvm`)
- Syzkaller bağlanamıyorsa: SSH anahtar izinlerini doğrulayın (`chmod 600 trixie.id_rsa`)
- Çökme yoksa: Daha uzun çalışmasına izin verin — çekirdek fuzzing zaman alır
- Bellek sorunları: Sistem RAM'i yetmezse yapılandırmadaki VM sayısını azaltın

### Gerçek Dünya Etkisi: Syzkaller'ın Çekirdek Güvenliğine Katkısı

**Vaka Çalışması - CVE-2022-32250 (Linux Netfilter Use-After-Free)**:

1. haftada bu güvenlik açığını öğrendiniz. İşte syzkaller'ın onu nasıl keşfettiği:

- **Hedef**: `net/netfilter/nf_tables_api.c` - Linux güvenlik duvarı alt sistemi
- **Keşif Tarihi**: Mayıs 2022
- **Fuzzing Süresi**: Kodun girişinden çökmeye ~72 saat
- **Kök Neden**: Durumlu expression işlemede referans sayım hatası

**Keşif Süreci**:

```bash
# Syzkaller's approach (simplified)
# 1. System call description for netfilter operations
{
    "nfnetlink_create": {
        "protocol": "NETLINK_NETFILTER",
        "operations": ["NFT_MSG_NEWTABLE", "NFT_MSG_NEWCHAIN", "NFT_MSG_NEWRULE"]
    }
}

# 2. Syscall sequence that triggered the bug
socket(AF_NETLINK, SOCK_RAW, NETLINK_NETFILTER)
sendmsg(fd, {
    type: NFT_MSG_NEWTABLE,
    flags: NLM_F_CREATE | NLM_F_EXCL,
    data: [table_attrs]
})
sendmsg(fd, {
    type: NFT_MSG_NEWCHAIN,
    data: [chain_with_stateful_expr]
})
# Trigger: Modify stateful expression in specific sequence
sendmsg(fd, {
    type: NFT_MSG_NEWRULE,
    data: [rule_update_that_frees_expr]
})
# Use freed expression -> UAF crash

# 3. KASAN detected use-after-free
# BUG: KASAN: use-after-free in nf_tables_expr_destroy+0x12/0x20
# Read of size 8 at addr ffff888012345678 by task syz-executor/1234
```

**Neden Syzkaller Buldu**:

1. **Syscall kapsamı**: Tüm netfilter işlemlerini sistematik biçimde test eder
2. **Sıra keşfi**: Milyonlarca syscall sıralamasını dener
3. **Durum takibi**: Çekirdek durumunu işlemler boyunca korur
4. **KASAN entegrasyonu**: Bellek bozulmasının anında tespiti
5. **Yeniden üretilebilirlik**: Geliştiriciler için C reproducer üretir

**Reproducer** (basitleştirilmiş):

```c
// Generated by syzkaller - minimal reproducer
#include <sys/socket.h>
#include <linux/netlink.h>
#include <linux/netfilter/nf_tables.h>

int main(void) {
    int fd = socket(AF_NETLINK, SOCK_RAW, NETLINK_NETFILTER);

    // Create table
    send_nft_msg(fd, NFT_MSG_NEWTABLE, ...);

    // Create chain with stateful expression
    send_nft_msg(fd, NFT_MSG_NEWCHAIN, ...);

    // Trigger UAF through rule update
    send_nft_msg(fd, NFT_MSG_NEWRULE, ...);

    return 0;
}
```

**Etki**: Ayrıcalıksız kullanıcı ad alanlarının (Ubuntu ve Debian'da varsayılan) açık olduğu sistemlerde herhangi bir kullanıcıdan root'a yerel ayrıcalık yükseltme. Kamuya açık exploit haftalar içinde yayımlandı.

**Vaka Çalışması - CVE-2023-32629 (Linux Netfilter Yarış Durumu)**:

- **Hedef**: `net/netfilter/nf_tables_api.c` - Aynı alt sistem, farklı hata
- **Hata Sınıfı**: Yığın işlem işlemede yarış durumu (batch transaction)
- **Keşif**: Syzkaller'ın çok iş parçacıklı syscall fuzzing'i
- **Etki**: Konteyner kaçışı + ayrıcalık yükseltme

**Syzkaller Yarış Durumlarını Nasıl Bulur**:

```bash
# Syzkaller executes syscalls in parallel across multiple threads
# VM 1, Thread 1:
socket(AF_NETLINK, ...) → fd1
sendmsg(fd1, NFT_MSG_NEWTABLE, ...)

# VM 1, Thread 2 (simultaneous):
socket(AF_NETLINK, ...) → fd2
sendmsg(fd2, NFT_MSG_NEWTABLE, ...)  # Race on same table

# Result: Concurrent access to nf_tables objects without proper locking
# KASAN detects: use-after-free or memory corruption
```

**Syzkaller'ın Çekirdek Fuzzing için Avantajları**:

1. **Syscall tanımları**: Çekirdek API'leri için alana özgü dil
2. **Kapsam-güdümlü**: Yeni yollar keşfetmek için kod kapsamını izler
3. **Çok iş parçacıklı**: Yarış durumlarını doğal olarak bulur
4. **VM-tabanlı izolasyon**: Çekirdek çökmeleri fuzzer'ı etkilemez
5. **Reproducer'lar**: Minimal C reproducer'ların otomatik üretimi
6. **Bisection**: Giriş yapan commit'i otomatik bulur

**Bir Syzkaller Hatasını Analiz Etmek**:

```bash
# Download reproducer from dashboard
mkdir -p ~/tuts/syz-repro && cd ~/tuts/syz-repro
wget "https://syzkaller.appspot.com/text?tag=ReproC&x=15ad9542580000" -O repro.c

# Compile and test on vulnerable kernel
gcc -pthread -o repro repro.c
./repro

# Expected: Segmentation Fault
# Kernel log shows UBSAN: array-index-out-of-bounds

# Analyze how it got identified:
https://syzkaller.appspot.com/bug?extid=77026564530dbc29b854
```

**Önemli Mesaj**: Çekirdek saldırı yüzeyi muazzamdır. Syzkaller'ın sistematik yaklaşımı, manuel testle yıllar alacak hataları bulur.

### Önemli Çıkarımlar

1. **Syzkaller çekirdek güvenliğinde devrim yaptı**: Manuel testin kaçırdığı 4.500+ hata buldu
2. **Syscall fuzzing alan bilgisi gerektirir**: Etkili fuzz etmek için çekirdek API'lerini anlamak şart
3. **Yarış durumları paralel yürütme gerektirir**: Çok iş parçacıklı fuzzing şart
4. **VM izolasyonu kritiktir**: Aksi halde çekirdek çökmeleri fuzzer'ı öldürür
5. **Reproducer'lar düzeltmeyi mümkün kılar**: Minimal C programları geliştiricilerin çabuk debug etmesini sağlar

### Tartışma Soruları

1. Syzkaller, yıllar süren üretim kullanımının neden ortaya çıkarmadığı binlerce çekirdek hatasını nasıl buldu?
2. Syzkaller'ın syscall tanım dili etkili çekirdek fuzzing'ini nasıl mümkün kılar?
3. Yarış durumu tespitini çekirdek fuzzing'inde özellikle değerli yapan nedir?
4. Ağ alt sistemleri (netfilter, inet) neden güvenlik açıklarının en sık kaynağıdır?
5. Kullanıcı ad alanları, istismar edilebilirliği artırarak çekirdek güvenlik açıklarını nasıl daha tehlikeli kılar?

## Gün 6: Çökme Analizi ve İstismar Edilebilirlik Değerlendirmesi

- **Hedef**: Fuzzer'ın bulduğu hatalar için çökme triyajı, kök neden analizi ve istismar edilebilirlik değerlendirmesini anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - Ari Takanen'in "Fuzzing for Software Security Testing and Quality Assurance" kitabı (6.1'den 6.6.6'ya bölümler)
    - "The Art of Software Security Assessment" 5. ve 6. bölüm
  - _Çevrimiçi Kaynaklar_:
    - [AddressSanitizer Dokümantasyonu](https://clang.llvm.org/docs/AddressSanitizer.html)
    - [CASR - Crash Analysis and Severity Report](https://github.com/ispras/casr/blob/master/docs/usage.md)
    - [OSS-Fuzz Rehberi](https://google.github.io/oss-fuzz/advanced-topics/reproducing/)
  - _Gerçek Dünya Bağlamı_:
    - [İstismar Edilebilirlik Derecelendirmeleri](https://www.cisa.gov/known-exploited-vulnerabilities)
    - [CASR ile Fuzzing Sırasında Çökme Birikimi](https://sydr-fuzz.github.io/papers/crash-accumulation.pdf)
    - [Etkili Fuzzing Harness](https://srlabs.de/blog/unlocking-secrets-effective-fuzzing-harness)
  - _Kavramlar_:
    - Çökme tekilleştirme (deduplication) ve gruplama (bucketing)
    - Stack trace'lerden kök neden analizi
    - İstismar edilebilirlik sınıflandırması
    - ASAN rapor yorumlama
    - Kanıt-hafıza (proof-of-concept) exploit oluşturma

### Çökme Analizi Araçlarını Anlamak

```bash
# Install crash analysis toolkit
sudo apt update
sudo apt install -y gdb python3-pip valgrind binutils

# Install GEF (GDB Enhanced Features) - if you haven't done so already
#wget -O ~/.gdbinit-gef.py -q https://gef.blah.cat/py
#echo "source ~/.gdbinit-gef.py" >> ~/.gdbinit

# Install CASR (Crash Analysis and Severity Report) and rust if you haven't already
#curl --proto '=https' --tlsv1.2 -sSf "https://sh.rustup.rs" | sh
#source ~/.cargo/env
cargo install casr

# Verify installations
casr-san --help | head -5
```

### Vaka Çalışması 1: Heap Tampon Taşması Analizi

**Senaryo**: Fuzzing bir görüntü parser'ında çökme buldu. Tam bir analiz yapalım.

```bash
# Create sample vulnerable image parser
mkdir -p ~/crash_analysis/case1_heap_overflow && cd ~/crash_analysis/case1_heap_overflow

cat > vuln_parser.c << 'EOF'
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

void build_huffman_table(uint8_t *input, size_t size) {
    if (size < 8) return;

    uint32_t table_size = *(uint32_t*)input;
    uint8_t *codes = input + 4;

    uint8_t *table = malloc(256);

    // VULNERABILITY: No bounds check on table_size
    // Can write beyond 256-byte buffer
    memcpy(table, codes, table_size);  // Heap buffer overflow!

    printf("Built Huffman table with %u codes\n", table_size);

    free(table);
}

int main(int argc, char **argv) {
    if (argc < 2) return 1;

    FILE *f = fopen(argv[1], "rb");
    if (!f) return 1;

    fseek(f, 0, SEEK_END);
    size_t size = ftell(f);
    fseek(f, 0, SEEK_SET);

    uint8_t *data = malloc(size);
    fread(data, 1, size, f);
    fclose(f);

    build_huffman_table(data, size);

    free(data);
    return 0;
}
EOF

# Compile with ASAN for detailed crash reports
clang-19 -g -O0 -fsanitize=address -o vuln_parser_asan vuln_parser.c

# Create crashing input (table_size = 512, overflows 256-byte buffer)
python3 << 'EOF'
import struct
# table_size = 512 (causes 256-byte overflow)
payload = struct.pack('<I', 512)
payload += b'A' * 512
with open('crash_heap_overflow.bin', 'wb') as f:
    f.write(payload)
EOF

# Run and capture ASAN output
./vuln_parser_asan crash_heap_overflow.bin 2>&1 | tee asan_crash.log
```

**ASAN Çıktı Analizi**:

```
==37160==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x511000000140 at pc 0x56d6a37d0f62 bp 0x7ffd9f024440 sp 0x7ffd9f023c00
WRITE of size 512 at 0x511000000140 thread T0
    #0 0x56d6a37d0f61 in __asan_memcpy
    #1 0x56d6a38147f5 in build_huffman_table vuln_parser.c:16:5
    #2 0x56d6a38148fe in main vuln_parser.c:37:5

0x511000000140 is located 0 bytes after 256-byte region [0x511000000040,0x511000000140)
allocated by thread T0 here:
    #0 0x56d6a37d3193 in malloc (vuln_parser_asan+0xcc193) (BuildId: e524ec295f274ddf6e407b3941080060bdfc9d1c)
    #1 0x56d6a38147df in build_huffman_table vuln_parser.c:12:22
    #2 0x56d6a38148fe in main vuln_parser.c:37:5

SUMMARY: AddressSanitizer: heap-buffer-overflow (vuln_parser_asan+0xc9f61) (BuildId: e524ec295f274ddf6e407b3941080060bdfc9d1c) in __asan_memcpy
Shadow bytes around the buggy address:
  0x510ffffffe80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x510fffffff00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x510fffffff80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x511000000000: fa fa fa fa fa fa fa fa 00 00 00 00 00 00 00 00
  0x511000000080: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
=>0x511000000100: 00 00 00 00 00 00 00 00[fa]fa fa fa fa fa fa fa
```

**ASAN Raporunun Yorumlanması**:

1. **Hata Tipi**: `heap-buffer-overflow`
2. **İşlem**: 512 baytlık WRITE
3. **Konum**: `build_huffman_table()` içinde `vuln_parser.c:16`
4. **Tahsis**: 12. satırda 256 baytlık tampon
5. **Taşma**: 256 baytlık tampona 512 bayt yazma = 256 bayt taşma

**Kök Neden Analizi**:

```bash
# View the vulnerable code with context
cat -n vuln_parser.c | sed -n '6,16p'
#     6  void build_huffman_table(uint8_t *input, size_t size) {
#     7      if (size < 8) return;
#     8
#     9      uint32_t table_size = *(uint32_t*)input;  // ATTACKER CONTROLLED
#    10      uint8_t *codes = input + 4;
#    11
#    12      uint8_t *table = malloc(256);             // Fixed 256 bytes
#    13
#    14      // VULNERABILITY: No bounds check on table_size
#    15      // Can write beyond 256-byte buffer
#    16      memcpy(table, codes, table_size);         // Copies attacker-controlled amount!
```

**İstismar Edilebilirlik Değerlendirmesi**:

```bash
# Classify crash automatically with CASR (using the ASAN run you captured above)
#casr-san -o heap_overflow.casrep -- ./vuln_parser_asan crash_heap_overflow.bin 2>&1 | tee casr_heap_overflow.log
casr-san --stdout -- ./vuln_parser_asan crash_heap_overflow.bin | tee heap_overflow.casrep

# The .casrep and log will contain fields like:
#   "Type": "EXPLOITABLE",
#   "ShortDescription": "heap-buffer-overflow(write)",

# You can still use GDB for manual inspection of the corrupted heap if you want:
gdb ./vuln_parser_asan
(gdb) run crash_heap_overflow.bin
```

**İstismar Edilebilirlik Sınıflandırması**: **EXPLOITABLE**

**Gerekçe**:

1. **Saldırgan taşma boyutunu kontrol eder**: Girdiden `table_size`
2. **Saldırgan taşma verisini kontrol eder**: `codes` dizisi içeriği
3. **Heap bozulması mümkün**: Komşu nesnelerin üzerine yazabilir
4. **İstismar yolu**:
   - Komşu heap nesnesine taşma
   - Fonksiyon işaretçisi veya vtable'ı bozma
   - Kontrol akışını ele geçirme
   - Rastgele kod yürütme

**Gerçek Dünya Örneği**: 1. haftadaki CVE-2023-4863'e (libWebP Heap Tampon Taşması) benzer.

### Vaka Çalışması 2: Use-After-Free Analizi

```bash
mkdir -p ~/crash_analysis/case2_uaf && cd ~/crash_analysis/case2_uaf

cat > vuln_uaf.c << 'EOF'
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char *name;
    void (*process)(void);
} Handler;

void default_handler(void) {
    printf("Default handler\n");
}

void evil_handler(void) {
    printf("Evil handler executed! Code execution via UAF.\n");
}

Handler *handler = NULL;

void register_handler(char *name) {
    handler = malloc(sizeof(Handler));
    handler->name = strdup(name);
    handler->process = default_handler;
}

void unregister_handler(void) {
    if (handler) {
        free(handler->name);
        free(handler);
        // BUG: Should set handler = NULL here!
    }
}

void attacker_groom_heap(void) {
    for (int i = 0; i < 1000; i++) {
        Handler *fake = malloc(sizeof(Handler));
        fake->name = "pwned";
        fake->process = evil_handler;
    }
}

void call_handler(void) {
    if (handler) {
        handler->process();
    }
}

int main(int argc, char **argv) {
    register_handler("test");
    unregister_handler();
    attacker_groom_heap();
    call_handler();

    return 0;
}
EOF

# Compile with ASAN
clang-19 -g -O0 -fsanitize=address -o vuln_uaf_asan vuln_uaf.c

# Run and capture output
./vuln_uaf_asan 2>&1 | tee uaf_crash.log
```

**ASAN Çıktısı**:

```
=================================================================
==38664==ERROR: AddressSanitizer: heap-use-after-free on address 0x502000000010 at pc 0x617b2245a953 bp 0x7ffe92f7c160 sp 0x7ffe92f7c158
READ of size 8 at 0x502000000010 thread T0
    #0 0x617b2245a952 in call_handler vuln_uaf.c:44:50
    #1 0x617b2245a9d0 in main vuln_uaf.c:53:5

0x502000000010 is located 0 bytes inside of 16-byte region [0x502000000010,0x502000000020)
freed by thread T0 here:
    #1 0x617b2245a86a in unregister_handler vuln_uaf.c:29:9
    #2 0x617b2245a9c6 in main vuln_uaf.c:51:5

previously allocated by thread T0 here:
    #1 0x617b2245a7a5 in register_handler vuln_uaf.c:21:15
    #2 0x617b2245a9c1 in main vuln_uaf.c:50:5

SUMMARY: AddressSanitizer: heap-use-after-free vuln_uaf.c:44:50 in call_handler
Shadow bytes around the buggy address:
  0x501ffffffd80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501ffffffe00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501ffffffe80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501fffffff00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501fffffff80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
=>0x502000000000: fa fa[fd]fd fa fa fd fa fa fa 00 00 fa fa 00 00
```

**İstismar Edilebilirlik Değerlendirmesi**:

```bash
# Classify crash with CASR again (now for a UAF instead of overflow)
casr-san --stdout -- ./vuln_uaf_asan 2>&1 | tee uaf.casrep

# The report will highlight:
#   - Bug class: heap-use-after-free
#   - Severity: "NOT_EXPLOITABLE"
#   - Reason: ASan instruments the READ of the function pointer *before* the call.
#     Since it's a read from freed memory, CASR defaults to "Not Exploitable".
#
#     This is a critical lesson: Automated tools are heuristics.
#     A human analyst sees "Read of function pointer from freed memory" -> Critical.

# To prove exploitability, we would need to:
# 1. Bypass ASan quarantine (so memory is reallocated/valid)
# 2. Overwrite with a bad pointer
# 3. Trigger the crash on the JUMP (SEGV), not the UAF read.
#
# For now, trust your manual analysis: Controlling a function pointer is exploitable.

# For deeper debugging, verify the exploit manually in GDB:
# NOTE: You must disable ASan quarantine to allow the freed chunk to be reused!
# Otherwise, malloc() will return a new address, and handler->process will still be old/garbage.
export ASAN_OPTIONS=detect_leaks=0:quarantine_size_mb=0

gdb ./vuln_uaf_asan
(gdb) break vuln_uaf.c:44   # Break at call_handler (before crash)
(gdb) run
(gdb) p handler
# $1 = (Handler *) 0x...

(gdb) p *handler
# With quarantine=0, you should see:
# name = "pwned"
# process = <evil_handler>

(gdb) p handler->process
# Should point to evil_handler

(gdb) continue
# Execution should flow to evil_handler() (or crash if ASan still catches the shadow marker)

```

**İstismar Edilebilirlik Sınıflandırması**: **EXPLOITABLE** (manuel analizle doğrulandı)

> [!NOT]: CASR gibi otomatik araçlar bunu `NOT_EXPLOITABLE` etiketleyebilir; çünkü ASan, çağrıdan önceki fonksiyon işaretçi _okuma_ını enstrümente eder. Yukarıda gösterilen manuel doğrulama, kontrol akışı ele geçirmenin mümkün olduğunu kanıtlar.

**İstismar Stratejisi**:

1. **Heap grooming**: Nesneleri konumlandırmak için tahsil/serbest bırakma
2. **Serbest belleği geri kazanma**: Aynı boyutta nesne tahsisi (lab'da ASan karantinasını atlatmayı gerektirir)
3. **Serbest belleğin içeriğini kontrol etme**: Saldırgan verisiyle doldurun
4. **UAF'yi tetikleme**: `call_handler()` çağırın
5. **Fonksiyon işaretçisi ele geçirme**: `handler->process` saldırgan kontrolü adresi gösterir
6. **Sonuç**: Rastgele kod yürütme

**Gerçek Dünya Örneği**: 1. haftadaki CVE-2024-2883'e (Chrome ANGLE UAF) benzer.

### Vaka Çalışması 3: Heap Bozulmasına Giden Tamsayı Taşması

```bash
mkdir -p ~/crash_analysis/case3_integer_overflow && cd ~/crash_analysis/case3_integer_overflow

cat > vuln_intoverflow.c << 'EOF'
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

void process_image(uint32_t width, uint32_t height, uint8_t *data) {
    size_t pixel_count = width * height;
    size_t buffer_size = pixel_count * 4;

    printf("Allocating %zu bytes for %ux%u image\n", buffer_size, width, height);

    uint8_t *buffer = malloc(buffer_size);

    for (size_t i = 0; i < (size_t)width * height; i++) {
        // WRITES out of bounds immediately
        // Use modulo to avoid reading out of bounds of 'data'
        buffer[i * 4] = data[i % 1024];
    }

    free(buffer);
}

int main(int argc, char **argv) {
    // Attacker-controlled dimensions
    uint32_t width = 0x10000;   // 65536
    uint32_t height = 0x10000;  // 65536

    uint8_t fake_data[1024];
    memset(fake_data, 'A', sizeof(fake_data));

    process_image(width, height, fake_data);

    return 0;
}
EOF

# Compile with ASAN and UBSAN
clang-19 -g -O0 -fsanitize=address,unsigned-integer-overflow -o vuln_int_asan vuln_intoverflow.c

# Run
./vuln_int_asan 2>&1 | tee intoverflow_crash.log
```

**Analiz**:

```
vuln_intoverflow.c:7:32: runtime error: unsigned integer overflow: 65536 * 65536 cannot be represented in type 'uint32_t' (aka 'unsigned int')
SUMMARY: UndefinedBehaviorSanitizer: undefined-behavior vuln_intoverflow.c:7:32
=================================================================
==39011==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x502000000014 at pc 0x5fa5104bd933 bp 0x7ffd7d3885a0 sp 0x7ffd7d388598
WRITE of size 1 at 0x502000000014 thread T0
    #0 0x5fa5104bd932 in process_image vuln_intoverflow.c:17:23
    #1 0x5fa5104bdad0 in main vuln_intoverflow.c:31:5

0x502000000014 is located 3 bytes after 1-byte region [0x502000000010,0x502000000011)
allocated by thread T0 here:
    #1 0x5fa5104bd7fc in process_image vuln_intoverflow.c:12:23

SUMMARY: AddressSanitizer: heap-buffer-overflow vuln_intoverflow.c:17:23 in process_image
Shadow bytes around the buggy address:
  0x501ffffffd80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501ffffffe00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501ffffffe80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501fffffff00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0x501fffffff80: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
=>0x502000000000: fa fa[01]fa fa fa fa fa fa fa fa fa fa fa fa fa

```

**Kök Neden**:

1. **Tamsayı Taşması**: `width * height`, 32-bit tamsayı aralığını taşır ve 0'a sarmalanır.
2. **Eksik tahsis**: `malloc(0)` minicik bir yığın tahsis eder.
3. **Mantık Uyuşmazlığı**: Döngü doğru 64-bit sınırları kullanır (veya iç içe döngüler), 4 milyar kere yinelenir.
4. **Heap Bozulması**: Döngü, tahsis edilen yığının çok ötesine yazar.

**İstismar Edilebilirlik Değerlendirmesi**:

```bash
# Classify crash with CASR
# Note: UBSAN might print an error first, but ASAN catches the memory corruption
casr-san --stdout -- ./vuln_int_asan 2>&1 | tee intoverflow.casrep

# The report will highlight:
#    "Type": "EXPLOITABLE",
#    "ShortDescription": "heap-buffer-overflow(write)",
#    "Description": "Heap buffer overflow",

# Verify manually in GDB:
gdb ./vuln_int_asan
(gdb) break vuln_intoverflow.c:17   # Break inside the loop
(gdb) run
(gdb) p buffer_size
# $1 = 0
(gdb) p buffer
# $2 = (uint8_t *) 0x... (Valid small chunk)
(gdb) x/4gx buffer
# Check adjacent memory (likely metadata or other chunks)
(gdb) step
# Watch the write to buffer[0] corrupting the heap
(gdb) continue
```

**İstismar Edilebilirlik Sınıflandırması**: **EXPLOITABLE**

**İstismar Stratejisi**:

1. **Heap Grooming**: Savunmasız 0-baytlık tahsisin hemen ardından hassas bir nesne tahsis edin (örn. fonksiyon işaretçili bir struct).
2. **Taşmayı tetikleme**: Tamsayı taşması yaratacak `0x10000 * 0x10000` boyutlarıyla girdi gönderin → `malloc(0)`.
3. **Üzerine yazma**: Döngü, saldırgan verisini (`fake_data`) komşu hassas nesneye yazar.
4. **Ele geçirme**: Bozulan nesnenin kullanımını tetikleyin (örn. fonksiyon işaretçisini çağırın).

### Kanıt-Of-Konsept (PoC) Exploit Oluşturma

#### Heap Taşma Örneği

```bash
cd ~/crash_analysis/case1_heap_overflow
cat > buf_ov.py << 'EOF'
#!/usr/bin/env python3
# POC for heap buffer overflow in vuln_parser

import struct

def craft_overflow_input():
    """Create input that causes a massive overflow"""
    # Target allocates 256 bytes. We claim size is 512.
    table_size = 512

    # Structure: [Size (4 bytes)] [Data (512 bytes)]
    payload = struct.pack('<I', table_size)
    payload += b'A' * table_size

    return payload

with open('poc_exploit.bin', 'wb') as f:
    f.write(craft_overflow_input())

print("[+] Created poc_exploit.bin")
print("[+] Run the ASan build for diagnostics or the no-sanitizer build for raw exploitation.")
EOF
python3 buf_ov.py
# Diagnostic run (shows detailed ASan report)
./vuln_parser_asan poc_exploit.bin

# Realistic exploit run (no sanitizers, glibc notices corrupted heap metadata)
clang-19 -g -O0 -o vuln_parser_nosan vuln_parser.c
MALLOC_CHECK_=0 ./vuln_parser_nosan poc_exploit.bin
```

#### Use-After-Free Örneği

```bash
cd ~/crash_analysis/case2_uaf

# Build a runtime version without sanitizers (ensures freed chunks are reused immediately)
clang-19 -g -O0 -o vuln_uaf_nosan vuln_uaf.c

# Optional: keep the ASan build for triage but disable quarantine to watch exploitation
# ASAN_OPTIONS=quarantine_size_mb=0 ./vuln_uaf_asan

# Execute the no-sanitizer build to watch the hijacked handler fire
./vuln_uaf_nosan
```

Beklenen konsol çıktısı:

```
Evil handler executed! Code execution via UAF.
```

Düzgün bir çökme zorlamak (instruction-pointer kontrolünü göstermek için), `attacker_groom_heap()` içindeki spray'i şu şekilde değiştirin:

```c
fake->process = (void (*)(void))0x4141414141414141ULL;
```

`./vuln_uaf_nosan` çalıştırmak artık `0x4141414141414141` adresinde segfault ile biter; AddressSanitizer araya girmeden kontrol-akışı ele geçirmeyi gösterir.

### Önemli Çıkarımlar

1. **Sanitized vs sanitize'siz derlemeler**: **Triyaj ve kök neden** için ASan/UBSan/KASAN derlemeleri kullanın; sonra gerçekçi heap davranışı ve istismarı incelemek için **sanitize'siz derlemelere** geçin (`ASAN_OPTIONS` veya `MALLOC_CHECK_` gibi ayarlarla).
2. **Otomatik derecelendirmeler sezgiseldir**: CASR'ın `Type`/`Severity` alanları yalnızca bir **başlangıç noktasıdır**; Vaka Çalışması 2, fonksiyon işaretçi ele geçirmesi bariz mümkünken UAF'yi `NOT_EXPLOITABLE` derecelendirdi.
3. **Çökme konumu vs kök neden**: Araçlar çoğu zaman **ilk geçersiz erişimde** durur (örn. serbest bellekten okuma); gerçek istismar primitive'i (örn. kontrol-akışı ele geçirme) bir talimat sonra olabilir.
4. **İstismar edilebilirlik kontrole bağlıdır**: Üç vaka çalışmasında da, saldırgan tahsis ve bellek yazmalarını yöneten **boyutları (uzunluk, boyutlar) ve veriyi** kontrol ettiğinde istismar gerçekçi hale gelir.
5. **Sistematik PoC geliştirme**: Yol hep şudur: _fuzz → çökme → triyaj (ASan + CASR) → kök neden → minimal reproducer → istismar PoC (heap metadata veya fonksiyon işaretçi üzerine yazma)_.

### Tartışma Soruları

1. Kendi iş akışınızda AddressSanitizer'ı ne zaman açık tutmayı tercih edersiniz, ne zaman istismar edilebilirliğini değerlendirirken sanitize'siz bir derlemeye geçersiniz?
2. CASR'ın UAF vakası için `NOT_EXPLOITABLE` derecelendirmesi az deneyimli bir analisti nasıl yanıltabilir ve bu hatayı hangi manuel kontroller (GDB'de) önler?
3. Tamsayı taşması vakasında hem eksik tahsisi hem de ensuing heap üzerine yazmayı doğrulamak için GDB'de hangi değişkenleri ve adresleri incelersiniz?
4. Net çökme yeri (örn. ilk geçersiz okuma vs bozulan fonksiyon işaretçisiyle sonraki zıplama) istismar edilebilirlik değerlendirmenizi nasıl değiştirir ve hangi araçlar bunu fark eder?
5. Modern azaltımlar (ASLR, DEP, sertleştirilmiş tahsisçiler, CFI), Vaka Çalışmaları 1-3'te kullandığınız istismar stratejileriyle nasıl etkileşir ve gerçek bir hedefte hangi ek adımlar gerekir?

### İleri Okuma

#### Blog Yazıları ve Vaka Çalışmaları

- [Leveling Up Fuzzing: Finding more vulnerabilities with AI ](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html)
- [AFL Başarı Hikâyeleri](https://lcamtuf.blogspot.com/2014/11/afl-fuzz-nobody-expects-cdata-sections.html)
- [Geribildirim Tabanlı Fuzzing ile Bulunan 5 CVE](https://www.code-intelligence.com/blog/5-cves-found-with-feedback-based-fuzzing)
- [Syzkaller: Linux Çekirdeğinde Hata Bulmak](https://lwn.net/Articles/677764/)
- [OpenSSL Fuzzing Rehberi](https://www.openssl.org/docs/man3.3/man7/ossl-guide-fuzzing.html)
- [Slice: SAST + LLM Interprocedural Context Extractor](https://noperator.dev/posts/slice/) - Derleme gerektirmeden CodeQL + Tree-Sitter + GPT‑5 kullanarak Linux çekirdeğindeki ~1700 statik UAF adayını tek bir gerçek hataya (CVE-2025-37778) indirir; fuzz tabanlı çökme triyajına iyi bir tamamlayıcı.

#### Pratik Hedefler

- [Fuzzing-Module](https://github.com/alex-maleno/Fuzzing-Module) - Öğrenme alıştırmaları
- [Damn Vulnerable C Program](https://github.com/hardik05/Damn_Vulnerable_C_Program) - Pratik için savunmasız kod

## Gün 7: Fuzzing Harness Geliştirme ve Gerçek Dünya Kampanyaları

- **Hedef**: Etkili fuzzing harness'ları yazmayı öğrenmek ve gerçek dünya fuzz kampanyalarını anlamak.
- **Etkinlikler**:
  - _Okuma_:
    - [libFuzzer Tutorial](https://github.com/google/fuzzing/blob/master/tutorial/libFuzzerTutorial.md)
    - [OSS-Fuzz Entegrasyon Rehberi](https://google.github.io/oss-fuzz/getting-started/new-project-guide/)
  - _Çevrimiçi Kaynaklar_:
    - [Fuzzing Harness Örnekleri](https://github.com/google/fuzzing/tree/master/tutorial)
    - [ClusterFuzz](https://google.github.io/clusterfuzz/) - Sürekli fuzzing altyapısı
  - _Kavramlar_:
    - Harness tasarım ilkeleri
    - In-process vs out-of-process fuzzing
    - Persistent mod optimizasyonu
    - Seed corpus küralasyonu
    - Sürekli fuzzing entegrasyonu

### Fuzzing Harness Nedir?

Fuzzing harness şu işleri yapan koddur:

1. Fuzzer'ın ürettiği girdiyi alır
2. Bu girdiyi hedef API için hazırlar
3. Hedef işlevselliği çağırır
4. Hataları/temizliği yönetir

**Örnek - Kötü Harness vs İyi Harness**:

```cpp
// BAD HARNESS: Slow, inefficient
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");  // File I/O every iteration!
    // ... read file ...
    // ... call target API ...
    fclose(f);
    return 0;
}

// GOOD HARNESS: Fast, in-process
extern "C" int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    // Direct memory buffer, no I/O
    // Called thousands of times per second in same process
    target_api(data, size);
    return 0;
}
```

### Vaka Çalışması: JSON Parser için Harness Yazmak

**Hedef**: json-c kütüphanesi (gerçek dünya JSON parser'ı)

```bash
mkdir -p ~/harness_dev && cd ~/harness_dev && mkdir json_harness && cd json_harness

# Clone json-c
git clone --depth 1 https://github.com/json-c/json-c.git

cd ~/harness_dev/json_harness/json-c
export CC=clang-19
export CXX=clang++-19
export CFLAGS="-fno-sanitize-coverage=trace-cmp -fsanitize=fuzzer-no-link,address -g -O1"
export CXXFLAGS="-fno-sanitize-coverage=trace-cmp -fsanitize=fuzzer-no-link,address -g -O1"
cmake -DBUILD_SHARED_LIBS=OFF ./
make -j$(nproc)

cd ~/harness_dev/json_harness

# Create fuzzing harness
cat > fuzz_parse.c << 'EOF'
#include <json-c/json.h>
#include <stdint.h>
#include <stddef.h>

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    const char *data1 = (const char *)data;
    json_tokener *tok = json_tokener_new();
    json_object *obj = json_tokener_parse_ex(tok, data1, size);

    if (obj) {
        // Exercise different API functions to increase coverage
        json_object_to_json_string_ext(obj, JSON_C_TO_STRING_PRETTY | JSON_C_TO_STRING_SPACED);

        if (json_object_is_type(obj, json_type_object)) {
            json_object_object_foreach(obj, key, val) {
                (void)json_object_get_type(val);
                (void)json_object_get_string(val);
            }
        }

        if (json_object_is_type(obj, json_type_array)) {
            size_t len = json_object_array_length(obj);
            for (size_t i = 0; i < len; i++) {
                json_object_array_get_idx(obj, i);
            }
        }

        json_object_put(obj);
    }

    json_tokener_free(tok);
    return 0;
}
EOF

# Compile with libFuzzer
clang-19 -g -fsanitize=address,fuzzer \
    -fno-sanitize-coverage=trace-cmp \
    -I. -Ijson-c \
    fuzz_parse.c \
    json-c/libjson-c.a \
    -o fuzz_json

# Create seed corpus
mkdir -p corpus
cat > corpus/valid1.json << 'EOF'
{"name": "test", "value": 42}
EOF

cat > corpus/valid2.json << 'EOF'
[1, 2, 3, {"nested": "object"}]
EOF

cat > corpus/valid3.json << 'EOF'
{
    "string": "value",
    "number": 123,
    "boolean": true,
    "null": null,
    "array": [1, 2, 3],
    "object": {"key": "value"}
}
EOF

# Run libFuzzer, it might take a while to actually crash
./fuzz_json corpus/ -max_total_time=300 -print_final_stats=1 -max_len=10000
```

#### Uygulanan Harness Tasarım İlkeleri

1. **In-process yürütme**: `LLVMFuzzerTestOneInput` - fork/exec yükü yok
2. **Doğrudan API hedefleme**: `json_tokener_parse_ex`'i doğrudan çağırır
3. **Kapsam maksimizasyonu**: Birden çok kod yolunu çalıştırır (nesneler, diziler, serileştirme)
4. **Düzgün temizlik**: OOM'u önlemek için tahsis edilen belleği boşaltır
5. **Sanitizer dostu**: Hata tespiti için ASAN/UBSAN ile çalışır

### Vaka Çalışması: Arşiv Çıkarıcıları Fuzz Etmek

CVE-2023-38831 kapalı kaynak WinRAR'dayken; benzer mimarili açık kaynak alternatiflerini fuzz edelim.

```bash
cd ~/harness_dev && mkdir archive_campaign && cd archive_campaign

# Target: libarchive (used by many archive tools)
git clone --depth 1 --branch v3.5.1 https://github.com/libarchive/libarchive.git
cd ~/harness_dev/archive_campaign/libarchive

export CC=clang-19
export CXX=clang++-19
export CFLAGS="-fno-sanitize-coverage=trace-cmp -fsanitize=fuzzer-no-link,undefined,address -g -O1"
export CXXFLAGS="-fno-sanitize-coverage=trace-cmp -fsanitize=fuzzer-no-link,undefined,address -g -O1"

cmake -DENABLE_TEST=OFF .
make -j$(nproc)

cd ~/harness_dev/archive_campaign/

cat > fuzz_archive_read.c << 'EOF'
#include "archive.h"
#include "archive_entry.h"
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    struct archive *a;
    struct archive_entry *entry;
    int r;

    a = archive_read_new();
    if (!a) return 0;

    archive_read_support_filter_all(a);
    archive_read_support_format_all(a);

    r = archive_read_open_memory(a, data, size);
    if (r != ARCHIVE_OK) {
        archive_read_free(a);
        return 0;
    }

    while (archive_read_next_header(a, &entry) == ARCHIVE_OK) {
        const char *name = archive_entry_pathname(entry);
        int64_t size = archive_entry_size(entry);
        mode_t mode = archive_entry_mode(entry);
        time_t mtime = archive_entry_mtime(entry);

        const char *linkname = archive_entry_symlink(entry);
        const char *hardlink = archive_entry_hardlink(entry);

        const void *buff;
        size_t read_size;
        int64_t offset;
        while (archive_read_data_block(a, &buff, &read_size, &offset) == ARCHIVE_OK) {
            // Just consume data, no processing needed
        }
    }

    archive_read_free(a);
    return 0;
}
EOF

# Compile harness
clang-19 -g -O1 -fsanitize=address,undefined,fuzzer \
    -fno-sanitize-coverage=trace-cmp \
    -I./libarchive/libarchive \
    fuzz_archive_read.c -o fuzz_archive \
    libarchive/libarchive/libarchive.a \
    -lz -llzma -lzstd -lxml2 -lcrypto -ldl -lpthread

# Build diverse seed corpus
mkdir -p corpus_archive

# Valid archives of different formats
# ZIP
echo "Test file" > /tmp/test.txt
zip corpus_archive/sample.zip /tmp/test.txt

# TAR.GZ
tar czf corpus_archive/sample.tar.gz /tmp/test.txt

# 7z (if available)
7z a corpus_archive/sample.7z /tmp/test.txt 2>/dev/null || true

# RAR (if available)
rar a corpus_archive/sample.rar /tmp/test.txt 2>/dev/null || true

# Archive with symlink (common bug location)
ln -sf /etc/passwd /tmp/symlink_test
tar czf corpus_archive/with_symlink.tar.gz /tmp/symlink_test 2>/dev/null || true

# Run fuzzing campaign
./fuzz_archive corpus_archive/ \
    -max_total_time=3600 \
    -timeout=30 \
    -rss_limit_mb=2048 \
    -print_final_stats=1
```

**Bu Kampanyanın Hedefleri**:

1. **Format parse hataları**: TAR, ZIP, RAR, 7z vs.
2. **Sıkıştırma algoritmaları**: gzip, bzip2, lzma, zstd
3. **Path traversal**: Symlink/hardlink işleme (CVE-2023-38831 gibi)
4. **Metadata parse**: Zaman damgaları, izinler, genişletilmiş öznitelikler
5. **Bellek bozulması**: Sıkıştırma rutinlerindeki tampon taşmaları

**Beklenen Bulgular** (gerçek OSS-Fuzz sonuçlarına dayanarak):

- Boyut hesaplamalarında tamsayı taşmaları
- Symlink'lerle path traversal
- Sıkıştırma codec'lerinde tampon taşmaları
- Hata işleme yollarında use-after-free

### Önemli Çıkarımlar

1. **Harness tasarımı kritiktir**: Verimli harness'lar (in-process, persistent), saf `fork()/exec()` sarmalayıcılarını belirgin şekilde geçer.
2. **G/Ç değil mantığı hedefleyin**: İyi harness'lar çekirdek API mantığını doğrudan çalıştırmak için CLI parse'ını atlar (örn. `json_tokener_parse_ex`).
3. **Seed corpus kalitesi**: Geçerli girdilerden oluşan çeşitli, küçültülmüş bir corpus kod kapsamı keşfini hızlandırır.
4. **Sanitizer'lar tespiti mümkün kılar**: Bellek hataları (ASAN) ve tanımsız davranış (UBSAN) yalnızca harness onlarla derlenirse bulunur.
5. **Sürekli entegrasyon**: OSS-Fuzz gibi araçlar "bul → düzelt → doğrula" döngüsünü otomatikleştirir, gelişen kodda regresyonları önler.

### Tartışma Soruları

1. In-process bir harness (`LLVMFuzzerTestOneInput` gibi), dosya tabanlı CLI sarmalayıcıdan neden kat kat kat hızlıdır?
2. Düzgün bir seed corpus tanımlamak (örn. geçerli JSON/ZIP dosyaları) fuzzer'ın hedef mantığına daha derine nüfuz etmesine nasıl yardımcı olur?
3. Harness'da "fazla mock'lama" (örn. çok fazla başlatmayı atlamak) riskleri ile "az mock'lama" (aşırı G/Ç yapmak) riskleri nelerdir?
4. Yanlış pozitifleri önlemek için (bellek sızıntıları veya global durum kirliliğinden) persistent modlu bir harness'da durum temizliğini nasıl yönetirsiniz?
5. Bir uygulamanın farklı katmanlarını (örn. sıkıştırma katmanı vs arşiv parse katmanı) ayrı ayrı fuzz etmek neden önemlidir?

## Hafta 2 Bitirme Projesi: Fuzz Kampanyası

- **Hedef**: Haftanın tekniklerini, gerçek dünya açık kaynak bir hedefte veya karmaşık bir challenge ikilisinde güvenlik açığı keşfetmek ve analiz etmek için uygulayın.
- **Etkinlikler**:
  - **Hedef Seçin**:
    - Karmaşık veri parse eden bir C/C++ kütüphanesi seçin (örn. JSON, XML, Görüntüler, Arşivler, Ağ Paketleri).
    - Öneriler: `json-c`, `libarchive`, `libpng`, `tinyxml2`, `mbedtls`; ya da bir projenin bilinen savunmasız sürümü (örn. `libwebp` 1.0.0).
  - **Harness Geliştirme**:
    - Bir `LLVMFuzzerTestOneInput` harness'ı veya AFL++ persistent mod harness'ı yazın.
    - Harness'ın ASAN ve UBSAN ile derlendiğinden emin olun.
  - **Kampanya Yürütme**:
    - Geçerli bir seed corpus toplayın (internetten veya örnek üreterek).
    - Corpus'u `afl-cmin` veya `afl-tmin` ile (veya libFuzzer'ın merge moduyla) küçültün.
    - Fuzzer'ı en az 4 saat çalıştırın (veya çökme bulunana kadar).
  - **Triyaj ve Analiz**:
    - Çökmeleri tekilleştirin.
    - Kök nedeni belirlemek için GDB ve ASAN raporlarını kullanın (örn. Heap Taşması, UAF).
    - İstismar edilebilirliği belirleyin (Instruction pointer kontrolü mü? Rastgele yazma mı?).
  - **Rapor**:
    - Hedefi, harness kodunu, kampanya komutlarını ve çökme analizini belgeleyin.

### Teslim Edilecekler

- Şunları içeren bir `fuzzing_report.md`:
  - **Hedef Detayları**: Proje adı, sürüm ve hedeflenen fonksiyon.
  - **Harness Kodu**: Yazdığınız C/C++ harness.
  - **Kampanya İstatistikleri**: Kullanılan fuzzer, süre, yürütme/sn ve ulaşılan kapsam.
  - **Çökme Analizi**: ASAN çıktısı, GDB incelemesi ve kök neden açıklaması.
  - **PoC**: Çökmeyi tetikleyen minimal bir girdi dosyası.

### Hafta 3'e Bakış

Gelecek hafta patch diffing öğreneceksiniz — güvenlik güncellemelerini analiz ederek neyin düzeltildiğini anlamak ve varyant güvenlik açıklarını keşfetmek. Fuzzing bulgularının yamalara nasıl dönüştüğünü ve bu yamaların analizinin ek hataları nasıl ortaya çıkarabildiğini göreceksiniz.

<!-- AnotherOne tarafından yazıldı — @Pwn3rzs Telegram kanalı -->

