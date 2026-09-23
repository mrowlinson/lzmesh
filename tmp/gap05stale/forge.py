#!/usr/bin/env python3
"""forge: flip pad/data bits, ask Apple decoder (oracle). Own harness only."""
import json, sys
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

def get_cell_bytes(corp, seed, level_tag, N=60000):
    alg = {"L00": 0xE00, "L01": 0xE01, "L05": 0xE05, "L09": 0xE09}[level_tag]
    data = GENS[corp](N, seed)
    e = enc_bytes(data, alg)
    return data, e, alg

def lane_info(enc, bi):
    blocks, ok, _ = walk(enc)
    b = blocks[bi]
    assert b["tag"] == 1
    pb = parse_comp(enc, b)
    ab = analyze_block(enc, pb)
    assert ab["decode"] == "ok", ab["decode"]
    s = b["start"]; bso = pb["bso"]
    starts = []
    a = 0
    for L in pb["lanes"]:
        starts.append(a); a += L
    return pb, ab, s, bso, starts

def flip(enc, absoff, bit):
    e = bytearray(enc)
    e[absoff] ^= (1 << bit)
    return bytes(e)

def trial(corp, seed, lv, bi, lane, mode):
    data, enc, alg = get_cell_bytes(corp, seed, lv)
    pb, ab, s, bso, starts = lane_info(enc, bi)
    ld = [d for d in ab["lanes_detail"] if d["lane"] == lane][0]
    L, C, k = ld["L"], ld["C"], ld["k"]
    assert L > 0 and k > 0, "need k>0 lane"
    absoff = s + bso + starts[lane] + L - 1
    m = C % 8  # == 8-k; bit C sits at position m
    assert m == 8 - k
    if mode == "pad1zero":
        assert ((enc[absoff] >> m) & 1) == 1
        forged = flip(enc, absoff, m)
    elif mode == "padzero":
        forged = bytearray(enc); forged[absoff] &= (1 << m) - 1; forged = bytes(forged)
    elif mode == "dataflip":
        forged = flip(enc, absoff, m - 1)  # bit C-1, last data bit
    elif mode == "padset":
        assert ((enc[absoff] >> m) & 1) == 0
        forged = flip(enc, absoff, m)  # 0->1 in zero pad
    else:
        raise ValueError(mode)
    r, d = dec_bytes(forged, len(data), alg)
    if r == len(data) and d == data:
        return "IDENTICAL"
    elif r == 0:
        return "REJECT-0"
    else:
        # count correct prefix bytes
        n = 0
        for a, bb in zip(d, data):
            if a == bb: n += 1
            else: break
        return f"DIFF-ret{r}-pre{n}"

if __name__ == "__main__":
    ev = json.load(open("EVENTS.json"))
    import collections
    # F1: pad1zero on ~24 diverse pad=1 events
    picks = [e for e in ev if e["pad"] == 1]
    # stratify by level/corp
    seen = collections.Counter(); f1 = []
    for e in picks:
        key = (e["level"], e["corp"])
        if seen[key] < 2:
            seen[key] += 1; f1.append(e)
    print(f"== F1 pad1zero x{len(f1)} (expect IDENTICAL if pad) ==")
    c1 = collections.Counter()
    for e in f1:
        r = trial(e["corp"], e["seed"], e["level"], e["bi"], e["lane"], "pad1zero")
        c1[r.split('-')[0]] += 1
        print(f"  {e['corp']}-S{e['seed']}-{e['level']} bi={e['bi']} lane={e['lane']} k={e['k']} -> {r}")
    print("F1 census:", dict(c1))
    # F2: padzero on all multibit
    multi = [e for e in ev if e["pad"] != 1]
    print(f"== F2 padzero-multibit x{len(multi)} (expect IDENTICAL) ==")
    c2 = collections.Counter()
    for e in multi:
        r = trial(e["corp"], e["seed"], e["level"], e["bi"], e["lane"], "padzero")
        c2[r.split('-')[0]] += 1
        print(f"  {e['corp']}-S{e['seed']}-{e['level']} bi={e['bi']} lane={e['lane']} k={e['k']} pad={e['pad']} -> {r}")
    print("F2 census:", dict(c2))
    # F3/F4: controls on clean k>0 lanes (first 12 found in logs)
    import glob
    clean = []
    for p in sorted(glob.glob("logs/cell-*.json")):
        l = json.load(open(p))
        for b in l.get("blocks", []):
            if b.get("tag") != 1: continue
            for ld in b.get("lanes_detail") or []:
                if ld["L"] > 0 and ld["k"] > 0 and not ld["event"]:
                    clean.append((l["corp"], l["seed"], l["level"], b["bi"], ld["lane"]))
        if len(clean) >= 12: break
    clean = clean[:12]
    print(f"== F3 dataflip x{len(clean)} (expect DIFF/REJECT) ==")
    c3 = collections.Counter()
    for (corp, seed, lv, bi, lane) in clean:
        r = trial(corp, seed, lv, bi, lane, "dataflip")
        c3[r.split('-')[0]] += 1
        print(f"  {corp}-S{seed}-{lv} bi={bi} lane={lane} -> {r}")
    print("F3 census:", dict(c3))
    print(f"== F4 padset(0->1) x{len(clean)} (expect IDENTICAL if decoder ignores pads) ==")
    c4 = collections.Counter()
    for (corp, seed, lv, bi, lane) in clean:
        r = trial(corp, seed, lv, bi, lane, "padset")
        c4[r.split('-')[0]] += 1
        print(f"  {corp}-S{seed}-{lv} bi={bi} lane={lane} -> {r}")
    print("F4 census:", dict(c4))
