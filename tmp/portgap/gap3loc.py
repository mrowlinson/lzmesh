import random, subprocess, os, concurrent.futures, json
# gap3loc: pinpoint the 9 dg2 residue gaps (sel,size,pat,pos,bit) with narrow scan.
# Regenerates verify2's 20 fresh blobs, keeps blen matches, flips+truncs each.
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
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
fresh = []
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in [(64,"period",4242),(1000,"sparse",4343),(4096,"textlike",4444),(1000,"run",4545),(4096,"alphabet",4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        st, blob = run(ORACLE, "enc", sel, raw, 0)
        if st == "ok": fresh.append((sel, size, pat, raw, blob))
print(f"blobs={len(fresh)}")
for (sel, size, pat, raw, blob) in fresh:
    print(f"  sel={hex(sel)} size={size} pat={pat} blen={len(blob)}")
targets = [(sel, size, pat, raw, blob) for (sel, size, pat, raw, blob) in fresh
           if (sel == 0xe01 and len(blob) == 2122) or (sel in (0xe05, 0xe09) and len(blob) == 90)]
print(f"targets={len(targets)}")
muts = []
for (sel, size, pat, raw, blob) in targets:
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            muts.append((sel, size, pat, len(raw), bytes(mb), f"pos{pos}b{bit}"))
    n = len(blob)
    cuts = range(n) if n <= 300 else list(range(0, n, max(1, n // 150))) + [n-2, n-1]
    for c in cuts:
        muts.append((sel, size, pat, len(raw), blob[:c], f"trunc{c}"))
print(f"mutants={len(muts)}")
def mut_one(m):
    sel, size, pat, olen, mb, tag = m
    so, bo = run(ORACLE, "dec", sel, mb, olen)
    sp, bp = run(PORT, "dec", sel, mb, olen)
    ok = (so == sp) and (bo == bp if so == "ok" else True)
    return (ok, so, sp, (bo == bp) if so == "ok" and sp == "ok" else None)
gaps = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for i, (ok, so, sp, beq) in enumerate(ex.map(mut_one, muts)):
        if not ok:
            sel, size, pat, olen, mb, tag = muts[i]
            gaps.append({"sel": hex(sel), "size": size, "pat": pat, "tag": tag,
                         "blen": len(mb), "o": so, "p": sp, "byteeq": beq})
            print(f"GAP {hex(sel)} {size} {pat} {tag} blen={len(mb)} o={so} p={sp}")
print(f"gaps={len(gaps)}")
json.dump(gaps, open("gap3loc.json", "w"), indent=1)
