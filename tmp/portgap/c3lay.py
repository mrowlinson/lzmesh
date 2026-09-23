import random, subprocess
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    assert p.returncode == 0
    return p.stdout
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
raw = gen_sparse(random.Random(1000 + 3*131 + 5*17), 1000)
blob = ence(0xe00, raw)
print(f"blen={len(blob)}")
ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
print(f"ds={ds} bo={bo} fo={fo} extent={fo+10} endbyte={blob[fo+10]:02x}")
ftr = blob[fo:fo+10]
modes = int.from_bytes(ftr[0:2], "little")
cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
print(f"modes=0x{modes:04x} m(lit,tok,len,dist)={[(modes >> (3*i)) & 7 for i in range(4)]} cnt(tok,len,lit,dist)={cnt}")
br = blob[9:bo]; bs = blob[bo:fo]
print(f"br_len={len(br)} bs_len={len(bs)}")
ib = bs[-1] >> 3
index_size = max(4, (7*ib + 12) >> 3)
payload = len(bs) - index_size
print(f"ib={ib} index_size={index_size} payload={payload}")
index = bs[payload:]
fields = []
for f in range(7):
    v = 0
    for b in range(ib):
        bit_idx = f*ib + b
        v |= ((index[bit_idx // 8] >> (bit_idx % 8)) & 1) << b
    fields.append(v)
print(f"fields={fields} sum={sum(fields)}")
starts = []
acc = 0
for f in fields:
    starts.append(acc); acc += f
starts.append(acc)
print(f"starts={starts} lane7len={payload - acc}")
for p in (30, 45, 60, 75, 90, 105, 135, 150, 165):
    region = "br" if p < bo else ("bs-payload" if p - bo < payload else "bs-index")
    print(f"  flip{p}: {region} byte=0x{blob[p]:02x}")
