#!/usr/bin/env python3
"""PDF'ten istenen sayfaları ayırır veya her sayfayı ayrı dosyaya böler.

Kullanım:
  python pdf_bol.py girdi.pdf cikti.pdf 1-3,5     # 1,2,3 ve 5. sayfalar tek dosyada
  python pdf_bol.py girdi.pdf klasor --tek-tek    # her sayfa ayrı dosya
Sayfa numaraları 1'den başlar. Verdiğin sıra korunur (sayfaları yeniden sıralamak için de kullanılır).
Kurulum:   pip install pypdf
"""
import os
import sys

from pypdf import PdfReader, PdfWriter


def sayfa_ayristir(ifade, toplam):
    sonuc = []
    for parca in ifade.split(","):
        parca = parca.strip()
        if "-" in parca:
            bas, son = parca.split("-", 1)
            bas, son = int(bas), int(son)
            adaylar = range(bas, son + 1)
        else:
            adaylar = [int(parca)]
        for no in adaylar:
            if not 1 <= no <= toplam:
                sys.exit(f"Sayfa {no} yok. PDF'te {toplam} sayfa var.")
            sonuc.append(no - 1)
    return sonuc


def main():
    if len(sys.argv) == 4 and sys.argv[3] == "--tek-tek":
        okuyucu = PdfReader(sys.argv[1])
        klasor = sys.argv[2]
        os.makedirs(klasor, exist_ok=True)
        for i, sayfa in enumerate(okuyucu.pages, start=1):
            yazici = PdfWriter()
            yazici.add_page(sayfa)
            with open(os.path.join(klasor, f"sayfa_{i:03d}.pdf"), "wb") as f:
                yazici.write(f)
        print(f"{len(okuyucu.pages)} sayfa -> {klasor}/")
        return
    if len(sys.argv) != 4:
        sys.exit("Kullanım: python pdf_bol.py girdi.pdf cikti.pdf 1-3,5   veya   ... klasor --tek-tek")
    okuyucu = PdfReader(sys.argv[1])
    yazici = PdfWriter()
    secilen = sayfa_ayristir(sys.argv[3], len(okuyucu.pages))
    for idx in secilen:
        yazici.add_page(okuyucu.pages[idx])
    with open(sys.argv[2], "wb") as f:
        yazici.write(f)
    print(f"{len(secilen)} sayfa yazıldı -> {sys.argv[2]}")


if __name__ == "__main__":
    main()
