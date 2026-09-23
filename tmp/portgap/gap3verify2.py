import random, subprocess, os, json
# gap3verify2: (6) O=0 suspects + (7) valid-identity vs LANDED port_cli.
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PREV = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"  # fix#1 base for identity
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
    return ("ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash"), p.stdout)
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
ceil = json.load(open("gap3ceil2.json"))
tot6 = div6 = 0
for r in ceil:
    if "rmax" not in r or r.get("clean_n") not in (2, 3): continue
    raw = gen_input(random.Random(r["sd"]), 1000, "sparse"); blob = ence(0xe05, raw)
    div = 0
    for v in range(256):
        mb = bytearray(blob); mb[r["runbyte"]] = v
        so, bo = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
        sp, bp = dec_st(PORT, 0xe05, bytes(mb), 1000)
        tot6 += 1
        if not ((so == sp) and (bo == bp if so == "ok" else True)): div += 1; div6 += 1
    print(f"(6) O0-suspect sd={r['sd']} rb={r['runbyte']} divs={div}/256", flush=True)
print(f"(6) TOTAL divs={div6}/{tot6}")
sels = (0xe00, 0xe01, 0xe05, 0xe09); sizes = (0, 1, 7, 64, 100, 1000, 4096, 10000)
pats = ("run", "period", "alphabet", "random", "textlike", "sparse")
diff = tot = 0
for sel in sels:
    for si, size in enumerate(sizes):
        for pi, pat in enumerate(pats):
            raw = gen_input(random.Random(777 + si*131 + pi*17), size, pat)
            for enc_side in (ORACLE, PORT):
                p = subprocess.run([enc_side, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
                if p.returncode != 0: continue
                sp, bp = dec_st(PREV, sel, p.stdout, len(raw))
                sf, bf = dec_st(PORT, sel, p.stdout, len(raw))
                tot += 1
                if not ((sp == sf) and (bp == bf if sp == "ok" else True)):
                    diff += 1; print(f"VALID-DIFF sel={hex(sel)} size={size} pat={pat}")
print(f"(7) valid identity: {tot-diff}/{tot} identical landed-vs-fix1base")
