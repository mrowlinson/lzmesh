#!/usr/bin/env python3
"""Q3: dense layout rep0 test. p0=1000, gap1=gap2=30 (equidistant, rep0==near).
p0 plant: P[0:Lf0]+termA; p1 plant: P[0:Ln1]+termB; p2 query: P[0:Lfq]+termC.
rep_len = match(query,p1), fresh_len = match(query,p0). No zeros gaps (dense) -> no t3/through.
"""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from walk import walk, parse_footer
from extract import extract_stream
from q1 import make_P

D = os.path.dirname(__file__) or "."

def run_dense(Lf0, Ln1, Lfq, seed, tag, gap=30):
    p0, p1 = 1000, 1000 + gap
    p2 = p1 + gap
    P = make_P(seed, max(Lf0, Ln1, Lfq) + 4)
    N = p2 + Lfq + 1 + 300
    base = bytearray(N)
    base[p0:p0+Lf0] = P[:Lf0]; base[p0+Lf0] = 0x11
    base[p1:p1+Ln1] = P[:Ln1]; base[p1+Ln1] = 0x22
    base[p2:p2+Lfq] = P[:Lfq]; base[p2+Lfq] = 0x33
    # input check
    rl = 0
    while base[p2+rl] == base[p1+rl]:
        rl += 1
    fl = 0
    while base[p2+fl] == base[p0+fl]:
        fl += 1
    fn = f"q3_{tag}"
    open(os.path.join(D, fn + ".bin"), "wb").write(bytes(base))
    r = subprocess.run(["./enc", fn + ".bin", fn + ".lz", "0xE05", "enc"],
                       capture_output=True, text=True, cwd=D)
    if "out=0" in r.stderr:
        return dict(tag=tag, err="encode-fail", in_rep=rl, in_fresh=fl)
    enc = open(os.path.join(D, fn + ".lz"), "rb").read()
    blocks, tpos, ok, msg = walk(enc)
    if not ok or len(blocks) != 1 or blocks[0]['tag'] != 1:
        return dict(tag=tag, err=f"walk:{msg}", in_rep=rl, in_fresh=fl)
    f = parse_footer(enc, blocks[0])
    if any(m == 2 for m in f['modes']):
        return dict(tag=tag, err=f"huffman:{f['modes']}", in_rep=rl, in_fresh=fl)
    try:
        allinfos, gout, recent = extract_stream(os.path.join(D, fn + ".lz"))
    except Exception as e:
        return dict(tag=tag, err=f"extract:{e}", in_rep=rl, in_fresh=fl)
    b, f2, infos, dbg = allinfos[0]
    if dbg['out'] != dbg['expect']:
        return dict(tag=tag, err=f"imbalance", in_rep=rl, in_fresh=fl)
    q = [i for i in infos if i['match_pos'] == p2]
    nt = [(i['match_pos'], i['match_len'], i['distance'], i['new_dist'], i['sel']) for i in infos if p2-3 <= i['match_pos'] <= p2+3]
    row = dict(tag=tag, in_rep=rl, in_fresh=fl, gap=gap, toks=str(nt),
               tc=f['token_count'], lc=f['length_count'], litc=f['literal_count'], dc=f['distance_count'])
    if len(q) == 1:
        q = q[0]
        v = "REP" if (q['new_dist'] == 0) else ("FRESH" if q['distance'] == 2*gap else f"OTHER({q['distance']})")
        row.update(verdict=v, taken=q['distance'], mlen=q['match_len'], mpos=q['match_pos'],
                   newd=q['new_dist'], sel=q['sel'], sym=q['sym'])
    else:
        row.update(verdict=f"NOMPOS({len(q)})", taken=-1, mlen=-1, mpos=-1, newd=-1, sel=-1, sym="")
    return row

if __name__ == "__main__":
    print("== dense rep0 (gap=30, rep dist=30, fresh dist=60)")
    for (Lf0, Ln1, Lfq, lbl) in [
        (20, 20, 20, "eq20"),
        (30, 20, 30, "rep20-fr30"),
        (50, 20, 50, "rep20-fr50"),
        (80, 20, 80, "rep20-fr80"),
        (20, 30, 30, "rep30-fr30eq"),
        (20, 30, 20, "rep20b-fr20"),
        (12, 12, 50, "rep12-fr50"),
        (8, 8, 50, "rep8-fr50"),
        (7, 7, 30, "rep7-fr30"),
        (50, 50, 20, "rep20-fr20b"),
    ]:
        r = run_dense(Lf0, Ln1, Lfq, 55, lbl)
        if "err" in r:
            print(f"{lbl}: in_rep={r['in_rep']} in_fresh={r['in_fresh']} ERROR {r['err']}")
        else:
            print(f"{lbl}: in_rep={r['in_rep']} in_fresh={r['in_fresh']} -> {r['verdict']} taken={r['taken']} mlen={r['mlen']} newd={r['newd']} sel={r['sel']} {r['toks']} tc={r['tc']} lc={r['lc']} litc={r['litc']} dc={r['dc']}")
