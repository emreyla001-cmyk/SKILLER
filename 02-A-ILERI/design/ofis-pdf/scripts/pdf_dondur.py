#!/usr/bin/env python3
"""PDF sayfalarını döndürür.

Kullanım:  python pdf_dondur.py girdi.pdf cikti.pdf 90 [1-3,5]
  derece: 90, 180 veya 270 (saat yönünde). Sayfa listesi verilmezse tüm sayfalar döner.
Kurulum:   pip install pypdf
"""
import sys

from pypdf import PdfReader, PdfWriter


def sayfa_ayristir(ifade, toplam):
    sonuc = set()
    for parca in ifade.split(","):
        parca = parca.strip()
        bas, son = (parca.split("-", 1) + [None])[:2] if "-" in parca else (parca, parca)
        for no in range(int(bas), int(son) + 1):
            if not 1 <= no <= toplam:
                sys.exit(f"Sayfa {no} yok. PDF'te {toplam} sayfa var.")
            sonuc.add(no - 1)
    return sonuc


def main():
    if len(sys.argv) not in (4, 5):
        sys.exit("Kullanım: python pdf_dondur.py girdi.pdf cikti.pdf 90 [1-3,5]")
    derece = int(sys.argv[3])
    if derece not in (90, 180, 270):
        sys.exit("Derece 90, 180 veya 270 olmalı.")
    okuyucu = PdfReader(sys.argv[1])
    toplam = len(okuyucu.pages)
    secilen = sayfa_ayristir(sys.argv[4], toplam) if len(sys.argv) == 5 else set(range(toplam))
    yazici = PdfWriter()
    for i, sayfa in enumerate(okuyucu.pages):
        if i in secilen:
            sayfa.rotate(derece)
        yazici.add_page(sayfa)
    with open(sys.argv[2], "wb") as f:
        yazici.write(f)
    print(f"{len(secilen)} sayfa {derece} derece döndürüldü -> {sys.argv[2]}")


if __name__ == "__main__":
    main()
