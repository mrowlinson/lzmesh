import random, subprocess, os, json, collections
# gap3verify: fast checks of fix2_cli (dg1 + gaps2 + residue + boundaries + valids).
FIX2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix2_cli"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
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
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
# (1) dg1 40 vs FIX2
closed = byteexact = 0
for line in open("dg1/findings-decgap.jsonl"):
    g = json.loads(line)
    sel = int(g["selector"], 16); size = g["size"]; pat = g["pattern"]
    raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
    blob = ence(sel, raw)
    mut = g["mut"]
    pos = int(mut[4:].split("x")[0]); fx = int(mut.split("x")[1], 16)
    mb = bytearray(blob); mb[pos] ^= fx
    so, bo = dec_st(ORACLE, sel, bytes(mb), len(raw))
    sp, bp = dec_st(FIX2, sel, bytes(mb), len(raw))
    ok = (so == sp) and (bo == bp if so == "ok" else True)
    closed += ok
    byteexact += (so == "ok" and sp == "ok" and bo == bp)
    if not ok: print(f"DG1-OPEN {g['selector']} {size} {pat} {mut} o={so} p={sp}")
print(f"(1) dg1-vs-fix2: closed={closed}/40 byte_exact={byteexact}")
# (2) gaps2 835 vs FIX2
SD = {(64,"period"):4242,(1000,"sparse"):4343,(4096,"textlike"):4444,(1000,"run"):4545,(4096,"alphabet"):4646}
gaps = json.load(open("gaps2.json"))
c = collections.Counter(); blobs = {}
for g in gaps:
    sel = int(g["sel"], 16); size = g["size"]; pat = g["pat"]
    k = (sel, size, pat)
    if k not in blobs:
        raw = gen_input(random.Random(SD[(size, pat)]), size, pat)
        blobs[k] = (raw, ence(sel, raw))
    raw, blob = blobs[k]
    mb = bytearray(blob); mb[g["pos"]] ^= (1 << g["bit"])
    so, bo = dec_st(ORACLE, sel, bytes(mb), len(raw))
    sp, bp = dec_st(FIX2, sel, bytes(mb), len(raw))
    c[(so, sp, (bo == bp if so == "ok" and sp == "ok" else None))] += 1
    if not ((so == sp) and (bo == bp if so == "ok" else True)):
        print(f"GAPS2-OPEN {g['sel']} {size} {pat} pos{g['pos']}b{g['bit']} o={so} p={sp}")
print("(2) gaps2-vs-fix2:", dict(c))
# (3) 9 residue vs FIX2
nine = [(0xe01,4096,"alphabet",4646,16,4),(0xe01,4096,"alphabet",4646,23,4),(0xe01,4096,"alphabet",4646,29,4),
        (0xe05,1000,"sparse",4343,70,5),(0xe05,1000,"sparse",4343,70,6),(0xe05,1000,"sparse",4343,70,7),
        (0xe09,1000,"sparse",4343,70,5),(0xe09,1000,"sparse",4343,70,6),(0xe09,1000,"sparse",4343,70,7)]
nclosed = 0
for sel, size, pat, sd, pos, bit in nine:
    raw = gen_input(random.Random(sd), size, pat); blob = ence(sel, raw)
    mb = bytearray(blob); mb[pos] ^= (1 << bit)
    so, bo = dec_st(ORACLE, sel, bytes(mb), len(raw))
    sp, bp = dec_st(FIX2, sel, bytes(mb), len(raw))
    ok = (so == sp) and (bo == bp if so == "ok" else True)
    nclosed += ok
    print(f"  RES {hex(sel)} {pat} pos{pos}b{bit} o={so} p={sp} {'CLOSED' if ok else 'OPEN'}")
print(f"(3) residue-vs-fix2: closed={nclosed}/9")
# (4) e05 pos70 + e01 b16 full sweeps vs FIX2
rawS = gen_input(random.Random(4343), 1000, "sparse"); b5 = ence(0xe05, rawS)
div = 0
for v in range(256):
    mb = bytearray(b5); mb[70] = v
    so, bo = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
    sp, bp = dec_st(FIX2, 0xe05, bytes(mb), 1000)
    if not ((so == sp) and (bo == bp if so == "ok" else True)):
        div += 1; print(f"  E05-DIV v=0x{v:02x} o={so} p={sp}")
print(f"(4a) e05-pos70 sweep divs={div}/256")
rawA = gen_input(random.Random(4646), 4096, "alphabet"); bA = ence(0xe01, rawA)
div = 0
for v in range(256):
    mb = bytearray(bA); mb[16] = v
    so, bo = dec_st(ORACLE, 0xe01, bytes(mb), 4096)
    sp, bp = dec_st(FIX2, 0xe01, bytes(mb), 4096)
    if not ((so == sp) and (bo == bp if so == "ok" else True)):
        div += 1; print(f"  E01-DIV v=0x{v:02x} o={so} p={sp}")
print(f"(4b) e01-b16 sweep divs={div}/256")
# (5) 81 ceiling boundaries (R and R+1 clean vals) vs FIX2
ceil = json.load(open("gap3ceil2.json"))
nmatch = ntot = 0
for r in ceil:
    if "rmax" not in r or r.get("clean_n") != 255: continue
    raw = gen_input(random.Random(r["sd"]), 1000, "sparse"); blob = ence(0xe05, raw)
    for v in range(256):
        mb = bytearray(blob); mb[r["runbyte"]] = v
        so, bo = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
        sp, bp = dec_st(FIX2, 0xe05, bytes(mb), 1000)
        ntot += 1
        if (so == sp) and (bo == bp if so == "ok" else True): nmatch += 1
        else: print(f"  CEIL-DIV sd={r['sd']} v=0x{v:02x} o={so} p={sp}")
print(f"(5) ceiling-sweeps: match={nmatch}/{ntot}")
# (6) O=0 suspects full-runbyte sweeps vs FIX2
for r in ceil:
    if "rmax" not in r or r.get("clean_n") not in (2, 3): continue
    raw = gen_input(random.Random(r["sd"]), 1000, "sparse"); blob = ence(0xe05, raw)
    div = 0
    for v in range(256):
        mb = bytearray(blob); mb[r["runbyte"]] = v
        so, bo = dec_st(ORACLE, 0xe05, bytes(mb), 1000)
        sp, bp = dec_st(FIX2, 0xe05, bytes(mb), 1000)
        if not ((so == sp) and (bo == bp if so == "ok" else True)): div += 1
    print(f"(6) O0-suspect sd={r['sd']} rb={r['runbyte']} divs={div}/256")
# (7) valid-192 identity fix2 vs port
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
                sp, bp = dec_st(PORT, sel, p.stdout, len(raw))
                sf, bf = dec_st(FIX2, sel, p.stdout, len(raw))
                tot += 1
                if not ((sp == sf) and (bp == bf if sp == "ok" else True)):
                    diff += 1; print(f"VALID-DIFF sel={hex(sel)} size={size} pat={pat}")
print(f"(7) valid identity: {tot-diff}/{tot} identical fix2-vs-port")
