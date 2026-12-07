#!/usr/bin/env python3
"""One-off: applies the Dec 2026 visual redesign to the markup (logo and favicon colours, font preloads,
removal of the decorative hero drawing). Idempotent. Text, headings, links and structured data are untouched.

  python3 tools/apply_redesign.py
"""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PRELOAD = ('<link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>'
           '<link rel="preload" href="/fonts/cal-sans-latin.woff2" as="font" type="font/woff2" crossorigin>')
files = [f for f in glob.glob("**/*.html", recursive=True)]
for f in sorted(files):
    h = open(f, encoding="utf-8").read(); o = h
    h = h.replace("#a1541a", "#111111").replace("%23a1541a", "%23111111")
    h = re.sub(r'<svg class="bg".*?</svg>', "", h, flags=re.S)
    if "/fonts/inter-latin.woff2" not in h:
        h = h.replace('<link rel="stylesheet" href="/style.css">', PRELOAD + '<link rel="stylesheet" href="/style.css">', 1)
    if h != o:
        open(f, "w", encoding="utf-8").write(h)
        print("updated", f)
