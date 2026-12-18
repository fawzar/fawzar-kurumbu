#!/usr/bin/env python3
"""Build Fawzar Kurumbu Bold from sources/FawzarKurumbu-source.ttf.

Sets the names, credits, metrics and rendering tables, and writes the TTF and
WOFF2. Outlines and Tamil OpenType shaping (GSUB, GPOS, GDEF) are kept as drawn.

    python scripts/build.py
"""
from pathlib import Path

from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources/FawzarKurumbu-source.ttf"
OUT = ROOT / "fonts/ttf/FawzarKurumbu-Bold.ttf"
WEB = ROOT / "fonts/webfonts/FawzarKurumbu-Bold.woff2"

FAMILY = "Fawzar Kurumbu"
PS = "FawzarKurumbu-Bold"
VERSION = "1.000"
REPO = "https://github.com/fawzar/fawzar-kurumbu"
COPYRIGHT = ("Copyright 2026 The Fawzar Kurumbu Project Authors (" + REPO + "), "
             "Copyright 2017, 2018 Google Inc. All Rights Reserved.")


def set_names(font):
    name = font["name"]
    name.names = []
    values = {
        0: COPYRIGHT,
        1: FAMILY,
        2: "Bold",
        3: f"{VERSION};UKWN;{PS}",
        4: f"{FAMILY} Bold",
        5: f"Version {VERSION}",
        6: PS,
        9: "Fawzar; based on Noto Sans Tamil and Noto Serif Tamil Slanted",
        10: "A bold, mischievous Tamil display face with spiral terminals, "
            "adapted from Noto Sans Tamil and Noto Serif Tamil Slanted.",
        11: REPO,
        12: "https://github.com/fawzar",
        13: "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
            "This license is available with a FAQ at: https://openfontlicense.org",
        14: "https://openfontlicense.org",
    }
    for nid, value in values.items():
        name.setName(value, nid, 3, 1, 0x409)


def set_metrics(font):
    os2, hhea, head = font["OS/2"], font["hhea"], font["head"]
    head.fontRevision = float(VERSION)
    head.macStyle = 0x01  # bold
    os2.usWeightClass = 700
    os2.achVendID = "UKWN"
    os2.fsSelection = (os2.fsSelection | 0x20 | 0x80) & ~(0x01 | 0x40 | 0x200)  # BOLD + USE_TYPO_METRICS
    glyf = font["glyf"]
    ymax = max(getattr(glyf[n], "yMax", 0) for n in font.getGlyphOrder())
    ymin = min(getattr(glyf[n], "yMin", 0) for n in font.getGlyphOrder())
    asc, desc = 1220, -485
    hhea.ascent, hhea.descent, hhea.lineGap = asc, desc, 0
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = asc, desc, 0
    os2.usWinAscent, os2.usWinDescent = max(asc, ymax), max(-desc, -ymin)
    os2.recalcAvgCharWidth(font)


def set_rendering_tables(font):
    for tag in ("fpgm", "prep", "cvt ", "DSIG", "hdmx", "LTSH", "VDMX"):
        if tag in font:
            del font[tag]
    # Unhinted: smooth rendering at every size, with smart dropout control.
    gasp = newTable("gasp"); gasp.version = 1; gasp.gaspRange = {0xFFFF: 0x000F}; font["gasp"] = gasp
    prep = newTable("prep"); prep.program = ttProgram.Program()
    prep.program.fromAssembly(["PUSHW[ ]", "511", "SCANCTRL[ ]", "PUSHB[ ]", "4", "SCANTYPE[ ]"])
    font["prep"] = prep
    meta = newTable("meta"); meta.data = {"dlng": "Taml", "slng": "Taml"}; font["meta"] = meta


def main():
    font = TTFont(SRC, recalcTimestamp=False)
    set_names(font)
    set_metrics(font)
    set_rendering_tables(font)
    font["head"].created = font["head"].modified = 3_880_915_200  # 2026-12-18, fixed for reproducible builds
    OUT.parent.mkdir(parents=True, exist_ok=True)
    font.save(OUT)
    web = TTFont(OUT, recalcTimestamp=False)
    web.flavor = "woff2"
    WEB.parent.mkdir(parents=True, exist_ok=True)
    web.save(WEB)
    print(f"{OUT.relative_to(ROOT)}: {len(font.getGlyphOrder())} glyphs, "
          f"{len(font.getBestCmap())} characters")


if __name__ == "__main__":
    main()
