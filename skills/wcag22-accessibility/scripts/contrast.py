#!/usr/bin/env python3
"""WCAG 2.2 contrast checker.

Usage:
  python3 contrast.py "#595959" "#ffffff"              # one pair (foreground, background)
  python3 contrast.py --palette colors.json             # every text/background pair
  python3 contrast.py --level AA --palette colors.json  # check against AA instead

Default level is AAA (normal text 7:1). With --level AA it is 4.5:1.

colors.json format:
  {"text": {"body": "#1a1a1a", "muted": "#6b7280"},
   "background": {"page": "#ffffff", "card": "#f3f4f6"}}

Reports the ratio and pass/fail for: normal text AA (4.5), large text AA (3.0),
UI components / graphics AA (3.0, criterion 1.4.11), and AAA (7.0 / 4.5).
Supports #rgb, #rrggbb and #rrggbbaa (alpha is blended over the background).
"""
import json
import sys


def parse(hex_color):
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) not in (6, 8):
        raise ValueError(f"Bad colour: {hex_color}")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return r, g, b, a


def blend(fg, bg):
    r, g, b, a = fg
    br, bgc, bb, _ = bg
    return (r * a + br * (1 - a), g * a + bgc * (1 - a), b * a + bb * (1 - a))


def luminance(rgb):
    def chan(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg_hex, bg_hex):
    bg = parse(bg_hex)
    fg = blend(parse(fg_hex), bg)
    l1, l2 = sorted((luminance(fg), luminance(bg[:3])), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def verdict(r):
    ok = lambda x: "PASS" if r >= x else "FAIL"
    return (f"{r:5.2f}:1  text AA {ok(4.5)} | large text AA {ok(3.0)} | "
            f"UI/graphics AA {ok(3.0)} | text AAA {ok(7.0)} | large AAA {ok(4.5)}")


def main(argv):
    level = "AAA"
    if len(argv) >= 3 and argv[1] == "--level":
        level = argv[2].upper()
        if level not in ("AA", "AAA"):
            print("--level must be AA or AAA")
            return 2
        argv = [argv[0]] + argv[3:]
    need = 7.0 if level == "AAA" else 4.5
    if len(argv) == 3 and argv[1] == "--palette":
        with open(argv[2], encoding="utf-8") as f:
            pal = json.load(f)
        fails = 0
        for tname, t in pal.get("text", {}).items():
            for bname, b in pal.get("background", {}).items():
                r = ratio(t, b)
                fails += r < need
                print(f"{tname:>14} {t} on {bname:<12} {b}  {verdict(r)}")
        print(f"\n{fails} pair(s) below {need}:1 for normal text at level {level}.")
        return 1 if fails else 0
    if len(argv) == 3:
        print(verdict(ratio(argv[1], argv[2])))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
