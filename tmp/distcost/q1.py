#!/usr/bin/env python3
"""Q1: near-vs-far equal-length matches. Zeros filler, 3 plants.
Usage: python3 q1.py  (runs sweep, writes q1_results.tsv)
"""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from walk import walk, parse_footer
from extract import extract_stream

def make_P(seed, L):
    P = bytearray()
    for i in range(L):
        v = (0xA0 + seed * 37 + i * 13) % 256
        if v == 0:
            v = 0x5A
        P.append(v)
    # avoid accidental 9-zero-run inside P (none, all nonzero) and ensure last byte nonzero
    return bytes(P)

def run_case(p0, p1, p2, L, seed, tag):
    N = p2 + L + 1 + 200
    base = bytearray(N)
    P = make_P(seed, L)
    terms = [0x11, 0x22, 0x33]
    for pos, term in [(p0, terms[0]), (p1, terms[1]), (p2, terms[2])]:
        base[pos:pos+L] = P
        base[pos+L] = term
    # ensure byte before each plant is zero (filler) and P[0] nonzero (no back-ext)
    assert base[p0-1] == 0 and base[p1-1] == 0 and base[p2-1] == 0
    assert P[0] != 0
    fn = f"q1_{tag}"
    open(fn + ".bin", "wb").write(bytes(base))
    r = subprocess.run(["./enc", fn + ".bin", fn + ".lz", "0xE05", "enc"],
                       capture_output=True, text=True, cwd=os.path.dirname(__file__) or ".")
    if "out=0" in r.stderr:
        return dict(tag=tag, err="encode-fail", detail=r.stderr.strip())
    enc = open(os.path.join(os.path.dirname(__file__) or ".", fn + ".lz"), "rb").read()
    blocks, tpos, ok, msg = walk(enc)
    if not ok:
        return dict(tag=tag, err="walk-fail", detail=msg)
    if len(blocks) != 1 or blocks[0]['tag'] != 1:
        return dict(tag=tag, err="not-single-comp",
                    detail=f"nblocks={len(blocks)} tags={[b['tag'] for b in blocks]} enclen={len(enc)}")
    f = parse_footer(enc, blocks[0])
    if any(m == 2 for m in f['modes']):
        return dict(tag=tag, err="huffman", detail=f"modes={f['modes']} counts={f['token_count']},{f['length_count']},{f['literal_count']},{f['distance_count']}")
    try:
        allinfos, gout, recent = extract_stream(os.path.join(os.path.dirname(__file__) or ".", fn + ".lz"))
    except Exception as e:
        return dict(tag=tag, err="extract-fail", detail=str(e))
    b, f2, infos, dbg = allinfos[0]
    if dbg['out'] != dbg['expect'] or dbg['lit_cur'] != dbg['lits'] or dbg['len_cur'] != dbg['lens'] or dbg['dist_cur'] != dbg['dsyms']:
        return dict(tag=tag, err="replay-imbalance", detail=str(dbg))
    # find query token at p2 and sanity token at p1
    q = [i for i in infos if i['match_pos'] == p2]
    s = [i for i in infos if i['match_pos'] == p1]
    if len(q) != 1:
        return dict(tag=tag, err="query-not-found",
                    detail=f"nmpos-p2={len(q)} all={[(i['match_pos'],i['match_len'],i['distance']) for i in infos]}")
    q = q[0]
    d_near, d_far = p2 - p1, p2 - p0
    taken = q['distance']
    verdict = "NEAR" if taken == d_near else ("FAR" if taken == d_far else f"OTHER({taken})")
    return dict(tag=tag, p0=p0, p1=p1, p2=p2, L=L, d_near=d_near, d_far=d_far,
                taken=taken, verdict=verdict, mlen=q['match_len'], newd=q['new_dist'],
                sel=q['sel'], sym=q['sym'], sb=q['sb'], suf=q['suffix'],
                tc=f['token_count'], lc=f['length_count'], litc=f['literal_count'],
                dc=f['distance_count'], modes=f['modes'],
                p1tok=(f"mpos={s[0]['match_pos']} len={s[0]['match_len']} d={s[0]['distance']}" if len(s)==1 else f"NMATCH-{len(s)}"))

