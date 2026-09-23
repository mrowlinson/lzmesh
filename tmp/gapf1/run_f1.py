#!/usr/bin/env python3
"""F1 runner: encode all cells, parse, MOK, abs-positions, verdict tables. Own code."""
import os, sys, json, subprocess, glob

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "waves", "inputs")
OUT = os.path.join(HERE, "waves", "out")
os.makedirs(OUT, exist_ok=True)
ENC = os.path.join(HERE, "gapf1_enc")

SEL = {"E00": "e00", "E01": "e01", "E05": "e05", "E09": "e09"}

def build_harness():
    src = os.path.join(HERE, "gapf1_enc.c")
    r = subprocess.run(["xcrun", "clang", "-g", "-O0", "-o", ENC, src, "-lcompression"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr); sys.exit(2)

def enc_cell(cellfile, sel):
    base = os.path.splitext(os.path.basename(cellfile))[0]
    enc = os.path.join(OUT, f"{base}.{sel}.enc")
    dec = os.path.join(OUT, f"{base}.{sel}.dec")
    r = subprocess.run([ENC, SEL[sel], cellfile, enc, dec], capture_output=True, text=True)
    if r.returncode != 0:
        return {"error": r.stderr.strip()}
    kv = {}
    for tok in r.stdout.strip().split():
        if '=' in tok:
            k, v = tok.split('=', 1); kv[k] = v
    return {"enc": enc, "dec": dec, "harness": kv}

def parse_enc(enc):
    r = subprocess.run([sys.executable, os.path.join(HERE, "blkparse.py"), enc],
                       capture_output=True, text=True)
    return json.loads(r.stdout)

def abs_positions(replay):
    """simulate literal/match advancement. returns list of (tok_idx, match_start, lit_run, mlen, dist, new_dist)."""
    if not replay or "tokens" not in replay: return None
    pos = 1  # first-byte rule consumed lits[0]
    out = []
    for t in replay["tokens"]:
        pos += t["lit_run"]
        start = pos
        out.append((t["i"], start, t["lit_run"], t["mlen"], t["dist"], t["new_dist"], t["byte"],
                    t.get("rep"), t.get("suffix")))
        pos += t["mlen"]
    return out

def summarize(cell, meta, sel_list):
    rec = {"cell": cell, "meta": meta, "legs": {}}
    f = meta.get("file")
    if not f:
        return rec
    for sel in sel_list:
        e = enc_cell(os.path.join(IN, f), sel)
        if "error" in e:
            rec["legs"][sel] = e; continue
        enc_bytes = open(e["enc"], 'rb').read() if os.path.exists(e["enc"]) else b""
        leg = {"harness": e["harness"], "enc_len": len(enc_bytes),
               "enc_head": enc_bytes[:32].hex()}
        try:
            pr = parse_enc(e["enc"])
        except Exception as ex:
            leg["parse_error"] = str(ex); rec["legs"][sel] = leg; continue
        blks = pr.get("blocks", [])
        leg["walk_ok"] = pr.get("walk_ok"); leg["nblocks"] = len(blks)
        if blks:
            b0 = blks[0]
            leg["b0"] = {k: b0.get(k) for k in ("type", "ds", "bo", "fo", "flags", "tc", "lc", "litc", "dc", "modes", "mode_names", "region", "br_overrun", "replay_note", "replay_error")}
            rp = b0.get("replay")
            if rp:
                leg["suffix_zero_assumed"] = rp.get("suffix_assumed_zero")
                leg["len_used"] = f"{rp.get('len_used')}/{rp.get('len_total')}"
                leg["dist_used"] = f"{rp.get('dist_used')}/{rp.get('dist_total')}"
                ap = abs_positions(rp)
                leg["toks_abs"] = ap
                # terminator check
                toks = rp["tokens"]
                if toks:
                    lt = toks[-1]
                    leg["term"] = "Y" if (lt["mlen"] == 2 and lt["new_dist"] == 0 and lt["rep"] == 0) else f"n({lt['mlen']},{lt['new_dist']},{lt['rep']})"
        rec["legs"][sel] = leg
    return rec

def verdict_auto(rec):
    """compute auto verdict for E05 leg. returns short string."""
    meta = rec["meta"]; leg = rec["legs"].get("E05", {})
    ap = leg.get("toks_abs")
    if ap is None: return leg.get("replay_note", leg.get("parse_error", "NOPARSE")) or "NOPARSE"
    p = meta.get("p", meta.get("pa", None))
    # drop terminator (last token len2) for decision search? keep but mark
    if p is None:  # gap/size/t3 cells: report token count + starts
        return f"toks={len(ap)} starts={[t[1] for t in ap][:6]}"
    cands = [t for t in ap if t[1] >= p - 7]
    if not cands: return f"NOTAKE(none>={p-7})"
    i, s, lr, ml, d, nd, by = cands[0][:7]
    rep = cands[0][7] if len(cands[0]) > 7 else None
    q = meta.get("q", p + 1)
    if s == p: tag = "TAKE"
    elif s == p + 1: tag = "LAZY+1"
    elif s == p + 2: tag = "LAZY+2"
    elif s < p: tag = f"BACKEXT{-1*(s-p)}"
    else: tag = f"OTHER@{s}"
    return f"{tag} ml={ml} d={d} nd={nd} rep={rep} lit={lr} tok={by}"

LEVELS = {
    "WA": ["E05"], "WB": ["E05"], "WC-a": ["E05"], "WC-b": ["E05"], "WC-c": ["E05"], "WC-d": ["E05"],
    "WD-a": ["E05"], "WD-b": ["E05"],
    "WE-a": ["E05", "E09"], "WE-b": ["E05", "E01"], "WE-c": ["E05", "E09", "E01", "E00"],
    "WF-a": ["E05"], "WF-b": ["E05", "E09"], "WF-c": ["E05"],
    "WG-a": ["E05", "E09"], "WG-b": ["E05"], "WG-c": ["E05"], "WG-d": ["E05", "E09"],
    "WH-a": ["E01", "E05"], "WH-b": ["E05"], "WH-c": ["E05", "E01"],
    "WJ-bx": ["E05"], "WJ-s6": ["E05"], "WJ-s5": ["E05"], "WJ-s7": ["E05"],
    "WJ-ord": ["E05"], "WJ-nvn": ["E05"],
    "WJ-bx2": ["E05"], "WJ-bx3": ["E05"], "WJ-s6b": ["E05"], "WJ-s5b": ["E05"],
    "WJ-s7b": ["E05"], "WJ-code": ["E05"], "WE-a2": ["E05", "E09"], "WF-b2": ["E05", "E09"],
    "WH-a2": ["E01", "E05"],
    "WJ-s5d": ["E05"],
    "WJ-s5neg": ["E05"], "WJ-bx3b": ["E05"],
    "WF-b3": ["E05", "E09"],
}

def main():
    build_harness()
    mans = []
    for mf in ("manifest_A-D.json", "manifest_E-H.json", "manifest_WJ.json", "manifest_WJ2.json", "manifest_WJ3.json", "manifest_WJ4.json", "manifest_WJ5.json"):
        p = os.path.join(IN, mf)
        if os.path.exists(p): mans.extend(json.load(open(p)))
    waves = {}
    for m in mans:
        waves.setdefault(m.get("wave", "?"), []).append(m)
    for w in sorted(waves):
        rows = []
        for m in sorted(waves[w], key=lambda x: x["cell"]):
            rec = summarize(m["cell"], m, LEVELS.get(w, ["E05"]))
            rec["auto_E05"] = verdict_auto(rec) if rec.get("legs") else "-"
            # cross-level verdict for WE-a/WG-a: compare E05 vs E09 decision
            if "E09" in rec.get("legs", {}) and rec["legs"]["E09"].get("toks_abs") is not None:
                e09ap = rec["legs"]["E09"]["toks_abs"]
                p = m.get("p")
                if p is not None:
                    c = [t for t in e09ap if t[1] >= p - 7]
                    rec["auto_E09"] = ("none" if not c else f"S={c[0][1]} ml={c[0][3]} d={c[0][4]}")
                else:
                    rec["auto_E09"] = f"toks={len(e09ap)}"
            rows.append(rec)
        jp = os.path.join(HERE, "waves", f"{w}.json")
        json.dump(rows, open(jp, 'w'), indent=1, default=str)
        # compact table
        with open(os.path.join(HERE, "waves", f"{w}.txt"), 'w') as f:
            f.write(f"# {w} compact: cell pred auto_E05 mok enc_len modes counts term\n")
            for r in rows:
                m = r["meta"]; leg = r.get("legs", {}).get("E05", {})
                h = leg.get("harness", {})
                b0 = leg.get("b0", {})
                f.write(f"{r['cell']:12s} pred={str(m.get('pred')):14s} auto={str(r.get('auto_E05')):34s} "
                        f"mok={h.get('mok','?')} enc={leg.get('enc_len','?')} modes={b0.get('mode_names','?')} "
                        f"tc={b0.get('tc','?')}/lc={b0.get('lc','?')}/lit={b0.get('litc','?')}/dc={b0.get('dc','?')} "
                        f"term={leg.get('term','?')} walk={leg.get('walk_ok','?')}\n")
                if "auto_E09" in r:
                    f.write(f"  E09: {r['auto_E09']}\n")
                for sel in ("E01", "E00", "E09"):
                    if sel in r.get("legs", {}) and sel != "E05":
                        lg = r["legs"][sel]
                        hh = lg.get("harness", {})
                        f.write(f"  {sel}: mok={hh.get('mok','?')} enc={lg.get('enc_len','?')} toks={lg.get('toks_abs','?')}\n")
                if leg.get("toks_abs") is not None and w in ("WA","WB","WC-a","WC-b","WC-c","WC-d","WD-a","WD-b"):
                    f.write(f"  E05toks: {leg['toks_abs']}\n")
        print(f"wave {w}: {len(rows)} cells -> waves/{w}.json/.txt")

if __name__ == "__main__":
    main()
