#!/usr/bin/env python3
"""run_cell.py — build one contest cell, encode via qh, parse winner, report."""
import os, sys, subprocess, hashlib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import parse as P

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"
QH = os.path.join(ROOT, "qh")

def run_one(name, N, Pc, d1, d2, L, seed, sel=0xE05, trials=11, helpers=True):
    buf, island, helps = B.build_contest(N, Pc, d1, d2, L, seed, helpers=helpers)
    in_path = os.path.join(ROOT, "inputs", f"{name}.bin")
    out_path = os.path.join(ROOT, "out", f"{name}.lz")
    open(in_path, "wb").write(buf)
    # encode
    r = subprocess.run([QH, hex(sel), in_path, out_path, str(trials)], capture_output=True, text=True)
    if r.returncode != 0:
        return {"name": name, "error": r.stderr + r.stdout}
    line = r.stdout.strip()
    # parse qh line: sel=.. in=.. out=.. dec=.. match=.. enc_min=.. ...
    kv = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            kv[k] = v
    enc = open(out_path, "rb").read() if os.path.exists(out_path) else b""
    sha = hashlib.sha256(enc).hexdigest()[:16] if enc else "empty"
    # walk+parse
    blocks, endpos, ok = P.walk(enc) if enc else ([], 0, False)
    nb = len(blocks)
    # collect per-block parse
    infos = []
    recent = [1,1,1,1]
    out_off = 0
    solvable = True
    huffman_hit = False
    for b in blocks:
        if b["tag"] == 0:
            infos.append(([], out_off, out_off+b["ds"], True, {"ds": b["ds"]}))
            out_off += b["ds"]
        else:
            f = P.parse_footer(enc, b)
            ss = P.extract_substreams(enc, b, f)
            if ss is None:
                solvable = False
                infos.append(([], out_off, out_off+b["ds"], False, {"foot": f, "extract": "FAIL"}))
                out_off += b["ds"]
                continue
            # check HUFFMAN in tok/len/dsym
            if ss["tok"] is None or ss["len"] is None or ss["dsym"] is None:
                huffman_hit = True
                solvable = False
                infos.append(([], out_off, out_off+b["ds"], False, {"foot": f, "huffman": True}))
                out_off += b["ds"]
                # recent unknown; break? still advance out
                continue
            lits_b = ss["lit"]  # may be None if lit HUFFMAN; allow None for offsets
            dists, evs, ok2 = P.solve_distances(ss["tok"], ss["len"], ss["lit"], ss["dsym"], b["ds"], out_off, recent, lits_bytes=lits_b, inp=bytes(buf))
            if not ok2:
                solvable = False
                infos.append(([], out_off, out_off+b["ds"], False, {"foot": f, "solve": "FAIL", "tok": ss["tok"][:8].hex() if ss["tok"] else "", "dsym": ss["dsym"][:8].hex() if ss["dsym"] else ""}))
                out_off += b["ds"]
                continue
            infos.append((evs, out_off, out_off+b["ds"], False, {"foot": f, "dists": dists}))
            # update recent/out for next block: replay already gives recent? need to get from last ev? recompute via replay return? simplify: take recent from replay by re-running with solved dists and capturing recent
            # call replay_block to get recent_out
            _, out2, rec2, _, _, _, _ = P.replay_block(ss["tok"], ss["len"], lits_b, dists, b["ds"], out_off, recent)
            recent = rec2
            out_off = out2
    verdict = P.classify_position(Pc, infos) if solvable else ("HUFFMAN" if huffman_hit else "UNSOLVED")
    # candidate enumeration at Pc
    ties = B.ties9_at(bytes(buf), Pc)
    ties_ds = [d for d,_ in ties]
    # lmax for d1/d2
    l1 = B.lmax_at(buf, Pc, d1) if Pc-d1 >= 0 else 0
    l2 = B.lmax_at(buf, Pc, d2) if Pc-d2 >= 0 else 0
    fresh, coverer = B.freshness(bytes(buf), Pc)
    # token bytes of winner if S/C
    return {
        "name": name, "N": N, "P": Pc, "d1": d1, "d2": d2, "L": L, "seed": seed,
        "enc": int(kv.get("out", -1)), "dec": kv.get("dec"), "match": kv.get("match"),
        "ns_min": kv.get("enc_min"), "ns_med": kv.get("enc_med"), "sha": sha,
        "nb": nb, "verdict": verdict, "ties9": ties_ds[:20], "nties": len(ties_ds),
        "l_d1": l1, "l_d2": l2, "fresh": fresh, "coverer": coverer,
        "helps": helps, "qh": line,
    }

if __name__ == "__main__":
    # smoke from args or default
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="smoke-d12-40-L12-P200")
    ap.add_argument("--N", type=int, default=300)
    ap.add_argument("--P", type=int, default=200)
    ap.add_argument("--d1", type=int, default=12)
    ap.add_argument("--d2", type=int, default=40)
    ap.add_argument("--L", type=int, default=12)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--trials", type=int, default=11)
    ap.add_argument("--sel", default="0xE05")
    a = ap.parse_args()
    r = run_one(a.name, a.N, a.P, a.d1, a.d2, a.L, a.seed, sel=int(a.sel,0), trials=a.trials)
    print(json.dumps(r, indent=1))
