---
name: offensive-reporting
description: "Sızma testi ve red team rapor yazım metodolojisi. Yönetici özeti yapılandırmasını kapsar (teknik olmayan okuyucular için risk-öncelikli anlatım), teknik bulgu formatı (başlık, önem derecesi, etkilenen kapsam, anlatım, yeniden üretim adımları, etki, düzeltme, kaynaklar), vektör gerekçeli CVSS v3.1 / v4.0 puanlama, OWASP risk puanlaması, kanıt hijyeni (kimlik bilgilerinin maskelenmesi, müşteri verisinin hash'lenmesi, her eylemin zaman damgası), ekran görüntüsü ve PoC artifact yönetimi, bulgu zinciri anlatıları, kapsam/sınırlamalar/varsayımlar dokümantasyonu, yeniden test kanıtı ve düzeltme takibi, teslimat formatları (PDF, DOCX, HTML, SIEM alımı için JSON), müşteri-teslimat ayrımı ve yaygın rapor hataları (aşırı CVSS, triager'ın elini zayıflatma, 'so what'in kaçırılması). Bir teslimat hazırlarken operasyonun sonunda, bir taslağı yönetici okunabilirliği için yeniden yapılandırırken veya bir danışmanlık pratiği için yeniden kullanılabilir rapor şablonu kurarken kullanılır."
---

# Sızma Testi Raporlaması — Profesyonel Metodoloji

Kötü bir raporda kaybolmuş harika bir bulgu, boşa harcanmış bir bulgudur. Rapor, müşterinin ödediği, denetçinin okuduğu, geliştiricinin düzeltmeden yararlandığı artefact'tir. Rapora, exploit ile aynı titizliği gösterin.

## Hızlı İş Akışı

1. Kanıtı exploit ederken yakalayın — sonradan yeniden kurmayın
2. Her bulguyu bağlam tazeyken hemen taslaklayın; bir bulgu = bir numaralı dosya
3. Yönetici özetini en son, tüm bulgular puanlandıktan sonra oluşturun
4. İki geçişli gözden geçirme: önce teknik doğruluk, sonra anlatım için CISO gibi okuyun
5. Yeniden test planı ve müşterinin takip sistemi için bir JSON/CSV indeksiyle devredin

---

## Rapor Yapısı (Standart)

```
1. Executive Summary             ← Last to write, first read
2. Engagement Overview
   2.1 Scope
   2.2 Methodology
   2.3 Limitations / Assumptions
   2.4 Timeline
   2.5 Team
3. Risk Summary                  ← Heatmap, finding count by severity
4. Technical Findings            ← One per finding, sorted by severity
5. Attack Narratives / Chains    ← Critical chains called out separately
6. Strategic Recommendations     ← Programmatic, not finding-by-finding
7. Appendices
   A. Tools Used
   B. Indicators of Compromise (for blue team)
   C. Raw Evidence Pointers
   D. Glossary
```
---

## Yönetici Özeti — 90 Saniyelik Okuma

Yönetici özeti Tali, GRC elemanı ve kurul üyesine yöneliktir. Yalnızca bunu okurlar.

**Yapı (en fazla bir sayfa):**

1. **Operasyon bağlamı** — neyin test edildiği, ne zaman, kim tarafından (1 cümle)
2. **Manşet bulgu** — bulduğunuz en kötü şey, iş diliyle (2–3 cümle)
3. **Risk hükmü** — genel duruş, düz bir dille (1 paragraf)
4. **Sayılar** — önem derecesine göre bulgu sayısı, küçük bir tabloda
5. **İlk 3 stratejik öneri** — programatik düzeltmeler, "CVE-X'i yamala" değil

**Yönetici özetinde kaçınılacak kelimeler:**
`payload`, `RCE`, `XSS`, `LDAP`, `SMB`, `kerberos`, `injection`. Hepisini çevirin. ("Bir saldırgan sunucu üzerinde keyfî komutlar çalıştırabilirdi" — deserialization gadget zinciri üzerinden RCE gibi yazmayın.)

**Dahil edilecek kelimeler:**
İş etkisi (`müşteri verisi`, `yasal düzenleyici maruziyeti`, `operasyonel kesinti`, `finansal kayıp`). Sıklıkla her bulguyu bir iş sonucuna bağlayın.

---

## Teknik Bulgu Şablonu

