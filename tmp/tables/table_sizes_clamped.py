import sys

# Section bounds from otool -l on tables/libcompression-ios270-sim.dylib (cache-slid addrs)
SECTIONS = [
    ("__TEXT.__const",       0x025d300310, 0x00076e31, 398096),  # 486961 B
    ("__TEXT.__cstring",     0x025d377141, 0x00000137, 885057),  # 311 B
    ("__DATA_CONST.__const", 0x026453f340, 0x00001208, 888832),  # 4616 B
    ("__DATA.__data",        0x0268961900, 0x00000480, 897024),  # 1152 B
    ("__DATA.__common",      0x0268961e00, 0x00001200, None),    # 4608 B zerofill
]

def find_section(addr):
    for name, base, size, off in SECTIONS:
        if base <= addr < base + size:
            return name, base, size, off
    return None, None, None, None

rows = []
for line in open(sys.argv[1]):
    p = line.split()
    if len(p) < 3:
        continue
    rows.append((int(p[0], 16), p[1], p[2]))
rows.sort()

print(f"# clamped inventory: {len(rows)} symbols")
print(f"# {'addr':<14} {'naive':>9} {'clamped':>9} {'t':>2} {'section':<22} name")
total_naive = 0
total_clamped = 0
for i, (a, t, n) in enumerate(rows):
    naive = rows[i+1][0] - a if i + 1 < len(rows) else 0
    sec, base, size, off = find_section(a)
    sec_end = base + size if sec else None
    if sec:
        nxt = rows[i+1][0] if i + 1 < len(rows) else sec_end
        clamped = min(nxt, sec_end) - a
    else:
        clamped = naive
        sec = "??OUTSIDE??"
    total_naive += naive
    total_clamped += clamped
    flag = "" if clamped == naive else "  <-- CLAMPED"
    print(f"{a:#012x} {naive:9d} {clamped:9d} {t} {sec:<22} {n}{flag}")

print(f"# total naive={total_naive} clamped={total_clamped}")
for name, base, size, off in SECTIONS:
    print(f"# section {name} base={base:#x} size={size} end={base+size:#x} fileoff={off}")
