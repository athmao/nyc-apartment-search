#!/usr/bin/env python3
"""Insert or refresh the shared tab bar in every page of the site.

Run from the repository root: python3 scripts/add_tabs.py
Each page gets the bar between <!--tabs:start--> and <!--tabs:end--> right after <body>.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TABS = [  # (folder, label); "" is the site root
    ("", "Feed"),
    ("sullivan-3d", "150 Sullivan 3D"),
    ("south-oxford-plan", "48 S Oxford plan"),
    ("criteria", "Search criteria"),
]
CSS = ("<style>.sitetabs{position:sticky;top:0;z-index:50;display:flex;gap:4px;overflow-x:auto;"
       "padding:8px 12px;background:#2a1d18;font:600 14px/1 system-ui,-apple-system,sans-serif;"
       "scrollbar-width:none}.sitetabs::-webkit-scrollbar{display:none}"
       ".sitetabs a{flex:0 0 auto;color:#f6efe9;text-decoration:none;padding:10px 14px;border-radius:8px;"
       "opacity:.8}.sitetabs a:hover{opacity:1;background:rgba(255,255,255,.08)}"
       ".sitetabs a[aria-current=page]{opacity:1;background:#f6efe9;color:#2a1d18}"
       ".sitetabs a:focus-visible{outline:3px solid #5fbf86;outline-offset:1px}</style>")

def bar(current, depth):
    up = "../" * depth
    links = []
    for folder, label in TABS:
        href = up + (folder + "/" if folder else "") or "./"
        if href == "":
            href = "./"
        cur = ' aria-current="page"' if folder == current else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    return ("<!--tabs:start-->" + CSS + '<nav class="sitetabs" aria-label="Pages">'
            + "".join(links) + "</nav><!--tabs:end-->")

for folder, _ in TABS:
    page = ROOT / folder / "index.html" if folder else ROOT / "index.html"
    html = page.read_text(encoding="utf-8")
    html = re.sub(r"<!--tabs:start-->.*?<!--tabs:end-->", "", html, flags=re.S)
    depth = 1 if folder else 0
    html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + bar(folder, depth), html, count=1)
    if n != 1:
        raise SystemExit(f"no <body> in {page}")
    page.write_text(html, encoding="utf-8")
    print("tabs ->", page.relative_to(ROOT))
