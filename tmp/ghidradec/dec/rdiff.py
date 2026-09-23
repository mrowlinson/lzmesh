import json, sys
# usage: rdiff.py <dec-dir> ; compares 12-list27.txt vs 22-pdf-*.json
D = sys.argv[1]
pairs = [
 ('_msh_decode_scratch_size', 'scratch'),
 ('_msh_decode_buffer', 'decode'),
 ('_MshDecoderFetchStream', 'fetch'),
 ('_compression_decode_buffer', 'disp'),
 ('_compression_decode_scratch_buffer_size', 'scratchsize'),
]
g = {}
cur = None
for line in open(f"{D}/12-list27.txt", errors='replace'):
    if line.startswith('FUNC '):
        cur = line.split()[1]
        g[cur] = {}
    elif line.startswith('I ') and cur is not None:
        p = line.split(None, 3)
        g[cur][int(p[1], 16)] = (p[2], p[3] if len(p) > 3 else '')
def gnorm(s):
    t = s.replace(',', ' ').split()
    return t[0].lower() if t else ''
def rnorm(op):
    t = op.replace(',', ' ').split()
    return t[0].lower() if t else ''
total_div = 0
for name, short in pairs:
    j = json.load(open(f"{D}/22-pdf-{short}.json"))
    rops = {o['addr']: (o.get('bytes', ''), o.get('opcode', '')) for o in j.get('ops', [])}
    ga, ra = set(g[name]), set(rops)
    divs = []
    for a in sorted(ga - ra):
        divs.append(f"ONLY-GHIDRA {a:#x} {g[name][a]}")
    for a in sorted(ra - ga):
        divs.append(f"ONLY-R2 {a:#x} {rops[a]}")
    for a in sorted(ga & ra):
        gb, gf = g[name][a]
        rb, ro = rops[a]
        if gb.lower() != rb.lower():
            divs.append(f"BYTES-DIFF {a:#x} ghidra={gb} r2={rb}")
        elif gnorm(gf) != rnorm(ro):
            divs.append(f"MNEM-DIFF {a:#x} ghidra=[{gf.strip()}] r2=[{ro}]")
    print(f"{name}: addrs g={len(ga)} r={len(ra)} divergences={len(divs)}")
    for d in divs[:40]:
        print('  ' + d)
    if len(divs) > 40:
        print(f"  ... +{len(divs)-40} more")
    total_div += len(divs)
print(f"TOTAL-DIVERGENCES {total_div}")
