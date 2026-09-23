#!/usr/bin/env python3
"""Q2: shorter-near vs longer-far. Find indifference (flip) points.
Layout: p0: P_long[0:Lf]+termA; p1: P_long[0:Ln]+termB(!=P_long[Ln]); p2: P_long[0:Lf]+termC.
At p2: far len Lf, near len Ln."""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from walk import walk, parse_footer
from extract import extract_stream
from q1 import make_P

def run_case(p0, p1, p2, Ln, Lf, seed, tag):
    assert Lf >= Ln
    N = p2 + Lf + 1 + 200
    base = bytearray(N)
    Plong = make_P(seed, Lf + 4)
    # terms: ensure divergence
    termA, termC = 0x11, 0x33
    assert termA != termC
    termB = (Plong[Ln] + 0x51) % 256
    if termB == 0:
        termB = 0x7E
    assert termB != Plong[Ln]
    base[p0:p0+Lf] = Plong[:Lf]
    base[p0+Lf] = termA
    base[p1:p1+Ln] = Plong[:Ln]
    base[p1+Ln] = termB
    base[p2:p2+Lf] = Plong[:Lf]
    base[p2+Lf] = termC
    assert base[p0-1] == 0 and base[p1-1] == 0 and base[p2-1] == 0
    fn = f"q2_{tag}"
    D = os.path.dirname(__file__) or "."
    open(os.path.join(D, fn + ".bin"), "wb").write(bytes(base))
    r = subprocess.run(["./enc", fn + ".bin", fn + ".lz", "0xE05", "enc"],
                       capture_output=True, text=True, cwd=D)
    if "out=0" in r.stderr:
        return dict(tag=tag, err="encode-fail", detail=r.stderr.strip())
    enc = open(os.path.join(D, fn + ".lz"), "rb").read()
    blocks, tpos, ok, msg = walk(enc)
    if not ok:
        return dict(tag=tag, err="walk-fail", detail=msg)
    if len(blocks) != 1 or blocks[0]['tag'] != 1:
        return dict(tag=tag, err="not-single-comp",
                    detail=f"nblocks={len(blocks)} enclen={len(enc)}")
    f = parse_footer(enc, blocks[0])
    if any(m == 2 for m in f['modes']):
        return dict(tag=tag, err="huffman", detail=f"modes={f['modes']}")
    try:
        allinfos, gout, recent = extract_stream(os.path.join(D, fn + ".lz"))
    except Exception as e:
        return dict(tag=tag, err="extract-fail", detail=str(e))
    b, f2, infos, dbg = allinfos[0]
    if dbg['out'] != dbg['expect'] or dbg['lit_cur'] != dbg['lits'] or dbg['len_cur'] != dbg['lens'] or dbg['dist_cur'] != dbg['dsyms']:
        return dict(tag=tag, err="replay-imbalance", detail=str(dbg))
    d_near, d_far = p2 - p1, p2 - p0
    # tokens covering/near p2
    near_toks = [(i['match_pos'], i['match_len'], i['distance'], i['new_dist'], i['sel'], i['lit_run'], i['tok'])
                 for i in infos if p2 - 3 <= i['match_pos'] <= p2 + 3]
    q = [i for i in infos if i['match_pos'] == p2]
    s = [i for i in infos if i['match_pos'] == p1]
    row = dict(tag=tag, p0=p0, p1=p1, p2=p2, Ln=Ln, Lf=Lf, dL=Lf - Ln,
               d_near=d_near, d_far=d_far,
               tc=f['token_count'], lc=f['length_count'], litc=f['literal_count'],
               dc=f['distance_count'],
               p1tok=(f"len={s[0]['match_len']} d={s[0]['distance']}" if len(s) == 1 else f"NM-{len(s)}"),
               neartoks=str(near_toks))
    if len(q) == 1:
        q = q[0]
        taken = q['distance']
        if taken == d_near:
            verdict = "NEAR"
        elif taken == d_far:
            verdict = "FAR"
        else:
            verdict = f"OTHER({taken})"
        row.update(taken=taken, verdict=verdict, mpos=q['match_pos'], mlen=q['match_len'],
                   newd=q['new_dist'], sel=q['sel'], sym=q['sym'], sb=q['sb'], suf=q['suffix'])
    else:
        row.update(taken=-1, verdict=f"NOMPOS({len(q)})", mpos=-1, mlen=-1,
                   newd=-1, sel=-1, sym="", sb="", suf="")
    return row

def sb_of(d):
    import math
    v = d + 7
    return v.bit_length() - 1 - 3

if __name__ == "__main__":
    D = os.path.dirname(__file__) or "."
    pairs = [
        ("samebucket", 1500, 1600),
        ("d1bit", 1000, 2000),
        ("d3bit", 1000, 5000),
        ("d5bit", 1000, 20000),
        ("d7bit", 1000, 100000),
        ("mid2bit", 5000, 20000),
        ("b4088", 1000, 4088),
        ("b4090", 1000, 4090),
        ("b8184", 1000, 8184),
        ("b8186", 1000, 8186),
        ("b16376", 1000, 16376),
        ("b16378", 1000, 16378),
    ]
    Ln = 20
    rows = []
    for pname, near, far in pairs:
        p0 = 1000
        p2 = p0 + far
        p1 = p2 - near
        if p1 - p0 < 120:
            print(f"{pname}: SKIP gap {p1-p0}")
            continue
        print(f"== {pname} near={near}(sb={sb_of(near)}) far={far}(sb={sb_of(far)}) Ln={Ln}")
        for Lf in list(range(Ln, Ln + 13)) + [Ln + 16, Ln + 24, Ln + 44]:
            tag = f"{pname}-Lf{Lf}"
            r = run_case(p0, p1, p2, Ln, Lf, 21, tag)
            rows.append(r)
            if "err" in r:
                print(f"  Lf={Lf}: ERROR {r['err']} {r.get('detail','')}")
            else:
                print(f"  Lf={Lf} dL={r['dL']}: {r['verdict']} taken={r['taken']} mlen={r['mlen']} mpos={r['mpos']} newd={r['newd']} sel={r['sel']} sym={r['sym']} p1[{r['p1tok']}] {r['neartoks']}")
    import csv
    hdr = ["tag", "p0", "p1", "p2", "Ln", "Lf", "dL", "d_near", "d_far", "taken",
           "verdict", "mpos", "mlen", "newd", "sel", "sym", "sb", "suf",
           "tc", "lc", "litc", "dc", "p1tok", "neartoks", "err", "detail"]
    with open(os.path.join(D, "q2_results.tsv"), "w") as fo:
        w = csv.DictWriter(fo, fieldnames=hdr, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"wrote {len(rows)} rows")
