
#!/usr/bin/env python3
"""Copy a test's blocks in, normalise ids, report word-min violations.
Generates no content. Usage: python3 prep.py t76"""
import json, re, shutil, sys

def wc(t): return len(re.sub(r"<[^>]+>", "", t).split())

TEST = sys.argv[1]
for s in ["physics", "chemistry", "botany", "zoology"]:
    src = f"/scratch/input/{TEST}_{s}.json"
    dst = f"/scratch/work/{TEST}_{s}.json"
    shutil.copy(src, dst)
    d = json.load(open(dst))
    for i, q in enumerate(d):
        q["id"] = i + 1
    json.dump(d, open(dst, "w"), ensure_ascii=False, indent=1)
    print(s, len(d), "items, ids normalised")

bad = []
for s in ["physics", "chemistry", "botany", "zoology"]:
    for q in json.load(open(f"/scratch/work/{TEST}_{s}.json")):
        m = q["mode"]; n = wc(q["stem"])
        lo = 40 if m in ("Hard", "Medium") else 80
        if n < lo: bad.append((s, q["id"], m, n))
        if wc(q["solution"]) < 100: bad.append((s, q["id"], "SOL", wc(q["solution"])))
print("violations:", bad)

