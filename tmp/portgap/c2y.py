import random, subprocess, os
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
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
# P1: e01-textlike br[14] (blob 23) full sweep
raw = gen_text(random.Random(4444), 4096)
st, blob = run(ORACLE, "enc", 0xe01, raw, 0)
oacc, facc, odiv = [], [], []
for v in range(256):
    mb = bytearray(blob); mb[23] = v
    so, bo = run(ORACLE, "dec", 0xe01, bytes(mb), 4096)
    sf, bf = run(FIX, "dec", 0xe01, bytes(mb), 4096)
    if so == "ok":
        oacc.append(v)
        if bo != raw: odiv.append(v)
    if sf == "ok": facc.append(v)
print(f"P1 br14: oracle({len(oacc)}) fix({len(facc)}) agree={oacc == facc}")
print(f"  oracle_out!=orig: {len(odiv)}")
if oacc != facc:
    print(f"  o-f={[hex(v) for v in oacc if v not in facc][:12]}")
    print(f"  f-o={[hex(v) for v in facc if v not in oacc][:12]}")
# P2: e00 run-4096 u32 ceiling
raw2 = bytes([0x5A]) * 4096
st, blob2 = run(ORACLE, "enc", 0xe00, raw2, 0)
print(f"P2 blen={len(blob2)} blob={blob2.hex()}")
ds = int.from_bytes(blob2[1:5], "little"); bo = int.from_bytes(blob2[5:7], "little")
print(f"  ds={ds} bo={bo} br={blob2[9:bo].hex()}")
oacc2 = []
for v in range(256):
    mb = bytearray(blob2); mb[12] = v
    so, bo2 = run(ORACLE, "dec", 0xe00, bytes(mb), 4096)
    if so == "ok": oacc2.append(v)
print(f"P2 u-lowbyte: oracle({len(oacc2)}): {[hex(v) for v in oacc2][:30]}")
