#!/usr/bin/env python3
"""Doldurulabilir (AcroForm) PDF formlarının alanlarını listeler ve doldurur.

Kullanım:
  python pdf_form.py listele form.pdf
  python pdf_form.py doldur  form.pdf degerler.json cikti.pdf

degerler.json örneği:  {"ad_soyad": "Ahmet Emre Yılmaz", "sehir": "Adana"}
Anahtarlar, 'listele' çıktısındaki alan adlarıdır.
Kurulum:   pip install pypdf
"""
import json
import sys

from pypdf import PdfReader, PdfWriter


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "listele" and len(sys.argv) == 3:
        alanlar = PdfReader(sys.argv[2]).get_fields()
        if not alanlar:
            sys.exit("Bu PDF'te doldurulabilir form alanı yok.")
        for ad, alan in alanlar.items():
            print(f"{ad!r}: tür={alan.get('/FT')} değer={alan.get('/V')!r}")
        return
    if len(sys.argv) == 5 and sys.argv[1] == "doldur":
        with open(sys.argv[3], encoding="utf-8") as f:
            degerler = json.load(f)
        okuyucu = PdfReader(sys.argv[2])
        mevcut = okuyucu.get_fields() or {}
        bilinmeyen = [k for k in degerler if k not in mevcut]
        if bilinmeyen:
            sys.exit(f"Formda olmayan alan adları: {bilinmeyen}. Önce 'listele' ile adları kontrol et.")
        yazici = PdfWriter(clone_from=okuyucu)
        for sayfa in yazici.pages:
            yazici.update_page_form_field_values(sayfa, degerler, auto_regenerate=False)
        yazici.set_need_appearances_writer(True)  # görüntüleyici alanları yeniden çizsin
        with open(sys.argv[4], "wb") as f:
            yazici.write(f)
        print(f"{len(degerler)} alan dolduruldu -> {sys.argv[4]}")
        return
    sys.exit("Kullanım: python pdf_form.py listele form.pdf   |   python pdf_form.py doldur form.pdf degerler.json cikti.pdf")


if __name__ == "__main__":
    main()
