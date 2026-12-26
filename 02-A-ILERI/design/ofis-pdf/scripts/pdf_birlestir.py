#!/usr/bin/env python3
"""Birden fazla PDF'i sırayla tek PDF'te birleştirir.

Kullanım:  python pdf_birlestir.py cikti.pdf a.pdf b.pdf [c.pdf ...]
Kurulum:   pip install pypdf
"""
import sys

from pypdf import PdfReader, PdfWriter


def main():
    if len(sys.argv) < 4:
        sys.exit("Kullanım: python pdf_birlestir.py cikti.pdf a.pdf b.pdf [...]")
    cikti, girdiler = sys.argv[1], sys.argv[2:]
    yazici = PdfWriter()
    for dosya in girdiler:
        for sayfa in PdfReader(dosya).pages:
            yazici.add_page(sayfa)
    with open(cikti, "wb") as f:
        yazici.write(f)
    print(f"{len(girdiler)} dosya birleştirildi -> {cikti}")


if __name__ == "__main__":
    main()
