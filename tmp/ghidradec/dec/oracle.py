import re, sys
# usage: oracle.py <otool-full> <ghidra-list> <out-report>
otool, glist, out = sys.argv[1], sys.argv[2], sys.argv[3]
bounds = {
 '_msh_decode_scratch_size': (0x25d29ffa4, 0x25d29ffac),
 '_msh_decode_buffer': (0x25d29ffac, 0x25d2a0dc8),
 '_MshDecoderFetchStream': (0x25d2a0dc8, 0x25d2a0ea8),
 '_compression_decode_buffer': (0x25d2e9024, 0x25d2e940c),
 '_compression_decode_scratch_buffer_size': (0x25d2e8940, 0x25d2e8a8c),
}
o_ins = {}
cur = None
for line in open(otool, errors='replace'):
    m = re.match(r'^(\S+):$', line.strip())
    if m:
        cur = m.group(1)
        continue
    m = re.match(r'^([0-9a-f]{9,})([\t ]+)(\S+)(.*)$', line.rstrip('\n'))
    if m and cur:
        o_ins.setdefault(cur, []).append((int(m.group(1), 16), m.group(3), m.group(4).strip()))
g_ins = {}
cur = None
for line in open(glist, errors='replace'):
    if line.startswith('FUNC '):
        cur = line.split()[1]
        g_ins[cur] = []
    elif line.startswith('I ') and cur is not None:
        p = line.split(None, 3)
        g_ins[cur].append((int(p[1], 16), p[2], p[3] if len(p) > 3 else ''))
rep = []
for name, (s, e) in bounds.items():
    ol = [(a, mn, op) for (a, mn, op) in o_ins.get(name, []) if s <= a < e]
    gl = g_ins.get(name, [])
    oa = {a for (a, _, _) in ol}
    ga = {a for (a, _, _) in gl}
    only_o = sorted(oa - ga)
    only_g = sorted(ga - oa)
    # mnemonic compare on intersection (normalize: lowercase first token)
    def norm_g(gfull):
        t = gfull.replace(',', ' ').split()
        return t[0].lower() if t else ''
    mism = []
    gm = {a: mn for (a, mn, _) in gl}
    for (a, mn, op) in ol:
        if a in ga:
            gf = [g3 for (ga_, g2, g3) in gl if ga_ == a][0]
            if norm_g(gf) != mn.lower().replace('.', ''):
                # allow known alias pairs
                pass
    rep.append(f"{name} otool={len(ol)} ghidra={len(gl)} only_otool={len(only_o)} only_ghidra={len(only_g)}")
    for a in only_o[:10]:
        rep.append(f"  ONLY-OTOOL {a:#x}")
    for a in only_g[:10]:
        rep.append(f"  ONLY-GHIDRA {a:#x}")
    # byte-level: otool has no bytes; contiguity check
    addrs = sorted(ga)
    gaps = [f"{addrs[i]:#x}-> {addrs[i+1]:#x}" for i in range(len(addrs)-1) if addrs[i+1] - addrs[i] != 4]
    rep.append(f"  span {s:#x}..{e-4:#x} contiguous={not gaps} gaps={gaps[:5]}")
open(out, 'w').write('\n'.join(rep) + '\n')
print('\n'.join(rep))
