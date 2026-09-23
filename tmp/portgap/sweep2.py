import random, subprocess, os
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
def gen_input(rng, size, pattern):
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
jobs = [(0xe01, 64, "period", 30), (0xe00, 1000, "run", 12)]
for sel, size, pat, pos in jobs:
    si, pi = SIZES.index(size), PATS.index(pat)
    raw = gen_input(random.Random(seed(si, pi)), size, pat)
    st, blob = run(ORACLE, "enc", sel, raw, 0)
    oacc, pacc, odiff = [], [], []
    for v in range(256):
        mb = bytearray(blob); mb[pos] = v; mb = bytes(mb)
        so, bo = run(ORACLE, "dec", sel, mb, len(raw))
        sp, bp = run(PORT, "dec", sel, mb, len(raw))
        if so == "ok":
            oacc.append(v)
            if bo != raw: odiff.append((v, len(bo)))
        if sp == "ok": pacc.append(v)
    print(f"sel={hex(sel)} pos={pos} orig=0x{blob[pos]:02x}")
    print(f"  oracle_accept({len(oacc)}): {[hex(v) for v in oacc]}")
    print(f"  port_accept({len(pacc)}): {[hex(v) for v in pacc]}")
    print(f"  oracle_out!=orig cases: {odiff[:10]}")
