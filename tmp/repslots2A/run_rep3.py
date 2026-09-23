#!/usr/bin/env python3
"""run_rep3 — Dt in {8,12,28} x L2..8. Checkpoint every 4 cells."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen2a import build_rep3, run_enc, parse_one, replay_all, check_rep3
from parse2a import fmt_block

RAW = os.path.join(HERE, "raw2a.log")
MD = os.path.join(HERE, "REPSLOTS2_A.md")

def log_raw(s):
    with open(RAW, "a") as f: f.write(s + "\n")

def md_append(s):
    with open(MD, "a") as f: f.write(s + "\n")

# init logs if missing
if not os.path.exists(RAW):
    open(RAW, "w").write("# raw2a log\n")
# ensure MD has checkpoint header
cells = []
configs = []
for Dt in (8, 12, 28):
    others = (20, 24, 32)
    for L in range(2, 9):
        configs.append((Dt, L, others))

for idx, (Dt, L, others) in enumerate(configs):
    tag = f"R3_D{Dt}L{L}"
    try:
        data, P = build_rep3(Dt, L, others=others)
        a, cap, back = check_rep3(data, P, Dt, L)
        enc, info = run_enc(data, tag)
        blks, comps, raws = parse_one(enc)
        det_all = replay_all(blks)
        # expect single COMP
        if len(comps) != 1 or raws:
            verdict = f"UNEXPECTED blocks comps={len(comps)} raws={len(raws)}"
            toks = "?"; dists = "?"; recent_before = "?"
            test_tok = "?"; kind = "?"; D = "?"
        else:
            b = comps[0]
            toks = " ".join(f"{x:02x}" for x in b["subs"]["tok"]) if b["subs"]["tok"] else "?"
            dists = b["distances"]
            det = det_all[0][1]
            # setup 4 + test? + term
            if len(det) == 5:
                # no test token: test as lit
                test_tok = "C0-term-lit"; kind = "LIT"; D = "-"
                recent_before = det[-1]["recent_before"]
                verdict = "NO-MATCH"
            elif len(det) == 6:
                t = det[4]
                test_tok = f"{t['tok']}"
                recent_before = t["recent_before"]
                D = t["dist"]
                if t["new"] == 0:
                    kind = f"REP{t['rep']}"
                else:
                    kind = "NEW"
                # check recent has Dt in slot3?
                rb = t["recent_before"]
                slot = rb.index(Dt) if Dt in rb else -1
                verdict = f"tok={test_tok} {kind} D={D} mlen={t['mlen']} lit={t['lit']} slot(Dt)={slot}"
            else:
                test_tok = "?"; kind = "?"; D = "?"
                recent_before = det[4]["recent_before"] if len(det) > 4 else "?"
                verdict = f"NTOK={len(det)} toks={toks}"
        line = f"[{idx}] {tag} P={P} in={len(data)} {info} chk(a={a},cap={cap},back={back}) toks=[{toks}] dists={dists} test={test_tok} {kind} D={D} verdict={verdict}"
        print(line, flush=True)
        log_raw(line)
        # detailed block dump to raw
        for b, det in det_all:
            log_raw(fmt_block(b))
            for d in det:
                log_raw(f"  {d}")
        cells.append(line)
    except Exception as e:
        import traceback
        line = f"[{idx}] {tag} ERROR {e}\n{traceback.format_exc()}"
        print(line, flush=True)
        log_raw(line)
        cells.append(line)
    # checkpoint every 4
    if (idx + 1) % 4 == 0 or (idx + 1) == len(configs):
        cp = f"\n## Checkpoint rep3 cells {idx+1}/{len(configs)}\n"
        for c in cells[-4:]:
            cp += f"- {c}\n"
        md_append(cp)
        print(f"--- checkpoint {idx+1}/{len(configs)} flushed ---", flush=True)
