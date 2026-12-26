#!/usr/bin/env python
"""Kare dizininden kontakt tablosu uretir (gorsel inceleme icin).

Kullanim:
  kontak.py --kare-dizini var/cikti/prova/kare --fps 30 --sure 12 \
            --cikti var/cikti/prova/KONTRAK.png
"""
import argparse
import pathlib

from PIL import Image, ImageDraw, ImageFont

HUY = 460  # kare genisligi (kod/metin okunur kalir)
SUTUN = 4
PAD = 14
ETIKET_Y = 30


def yukle(dizin, i):
    im = Image.open(dizin / f"{i:05d}.png").convert("RGB")
    w = HUY
    h = round(im.height * w / im.width)
    return im.resize((w, h), Image.LANCZOS), w, h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kare-dizini", required=True)
    ap.add_argument("--fps", type=int, required=True)
    ap.add_argument("--sure", type=float, required=True)
    ap.add_argument("--cikti", required=True)
    ap.add_argument("--adet", type=int, default=12)
    a = ap.parse_args()

    dizin = pathlib.Path(a.kare_dizini)
    toplam = round(a.sure * a.fps)
    secim = [round(i * (toplam - 1) / (a.adet - 1)) for i in range(a.adet)]

    hucreler = [(*yukle(dizin, i), i) for i in secim]
    yuk = max(h for _, _, h, _ in hucreler)
    satir = len(hucreler) // SUTUN + (1 if len(hucreler) % SUTUN else 0)
    gen = SUTUN * HUY + (SUTUN - 1) * PAD + 2 * PAD
    yuk_t = satir * (yuk + ETIKET_Y + PAD) + PAD
    tablo = Image.new("RGB", (gen, yuk_t), "#E8E2D5")
    d = ImageDraw.Draw(tablo)
    font = ImageFont.load_default()

    for n, (im, w, h, kare_no) in enumerate(hucreler):
        sy, sx = divmod(n, SUTUN)
        x = PAD + sx * (HUY + PAD)
        y = PAD + sy * (yuk + ETIKET_Y + PAD)
        tablo.paste(im, (x, y))
        t = kare_no / a.fps
        d.text((x + 4, y + h + 4), f"#{n + 1} k{kare_no:05d}.png t={t:.1f}s",
               fill="#201B14", font=font)

    tablo.save(a.cikti)
    print(f"kontak: {a.cikti} ({a.adet} kare, {gen}x{yuk_t})")


if __name__ == "__main__":
    main()
