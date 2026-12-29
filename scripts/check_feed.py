#!/usr/bin/env python3
"""Check feed.json before a push: it parses, ids and urls are unique,
and every photo it names exists under img/. Exits non-zero on a problem.

Run from the repository root: python3 scripts/check_feed.py
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
feed = json.loads((ROOT / "feed.json").read_text(encoding="utf-8"))
items = feed.get("items", [])
problems = []
seen_id, seen_url = set(), set()
ok_path = re.compile(r"^img/[\w.-]+\.(jpg|jpeg|png|webp)$", re.I)
used = set()
for it in items:
    i = it.get("id")
    if i in seen_id: problems.append(f"duplicate id {i}")
    seen_id.add(i)
    u = (it.get("url") or "").split("?")[0]
    if u in seen_url: problems.append(f"duplicate url {u}")
    seen_url.add(u)
    paths = list(it.get("images") or []) + ([it["image"]] if it.get("image") else [])
    for p in paths:
        used.add(p)
        if not ok_path.match(p): problems.append(f"{i}: bad photo path {p}")
        elif not (ROOT / p).is_file(): problems.append(f"{i}: missing {p}")
unused = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "img").glob("*") if str(p.relative_to(ROOT)) not in used)
print(f"{len(items)} listings, {len(used)} photos referenced, {len(unused)} unused files in img/")
for p in problems: print("PROBLEM:", p)
sys.exit(1 if problems else 0)