```markdown
## Finding ID — Short Descriptive Title

**Severity:** Critical (CVSS 9.8 — vector below)
**Affected Scope:** <hosts/URLs/components, with version where relevant>
**Status:** Open / Fixed in retest / Accepted Risk
**CWE:** CWE-89 (SQL Injection)
**OWASP:** A03:2021 — Injection

### Summary
One paragraph. What is the finding, why does it matter, what's the worst case.

### Background
What technology is involved and why this class of bug exists. Two paragraphs max.
Skip if obvious (e.g. don't explain XSS to an XSS shop).

### Description
Detailed walkthrough of the issue. The root cause, not just the symptom.

### Reproduction Steps
1. Numbered, copy-paste ready.
2. Include the exact request/response, redacted.
3. A reader with no engagement context should reproduce in <15 minutes.

### Evidence
- `screenshots/finding-007/01-payload.png`
- `requests/finding-007/initial-poc.http`
- `evidence-log.csv` line 142 (timestamp 2025-04-12 14:33:07Z)

### Impact
Concrete. Quantified where possible.
- "Read access to the entire customer table (~2.3M records)"
- "Authenticate as any user; verified for sample ID 1, 2, 999, 1000000"
- "Cross-tenant access — verified by reading data from acquired-tenant ABC"

### Remediation
Specific, actionable, ordered by precedence:
1. **Fix the bug** — exact code change or config flag
2. **Defense in depth** — secondary control (WAF rule, input validation)
3. **Detection** — log line / SIEM rule that would have caught the exploit

### References
- CWE / OWASP / CAPEC
- Vendor advisory if known CVE
- Blog posts only if directly relevant

### Notes for Retest
What you'd do to verify the fix. Specific request, specific expected response.
```
---

## Önem Derecesi Puanlama

### CVSS v3.1 İstikrarı

CVSS bir araçtır, hüküm değil. Puanlayın, sonra iş etkisiyle sağduyu kontrolü yapın.

```
CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H = 9.8 Critical
```
Her metrik için seçimi tek cümleyle gerekçelendirin:
- `AV:N` — internete açık (port 443)
- `AC:L` — özel önkoşul yok
- `PR:N` — kimlik doğrulama gerekmez
- `UI:N` — kullanıcı etkileşimi gerekmez
- `S:U` — güvenlik kapsamını aşmıyor
- `C:H` `I:H` `A:H` — veritabanı üzerinde tam okuma/yazma/erişilebilirlik etkisi

İki makul insan farklı puan veriyorsa, neyi neden seçtiğinizi belgeleyin.

### CVSS'in Yalan Söylediği Yerler

CVSS iş bağlamını yakalamaz. PII ile uğraşan doğrulanmış ajanların kullandığı müşteri destek sohbet panelindeki "Medium" CVSS'li bir XSS, metadatasız bir iç servis üzerindeki doğrulama gerektirmeyen "High" SSRF'den daha tehlikelidir. CVSS'i taban olarak kullanın, tavan değil.

Bu tür durumlar CVSS'i dürüstçe puanlayın ve ardından daha yüksek raporlama önemini savunan bir "İş Etkisi Ayarı" paragrafı ekleyin. CVSS ile yalan söylemeyin.

### CVSS v4.0 (gerekli yerlerde)

CVSS v4.0, gerçek dünyadaki riski daha iyi yakalayan ortam ve tehdit metrikleri ekler. Müşteri istediğinde kullanın (PCI DSS 4.0 bu yöne gidiyor) — aksi hâlde v3.1 ortak dil kalır.

### OWASP Risk Puanlaması (alternatif)

CVSS'in zorladığı saf web uygulaması operasyonlarında, OWASP risk puanlaması (birden çok faktör boyunca olasılık × etki) genellikle daha iyi iletişim kurar.

---

## Kanıt Disiplini

### Neyi Yakalamalı

Her bulgu için, her eylem için:

1. **Zaman damgası** (UTC, ISO 8601)
2. **Kaynak IP** (sizin, pivot dahil)
3. **Hedef** (host, URL, RPC arabirimi)
4. **Eylem** (gönderilen istek)
5. **Sonuç** (yanıt, elde ettiğiniz şey)
6. Çıkarılan herhangi bir verinin **hash'i** (gördüğünüzü kanıtlayebilmeniz için)

```csv
timestamp,operator,src_ip,target,action,result_hash,notes
2025-04-12T14:33:07Z,KA,10.10.10.5,app.client.com,SQLi probe ' OR 1=1--,sha256:abc...,initial detection
```
Bu denetim izidir. Olgun güvenlik ekibi olan müşteriler bunu isterler.

### Maskeleme Kuralları

Herhangi bir artefact güvenli ortamınızdan çıkmadan önce:

