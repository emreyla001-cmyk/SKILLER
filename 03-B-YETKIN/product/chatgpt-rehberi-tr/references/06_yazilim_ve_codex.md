# 06 — Yazılım geliştirme ve Codex

ChatGPT kod açıklama, örnek üretme, hata ayıklama, test tasarımı, mimari tartışma ve kod incelemede yardımcı olabilir. Codex, desteklenen ürünlerde yazılım görevlerini kod tabanında yürütmeye yönelik bir ajandır.

## Kod görevleri
- Bir hata mesajını açıklama ve olası kök nedenleri sıralama
- Test senaryoları ve kenar durumları üretme
- Kod inceleme ve güvenlik kontrol listesi
- Refaktör planı ve mimari alternatifler
- Dokümantasyon ve kurulum yönergeleri

## Güvenli kod ajanı protokolü
1. Repo, branch, HEAD ve çalışma ağacını kaydet.
2. İlgili dosyaları oku; kapsam dışına çıkma.
3. Değişiklikten önce yedek veya geri dönüş noktası oluştur.
4. Küçük değişiklikler yap.
5. Test, lint, diff ve güvenlik kontrollerini çalıştır.
6. Değişen dosyaları ve sonuçları raporla.
7. Commit yalnızca talep/onay ve doğrulama koşulları karşılanınca.

Kodun çalıştırılmış olması doğru olduğu anlamına gelmez. Test kapsamı ve ortam sınırları açıkça belirtilmelidir.
