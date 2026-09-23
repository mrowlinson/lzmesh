#!/usr/bin/env python3
"""Q14 runner: legs m / n / o (+o-analysis, 0 encodes). Rig oq.py, alg 0xE01."""
import sys, os, json, random, struct, math, re

SYS0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SYS0)
import oq  # noqa: E402

ALG = 0xE01
HERE = os.path.dirname(os.path.abspath(__file__))
Q11 = os.path.join(os.path.dirname(HERE), "q11", "Q11-ANSWERS.md")

def shuf(n, u, seed):
    r = random.Random(seed)
    a = [(i % u) + 1 for i in range(n)]
    r.shuffle(a)
    return bytes(a)

def stride(step, n, u, seed):
    r = random.Random(seed)
    a = sorted((i % u) + 1 for i in range(n))
    return bytes(a[(i * step) % n] for i in range(n))

def stair(k, seed):
    r = random.Random(seed)
    out = bytearray()
    for i in range(1, k + 1):
        L = 8 + 2 * i
        b = bytes(r.randrange(1, 45) for _ in range(L))
        out += b + b
    return bytes(out)

def period(T, n, u, seed):
    r = random.Random(seed)
    key = [r.randrange(1, u + 1) for _ in range(T)]
    return bytes(key[i % T] for i in range(n)), key

def deal(p, n, u, seed):
    r = random.Random(seed)
    a = sorted((i % u) + 1 for i in range(n))
    return bytes(a[(i * p) % n] for i in range(n))

def mut(data, seed, nm):
    r = random.Random(seed)
    a = bytearray(data)
    n = len(a)
    for _ in range(nm):
        a[r.randrange(n)] = r.randrange(1, 256)
    return bytes(a)

def entropy(syms):
    from collections import Counter
    c = Counter(syms)
    n = len(syms)
    return -sum(v / n * math.log2(v / n) for v in c.values())

def run_one(name, data, pred=""):
    blob = oq.encode(data, ALG)
    assert blob, name + " encode failed"
    st, ret, out = oq.verdict(blob, ALG, len(data))
    rt = (st == "ok" and out == data)
    tag = blob[0]
    rec = {"vec": name, "n": len(data), "u": len(set(data)), "out": len(blob),
           "tag": tag, "rt": rt, "pred": pred, "FULL": blob.hex()}
    if tag == 1:
        ds, bo, fo = struct.unpack_from("<IHH", blob, 1)
        modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", blob, fo)
        ib = blob[fo - 1] >> 3
        body = blob[9:-11]
        rec.update({"ds": ds, "bo": bo, "fo": fo, "modes": modes,
                    "m": [modes & 7, (modes >> 3) & 7, (modes >> 6) & 7, (modes >> 9) & 7],
                    "tc": tc, "lc": lc, "litc": litc, "dc": dc, "ib": ib,
                    "bodylen": len(body), "out-20": len(blob) - 20,
                    "carve_ok": len(body) == len(blob) - 20,
                    "fo_replay": fo + 10 + 1 == len(blob),
                    "end_ok": blob[fo + 10] == 0xFF, "save": len(data) + 6 - len(blob)})
    else:
        rec.update({"raw_ok": len(blob) == len(data) + 6})
    return rec

def show(recs):
    for r in recs:
        if r["tag"] == 1:
            print(f"{r['vec']} out={r['out']} modes={r['modes']:04x} m={''.join(map(str,r['m']))} "
                  f"tc={r['tc']} lc={r['lc']} litc={r['litc']} dc={r['dc']} bo={r['bo']} fo={r['fo']} "
                  f"ib={r['ib']} save={r['save']} rt={'ok' if r['rt'] else 'FAIL'} carve={'ok' if r['carve_ok'] else 'FAIL'}")
        else:
            print(f"{r['vec']} RAW out={r['out']} rt={'ok' if r['rt'] else 'FAIL'}")

