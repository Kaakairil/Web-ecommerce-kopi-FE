#!/usr/bin/env python3
"""Check that every local href/src referenced in the built HTML exists."""
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

refs = set()
for root, _dirs, files in os.walk(BASE):
    if any(part in root for part in ("supabase-import", "_archive", ".git", "node_modules")):
        continue
    for name in files:
        if not name.endswith(".html"):
            continue
        path = os.path.join(root, name)
        from_page = os.path.relpath(path, BASE)
        html = open(path, encoding="utf-8").read()
        for m in re.finditer(r'(?:href|src)="([^"]+)"', html):
            url = m.group(1)
            if url.startswith(("http://", "https://", "#", "data:", "mailto:")):
                continue
            refs.add((from_page, url.split("#")[0].split("?")[0]))

missing = []
for from_page, ref in sorted(refs):
    if not os.path.exists(os.path.join(os.path.dirname(os.path.join(BASE, from_page)), ref)):
        missing.append(f"{from_page} -> {ref}")

if missing:
    print("MISSING:")
    for m in missing:
        print(" ", m)
    sys.exit(1)
print(f"OK: {len(refs)} local refs all resolve")
