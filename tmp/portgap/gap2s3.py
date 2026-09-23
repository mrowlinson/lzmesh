import random, subprocess, os
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_sparse(rng, size):
    b = bytearray(size)
    for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
    return bytes(b)
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
def trace(sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([TOK, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    d = {}
    for l in p.stderr.decode().splitlines():
        if l.startswith("T "):
            kv = dict(x.split("=") for x in l.split()[1:])
            d[int(kv["ti"])] = (kv["run"], kv["take"], kv["wblk"], kv["litused"])
    return p.returncode, d
raw = gen_sparse(random.Random(4343), 1000); blob = enc(0xe05, raw)
bo = int.from_bytes(blob[5:7], "little")
rc0, base = trace(0xe05, blob, 1000)
print(f"blen={len(blob)} bo={bo} ntok={len(base)} rc0={rc0}")
for pos in range(9, bo):
    ch = {}
    for v in (0x00, 0xff):
        mb = bytearray(blob); mb[pos] = v
        rc, d = trace(0xe05, bytes(mb), 1000)
        diff = [ti for ti in set(base) | set(d) if base.get(ti) != d.get(ti)]
        ch[v] = (rc, diff[:6], len(d))
    print(f"pos={pos} orig=0x{blob[pos]:02x} v00_rc={ch[0][0]}_ntok={ch[0][2]}_diff={ch[0][1]} vff_rc={ch[255][0]}_ntok={ch[255][2]}_diff={ch[255][1]}")
