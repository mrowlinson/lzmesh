import random, subprocess, os, json
# gap3dump: parity gap3_cli vs port_cli, then dump deep traces for 9 gaps + boundary cases.
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
GAP3 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/gap3_cli"
def gen_input(rng, size, pattern):
    if size == 0: return b""
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "random": return bytes(rng.randrange(256) for _ in range(size))
    if pattern == "textlike":
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
def dec_st(argv, sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    st = "ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash")
    return st, p.stdout, p.stderr.decode()
def enc(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
# --- parity on valids + mutants ---
import itertools
SDS = [(64,"period",4242),(1000,"sparse",4343),(4096,"textlike",4444),(1000,"run",4545),(4096,"alphabet",4646)]
n = bad = 0
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in SDS:
        raw = gen_input(random.Random(sd), size, pat)
        blob = enc(sel, raw)
        tests = [blob]
        rng = random.Random(99)
        for _ in range(6):
            mb = bytearray(blob); mb[rng.randrange(len(blob))] ^= (1 << rng.randrange(8))
            tests.append(bytes(mb))
        tests.append(blob[:len(blob)//2])
        for mb in tests:
            sp, bp, _ = dec_st(PORT, sel, mb, len(raw))
            sg, bg, _ = dec_st(GAP3, sel, mb, len(raw))
            n += 1
            if sp != sg or bp != bg:
                bad += 1
                print(f"PARITY-DIFF sel={hex(sel)} {size} {pat} p={sp} g={sg}")
print(f"parity: {n-bad}/{n} identical")
# --- e05/e09 blob identity ---
rawS = gen_input(random.Random(4343), 1000, "sparse")
b5 = enc(0xe05, rawS); b9 = enc(0xe09, rawS)
print(f"e05 blen={len(b5)} e09 blen={len(b9)} identical={b5==b9} b70: 0x{b5[70]:02x} 0x{b9[70]:02x}")
os.makedirs("gap3traces", exist_ok=True)
def save(sel, blob, olen, name):
    st, out, err = dec_st(GAP3, sel, blob, olen)
    open(f"gap3traces/{name}.log", "w").write(f"# st={st} outlen={len(out)}\n" + err)
    return st
# valids
save(0xe05, b5, 1000, "e05-valid"); save(0xe09, b9, 1000, "e09-valid")
rawA = gen_input(random.Random(4646), 4096, "alphabet")
bA = enc(0xe01, rawA)
save(0xe01, bA, 4096, "e01-valid")
# 9 gaps
for (pos, bit) in ((16,4),(23,4),(29,4)):
    mb = bytearray(bA); mb[pos] ^= (1 << bit)
    save(0xe01, bytes(mb), 4096, f"e01-gap-pos{pos}b{bit}")
for bit in (5,6,7):
    for sel, bb, tag in ((0xe05,b5,"e05"),(0xe09,b9,"e09")):
        mb = bytearray(bb); mb[70] ^= (1 << bit)
        save(sel, bytes(mb), 1000, f"{tag}-gap-pos70b{bit}")
# e05 pos70 full sweep table (oracle vs port + run)
print("e05 pos70: v run take o p")
for v in range(256):
    mb = bytearray(b5); mb[70] = v
    so, bo, _ = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
    sp, bp, _ = dec_st(PORT, 0xe05, bytes(mb), 1000)
    sg, bg, err = dec_st(GAP3, 0xe05, bytes(mb), 1000)
    run = take = "-"
    for l in err.splitlines():
        if l.startswith("G3 ti=16 "):
            p = dict(kv.split("=") for kv in l.split()[1:] if "=" in kv)
            run, take = p["run"], p["littake"]
    if so == "ok" or sp == "ok":
        print(f"0x{v:02x} run={run} take={take} o={so} p={sp}")
# boundary traces: run=24 (both ok) vs run=25 (o ref, p ok)
for v in range(256):
    mb = bytearray(b5); mb[70] = v
    sg, bg, err = dec_st(GAP3, 0xe05, bytes(mb), 1000)
    for l in err.splitlines():
        if l.startswith("G3 ti=16 "):
            p = dict(kv.split("=") for kv in l.split()[1:] if "=" in kv)
            if p["run"] in ("24","25"):
                save(0xe05, bytes(mb), 1000, f"e05-pos70-run{p['run']}-v{v:02x}")
                break
# e01 b16 boundary traces
for v in (0x6f, 0x7a, 0x7b, 0x7f, 0x80):
    mb = bytearray(bA); mb[16] = v
    save(0xe01, bytes(mb), 4096, f"e01-b16-{v:02x}")
print("dumped")