def leg_m():
    n1bytes = shuf(512, 4, 7)
    vecs = [
        ("m1", n1bytes, "tc9..20"),
        ("m2", shuf(512, 6, 7), "tc6..14"),
        ("m3", shuf(512, 8, 99), "tc5..10 m2=0"),
        ("m4", shuf(512, 10, 7), "tc3..9 m2=0"),
        ("m5", shuf(512, 12, 7), "tc3..9 m2=0"),
        ("m6", shuf(512, 20, 7), "tc1..5"),
        ("m7", shuf(512, 24, 7), "tc1..5"),
        ("m8", shuf(512, 32, 7), "tc1..5"),
        ("m9", stride(37, 510, 44, 7), "tc30..40 m2=2"),
        ("m10", stride(7, 510, 44, 7), "tc10..40"),
        ("m11", stride(131, 510, 44, 7), "tc10..40"),
        ("m12", stair(10, 7), "tc~10 m2=0"),
        ("m13", stair(16, 7), "tc~16 m2=2"),
        ("m14", stair(20, 7), "tc~20 m2=2"),
        ("m15", stair(24, 7), "tc~24 m2=2"),
        ("m16", bytes(n1bytes), "dup m1"),
    ]
    recs = [run_one(n, d, p) for n, d, p in vecs]
    det = recs[0]["FULL"] == recs[15]["FULL"]
    print("DET m1==m16:", det)
    show(recs)
    json.dump(recs, open(os.path.join(HERE, "res_q14_m.json"), "w"), indent=1)
    print("wrote res_q14_m.json det=", det)

def leg_n():
    d1, k1 = period(51, 510, 44, 1)
    def pred(key, T):
        H = entropy(key)
        est = T * H + 120
        thr = 8 * T
        return f"H={H:.2f} est={est:.0f}b thr={thr} {'TAKEN' if est >= thr else 'KEPT'}"
    d2, k2 = period(51, 510, 16, 1)
    d3, k3 = period(51, 510, 64, 1)
    d4, k4 = period(51, 510, 44, 2)
    d5, k5 = period(40, 520, 44, 1)
    d6, k6 = period(64, 512, 44, 1)
    d7 = deal(10, 510, 44, 7)
    d8 = mut(d1, 5, 4)
    vecs = [("n1", d1, pred(k1, 51)), ("n2", d2, pred(k2, 51)),
            ("n3", d3, pred(k3, 51)), ("n4", d4, pred(k4, 51)),
            ("n5", d5, pred(k5, 40)), ("n6", d6, pred(k6, 64)),
            ("n7", d7, "h6-class TAKEN"), ("n8", d8, "TAKEN litc51..60")]
    recs = [run_one(n, d, p) for n, d, p in vecs]
    show(recs)
    for r in recs:
        print(f"  {r['vec']} pred[{r['pred']}] obs m1={r['m'][0] if r['tag']==1 else '-'} "
              f"litc={r.get('litc','-')}")
    json.dump(recs, open(os.path.join(HERE, "res_q14_n.json"), "w"), indent=1)
    print("wrote res_q14_n.json")

def leg_o_analysis():
    txt = open(Q11).read()
    fulls = re.findall(r"^FULL: ([0-9a-f]+)$", txt, re.M)
    heads = re.findall(r"^### (\w+) tag=(\d+) out=(\d+)", txt, re.M)
    print(f"FULLs={len(fulls)} heads={len(heads)}")
    m1eq2 = []
    for (name, tag, out), fh in zip(heads, fulls):
        b = bytes.fromhex(fh)
        assert len(b) == int(out), name
        if int(tag) == 1:
            ds, bo, fo = struct.unpack_from("<IHH", b, 1)
            modes = struct.unpack_from("<H", b, fo)[0]
            m1 = modes & 7
            m1eq2.append((name, m1))
    n2 = sum(1 for _, m in m1eq2 if m == 2)
    print("m1==2 count:", n2, [n for n, m in m1eq2 if m == 2])
    # carve check h1 + h6
    idx = {n: i for i, (n, _, _) in enumerate(heads)}
    out = {"m1eq2": n2, "m1list": m1eq2}
    for nm in ("h1", "h6"):
        b = bytes.fromhex(fulls[idx[nm]])
        m = re.search(rf"^### {nm} .*?^BODY\[\d+B\]: ([0-9a-f]+)$", txt, re.M | re.S)
        printed = m.group(1)
        true12 = b[9:-12].hex()
        true11 = b[9:-11].hex()
        out[nm] = {"printed==FULL[9:-12]": printed == true12,
                   "true_len==out-20": len(b[9:-11]) == len(b) - 20,
                   "dropped": f"{b[-12]:02x}"}
        print(nm, out[nm])
    json.dump(out, open(os.path.join(HERE, "res_q14_o_analysis.json"), "w"), indent=1)
    print("wrote res_q14_o_analysis.json")

def leg_o_fresh():
    recs = [run_one("o1", shuf(512, 8, 7), "k1-class"),
            run_one("o2", shuf(510, 44, 7), "h1-class")]
    show(recs)
    json.dump(recs, open(os.path.join(HERE, "res_q14_o.json"), "w"), indent=1)
    print("wrote res_q14_o.json")

if __name__ == "__main__":
    leg = sys.argv[1]
    {"m": leg_m, "n": leg_n, "o-analysis": leg_o_analysis, "o": leg_o_fresh}[leg]()
