# Fawzar Kurumbu

**குறும்பு** (Kurumbu, "mischief") is a bold, playful Tamil display typeface. Its letters slant forward and finish in curly spiral tails, like a cheeky flourish at the end of every stroke. It comes in one Bold style and is made for posters, titles, children's books, greeting cards and social media graphics.

![Fawzar Kurumbu specimen](documentation/specimen.png)

## Character set

- the full Tamil Unicode block (72 characters), with complete Tamil OpenType shaping: conjuncts, vowel signs, க்ஷ, ஸ்ரீ and Tamil numerals
- digits, common punctuation, ₹ and the dotted circle

It has no Latin letters (A–Z). Pair it with a Latin font for mixed text.

## Download

- [FawzarKurumbu-Bold.ttf](fonts/ttf/FawzarKurumbu-Bold.ttf) for desktop apps
- [FawzarKurumbu-Bold.woff2](fonts/webfonts/FawzarKurumbu-Bold.woff2) for websites

```css
@font-face {
  font-family: "Fawzar Kurumbu";
  src: url("FawzarKurumbu-Bold.woff2") format("woff2");
  font-weight: 700;
  font-display: swap;
}
```

## Building

```bash
python -m pip install -r requirements.txt
python scripts/build.py          # sources/ -> fonts/
python scripts/test_font.py      # shaping checks
python scripts/render_specimen.py
```

`sources/FawzarKurumbu-source.ttf` holds the drawn letterforms. `build.py` sets the names, metrics and rendering tables and writes the TTF and WOFF2. `test_font.py` checks that every Tamil character is present and that 320 test strings shape cleanly, exactly as in the source.

## Credits and license

Designed by Fawzar. Additional shapes and the Tamil shaping rules are adapted from **Noto Sans Tamil** and **Noto Serif Tamil Slanted**, © 2017, 2018 Google Inc., used under the SIL Open Font License.

Fawzar Kurumbu is licensed under the [SIL Open Font License 1.1](OFL.txt). You can use it free in personal and commercial work, and bundle, modify and share it. You can't sell the font on its own.
