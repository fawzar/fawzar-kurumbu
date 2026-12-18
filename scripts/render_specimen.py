#!/usr/bin/env python3
"""Render documentation/specimen.png from the built font."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "fonts/ttf/FawzarKurumbu-Bold.ttf"
BG, CREAM, GOLD, RULE = "#1f3b5c", "#fff8e8", "#ffc857", "#4f6f94"


def font(size):
    return ImageFont.truetype(str(FONT), size, layout_engine=ImageFont.Layout.RAQM)


def label_font(size):
    for p in ("/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def centered(d, baseline, text, f, fill, width, lang="ta"):
    d.text((width / 2, baseline), text, font=f, fill=fill, language=lang, anchor="ms")


def specimen():
    W, H = 1600, 1820
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    centered(d, 100, "FAWZAR  /  KURUMBU  /  TAMIL DISPLAY", label_font(32), CREAM, W, "en")
    centered(d, 470, "தமிழ்", font(300), CREAM, W)
    centered(d, 820, "குறும்பு", font(230), GOLD, W)
    d.line((120, 930, W - 120, 930), fill=RULE, width=2)
    rows = [("அ ஆ இ ஈ உ ஊ எ ஏ", 72), ("ஐ ஒ ஓ ஔ க ச ட த", 72),
            ("ந ப ம ய ர ல வ ழ ள", 72), ("கா கி கீ கு கூ கெ கை", 72)]
    for i, (row, size) in enumerate(rows):
        centered(d, 1070 + i * 140, row, font(size), CREAM, W)
    centered(d, 1690, "ஸ்ரீ  க்ஷ  ௧௨௩௪௫  ₹ 2026", font(72), GOLD, W)
    im.save(ROOT / "documentation/specimen.png", optimize=True)


if __name__ == "__main__":
    specimen()
    print("Rendered documentation/specimen.png")
