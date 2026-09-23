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
# Case A: 2D sweep byte12 x byte13 on oracle only (u16 hypothesis)
sel, size, pat = 0xe00, 1000, "run"
raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
st, blob = run(ORACLE, "enc", sel, raw, 0)
print("caseA u16 sweep (oracle accepts, byte13 x byte12-sample):")
for b13 in (0x00, 0x01, 0x02, 0x03, 0x04, 0x10, 0xff):
    acc = []
    for v in range(0, 256, 7):
        mb = bytearray(blob); mb[12] = v; mb[13] = b13; mb = bytes(mb)
        so, bo = run(ORACLE, "dec", sel, mb, len(raw))
        if so == "ok": acc.append(v)
    print(f"  b13=0x{b13:02x}: n={len(acc)} {[hex(v) for v in acc][:12]}")
# Case B: byte30 x byte31 on oracle only
sel, size, pat = 0xe01, 64, "period"
raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
st, blob = run(ORACLE, "enc", sel, raw, 0)
print("caseB byte30 x byte31 (oracle accepts):")
for b31 in (0x00, 0x01, 0x02, 0x80, 0xff):
    acc = []
    for v in range(256):
        mb = bytearray(blob); mb[30] = v; mb[31] = b31; mb = bytes(mb)
        so, bo = run(ORACLE, "dec", sel, mb, len(raw))
        if so == "ok": acc.append(v)
    print(f"  b31=0x{b31:02x}: n={len(acc)} {[hex(v) for v in acc][:20]}")
