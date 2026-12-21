#!/usr/bin/env python3
"""Check files against the Soft Purple Fintech UI tokens.

Usage: python3 check_design.py <file-or-folder> [...]
Reports: colors not in the palette, fonts not allowed, radii not in the scale,
font sizes not in the type scale, and spacing off the 4 px grid (warning).
Exit code 1 when there is at least one error.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOK = json.loads((HERE.parent / "assets" / "tokens.json").read_text(encoding="utf-8"))
PALETTE = {v.upper() for v in TOK["colors"].values()}
PALETTE |= {"#FFFFFF", "#000000"}          # pure white is always allowed; black only inside rgba shadows
RGB_OK = {(255, 255, 255), (36, 34, 54), (112, 85, 232), (0, 0, 0)}
FONTS_OK = {f.lower() for f in TOK["font"].values()} | {
    "system-ui", "-apple-system", "sans-serif", "monospace", "ui-monospace",
    "material symbols outlined", "inherit", "var(--font-sans)", "var(--font-mono)"}
RADII_OK = {0, 4, 8, 12, 16, 20, 24, 9999}
SIZES_OK = {11, 12, 14, 16, 18, 22, 28, 32, 40, 13}
EXT = {".html", ".css", ".tsx", ".ts", ".jsx", ".js", ".vue", ".svelte"}

def norm(h):
    h = h.lstrip("#").upper()
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return "#" + h[:6]

def scan(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    errs, warns = [], []
    for i, line in enumerate(text.splitlines(), 1):
        line = re.sub(r"&#x?[0-9a-fA-F]+;", "", line)   # HTML entities such as &#8362; are not colors
        for m in re.finditer(r"#[0-9a-fA-F]{3,8}\b", line):
            if len(m.group(0)) in (4, 5, 7, 9) and norm(m.group(0)) not in PALETTE:
                errs.append((i, f"color {m.group(0)} is not a token"))
        for m in re.finditer(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", line):
            if tuple(int(x) for x in m.groups()) not in RGB_OK:
                errs.append((i, f"{m.group(0)}...) is not a token color"))
        for m in re.finditer(r"font-family\s*:\s*([^;}\"]+)", line, re.I):
            for f in m.group(1).split(","):
                f = f.strip().strip("'\"").lower()
                if f and f not in FONTS_OK:
                    errs.append((i, f"font '{f}' is not allowed"))
        for m in re.finditer(r"border-radius\s*:\s*([^;}\"]+)", line, re.I):
            for v in re.findall(r"(\d+(?:\.\d+)?)px", m.group(1)):
                if float(v) not in RADII_OK:
                    errs.append((i, f"radius {v}px is not in the scale"))
        for m in re.finditer(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", line, re.I):
            if float(m.group(1)) not in SIZES_OK:
                errs.append((i, f"font-size {m.group(1)}px is not in the type scale"))
        for m in re.finditer(r"(?:margin|padding|gap)[a-z-]*\s*:\s*(\d+)px", line, re.I):
            if int(m.group(1)) % 4:
                warns.append((i, f"spacing {m.group(1)}px is off the 4 px grid"))
        if re.search(r"\b(?:margin|padding)-(?:left|right)\b|\b(?:left|right)\s*:", line):
            warns.append((i, "physical left/right used; prefer logical properties for RTL"))
    return errs, warns

def main(args):
    files = []
    for a in args:
        p = Path(a)
        files += [f for f in (p.rglob("*") if p.is_dir() else [p]) if f.suffix in EXT]
    total_e = 0
    for f in files:
        e, w = scan(f)
        total_e += len(e)
        if e or w:
            print(f"\n{f}")
            for n, m in e: print(f"  ERROR  line {n}: {m}")
            for n, m in w[:10]: print(f"  warn   line {n}: {m}")
    print(f"\n{len(files)} file(s), {total_e} error(s)")
    return 1 if total_e else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__) or 2)