- **Kimlik bilgilerini** yer tutucularla değiştirin: `<REDACTED-PASSWORD>`, `<TOKEN-A1>`
- **Çıkarılan PII'yi hash'leyin** — ekran görüntülerinde asla gerçek adlar, e-postalar, kimlik numaraları içermez
- **Ekran görüntülerini kırpın**; tarayıcı sekmesi sızıntılarını kontrol edin (diğer sekmeler görünüyor)
- **EXIF'i temizleyin**; `exiftool -all= *.png` ile otomatik maskeleyin
- Müşteri altyapı yollarını ifşa eden ekran görüntülerinden **debug araç çubuklarını kaldırın**
- Ekran görüntülerindeki **URL'leri doğrulayın** — oturum token'ı içermez

### Depolama ve Zincir İnşası

- Operasyon süresince şifrelenmiş hacim (LUKS, FileVault, BitLocker)
- Operasyon başına anahtar, ana operatör anahtarı değil
- Operasyonun sonunda müşteri spec'iyle silin (genellikle teslimden 30–90 gün sonra)
- Yalnızca rapor ve bir kanıt hash manifestosu saklayın; istekle silinebilir

---

## Kapsam, Sınırlamalar ve Varsayımlar

Bu üç bölüm size ve müşteriye ikisini birden korur. Açık konuşun.

### Kapsam
- Kapsam içindeki IP'ler / alan adları / repolar / hesaplar, operasyon penceresinin başı/sonuyla
- Hariç: müşterinin kullandığı üçüncü taraf SaaS (sahibi değiller)
- Talep üzerine kapsam dışı: fiziksel, personele karşı sosyal mühendislik, DoS

### Sınırlamalar
- "Test yalnızca internetten yapıldı; iç ağ erişimi sağlanmadı"
- "Kaynak kodu incelemesi kapsam dışıydı"
- "Üretim veritabanı mutasyonları ROE gereği kaçınıldı"
- "Koordineli kapalı olmaksızın — test pencereleri 22:00–06:00 UTC idi"

### Varsayımlar
- "Staging ortamının üretimi yansıttığını varsaydık"
- "app.client.com önündeki WAF'ın üretimle aynı olduğunu varsaydık"
- "Admin yetkisi taşıyan service account'ların önceden var olduğunu varsaydık"

---

## Risk Özeti ve Isı Haritası

Gösterin, anlatmayın. Her yöneticinin 5 saniyede okuyabileceği görsel bir özet:

```
Severity   Count   Top Example
Critical     3     RCE via deserialization (Finding #2)
High         7     ADCS ESC1 → Domain Admin (Finding #11)
Medium      14     Stored XSS in customer support panel (Finding #4)
Low         22     TLS 1.0 still enabled on api.client.com (Finding #29)
Info        11     —
```
Basit bir çubuk grafik veya trafik ışığı ızgarası bunu bir bakışta özete çevirir. 2. sayfaya koyun (yönetici özetinden sonra).

---

## Saldırı Zincirleri / Anlatılar

Kritik bulgular nadiren izole anlam taşır. Zincir hikâyedir:

```
1. Phishing email → user runs HTA payload (Finding #1, Medium)
2. Local UAC bypass via Token Manipulation (Finding #5, Low)
3. Kerberoast service account (Finding #11, High)
4. Crack TGS offline → service account password (Finding #11)
5. ACL abuse: service account has WriteDacl on Domain Users (Finding #14, High)
6. Grant DCSync, dump krbtgt → Golden Ticket → Domain Admin (Finding #15, Critical)

Total time: 4 hours. Detection points missed: 3 (see Appendix B).
```
Zincirleri ayrıca vurgulayın çünkü onların birleşimi, çoğu zaman tekil bulgularından daha yüksek önem hak eder.

---

## Stratejik Öneriler

Bulgu-bulgu düzeltmelerin altına 3–5 programatik öneri yazın:

- "Java servisleri için CI'da SAST benimsenmesi" (12 bulguyu ele alır)
- "AD için tier-0 admin modeli devreye alınması" (tüm AD saldırı zincirini ele alır)
- "Sırların HashiCorp Vault'ta merkezileştirilmesi; sabit kodlu kimlik bilgilerinin döndürülmesi" (9 bulguyu ele alır)

CISO'nun ise kurula sunduğu budur. Akılda kalıcı yapın.

---

## Teslimat Formatları

| Format | Kullanım |
|--------|-----|
| **PDF** | Yönetici okuması, resmi kayıt, sözleşmeli teslimat |
| **DOCX** | Müşteri maskelemek veya genişletmek isterse |
| **HTML** | İç portal yüklemesi, grep ile aranabilir |
| **JSON** | SIEM / GRC araç alımı (DefectDojo, Faraday, ServiceNow) |
| **CSV** | Takip için Jira / Asana'ya hızlı içe aktarma |
| **Markdown kaynak** | Yukarıdakilerin tamamını üreten tek doğruluk kaynağı |

Tüm formatları tek bir Markdown kaynaktan Pandoc / statik site üreteci ile kurun. Paralel formatları elle asla sürdürmeyin.

