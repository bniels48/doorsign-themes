#!/usr/bin/env python3
"""Rebuild index.json after adding or changing a theme:  python3 tools/build_index.py
The sign compares every downloaded file with the SHA-256 written here, so run this before each commit."""
import hashlib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = json.load(open(os.path.join(ROOT, "pack.json"), encoding="utf-8"))
ALLOWED = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,59}\.(css|json|png|jpg|webp|svg|woff2|txt)")

themes = []
for tid in sorted(os.listdir(os.path.join(ROOT, "themes"))):
    folder = os.path.join(ROOT, "themes", tid)
    if not os.path.isdir(folder):
        continue
    meta = json.load(open(os.path.join(folder, "theme.json"), encoding="utf-8"))
    if meta["id"] != tid or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", tid):
        raise SystemExit("%s: the id in theme.json must match the folder name (a-z, 0-9 and dashes)" % tid)
    files, total = [], 0
    for n in sorted(os.listdir(folder)):
        if not ALLOWED.fullmatch(n):
            raise SystemExit("%s/%s: this file type or name isn't allowed" % (tid, n))
        data = open(os.path.join(folder, n), "rb").read()
        total += len(data)
        files.append({"name": n, "sha256": hashlib.sha256(data).hexdigest()})
    if not {"theme.css", "theme.json"} <= {f["name"] for f in files} or len(files) > 16 or total > 3 * 1024 * 1024:
        raise SystemExit("%s: needs theme.css and theme.json, at most 16 files and 3 MB" % tid)
    themes.append(dict(meta, files=files))
with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"format": 1, "name": PACK["name"], "themes": themes}, f, indent=1)
    f.write("\n")
print("%d themes" % len(themes))
