import random, subprocess, os
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
def gen_period(rng, size):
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
# case B: len[1] at blob offset 27. sweep 0x00..0xfe (mc=31+eb, ml=33+eb, room=48)
raw = gen_period(random.Random(1000 + 2*131 + 1*17), 64)
st, blob = run(ORACLE, "enc", 0xe01, raw, 0)
oacc, pacc, odiv = [], [], []
for v in range(256):
    mb = bytearray(blob); mb[27] = v
    so, bo = run(ORACLE, "dec", 0xe01, bytes(mb), 64)
    sp, bp = run(PORT, "dec", 0xe01, bytes(mb), 64)
    if so == "ok":
        oacc.append(v)
        if bo != raw: odiv.append(v)
    if sp == "ok": pacc.append(v)
print(f"match-mc sweep: oracle({len(oacc)}) port({len(pacc)}) agree={oacc == pacc}")
print(f"  oracle_out!=orig: {len(odiv)} e.g. {[hex(v) for v in odiv[:8]]}")
if oacc != pacc:
    print(f"  o-p={[hex(v) for v in oacc if v not in pacc][:16]}")
    print(f"  p-o={[hex(v) for v in pacc if v not in oacc][:16]}")
