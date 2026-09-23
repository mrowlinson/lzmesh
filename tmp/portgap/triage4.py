import random, subprocess, os
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
jobs = [(0xe01, 4096, "alphabet", 4646), (0xe05, 64, "period", 4242), (0xe09, 64, "period", 4242)]
for sel, size, pat, sd in jobs:
    raw = gen_input(random.Random(sd), size, pat)
    st, blob = run(ORACLE, "enc", sel, raw, 0)
    ds = int.from_bytes(blob[1:5], "little"); bo = int.from_bytes(blob[5:7], "little"); fo = int.from_bytes(blob[7:9], "little")
    print(f"=== sel={hex(sel)} size={size} blen={len(blob)} ds={ds} bo={bo} fo={fo} blob={blob.hex()[:120]}")
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            so, bo_ = run(ORACLE, "dec", sel, bytes(mb), len(raw))
            sf, bf = run(FIX, "dec", sel, bytes(mb), len(raw))
            ok = (so == sf) and (bo_ == bf if so == "ok" else True)
            if not ok:
                print(f"  GAP pos={pos} bit={bit} byte=0x{blob[pos]:02x}->0x{mb[pos]:02x} o={so} f={sf} olen={len(bo_) if so=='ok' else -1} flen={len(bf) if sf=='ok' else -1} omatch={bo_==raw if so=='ok' else '-'}")