```bash
# Markdown → polished PDF via Pandoc + LaTeX template
pandoc report.md -o report.pdf \
  --template=client-template.tex \
  --pdf-engine=xelatex \
  --metadata=title:"Penetration Test Report — Client Co." \
  --toc --number-sections
```
---

## Yaygın Rapor Hataları

| Hata | Düzeltme |
|---------|-----|
| Her bulguda CVSS 9.0 ("aşırı CVSS") | Dürüst puanlayın; her şey kritikse müşteri güveni yiter |
| Pazarlama dili ("devrim niteliğinde saldırı") | Düz, profesyonel ton |
| Kanıt olarak ham araç çıktısı dökülmesi | Seçip gösterin; ilgili 5 satırı |
| Genel düzeltme ("girdiyi doğrulayın") | Spesifik kod/config değişiklikleri |
| Yeniden üretim adımlarının eksikliği | Yeniden üretemezlerse düzeltemezler |
| Zaman damgasız kanıt | Her eylem UTC zaman damgası alır |
| Özdeş bulguların karıştırılması | Sınıfa göre gruplayın, etkilenen öğeleri tabloda listeleyin |
| Unutulmuş yeniden test planı | Her bulgu düzeltmeyi nasıl doğrulayacağınızı içerir |
| Kapsamı sınırlamalardan ayıramama | Kapsam = neyi test ettik; Sınırlamalar = neyi engelledi |
| Bilgi niteliğindeki bulguları dolgu sayma | Ya bunları atın ya bunları iyi yazın |

---

## Bug Bounty için Raporlama (Farklı Hedef Nokta)

Bug bounty triager'ları zamana ilişkilendirilmiş ve şüpheyle eğilimlidir. **Yapılandır:**

- **Başlık**: 80 karakterde bug sınıfı + endpoint + etki
- **Yeniden üretim**: mümkünse tek bir curl komutu, ek olarak beklenen ve gerçek yanıt
- **Etki**: programın tehdit modeline bağlayın (PII okuma? auth bypass? çapraz hesap?)
- **Kaçının**: metin duvarları, istek logu olmayan ekran görüntüleri, yeniden üretimsiz iddialar

İyi bir bounty raporu 2 dakikada okunur ve 5 dakikada yeniden üretilir. Kötü olan "daha fazla bilgi" ile geri döner.

---

## Yeniden Test ve Kapanış

```markdown
### Retest Summary

| Finding | Original Severity | Retest Status | Verification Date |
|---------|-------------------|---------------|-------------------|
| #1 | Critical | ✓ Fixed (verified) | 2025-05-10 |
| #2 | High | ✓ Fixed | 2025-05-10 |
| #5 | Medium | ⚠ Partially fixed — see notes | 2025-05-10 |
| #11 | High | ✗ Not fixed — finding stands | 2025-05-10 |
| #14 | Low | • Accepted Risk (client decision) | 2025-05-10 |
```
Her bulgu için düzeltmeyi gösteren kesin doğrulama isteğini/yanıtını ekleyin. Kanıtsız "düzeltildi", söylentiden ibarettir.

---

## Örnek CVSS Vektörleri (Referans)

| Sınıf | Tipik Vektör | Puanı |
|-------|---------------|-------|
| Unauth RCE | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` | 9.8 |
| Authed RCE | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | 8.8 |
| Stored XSS | `AV:N/AC:L/PR:L/UI:R/S:C/C:L/I:L/A:N` | 5.4 |
| IDOR (PII read) | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` | 6.5 |
| SSRF (cloud meta) | `AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N` | 9.0 |
| Open Redirect | `AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:L/A:N` | 4.3 |

Bunları başlangıç noktası olarak kullanın; ortama göre ayarlayın.

---

## Araçlama

| Araç | Kullanım |
|------|-----|
| Pandoc + LaTeX | Markdown → cilalı PDF |
| Sphinx / mkdocs | Markdown → HTML portal |
| DefectDojo | Bulgu takibi, JSON dışa aktarma |
| Faraday | Çok operasyonlu toplama |
| Dradis | İşbirlikçi rapor hazırlığı |
| serpico (eski ama hâlâ kullanılıyor) | Sızma testi rapor şablonları |
| Plextrac | Ticari raporlama platformu |

---

## Ana Kaynaklar

- NIST SP 800-115 (teknik güvenlik testi raporlaması)
- PTES — Penetration Testing Execution Standard, raporlama bölümü
- OWASP Testing Guide — raporlama bölümü
- FIRST CVSS v3.1 / v4.0 spekkifikasyonları
- CREST Cyber Security Incident Response ve Penetration Testing raporlama standartları
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/reporting.md
