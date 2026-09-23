import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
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
    return p.stdout
def run_t(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([TOK, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, p.stderr.decode().strip().splitlines()
rawA = gen_sparse(random.Random(4343), 1000)
blobA = enc(0xe05, rawA)
for v in (0x15, 0x16):
    mb = bytearray(blobA); mb[70] = v
    rc, lines = run_t(0xe05, bytes(mb), 1000)
    print(f"e05 br61=0x{v:02x} rc={rc}")
    for l in lines[-4:]: print(f"   {l}")
rawB = gen_alpha(random.Random(4646), 4096)
blobB = enc(0xe01, rawB)
for v in (0x7a, 0x7b):
    mb = bytearray(blobB); mb[16] = v
    rc, lines = run_t(0xe01, bytes(mb), 4096)
    print(f"e01 b16=0x{v:02x} rc={rc}")
    tl = [l for l in lines if l.startswith("T ")]
    # print first 3 and last 4 token lines
    for l in (tl[:3] + ["..."] + tl[-4:]): print(f"   {l}")
