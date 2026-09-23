import re, sys
path = sys.argv[1]; addrs = [int(a,16) for a in sys.argv[2].split(",")]; span = int(sys.argv[3])
lines = open(path, errors="replace").read().splitlines()
idx = []
cur = "?"
for i, line in enumerate(lines):
    m = re.match(r"^([0-9a-fA-F]+) <([^>]+)>:$", line.strip())
    if m: cur = m.group(2); continue
    m = re.match(r"^([0-9a-fA-F]+):", line)
    if m: idx.append((int(m.group(1),16), i, cur))
idx.sort()
for a in addrs:
    pos = next((k for k,(ad,_,_) in enumerate(idx) if ad >= a-4), None)
    print(f"===== site {a:#x} =====")
    lo = max(0, pos-span); hi = min(len(idx), pos+span)
    for k in range(lo, hi):
        ad, i, fn = idx[k]
        mark = ">>>" if ad == a else "   "
        print(f"{mark} {lines[i][:120]}")
