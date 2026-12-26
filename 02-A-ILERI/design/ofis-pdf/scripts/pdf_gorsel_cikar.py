#!/usr/bin/env python3
"""PDF içine gömülü görselleri bir klasöre çıkarır.

Kullanım:  python pdf_gorsel_cikar.py girdi.pdf klasor
Kurulum:   pip install pypdf pillow
"""
import os
import sys

from pypdf import PdfReader


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python pdf_gorsel_cikar.py girdi.pdf klasor")
    okuyucu = PdfReader(sys.argv[1])
    klasor = sys.argv[2]
    os.makedirs(klasor, exist_ok=True)
    adet = 0
    for no, sayfa in enumerate(okuyucu.pages, start=1):
        for gorsel in sayfa.images:
            yol = os.path.join(klasor, f"sayfa{no:03d}_{gorsel.name}")
            with open(yol, "wb") as f:
                f.write(gorsel.data)
            adet += 1
    print(f"{adet} görsel çıkarıldı -> {klasor}/" if adet else "PDF'te gömülü görsel bulunamadı.")


if __name__ == "__main__":
    main()
