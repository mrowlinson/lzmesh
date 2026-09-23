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
# (a) caseB pos28 (dist fill) accept sets
sel, size, pat = 0xe01, 64, "period"
raw = gen_input(random.Random(seed(2, 1)), size, pat)
st, blob = run(ORACLE, "enc", sel, raw, 0)
oacc, pacc = [], []
for v in range(256):
    mb = bytearray(blob); mb[28] = v
    so, bo = run(ORACLE, "dec", sel, bytes(mb), len(raw))
    sp, bp = run(PORT, "dec", sel, bytes(mb), len(raw))
    if so == "ok": oacc.append(v)
    if sp == "ok": pacc.append(v)
print(f"(a) distfill oracle({len(oacc)}): {[hex(v) for v in oacc]}")
print(f"(a) distfill port({len(pacc)}): {[hex(v) for v in pacc]}")
# (b) double-mutant: bs[0] bit0=1 (byte29 0x02->0x03) x byte30 in {0x01,0x00,0x02}
for b29, b30 in [(0x02,0x01),(0x03,0x01),(0x03,0x00),(0x03,0x02),(0x02,0x00)]:
    mb = bytearray(blob); mb[29] = b29; mb[30] = b30
    so, bo = run(ORACLE, "dec", sel, bytes(mb), len(raw))
    print(f"(b) b29=0x{b29:02x} b30=0x{b30:02x}: oracle={so} match_orig={bo==raw} olen={len(bo) if so=='ok' else -1}")
