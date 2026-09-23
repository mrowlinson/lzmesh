import random, subprocess, os
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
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
    assert p.returncode == 0
    return p.stdout
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
def sweep(sel, raw, blob, pos, olen, tag):
    oacc, facc, odiv = [], [], []
    for v in range(256):
        mb = bytearray(blob); mb[pos] = v
        so, bo = run(ORACLE, "dec", sel, bytes(mb), olen)
        sf, bf = run(FIX, "dec", sel, bytes(mb), olen)
        if so == "ok":
            oacc.append(v)
            if bo != raw: odiv.append(v)
        if sf == "ok": facc.append(v)
    print(f"{tag}: oracle({len(oacc)}) fix({len(facc)}) odiv={len(odiv)}")
    print(f"  o-acc: {[hex(v) for v in oacc][:40]}")
    print(f"  f-acc: {[hex(v) for v in facc][:40]}")
rawA = gen_sparse(random.Random(4343), 1000)
blobA = enc(0xe05, rawA)
sweep(0xe05, rawA, blobA, 70, 1000, "e05-br61")
rawB = gen_alpha(random.Random(4646), 4096)
blobB = enc(0xe01, rawB)
sweep(0xe01, rawB, blobB, 16, 4096, "e01-b16")
