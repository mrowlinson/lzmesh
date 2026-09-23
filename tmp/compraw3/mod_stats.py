"""mod_stats — R rate by pos mod 8/16 from c_align log."""
# parse logs/c_align.log (format: pos enc/R per size)
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
path = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3/logs/c_align.log"
sizes = []
rows = []  # (pos, [verdicts])
with open(path) as f:
    for line in f:
        line=line.strip()
        if line.startswith("pos"):
            # header: pos\sz   38   39 ...
            parts = line.split()
            # first is 'pos\\sz', rest sizes
            sizes = [int(x) for x in parts[1:]]
        elif line and line[0].isdigit():
            parts = line.split()
            pos = int(parts[0])
            cells = parts[1:]
            verdicts = []
            for c in cells:
                verdicts.append("R" if c=="R" else "C")
            rows.append((pos, verdicts))
print(f"sizes={sizes} npos={len(rows)}")
for mod in [8,16,4]:
    print(f"--- mod {mod} ---")
    for r in range(mod):
        tot = sum(1 for pos,_ in rows if pos%mod==r for _ in sizes)
        rcnt = sum(1 for pos,v in rows if pos%mod==r for x in v if x=="R")
        # per-size detail?
        print(f" mod{r}: R={rcnt}/{tot}")
# per-size R positions
for si, sz in enumerate(sizes):
    rpos = [pos for pos,v in rows if v[si]=="R"]
    print(f"S{sz} R at {rpos} mods8={[p%8 for p in rpos]} mods16={[p%16 for p in rpos]}")
