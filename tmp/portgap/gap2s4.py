import random, subprocess, os, json
TOK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/tok_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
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
def dec_st(argv, sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash"), p.stdout, p.stderr.decode())
SD = {(64,"period"):4242,(1000,"sparse"):4343,(4096,"textlike"):4444,(1000,"run"):4545,(4096,"alphabet"):4646}
gaps = json.load(open("gaps2.json"))
print(f"total={len(gaps)}")
blobs = {}
def getblob(sel,size,pat):
    k=(sel,size,pat)
    if k not in blobs:
        raw = gen_input(random.Random(SD[(size,pat)]), size, pat)
        p = subprocess.run([ORACLE,"enc",format(sel,"x")], input=raw, stdout=subprocess.PIPE, timeout=20)
        blobs[k]=(raw,p.stdout)
    return blobs[k]
import collections
c = collections.Counter()
open_rows = []
for g in gaps:
    sel=int(g["sel"],16); size=g["size"]; pat=g["pat"]
    raw,blob = getblob(sel,size,pat)
    mb=bytearray(blob); mb[g["pos"]] ^= (1<<g["bit"])
    so,bo,_ = dec_st(ORACLE,sel,bytes(mb),len(raw))
    sf,bf,_ = dec_st(FIX,sel,bytes(mb),len(raw))
    ok = (so==sf and (bo==bf if so=="ok" else True))
    c[(so,sf)] += 1
    if not ok:
        st,_,err = dec_st(TOK,sel,bytes(mb),len(raw))
        lines=[l for l in err.splitlines() if l.startswith("T ")]
        last = lines[-1] if lines else "NONE"
        open_rows.append((g["sel"],size,pat,g["pos"],g["bit"],so,sf,last))
print(dict(c))
print(f"still_open={len(open_rows)}")
for r in open_rows[:60]:
    print(r)
json.dump(open_rows, open("gap2s4-open.json","w"))