if __name__ == "__main__":
    D = os.path.dirname(__file__) or "."
    # Sweep A: fixed near=1000, L=20, far across scales
    cases = []
    L = 20
    p0 = 1000
    near = 1000
    for far in [1200, 1500, 2040, 2041, 2042, 3000, 4088, 4089, 4090,
                5000, 8184, 8185, 8186, 10000, 16376, 16377, 16378, 20000, 32761, 50000, 65529, 100000]:
        p2 = p0 + far
        p1 = p2 - near
        cases.append((p0, p1, p2, L, f"A-far{far}"))
    # Sweep A2: small near, far across first boundaries
    for far in [300, 500, 1016, 1017, 1018, 1500, 2041, 5000]:
        near2 = 100
        p2 = p0 + far
        p1 = p2 - near2
        cases.append((p0, p1, p2, L, f"A2-n100-far{far}"))
    # Sweep B: straddle each boundary, near/close pair (near=bound-1... actually near just below, far just above)
    for bound in [1017, 2041, 4089, 8185, 16377, 32761, 65529]:
        # near = bound-2 (below), far = bound+2 (above)? distances from p2
        p2b = 70000
        p0b = p0
        # use p0 fixed, p2 fixed, p1 = p2-near; far = p2-p0 fixed by p2. Instead vary both:
        # simpler: p0=1000, far=bound+2 -> p2=1000+far, near=bound-2 -> p1=p2-near
        far = bound + 30
        p2 = p0 + far
        p1 = p2 - (bound - 30)
        if p1 <= p0 + 50:
            continue
        cases.append((p0, p1, p2, L, f"B-b{bound}"))
    # Sweep C: same-bucket close pairs (far-near small, same sb)
    for (near_c, far_c) in [(1500, 1600), (3000, 3100), (5000, 5100), (10000, 10100), (20000, 20100)]:
        p2 = p0 + far_c
        p1 = p2 - near_c
        cases.append((p0, p1, p2, L, f"C-n{near_c}-f{far_c}"))
    # Sweep D: scale ladder from task (1000 vs 5000 vs 20000 vs 100000): pairwise
    for (near_d, far_d) in [(1000, 5000), (1000, 20000), (1000, 100000), (5000, 20000), (5000, 100000), (20000, 100000)]:
        p2 = p0 + far_d
        p1 = p2 - near_d
        cases.append((p0, p1, p2, L, f"D-n{near_d}-f{far_d}"))
    # Sweep E: L sensitivity at fixed pair
    for Le in [12, 16, 24, 32, 48, 64]:
        far_e, near_e = 5000, 1000
        p2 = p0 + far_e
        p1 = p2 - near_e
        cases.append((p0, p1, p2, Le, f"E-L{Le}"))
    hdr = ["tag", "p0", "p1", "p2", "L", "d_near", "d_far", "taken", "verdict",
           "mlen", "newd", "sel", "sym", "sb", "suf", "tc", "lc", "litc", "dc", "modes", "p1tok", "err", "detail"]
    rows = []
    for (p0c, p1c, p2c, Lc, tagc) in cases:
        if p1c - p0c < 50 or p2c - p1c < 30:
            print(f"{tagc}: SKIP overlap gap1={p1c-p0c} gap2={p2c-p1c}")
            continue
        r = run_case(p0c, p1c, p2c, Lc, 7, tagc)
        rows.append(r)
        if "err" in r:
            print(f"{tagc}: ERROR {r['err']} {r.get('detail','')}")
        else:
            print(f"{tagc}: near={r['d_near']} far={r['d_far']} L={r['L']} -> taken={r['taken']} {r['verdict']} mlen={r['mlen']} newd={r['newd']} sel={r['sel']} sym={r['sym']} sb={r['sb']} suf={r['suf']} tc={r['tc']} lc={r['lc']} litc={r['litc']} dc={r['dc']} p1[{r['p1tok']}]")
    import csv
    with open(os.path.join(D, "q1_results.tsv"), "w") as fo:
        w = csv.DictWriter(fo, fieldnames=hdr, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"wrote {len(rows)} rows")
