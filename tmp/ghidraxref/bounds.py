import sys

path, needles = sys.argv[1], sys.argv[2:]
rows = []
for line in open(path):
    p = line.split()
    if len(p) < 3:
        continue
    try:
        a = int(p[0], 16)
    except ValueError:
        continue
    rows.append((a, p[1], p[2]))
rows.sort()
total = 0
print(f"# bounds from {path} needles={needles}")
for i, (a, t, n) in enumerate(rows):
    if not any(k in n for k in needles):
        continue
    nxt = rows[i + 1][0] if i + 1 < len(rows) else a
    size = nxt - a
    if t in "tT":
        total += size
    print(f"{a:#012x} +{size:<6d} {t} {n}  next={nxt:#012x}")
print(f"# TOTAL-TEXT {total}")
