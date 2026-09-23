import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def gen_alpha(rng, size):
    k = rng.choice([2, 4, 16, 256])
    a = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(a) for _ in range(size))
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
def dec_st(argv, sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash"), p.stdout, p.stderr.decode())
# (a) e00 sparse-1000 full posxbit residue vs FIX
raw0 = gen_sparse(random.Random(4343), 1000); blob0 = enc(0xe00, raw0)
print(f"e00 blen={len(blob0)} ds={int.from_bytes(blob0[1:5],'little')}")
ndiv = 0
for pos in range(len(blob0)):
    for bit in range(8):
        mb = bytearray(blob0); mb[pos] ^= (1 << bit)
        so, bo, _ = dec_st(ORACLE, 0xe00, bytes(mb), 1000)
        sf, bf, _ = dec_st(FIX, 0xe00, bytes(mb), 1000)
        if not (so == sf and (bo == bf if so == "ok" else True)):
            ndiv += 1
            if ndiv <= 25:
                print(f"  DIV pos={pos} bit={bit} o={so} f={sf}")
print(f"e00 full-flip divs={ndiv}")
# (b) e01-b16 full table
rawB = gen_alpha(random.Random(4646), 4096); blobB = enc(0xe01, rawB)
print(f"e01 blen={len(blobB)} b16orig=0x{blobB[16]:02x}")
print("v ti0run ti5(litused,run,take,wblk) o f")
for v in range(256):
    mb = bytearray(blobB); mb[16] = v
    so, bo, _ = dec_st(ORACLE, 0xe01, bytes(mb), 4096)
    sf, bf, _ = dec_st(FIX, 0xe01, bytes(mb), 4096)
    st, _, err = dec_st(TOK, 0xe01, bytes(mb), 4096)
    d = {}
    for l in err.splitlines():
        if l.startswith("T "):
            p = dict(kv.split("=") for kv in l.split()[1:])
            d[int(p["ti"])] = p
    t0 = d.get(0, {}).get("run", "-")
    t5 = d.get(5)
    t5s = f"lu={t5['litused']} r={t5['run']} t={t5['take']} w={t5['wblk']}" if t5 else "DIED-EARLY"
    mark = "" if (so == sf and (bo == bf if so == "ok" else True)) else "  <-- DIV"
    print(f"0x{v:02x} t0r={t0} {t5s} o={so} f={sf}{mark}")
