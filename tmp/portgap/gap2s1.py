import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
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
rawA = gen_sparse(random.Random(4343), 1000); blobA = enc(0xe05, rawA)
print("e05 abs70: v run take o f")
for v in range(256):
    mb = bytearray(blobA); mb[70] = v
    so, bo, _ = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
    sf, bf, _ = dec_st(FIX, 0xe05, bytes(mb), 1000)
    st, _, err = dec_st(TOK, 0xe05, bytes(mb), 1000)
    run = take = "-"
    for l in err.splitlines():
        if l.startswith("T ti=16 "):
            p = dict(kv.split("=") for kv in l.split()[1:])
            run, take = p["run"], p["take"]
    mark = "" if (so == sf and (bo == bf if so == "ok" else True)) else "  <-- DIV"
    print(f"0x{v:02x} run={run} take={take} o={so} f={sf}{mark}")
