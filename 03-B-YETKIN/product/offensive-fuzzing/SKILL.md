---
name: offensive-fuzzing
description: "Pratik saldırgan (offensive) fuzzing metodolojisi: hedef tespiti, fuzzer seçimi (AFL++, libFuzzer, Honggfuzz, Boofuzz, syzkaller), harness yazımı, corpus derleme, mutasyon stratejileri, kapsam ölçümü ve çökme triyajı. Herhangi bir hedefe karşı fuzz kampanyası kurarken veya çalıştırırken kullanın: dosya parser'ları, ağ protokolleri, çekirdek sürücüleri, EDR motorları, gömülü firmware veya dil çalışma ortamları (runtime)."
---

# Saldırgan Fuzzing (Offensive Fuzzing)

## Fuzzer Tipleri

| Tip | Kapsam | Hız | Araçlar |
|------|----------|-------|-------|
| BlackBox | Kötü | Hızlı | Peach, Boofuzz |
| GreyBox | İyi | Hızlı | AFL++, Honggfuzz, libFuzzer, WinAFL |
| Snapshot | İyi | En hızlı | Nyx, wtf, Snapchange |
| WhiteBox | En iyi | Yavaş | KLEE, QSYM, SymSan |
| Ensemble | En iyi | Hızlı | AFL++ + Honggfuzz + libFuzzer |

**GreyBox alt türleri:** Directed (AFLGo, UAFuzz), Grammar (AFLSmart, Tlspuffin), Concolic (QSYM, Driller), Kernel (syzkaller, kAFL, wtf).

## Çekirdek İş Akışı

```
Hedefi araştır → Analizleri seç → Harness kur → Seed corpus → Enstrümante et → Fuzz et → Çökmeleri triyajla → Raporla
```

### 1. Hedefi Araştır

