#!/usr/bin/env python3
"""Check the built font.

- every assigned Tamil code point and 0-9 are present;
- HarfBuzz shapes every vowel, consonant x vowel-sign sequence and sample text
  with no .notdef or dotted circle, exactly as in the source font.

    python scripts/test_font.py
"""
from pathlib import Path
import sys, string, unicodedata

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources/FawzarKurumbu-source.ttf"
OUT = ROOT / "fonts/ttf/FawzarKurumbu-Bold.ttf"

VOWELS = "அஆஇஈஉஊஎஏஐஒஓஔஃ"
CONSONANTS = "கஙசஞடணதநபமயரலவழளறனஜஷஸஹஶ"
SIGNS = ["", "ா", "ி", "ீ", "ு", "ூ", "ெ", "ே", "ை", "ொ", "ோ", "ௌ", "்"]
WORDS = ["தமிழ் குறும்பு", "க்ஷ", "ஸ்ரீ", "௧௨௩௪௫௬௭௮௯௦", "ௐ", "₹ 2026",
         "யாதும் ஊரே யாவரும் கேளிர்", "குறும்பு 0123456789"]


def shaper(path):
    font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
    order = TTFont(path).getGlyphOrder()

    def shape(text):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(font, buf, {})
        return [(order[i.codepoint], p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]
    return shape


def main():
    out, src = TTFont(OUT), TTFont(SRC)
    cmap = out.getBestCmap()
    tamil = [c for c in range(0xB80, 0xC00) if unicodedata.category(chr(c)) != "Cn"]
    need = tamil + [ord(c) for c in string.digits]
    missing = [hex(c) for c in need if c not in cmap]
    assert not missing, f"missing code points: {missing}"
    assert cmap == src.getBestCmap(), "character map changed"

    a, b = shaper(OUT), shaper(SRC)
    texts = list(VOWELS) + [c + s for c in CONSONANTS for s in SIGNS] + WORDS
    for t in texts:
        ra = a(t)
        names = [g for g, *_ in ra]
        assert ".notdef" not in names, (t, names)
        assert not any(n in ("uni25CC", "dottedcircle") for n in names), (t, names)
        assert ra == b(t), (t, "shaping differs from source")
    print(f"PASS: {len(tamil)} Tamil code points, {len(cmap)} characters, "
          f"{len(texts)} shaping strings clean and identical to source")


if __name__ == "__main__":
    sys.exit(main())
