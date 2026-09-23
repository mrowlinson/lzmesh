import random, subprocess, os, json
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_text(rng, size):
    w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
    o = bytearray()
    while len(o) < size: o += rng.choice(w).encode() + b" "
    return bytes(o[:size])
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
# P1 re-sweep with gated fix
raw = gen_text(random.Random(4444), 4096)
st, blob = run(ORACLE, "enc", 0xe01, raw, 0)
oacc, facc, div = [], [], []
for v in range(256):
    mb = bytearray(blob); mb[23] = v
    so, bo = run(ORACLE, "dec", 0xe01, bytes(mb), 4096)
    sf, bf = run(FIX, "dec", 0xe01, bytes(mb), 4096)
    if so == "ok": oacc.append(v)
    if sf == "ok": facc.append(v)
    if (so == "ok") != (sf == "ok") or (so == "ok" and bo != bf): div.append(v)
print(f"P1-gated: oracle={len(oacc)} fix={len(facc)} divergences={len(div)} {[hex(v) for v in div][:8]}")
print(f"  oracle refuses: {[hex(v) for v in range(256) if v not in oacc]}")
# dg1 40 recheck (quick: reuse repro of key cases)
