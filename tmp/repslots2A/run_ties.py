#!/usr/bin/env python3
"""run_ties — 0v1 4 cells + 1v2 4 cells (diff8+ for 1v2). Checkpoint every 4."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tie0v1 import build_0v1, check_tie
from tie1v2 import build_1v2
from gen2a import run_enc, parse_one, replay_all

RAW = os.path.join(HERE, "raw2a.log")
MD = os.path.join(HERE, "REPSLOTS2_A.md")
def log_raw(s):
    with open(RAW,"a") as f: f.write(s+"\n")
def md_append(s):
    with open(MD,"a") as f: f.write(s+"\n")

cells = []
# 0v1 4 cells (already validated, re-run for log)
pairs0 = [(32,28),(28,24),(24,20),(32,24)]
# 1v2 4 cells diff8+
pairs1 = [(28,20),(24,16),(20,12),(28,16)]
allcells = [("0v1",a,b) for (a,b) in pairs0] + [("1v2",a,b) for (a,b) in pairs1]

for idx,(kind,Da,Db) in enumerate(allcells):
    tag = f"T{kind}_{Da}_{Db}"
    try:
        if kind=="0v1":
            data,P,S0,S1,Ls = build_0v1(Da,Db,L=4)
            a0,a1,c0,c1,b0,b1 = check_tie(data,P,Da,Db,4)
            tieinfo = f"S0={S0} S1={S1} Ls={Ls} tie=({a0},{a1},{c0},{c1},{b0},{b1})"
            want = f"want slots 0v1 D{Da}vD{Db}"
        else:
            Dx=32
            data,P,S1,S2,Ls,pairs = build_1v2(Da,Db,Dx=Dx,L=4)
            a0,a1,c0,c1,b0,b1 = check_tie(data,P,Da,Db,4)
            ax = data[P:P+4]==data[P-Dx:P-Dx+4]
            tieinfo = f"S1={S1} S2={S2} Ls={Ls} pairs={pairs} tie=({a0},{a1},{c0},{c1},{b0},{b1}) Dx{Dx}match={ax}"
            want = f"want slots 1v2 D{Da}vD{Db} Dx{Dx}nomatch"
        enc,info = run_enc(data,tag)
        blks,comps,raws = parse_one(enc)
        det_all = replay_all(blks)
        # find test token: last COMP, token before term (term is last tok c0)
        b = comps[0]; det = det_all[0][1]
        toks = " ".join(f"{x:02x}" for x in b["subs"]["tok"])
        dists = b["distances"]
        # test token = second-last (before term c0)? Assume term last.
        if len(det)>=2:
            t = det[-2]
            rb = t["recent_before"]
            # slots of Da,Db in rb
            try: sa = rb.index(Da)
            except: sa = -1
            try: sb = rb.index(Db)
            except: sb = -1
            kind2 = f"REP{t['rep']}" if t["new"]==0 else "NEW"
            verdict = f"tok={t['tok']} {kind2} D={t['dist']} mlen={t['mlen']} rb={rb} slots=({sa},{sb})"
        else:
            verdict = f"NTOK={len(det)}"
        line = f"[T{idx}] {tag} P={P} in={len(data)} {info} {tieinfo} toks=[{toks}] dists={dists} {want} verdict={verdict}"
        print(line, flush=True); log_raw(line)
        for bb,dd in det_all:
            from parse2a import fmt_block
            log_raw(fmt_block(bb))
            for d in dd: log_raw(f"  {d}")
        cells.append(line)
    except Exception as e:
        import traceback
        line=f"[T{idx}] {tag} ERROR {e}\n{traceback.format_exc()}"
        print(line,flush=True); log_raw(line); cells.append(line)
    if (idx+1)%4==0 or (idx+1)==len(allcells):
        cp=f"\n## Checkpoint ties {idx+1}/{len(allcells)}\n"
        for c in cells[-4:]: cp+=f"- {c}\n"
        md_append(cp)
        print(f"--- tie checkpoint {idx+1}/{len(allcells)} ---",flush=True)
