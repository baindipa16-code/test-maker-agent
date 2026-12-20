
#!/usr/bin/env python3
"""Report near-duplicate stems across papers. Generates nothing.
Usage: python3 dupes.py t80 t81 ... (or no args for every tNN_*.json in work)"""
import json, glob, re, sys
from difflib import SequenceMatcher

def norm(t):
    t = re.sub(r"<[^>]+>", " ", t).lower()
    t = re.sub(r"^consider the following statements[: ]*", "", t)
    return re.sub(r"[^a-z0-9 ]", "", t).strip()

files = [f"/scratch/work/t{a.zfill(2)}_{s}.json" for a in sys.argv[1:] for s in
         ("physics", "chemistry", "botany", "zoology")] if len(sys.argv) > 1 else \
        sorted(glob.glob("/scratch/work/t[0-9][0-9]_*.json"))

items = []
for f in files:
    try: d = json.load(open(f))
    except Exception: continue
    for q in d:
        items.append((f.split("/")[-1], q["id"], norm(q["stem"])))

hits = []
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        a, b = items[i], items[j]
        if a[0] == b[0] and a[1] == b[1]: continue
        r = SequenceMatcher(None, a[2], b[2]).ratio()
        if r >= 0.75: hits.append((round(r, 3), a[0], a[1], b[0], b[1]))
for h in sorted(hits, reverse=True)[:80]:
    print(h)
print("pairs at or above 0.75:", len(hits))

