import sys
path = sys.argv[1]
rows = []
for line in open(path):
    p = line.split()
    if len(p) < 3:
        continue
    rows.append((int(p[0], 16), p[1], p[2]))
rows.sort()
for i, (a, t, n) in enumerate(rows):
    if i + 1 < len(rows):
        size = rows[i+1][0] - a
    else:
        size = 0
    print(f"{a:#012x} {size:9d} {t} {n}")
