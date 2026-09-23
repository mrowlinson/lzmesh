import random, subprocess, os
DBG = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/dbg_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    assert p.returncode == 0
    return p.stdout
def dec_dbg(sel, blob, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([DBG, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, p.stderr.decode()
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
# case B mutants: byte30 in {0x00(valid-per-oracle,port-rejects),0x02,0x04,0x01(port-accepts)}
sel, size, pat, pos = 0xe01, 64, "period", 30
raw = gen_input(random.Random(seed(2, 1)), size, pat)
blob = enc(sel, raw)
for v in (0x01, 0x00, 0x02, 0x04, 0x08):
    mb = bytearray(blob); mb[pos] = v
    rc, err = dec_dbg(sel, bytes(mb), len(raw))
    print(f"caseB b30=0x{v:02x} rc={rc} trace={err.strip().splitlines()[:6]}")
# case A mutants: byte12 in {0xe4(port-accepts),0xe5,0xf0,0xfc,0xfd(port+oracle reject)}
sel, size, pat, pos = 0xe00, 1000, "run", 12
raw = gen_input(random.Random(seed(3, 0)), size, pat)
blob = enc(sel, raw)
for v in (0xe4, 0xe5, 0xf0, 0xfc, 0xfd):
    mb = bytearray(blob); mb[pos] = v
    rc, err = dec_dbg(sel, bytes(mb), len(raw))
    print(f"caseA b12=0x{v:02x} rc={rc} trace={err.strip().splitlines()[:6]}")
