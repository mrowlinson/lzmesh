import random, subprocess, os, concurrent.futures, json
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
FIXDBG = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fixdbg_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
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
        return ("timeout", b"", b"")
    if p.returncode == 0: return ("ok", p.stdout, p.stderr)
    if p.returncode == 10: return ("refused", b"", p.stderr)
    return ("crash", b"", p.stderr)
fresh = []
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in [(64, "period", 4242), (1000, "sparse", 4343), (4096, "textlike", 4444), (1000, "run", 4545), (4096, "alphabet", 4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        st, blob, _ = run(ORACLE, "enc", sel, raw, 0)
        if st == "ok": fresh.append((sel, size, pat, raw, blob))
muts = []
for bi, (sel, size, pat, raw, blob) in enumerate(fresh):
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            muts.append((bi, sel, size, pat, len(raw), pos, bit, bytes(mb)))
def one(m):
    bi, sel, size, pat, olen, pos, bit, mb = m
    so, bo, _ = run(ORACLE, "dec", sel, mb, olen)
    sf, bf, _ = run(FIX, "dec", sel, mb, olen)
    ok = (so == sf) and (bo == bf if so == "ok" else True)
    return (ok, so, sf, len(bo) if so == "ok" else -1, bo == fresh[bi][3] if so == "ok" else None)
gaps = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for m, (ok, so, sf, olen, match) in zip(muts, ex.map(one, muts)):
        if not ok:
            bi, sel, size, pat, olen0, pos, bit, mb = m
            gaps.append({"bi": bi, "sel": hex(sel), "size": size, "pat": pat, "pos": pos, "bit": bit, "o": so, "f": sf, "olen": olen, "match": match})
json.dump(gaps, open("gaps2.json", "w"))
print(f"gaps={len(gaps)}")
import collections
c = collections.Counter((g["sel"], g["size"], g["pat"], g["o"], g["f"]) for g in gaps)
for k, v in c.most_common(20): print(v, k)
# trace one gap per bucket
seen = set()
for g in gaps:
    key = (g["sel"], g["size"], g["pat"])
    if key in seen: continue
    seen.add(key)
    bi = g["bi"]
    sel, size, pat, raw, blob = fresh[bi]
    mb = bytearray(blob); mb[g["pos"]] ^= (1 << g["bit"])
    sf, bf, err = run(FIXDBG, "dec", sel, bytes(mb), len(raw))
    lines = err.decode().strip().splitlines()[:4]
    print(f"{key} pos={g['pos']} bit={g['bit']} blen={len(blob)} match_orig={g['match']} trace={lines}")
