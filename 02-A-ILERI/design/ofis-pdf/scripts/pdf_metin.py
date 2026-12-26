#!/usr/bin/env python3
"""PDF dosyasından sayfa sayfa metin çıkarır.

Kullanım:  python pdf_metin.py dosya.pdf
Kurulum:   pip install pypdf
"""
import sys

from pypdf import PdfReader


def main():
    if len(sys.argv) != 2:
        sys.exit("Kullanım: python pdf_metin.py dosya.pdf")
    okuyucu = PdfReader(sys.argv[1])
    toplam_metin = 0
    for no, sayfa in enumerate(okuyucu.pages, start=1):
        metin = (sayfa.extract_text() or "").strip()
        toplam_metin += len(metin)
        print(f"--- Sayfa {no} ---")
        print(metin)
    if toplam_metin == 0:
        print("\nUyarı: Hiç metin çıkmadı. PDF taranmış görsel olabilir, OCR gerekir.")


if __name__ == "__main__":
    main()
