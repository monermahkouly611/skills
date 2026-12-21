#!/usr/bin/env python3
"""Heuristic static scan for common WCAG 2.2 AAA problems in Next.js and Expo/React Native code.

Usage: python scan_a11y.py <project-dir> [--json]

It is a fast first pass that finds likely issues by pattern. It is NOT a conformance test:
it misses things and can flag false positives. Follow up with eslint-plugin-jsx-a11y,
eslint-plugin-react-native-a11y, axe-core and manual assistive-technology testing.
"""
import json, os, re, sys

EXTS = {".tsx", ".jsx", ".ts", ".js", ".css", ".scss", ".json", ".html", ".mdx"}
SKIP = {"node_modules", ".next", ".expo", "dist", "build", ".git", "ios", "android", "coverage"}

# (id, SC, regex, message, file-extension filter or None)
RULES = [
    ("img-no-alt", "1.1.1", r"<(?:img|Image)\b(?![^>]*\b(?:alt|aria-label|accessibilityLabel|accessible=\{false\})\b)[^>]*>",
     "Image without alt / label (or explicit decorative marking)", {".tsx", ".jsx", ".mdx", ".html"}),
    ("div-onclick", "2.1.1 / 4.1.2", r"<(?:div|span|li)\b[^>]*\bonClick=",
     "Click handler on a non-interactive element; use <button> or <a href>", {".tsx", ".jsx"}),
    ("positive-tabindex", "2.4.3", r"tabIndex=\{?[\"']?[1-9]",
     "Positive tabIndex breaks focus order", {".tsx", ".jsx", ".html"}),
    ("outline-none", "2.4.7 / 2.4.13", r"outline\s*:\s*(?:none|0)\b",
     "Focus outline removed; make sure a ≥2px, 3:1 replacement exists (prefer :focus-visible)", {".css", ".scss", ".tsx", ".jsx"}),
    ("zoom-disabled", "1.4.4", r"(?:user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?:\.0)?\b|userScalable\s*:\s*false|maximumScale\s*:\s*1\b)",
     "Pinch-zoom disabled", None),
    ("justify", "1.4.8", r"(?:text-align\s*:\s*justify|textAlign\s*:\s*['\"]justify)",
     "Justified text is not allowed at AAA", None),
    ("font-scaling-off", "1.4.4", r"allowFontScaling=\{false\}",
     "Font scaling disabled", {".tsx", ".jsx"}),
    ("tight-font-multiplier", "1.4.4", r"maxFontSizeMultiplier=\{(?:1(?:\.\d+)?)\}",
     "maxFontSizeMultiplier below 2 limits text resize", {".tsx", ".jsx"}),
    ("orientation-lock", "1.3.4", r"\"orientation\"\s*:\s*\"(?:portrait|landscape)\"|lockAsync\(",
     "Orientation locked; only allowed when essential", {".json", ".ts", ".tsx", ".js"}),
    ("pressable-no-label", "4.1.2", r"<(?:Pressable|TouchableOpacity|TouchableHighlight|TouchableWithoutFeedback)\b(?![^>]*\b(?:accessibilityLabel|aria-label|accessibilityRole|role)\b)[^>]*>",
     "Touchable without role/label (fine only if it wraps a Text that names it AND has a role)", {".tsx", ".jsx"}),
    ("on-press-in", "2.5.2", r"\bonPressIn=\{(?!\s*\(\)\s*=>\s*set)",
     "Action on press-down; prefer onPress (up-event) for actions", {".tsx", ".jsx"}),
    ("autoplay", "1.4.2 / 2.2.2", r"\bautoPlay\b|\bshouldPlay\b|\bautoplay\b",
     "Autoplaying media/animation; needs pause control, no sound, or removal", {".tsx", ".jsx", ".html"}),
    ("physical-direction", "RTL / 1.3.2", r"(?:margin-left|margin-right|padding-left|padding-right|\bleft\s*:|\bright\s*:|marginLeft|marginRight|paddingLeft|paddingRight|textAlign\s*:\s*['\"](?:left|right))",
     "Physical direction; use logical properties (inline-start/end, marginStart/End) so RTL works", {".css", ".scss", ".tsx", ".jsx"}),
    ("no-paste", "3.3.8", r"onPaste=\{[^}]*preventDefault|contextMenuHidden=\{true\}",
     "Paste blocked; breaks password managers and accessible authentication", {".tsx", ".jsx"}),
    ("vague-link", "2.4.9", r">\s*(?:click here|read more|more|here|לחצו כאן|לחץ כאן|קרא עוד|קראו עוד|עוד|اضغط هنا|اقرأ المزيد|подробнее|здесь|en savoir plus|cliquez ici|leer más|haz clic aquí)\s*<",
     "Link text unclear on its own; add context to the accessible name", {".tsx", ".jsx", ".html", ".mdx"}),
    ("target-blank", "3.2.5", r"target=[\"']_blank",
     "Opens a new window; say so in the link text and keep it rare", {".tsx", ".jsx", ".html"}),
    ("placeholder-label", "3.3.2", r"<(?:input|TextInput)\b(?=[^>]*placeholder)(?![^>]*(?:aria-label|aria-labelledby|accessibilityLabel|\bid=))[^>]*>",
     "Input that seems to rely on placeholder as its only label", {".tsx", ".jsx", ".html"}),
    ("timer", "2.2.3 / 2.2.6", r"set(?:Timeout|Interval)\([^)]*(?:logout|signOut|expire|redirect|router\.push|navigate)",
     "Timer-driven logout/redirect; AAA requires no timing and warnings before data loss", {".ts", ".tsx", ".js", ".jsx"}),
]

def scan(root):
    findings = []
    has_html_lang = False
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP]
        for fn in fns:
            ext = os.path.splitext(fn)[1]
            if ext not in EXTS:
                continue
            path = os.path.join(dp, fn)
            try:
                text = open(path, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            if re.search(r"<html[^>]*\blang=", text):
                has_html_lang = True
            for rid, sc, pat, msg, exts in RULES:
                if exts and ext not in exts:
                    continue
                for m in re.finditer(pat, text, flags=re.I | re.S):
                    line = text.count("\n", 0, m.start()) + 1
                    snippet = m.group(0).replace("\n", " ")[:100]
                    findings.append({"rule": rid, "sc": sc, "file": os.path.relpath(path, root), "line": line, "message": msg, "snippet": snippet})
    if os.path.isdir(os.path.join(root, "app")) and not has_html_lang:
        findings.append({"rule": "html-lang", "sc": "3.1.1", "file": "-", "line": 0,
                         "message": "No <html lang=...> found (web). Set lang and dir per locale in the root layout.", "snippet": ""})
    return findings

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    f = scan(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(f, ensure_ascii=False, indent=2))
    else:
        by = {}
        for x in f:
            by.setdefault((x["rule"], x["sc"], x["message"]), []).append(x)
        for (rid, sc, msg), items in sorted(by.items(), key=lambda kv: -len(kv[1])):
            print(f"\n[{sc}] {rid} — {msg} ({len(items)})")
            for x in items[:15]:
                print(f"  {x['file']}:{x['line']}  {x['snippet']}")
            if len(items) > 15:
                print(f"  … {len(items) - 15} more")
        print(f"\n{len(f)} possible issues. Heuristic only: confirm each one, then run axe / eslint a11y plugins and manual tests.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
