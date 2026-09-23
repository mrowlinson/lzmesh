import sys
rows = []
for line in open(sys.argv[1]):
    p = line.split()
    if len(p) < 3:
        continue
    rows.append((int(p[0], 16), p[1], p[2]))
rows.sort()
# section bounds for clamping (from otool -l on this extraction)
TEXT_CONST = (0x25d300310, 0x25d300310 + 0x76e31)
for i, (a, t, n) in enumerate(rows):
    size = rows[i+1][0] - a if i + 1 < len(rows) else 0
    print(f"{a:#012x} {size:9d} {t} {n}")
