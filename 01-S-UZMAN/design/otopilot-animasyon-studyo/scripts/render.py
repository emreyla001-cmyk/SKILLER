#!/usr/bin/env python
"""Kare kare render motoru.

HTML draw(t) sahnesini headless Edge ile kare kare PNG'ye ceker,
FFmpeg ile MP4 birlestirir. npm/JS toolchain YOK; yalniz tarayici + ffmpeg.

Kullanim:
  render.py --html sahneler/prova.html --sure 12 --fps 30 \
            --boy 1920x1080 --kare-dizini var/cikti/prova/kare \
            --cikti var/cikti/prova/prova.mp4
"""
import argparse
import json
import pathlib
import subprocess
import sys

from playwright.sync_api import sync_playwright


def boy_ayristir(metin):
    w, h = metin.lower().split("x")
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--sure", type=float, required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--boy", default="1920x1080")
    ap.add_argument("--cikti", required=True)
    ap.add_argument("--kare-dizini", required=True)
    ap.add_argument("--altyazi", help="transkript JSON; window.__altyazilar olarak enjekte edilir")
    a = ap.parse_args()

    html = pathlib.Path(a.html).resolve()
    if not html.exists():
        sys.exit(f"html yok: {html}")
    boy = boy_ayristir(a.boy)
    kd = pathlib.Path(a.kare_dizini)
    kd.mkdir(parents=True, exist_ok=True)
    toplam = round(a.sure * a.fps)
    print(f"render: {toplam} kare @ {a.fps} fps, {boy[0]}x{boy[1]}")

    with sync_playwright() as p:
        tarayici = p.chromium.launch(channel="msedge", headless=True)
        sayfa = tarayici.new_page(viewport={"width": boy[0], "height": boy[1]})
        sayfa.goto(html.as_uri())
        sayfa.wait_for_timeout(2500)  # font yuklemesi
        if a.altyazi:
            veri = json.loads(pathlib.Path(a.altyazi).read_text(encoding="utf-8"))
            sayfa.evaluate("(v) => { window.__altyazilar = v; }", veri)
        for i in range(toplam):
            t = i / a.fps
            sayfa.evaluate("(t) => { window.__setTime(t); }", t)
            sayfa.screenshot(path=str(kd / f"{i:05d}.png"))
            if i % 60 == 0 or i == toplam - 1:
                print(f"  kare {i + 1}/{toplam} (t={t:.2f}s)", flush=True)
        tarayici.close()

    cikti = pathlib.Path(a.cikti)
    cikti.parent.mkdir(parents=True, exist_ok=True)
    sonuc = subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(a.fps), "-i", str(kd / "%05d.png"),
         "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", str(cikti)],
        capture_output=True, encoding="utf-8", errors="replace")
    if sonuc.returncode != 0:
        sys.exit(f"ffmpeg hatasi:\n{sonuc.stderr[-800:]}")
    print(f"tamam: {cikti} ({cikti.stat().st_size / 1024 / 1024:.1f} MB)")


if __name__ == "__main__":
    main()