- Tüm giriş yüzeylerini haritala (dosyalar, ağ, IPC, syscall'lar, IOCTL)
- Yüksek değerli alanları belirle: daha önce yamalanmış kod, karmaşık parser'lar, yeni eklenen kod, giriş alma noktaları
- Çekirdek modülleri için: `copy_from_user` ötesine bak — DMA-BUF operasyonları, page fault handler'ları, VM operasyon struct'ları, tahsis (allocation) geri çağrıları

### 2. Enstrümantasyon ve Derleme

```bash
# AFL++ (GreyBox için tercih edilen)
CC=afl-clang-fast CXX=afl-clang-fast++ cmake -DCMAKE_BUILD_TYPE=Release .. && make -j

# libFuzzer + ASan/UBSan (C/C++)
cmake -DCMAKE_CXX_FLAGS="-fsanitize=fuzzer,address,undefined -O1 -g" ..

# Zor karşılaştırmalar için CmpLog derlemesi
AFL_LLVM_CMPLOG=1 CC=afl-clang-fast CXX=afl-clang-fast++ make clean all
```

**Windows (MSVC):** `Project Properties → C/C++ → Address Sanitizer: Yes (/fsanitize=address)`

### 3. Harness Yaz

**libFuzzer (C++):**
```cpp
#include <cstdint>
#include <cstddef>
extern "C" int LLVMFuzzerTestOneInput(const uint8_t* data, size_t size) {
    parse_or_process(data, size);
    return 0;
}
```

**Honggfuzz HF_ITER (persistent mod — büyük hedefler için tercih edilir):**
```cpp
#include "honggfuzz.h"
int main(int argc, char** argv) {
    initialize_target(); // runs once
    for (;;) {
        size_t len; uint8_t *buf;
        HF_ITER(&buf, &len);
        FILE* s = fmemopen(buf, len, "r");
        target_function(s);
        fclose(s);
        reset_target_state();
    }
}
```

**AFL++ persistent mod (`__AFL_LOOP`):**
```cpp
while (__AFL_LOOP(10000)) {
    // re-read input and process
}
```

**macOS IPC (Mach message fuzzing):**
```c
void *lib_handle = dlopen("libexample.dylib", RTLD_LAZY);
pFunction = dlsym(lib_handle, "DesiredFunction");
```

### 4. Seed Corpus Oluştur

- Hedefin test paketinden, hata raporlarından ve gerçek dünya örneklerinden derle
- Dosya formatları için web gezinmesi yap (Common Crawl); MIME türüne göre filtrele
- Küçült: `afl-cmin -i raw_corpus -o seeds -- ./target @@`
- Girdileri kırp: `afl-tmin -i crash -o crash.min -- ./target @@`

### 5. Fuzzing'i Başlat

**AFL++ paralel (birincil + cmplog'lu ikincil):**
```bash
afl-fuzz -M f1 -i seeds -o findings -x dict.txt -- ./target @@
afl-fuzz -S s1 -i seeds -o findings -c 0 -- ./target @@
```

**libFuzzer:**
```bash
./target_libfuzzer corpus/ -max_total_time=3600 -workers=4
```

**Yalnızca-ikili (QEMU):**
```bash
afl-fuzz -Q -i seeds -o findings -- target.exe @@
```

**Snapshot (AFL++ Nyx):**
```bash
NYX_MODE=1 AFL_MAP_SIZE=1048576 afl-fuzz -i seeds -o findings -- ./target_nyx @@
```

**Ensemble (corpus paylaşan AFL++ + Honggfuzz):**
```bash
# Terminal 1
afl-fuzz -M fuzzer1 -i seeds -o sync_dir -- ./target @@
# Terminal 2
../honggfuzz/honggfuzz -i sync_dir/fuzzer1/queue -W sync_dir/hfuzz \
  --linux_perf_ipt_block -t 10 -- ./target ___FILE___
```

### 6. İzleme ve Takılanı Çözme

İlerleme duraklarsa:
- CmpLog'u etkinleştir: AFL++ ikincil örneklerinde `-c 0`
- Sözlük ekle: `-x dict.txt` veya `AFL_TOKEN_FILE`
- Belirli BB'leri/fonksiyonları hedefleyen directed fuzzing'e geç (AFLGo)
- Zor dallarda concolic destek kullan (QSYM, Driller)
- exec/s'yi artırmak için hedefi snapshot'a al
- `AFL_MAP_SIZE=1048576`, MOpt zamanlayıcı için `-L 0`

### 7. Çökmeleri Triyajla

```bash
# 1. Minimize et
afl-tmin -i crash -o crash.min -- ./target @@
# 2. Sembolleştir
ASAN_OPTIONS=abort_on_error=1:symbolize=1 ./target crash.min 2>asan.log
# 3. Hash + kova
./cov-tool --bbids ./target crash.min > cov.hash
./bucket.py --key "$(cat cov.hash)" --log asan.log --out triage/
```

**Sanitizer ortam değişkenleri hızlı referansı:**
```
ASAN_OPTIONS=abort_on_error=1:symbolize=1:detect_stack_use_after_return=1
UBSAN_OPTIONS=print_stacktrace=1:halt_on_error=1
TSAN_OPTIONS=halt_on_error=1:history_size=7
MSAN_OPTIONS=poison_in_dtor=1:track_origins=2
```

## Oracle Seçimi

| Hata Sınıfı | Oracle |
|-----------|--------|
| Bellek güvenliği | ASan, HWASan (AArch64, daha düşük overhead) |
| Başlatılmamış okumalar | MSan |
| Eşzamanlılık | TSan |
| Tanımsız davranış | UBSan |
| Tip güvenliği | TypeSan |
| Heap sıkılaştırma | Scudo Hardened Allocator |
| Mantık hataları | Differential / idempotency oracle'ları |
| Çekirdek belleği | KASAN, KMSAN, KCSAN |
| Çekirdek UB | KUBSan (`CONFIG_UBSAN_TRAP=y`) |
| CFI | KCFI (`-fsanitize=kcfi`, Clang 18) |
| Yalnızca-ikili | QASAN (QEMU+ASan), DynamoRIO |

**Property (özellik) oracle desenleri:**
- Idempotency: `f(x) == f(f(x))`
- Differential: iki uygulamayı (impl) karşılaştır, çıktı uyuşmazlığında kovalara ayır
- Invariants: monotonik uzunluklar, checksum eşitliği, parse sonrası şema doğrulama

## Özel Hedefler

### Çekirdek (Linux) — syzkaller

```json
{
  "target": "linux/arm64",
  "http": ":56700",
  "workdir": "/path/to/workdir",
  "kernel_obj": "/path/to/kernel",
  "image": "/path/to/rootfs.ext3",
  "sshkey": "/path/to/id_rsa",
  "procs": 8,
  "enable_syscalls": ["openat$module_name", "ioctl$IOCTL_CMD", "mmap"],
  "type": "qemu",
  "vm": { "count": 4, "cpu": 2, "mem": 2048 }
}
```

- `enable_syscalls` listesini sınırla; belirli alt sistemlerde kapsamı derinleştir
- Özel modüller için sabitleri çekmek üzere `syz-extract` kullan
- `CONFIG_KASAN=y`, `CONFIG_KCFI=y`, `CONFIG_DEBUG_INFO_BTF=y` etkinleştir
- Kapsamı yönlendirmek için `kcov` filtreleri ve `syz_cover_filter` kullan
- Ağ fuzzing: `TUN/TAP` + pseudo-syscall'larla enjeksiyon (`syz_emit_ethernet`)
- Çökme çözümleme: `./scripts/decode_stacktrace.sh vmlinux ... < dmesg.log`

**syzkaller repro:**
```bash
syz-execprog -repeat=0 -procs=1 -cover=0 -debug target.repro
```

### EDR / Windows Tarama Motorları

**WTF snapshot harness iskeleti (mpengine.dll / mini-filter):**
```cpp
g_Backend->SetBreakpoint("nt!KeBugCheck2", [](Backend_t *Backend) {
    const uint64_t BCode = Backend->GetArg(0);
    Backend->Stop(Crash_t(fmt::format("crash-{:#x}", BCode)));
});
```

**FilterConnectionPort fuzzing:**
```cpp
HANDLE hPort;
FilterConnectCommunicationPort(L"\\PortName", 0, NULL, 0, NULL, &hPort);
FilterSendMessage(hPort, fuzzData, sizeof(fuzzData), NULL, 0, &bytesReturned);
```

**IOCTL fuzzing deseni:**
```cpp
HANDLE hDev = CreateFile(L"\\\\.\\DeviceName", GENERIC_READ|GENERIC_WRITE, ...);
DeviceIoControl(hDev, ioctlCode, inputBuf, inputLen, outBuf, outLen, &ret, NULL);
```

- Başlatma tamamlandıktan sonra, parse/dispatch döngüsünün hemen öncesinde snapshot al
- Kapsam görselleştirme için IDA Lighthouse kullan
- İzle: `DRIVER_VERIFIER_DETECTED_VIOLATION (0xc4)`, `IRQL_NOT_LESS_OR_EQUAL (0xa)`
- WinDbg: `.symfix; !analyze -v; k; !heap -p -a @rax`

**Linux'ta çapraz platform mpengine.dll (loadlibrary + HF_ITER + Intel PT):**
```cpp
// Bypass Lua VM to avoid stability issues
insert_function_redirect((void*)luaV_execute_address, my_lua_exec, HOOK_REPLACE_FUNCTION);
for (;;) {
    HF_ITER(&buf, &len);
    ScanDescriptor.UserPtr = fmemopen(buf, len, "r");
    __rsignal(&KernelHandle, RSIG_SCAN_STREAMBUFFER, &ScanParams, sizeof ScanParams);
}
```

### Rust

```bash
# Full Rust fuzzing pipeline
cargo test                                         # 1. property tests
cargo +nightly miri test                           # 2. UB via interpreter
cargo +nightly careful test                        # 3. runtime bounds checks
cargo fuzz run fuzz_target_1 -- -max_total_time=3600  # 4. libFuzzer crashes
RUSTFLAGS="--cfg loom" cargo test --release        # 5. concurrency (if needed)
cargo fuzz coverage fuzz_target_1                  # 6. coverage report
```

`unsafe` bloklarını şunlara odakla: `Vec::from_raw_parts`, işaretlenmemiş indeksleme, `transmute` boyut uyuşmazlıkları, işaretçi aritmetiği, FFI tamsayı kesmesi (truncation).

### Gömülü / Yalnızca-İkili

- **LibAFL**: Modüler Rust çerçevesi; Unicorn motoru, snapshot modülü, LBRFeedback (Intel'de sıfır enstrümantasyon), SAND'e ayrıklaştırılmış sanitizasyon
- **Retrowrite / QASAN**: Kaynak kod olmadan kapsam + ASan için ikili yeniden yazımı (binary rewriting)
- **Nautilus**: Yapılandırılmış formatlar için gramer tabanlı fuzzing

### Dil Ekosistemleri

- **Go 1.18+**: `go test -fuzz=Fuzz -run=^$ ./...`
- **Python**: [Atheris](https://github.com/google/atheris) (CPython native eklenti fuzzing)
- **Rust**: `cargo-fuzz` veya `honggfuzz-rs`
- **JS motorları**: Genişletilmiş enstrümantasyonlu Fuzzilli (PC takibi için `__builtin_return_address(0)`)
- **Wasm çalışma ortamları**: `wasmtime-fuzz`, V8/Wasmer/Wasmtime arası differential fuzzing için `wafl`
- **Akıllı sözleşmeler**: Echidna, Foundry-fuzz (Solidity); Move-Fuzz (Aptos/Sui)

## CI/CD Entegrasyonu

```yaml
- name: Build with afl-clang-fast
  run: CC=afl-clang-fast make -j
- name: Fuzz (smoke, 15 min)
  run: timeout 15m afl-fuzz -i seeds -o findings -- ./target @@ || true
- name: Upload crashes
  if: always()
  uses: actions/upload-artifact@v4
  with:
    path: findings/**/crashes/*
```

Kalıcı sürekli fuzzing için **ClusterFuzzLite** kullan; çalıştırmalar arasında corpus'ları önbelleğe al.

## Çökme Analizi Hızlı Referansı

**Linux:**
```bash
ulimit -c unlimited && sysctl -w kernel.core_pattern=core.%e.%p
gdb -q ./target core.* -ex 'bt' -ex 'info reg' -ex q
addr2line -e ./target 0xDEADBEEF
```

**Windows:**
```powershell
# Enable local dumps
New-Item 'HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps' -Force
# PageHeap
gflags /p /enable target.exe /full
```

**Çekirdek KASAN/KMSAN:**
```bash
dmesg -T | egrep -i 'kasan|kmsan' -A 60
./scripts/decode_stacktrace.sh vmlinux /lib/modules/$(uname -r)/build < dmesg.log
```

**Tekrarlanabilirlik (Reproducibility):** CPU governor'ı sabitle, ASLR'ı yalnızca güvenli yerlerde devre dışı bırak, RNG seed'lerini düzelt, girdi dizilerini persistent modda kaydet, her çökmeyle birlikte ikili dosya hash'lerini ve sanitizer seçeneklerini kaydet.

## Araç Endeksi

| Araç | Kullanım Alanı |
|------|----------|
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | Genel GreyBox, CmpLog, MOpt, Nyx |
| [Honggfuzz](https://github.com/google/honggfuzz) | Intel PT, çökme tespiti, HF_ITER |
| [libFuzzer](https://llvm.org/docs/LibFuzzer.html) | In-process, kaynak kodu mevcut |
| [syzkaller](https://github.com/google/syzkaller) | Linux/Windows çekirdek syscall fuzzing |
| [wtf](https://github.com/0vercl0k/wtf) | Snapshot fuzzing, Windows hedefleri |
| [Nyx](https://github.com/nyx-fuzz/Nyx) | AFL++ snapshot modu (Intel PT) |
| [Snapchange](https://github.com/awslabs/snapchange) | AWS snapshot fuzzing |
| [LibAFL](https://github.com/AFLplusplus/LibAFL) | Özel Rust fuzzing çerçevesi |
| [AFLGo](https://github.com/aflgo/aflgo) | Belirli BB/fonksiyona yöneltilmiş (directed) fuzzing |
| [kAFL](https://github.com/IntelLabs/kAFL) | Çekirdek + OS fuzzing |
| [Jackalope](https://github.com/googleprojectzero/Jackalope) | Kapsam yönetimli ikili fuzzing (Windows/macOS) |
| [cargo-fuzz](https://github.com/rust-fuzz/cargo-fuzz) | Rust libFuzzer entegrasyonu |
| [Atheris](https://github.com/google/atheris) | Python fuzzing |
| [Nautilus](https://github.com/nautilus-fuzz/nautilus) | Gramer tabanlı fuzzing |
| [AFLTriage](https://github.com/quic/AFLTriage) | Otomatik çökme triyajı |
| [afl-cov](https://github.com/mrash/afl-cov) | AFL++ kapsam analizi |
| [ClusterFuzz](https://github.com/google/clusterfuzz) | Dağıtık fuzzing altyapısı |
