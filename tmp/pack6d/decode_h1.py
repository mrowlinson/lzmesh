import re
Q11 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
txt = open(Q11).read().splitlines()
vecs, cur = {}, None
for ln in txt:
    m = re.match(r"### (\w+) tag=(\d+) out=(\d+) n=(\d+) u=(\d+)", ln)
    if m:
        cur = m.group(1)
        vecs[cur] = {"tag": int(m.group(2)), "out": int(m.group(3)), "n": int(m.group(4)), "u": int(m.group(5))}
        continue
    m2 = re.match(r"modes=(0x[0-9a-f]+) m=(\S+) tc=(\d+) lc=(\d+) litc=(\d+) dc=(\d+) bo=(\d+) fo=(\d+) ib=(\d+) ds=(\d+) body=(\d+)B", ln)
    if m2 and cur and "full" not in vecs.get(cur, {}):
        vecs[cur].update({"modes": int(m2.group(1), 16), "tc": int(m2.group(3)), "lc": int(m2.group(4)), "litc": int(m2.group(5)), "dc": int(m2.group(6)), "bo": int(m2.group(7)), "fo": int(m2.group(8)), "ib": int(m2.group(9)), "ds": int(m2.group(10))})
        continue
    if ln.startswith("FULL: ") and cur:
        vecs[cur]["full"] = ln[6:].strip()

def bits_lsb(data):
    out = []
    for b in data:
        for k in range(8):
            out.append((b >> k) & 1)
    return out

def unpack_fields(index_bytes, ib, nfields=7):
    b = bits_lsb(index_bytes)
    return [sum(b[i*ib+k] << k for k in range(ib)) for i in range(nfields)]

idx = bytes.fromhex("39ca185f2c")
assert unpack_fields(idx, 5) == [25,17,18,17,17,15,17], unpack_fields(idx, 5)
print("UNIT c_code200k index: PASS")
lane0 = bytes.fromhex("09000000000200000c")
b = bits_lsb(lane0)
meta = [b[3*i] + 2*b[3*i+1] + 4*b[3*i+2] for i in range(11)]
assert meta == [1,1,0,0,0,0,0,0,0,0,0], meta
assert sum(b[33+k] << k for k in range(32)) == 0x100
print("UNIT h_skew250 lane0: PASS")

def canon_rev(lengths):
    syms = sorted([s for s, l in enumerate(lengths) if l > 0], key=lambda s: (lengths[s], s))
    table, code, prev = {}, 0, 0
    for s in syms:
        l = lengths[s]
        code <<= (l - prev)
        prev = l
        rv = sum(((code >> (l-1-k)) & 1) << k for k in range(l))
        table[s] = (rv, l)
        code += 1
    return table

class BitReader:
    def __init__(self, data, start=0):
        self.b = bits_lsb(data)
        self.p = start
    def get(self, n):
        v = 0
        for k in range(n):
            v |= self.b[self.p] << k
            self.p += 1
        return v
    def decode(self, table):
        v, maxl = 0, max(x[1] for x in table.values())
        for l in range(1, maxl+1):
            v |= self.b[self.p] << (l-1)
            self.p += 1
            for s, (rv, ll) in table.items():
                if ll == l and rv == v:
                    return s
        raise ValueError("no match")

def kraft(lengths, scale):
    return sum(1 << (scale - l) for l in lengths if l > 0)

for name in ["h1", "h2", "i1", "i2", "l1"]:
    v = vecs[name]
    full = bytes.fromhex(v["full"])
    assert len(full) == v["out"], (name, len(full), v["out"])
    assert full[0] == v["tag"]
    ds = int.from_bytes(full[1:5], "little"); bo = int.from_bytes(full[5:7], "little"); fo = int.from_bytes(full[7:9], "little")
    assert (ds, bo, fo) == (v["ds"], v["bo"], v["fo"]), name
    rawpre = full[9:bo]; region = full[bo:fo]; footer = full[fo:fo+10]; end = full[fo+10:]
    modes = int.from_bytes(footer[0:2], "little"); tc = int.from_bytes(footer[2:4], "little"); lc = int.from_bytes(footer[4:6], "little"); litc = int.from_bytes(footer[6:8], "little"); dc = int.from_bytes(footer[8:10], "little")
    assert (modes, tc, lc, litc, dc) == (v["modes"], v["tc"], v["lc"], v["litc"], v["dc"]), (name, hex(modes), tc, lc, litc, dc)
    assert end == b"\xff", name
    ib = region[-1] >> 3
    assert ib == v["ib"], (name, ib)
    idx_size = max(4, (7*ib+12) >> 3)
    index = region[-idx_size:]; payload = region[:-idx_size]
    L = unpack_fields(index, ib) + [0]
    L[7] = len(payload) - sum(L[:7])
    assert L[7] >= 0, (name, L)
    lanes, o = [], 0
    for k in range(8):
        lanes.append(payload[o:o+L[k]])
        o += L[k]
    assert o == len(payload)
    r0 = BitReader(lanes[0], 0)
    meta = [r0.get(3) for _ in range(11)]
    km = kraft(meta, 10)
    bm = r0.get(32)
    pop = bin(bm).count("1")
    used = 8*pop
    mt = canon_rev(meta)
    readers = [r0] + [BitReader(lanes[k], 0) for k in range(1, 8)]
    vals = [readers[i % 8].decode(mt) for i in range(used)]
    groups = sorted(g for g in range(32) if (bm >> g) & 1)
    length = [0]*256
    for j, val in enumerate(vals):
        length[8*groups[j // 8] + (j % 8)] = val
    k_main = kraft(length, 16)
    nz = [(s, l) for s, l in enumerate(length) if l > 0]
    print(f"{name}: rawpre={len(rawpre)}B region={len(region)}B payload={len(payload)}B idx={idx_size}B L={L}")
    print(f"  meta={meta} Kraft10={km} (want 1024) bitmap={bm:#x} pop={pop} used={used}")
    print(f"  groups={groups} nsym={len(nz)} Kraft16={k_main:#x} (want 0x10000) {'PASS' if k_main == 0x10000 else 'FAIL'}")
    print(f"  len[0..47]={length[:48]}")
