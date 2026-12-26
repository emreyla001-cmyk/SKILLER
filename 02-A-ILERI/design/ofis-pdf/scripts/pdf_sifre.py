#!/usr/bin/env python3
"""PDF'i parolayla korur veya parolasını kaldırır.

Kullanım:
  python pdf_sifre.py sifrele girdi.pdf cikti.pdf PAROLA
  python pdf_sifre.py coz     girdi.pdf cikti.pdf PAROLA
Kurulum:   pip install pypdf cryptography
Not: Parolayı unutursan PDF'i açmanın yolu yoktur. Parolayı güvenli bir yerde sakla.
"""
import sys

from pypdf import PdfReader, PdfWriter


def main():
    if len(sys.argv) != 5 or sys.argv[1] not in ("sifrele", "coz"):
        sys.exit("Kullanım: python pdf_sifre.py sifrele|coz girdi.pdf cikti.pdf PAROLA")
    mod, girdi, cikti, parola = sys.argv[1:]
    okuyucu = PdfReader(girdi)

    if mod == "coz":
        if not okuyucu.is_encrypted:
            sys.exit("Bu PDF zaten parolasız.")
        if okuyucu.decrypt(parola) == 0:
            sys.exit("Parola yanlış.")
    elif okuyucu.is_encrypted:
        sys.exit("Bu PDF zaten parolalı. Önce 'coz' ile parolasını kaldır.")

    yazici = PdfWriter(clone_from=okuyucu)
    if mod == "sifrele":
        try:
            yazici.encrypt(user_password=parola, algorithm="AES-256")
        except ImportError:
            sys.exit("AES şifreleme için 'pip install cryptography' gerekli.")
    with open(cikti, "wb") as f:
        yazici.write(f)
    print(("Parola eklendi" if mod == "sifrele" else "Parola kaldırıldı") + f" -> {cikti}")


if __name__ == "__main__":
    main()
