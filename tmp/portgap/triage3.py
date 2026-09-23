import random, subprocess, os
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
raw = gen_sparse(random.Random(4343), 1000)
st, blob = run(ORACLE, "enc", 0xe00, raw, 0)
print(f"blen={len(blob)}")
ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
print(f"ds={ds} bo={bo} fo={fo}")
ftr = blob[fo:fo+10]
modes = int.from_bytes(ftr[0:2], "little")
cnt = [int.from_bytes(ftr[2+i:4+i], "little") for i in (0, 2, 4, 6)]
print(f"modes=0x{modes:04x} m(lit,tok,len,dist)={[(modes >> (3*i)) & 7 for i in range(4)]} cnt(tok,len,lit,dist)={cnt}")
print(f"br={blob[9:bo].hex()}")
import collections
c = collections.Counter()
mine = []
for pos in range(len(blob)):
    for bit in range(8):
        mb = bytearray(blob); mb[pos] ^= (1 << bit)
        so, bo_ = run(ORACLE, "dec", 0xe00, bytes(mb), 1000)
        sf, bf = run(FIX, "dec", 0xe00, bytes(mb), 1000)
        sp, bp = run(PORT, "dec", 0xe00, bytes(mb), 1000)
        if not ((so == sf) and (bo_ == bf if so == "ok" else True)):
            c[(so, sf, sp)] += 1
            if sp == "refused": mine.append((pos, bit))
print(dict(c))
print(f"MY over-accepts={len(mine)} posbits={mine[:40]}")
