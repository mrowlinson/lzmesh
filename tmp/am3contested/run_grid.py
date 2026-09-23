#!/usr/bin/env python3
"""run_grid.py — am3contested mutation grid runner.
Uses am3_harness (dlopen Apple libcompression) + lzmesh_parse + gen_contested.
All artifacts local. Phases:
 (a) equal-length contests, L 3..32, pairs (1,9),(2,10),(4,20),(8,40)
 (b) longer-near vs shorter-far tradeoffs
 (c) triple contests
 (d) block-start vs mid-block
 (e) round-trip ACCEPT per cell (encoder winner == decoder accepted)
Winner mapping via RAW token replay + output-offset tracking.
"""
import os, subprocess, sys, json, struct

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "am3_harness")
sys.path.insert(0, HERE)
from gen_contested import build_equal_contest, build_tradeoff, verify, lcg_fill
from lzmesh_parse import block_walk, parse_comp_block, replay_tokens, dist_to_symbol, dist_from_symbol

RAWLOG = os.path.join(HERE, "rawlog.txt")
logf = open(RAWLOG, "w")

def log(s):
    logf.write(s + "\n"); logf.flush()

def run_harness(args):
    p = subprocess.run([HARNESS] + args, capture_output=True, text=True, cwd=HERE)
    return p.returncode, p.stdout, p.stderr

def encode_bytes(data, algo="E05"):
    inp = os.path.join(HERE, "_cell_in.bin")
    outp = os.path.join(HERE, "_cell_out.lzmesh")
    open(inp, "wb").write(bytes(data))
    rc, out, err = run_harness(["encode", algo, inp, outp])
    log(f"HARNESS encode rc={rc} out={out.strip()} err={err.strip()}")
    if rc != 0 or not os.path.exists(outp):
        return None, out
    enc = open(outp, "rb").read()
    # re-read in case of stale? harness overwrites only on success; check size line
    return enc, out

def decode_bytes(enc, cap, algo="E05"):
    inp = os.path.join(HERE, "_cell_dec_in.lzmesh")
    outp = os.path.join(HERE, "_cell_dec_out.bin")
    open(inp, "wb").write(bytes(enc))
    if os.path.exists(outp): os.remove(outp)
    rc, out, err = run_harness(["decode", algo, inp, outp, str(cap)])
    log(f"HARNESS decode rc={rc} out={out.strip()} err={err.strip()}")
    if "dec=0" in out or not os.path.exists(outp):
        return None, out
    return open(outp, "rb").read(), out

def parse_stream(enc):
    """Walk + parse all comp blocks. Returns (blocks_info, error)."""
    try:
        blocks, term = block_walk(enc)
    except ValueError as e:
        return None, f"WALK-FAIL {e}"
    infos = []
    for b in blocks:
        if b["type"] == "raw":
            infos.append({"type": "raw", "pos": b["pos"], "decoded_size": b["decoded_size"]})
        else:
            try:
                pb = parse_comp_block(enc, b)
            except Exception as e:
                infos.append({"type": "comp", "pos": b["pos"], "parse_error": str(e)})
                continue
            infos.append(pb)
    trailing = len(enc) - term - 1
    return {"blocks": infos, "term": term, "trailing": trailing, "total": len(enc)}, None

def replay_stream(enc_info, recent_init=(1,1,1,1)):
    """Replay all comp blocks' RAW tokens with output-offset tracking.
    Returns (events, status) where events = list of {out_start, kind, ...}.
    status notes UNPARSED blocks (HUFFMAN tokens)."""
    events = []
    out_off = 0
    recent = tuple(recent_init)
    unparsed = []
    for bi, b in enumerate(enc_info["blocks"]):
        if b.get("type") == "raw":
            events.append({"block": bi, "kind": "RAW", "out_start": out_off,
                           "out_len": b["decoded_size"]})
            out_off += b["decoded_size"]
            continue
        if "parse_error" in b:
            unparsed.append((bi, "parse_error " + b["parse_error"]))
            return events, {"unparsed": unparsed, "out_off": out_off}
        modes = b["modes"]
        pl = b["payloads"]
        # need tokens+lengths+distances as bytes (RAW/REPEAT expanded)
        def get_stream(name, si):
            m = modes[si]
            if m == 0:
                return bytes(pl[name])
            elif m == 1:
                if b[["literal_count","token_count","length_count","distance_count"][si]] == 0:
                    return b""
                return bytes(pl.get(name + "_expanded", b""))
            else:
                return None
        toks_raw = get_stream("tokens", 1)
        lens_raw = get_stream("lengths", 2)
        diss_raw = get_stream("distances", 3)
        if toks_raw is None or lens_raw is None or diss_raw is None:
            unparsed.append((bi, f"HUFFMAN modes={b['mode_names']}"))
            # still advance out_off by decoded_size (assume block valid)
            out_off += b["decoded_size"]
            continue
        # suffix availability: all sb==0?
        need_suffix = [((s >> 3) & 0x1F) for s in diss_raw]
        if any(sb != 0 for sb in need_suffix):
            unparsed.append((bi, f"SUFFIX-NEEDED sbs={need_suffix} syms={[hex(s) for s in diss_raw]}"))
            out_off += b["decoded_size"]
            # still record syms for winner-by-sym inference
            events.append({"block": bi, "kind": "COMP-SUFFIX-NEEDED", "out_start": out_off - b["decoded_size"],
                           "dist_syms": [f"0x{s:02x}" for s in diss_raw], "sbs": need_suffix,
                           "tok_bytes": toks_raw.hex(" "), "modes": b["mode_names"]})
            continue
        try:
            toks, st = replay_tokens(toks_raw, lens_raw, diss_raw, [0]*len(diss_raw), recent)
        except Exception as e:
            unparsed.append((bi, f"replay-FAIL {e}"))
            out_off += b["decoded_size"]
            continue
        # first-byte rule
        lit_c = b["literal_count"]
        if out_off == 0:
            if lit_c == 0:
                unparsed.append((bi, "first-byte-rule violation lit==0"))
                out_off += b["decoded_size"]
                continue
            events.append({"block": bi, "kind": "FIRST-BYTE", "out_start": 0, "out_len": 1})
            out_off = 1
        for t in toks:
            if t["lit_run"] > 0:
                events.append({"block": bi, "kind": "LIT", "out_start": out_off,
                               "out_len": t["lit_run"], "tok": t["i"]})
                out_off += t["lit_run"]
            events.append({"block": bi, "kind": "MATCH", "out_start": out_off,
                           "out_len": t["match_len"], "tok": t,
                           "tok_byte": f"0x{t['byte']:02x}"})
            out_off += t["match_len"]
            recent = t["recent_after"]
        # block-end check
        events.append({"block": bi, "kind": "BLOCK-END", "out_start": out_off,
                       "expected_end": events[0] and None})
    return events, {"unparsed": unparsed, "out_off": out_off,
                    "recent_final": recent}

def find_winner(events, P):
    """Find event covering position P. Returns desc."""
    for e in events:
        if e["kind"] == "MATCH" and e["out_start"] == P:
            t = e["tok"]
            if t["new_dist"]:
                return {"at": "MATCH-START", "distance": t["distance"],
                        "via": "new", "sym": f"0x{t['dist_sym']:02x}",
                        "mlen": t["match_len"], "tok_byte": f"0x{t['byte']:02x}",
                        "block": e["block"], "tok_i": t["i"]}
            else:
                return {"at": "MATCH-START", "distance": t["distance"],
                        "via": f"rep{t['rep_index']}", "sym": None,
                        "mlen": t["match_len"], "tok_byte": f"0x{t['byte']:02x}",
                        "block": e["block"], "tok_i": t["i"]}
    for e in events:
        if e["kind"] in ("MATCH", "LIT", "RAW", "FIRST-BYTE"):
            s = e["out_start"]; l = e["out_len"]
            if s <= P < s + l:
                return {"at": f"INSIDE-{e['kind']}", "cover_start": s, "cover_len": l,
                        "block": e.get("block")}
    return {"at": "NOT-COVERED"}

def winner_by_sym(dist_syms_hex, candidates):
    """When suffix-needed, match observed syms against candidates' expected syms.
    Returns list of (sym, [matching candidates])."""
    out = []
    for sx in dist_syms_hex:
        s = int(sx, 16)
        sb = (s >> 3) & 0x1F; lo = s & 7
        match = []
        for d in candidates:
            esym, esb, esuf = dist_to_symbol(d)
            if esym == s:
                match.append({"d": d, "sb": esb, "suf": esuf})
        out.append({"sym": sx, "sb": sb, "low3": lo, "cands": match})
    return out

results = []

def do_cell(cell_id, data, P, dlist, Ldesc, phase, extra=None):
    N = len(data)
    # verify actual
    def mlen_at(d):
        k = 0
        while P + k < N and P - d + k >= 0 and data[P+k] == data[P-d+k]:
            k += 1
        return k
    actual = {d: mlen_at(d) for d in dlist}
    ties = [d for d in range(1, P+1) if mlen_at(d) >= min(actual.values())] if dlist else []
    # cap ties list
    ties_full = ties
    ties = ties[:16]
    enc, enc_out = encode_bytes(data)
    if enc is None:
        results.append({"cell": cell_id, "phase": phase, "P": P, "dlist": dlist,
                        "L": Ldesc, "actual": actual, "ties": ties, "nties": len(ties_full),
                        "encode": "FAIL", "enc_out": enc_out, "extra": extra})
        log(f"CELL {cell_id} ENCODE-FAIL")
        return
    # parse
    info, perr = parse_stream(enc)
    # roundtrip
    dec, dec_out = decode_bytes(enc, N)
    rt = (dec is not None and bytes(dec) == bytes(data))
    accept = "ACCEPT" if dec is not None else "REJECT"
    rec = {"cell": cell_id, "phase": phase, "P": P, "dlist": dlist, "L": Ldesc,
           "actual": actual, "ties": ties, "nties": len(ties_full),
           "in_len": N, "enc_len": len(enc), "accept": accept,
           "roundtrip_match": rt, "extra": extra}
    if perr:
        rec["parse"] = perr
        results.append(rec); log(f"CELL {cell_id} {accept} rt={rt} parse-ERR {perr}"); return
    # summarize blocks
    bsumm = []
    for b in info["blocks"]:
        if b.get("type") == "raw":
            bsumm.append(f"RAW(dec={b['decoded_size']})")
        elif "parse_error" in b:
            bsumm.append("COMP-PARSE-ERR")
        else:
            bsumm.append(f"COMP(dec={b['decoded_size']} modes={','.join(b['mode_names'])} tok={b['token_count']} len={b['length_count']} lit={b['literal_count']} dis={b['distance_count']} bs={b['bitstream_size']})")
    rec["blocks"] = bsumm
    rec["nblocks"] = len(info["blocks"])
    # replay
    events, st = replay_stream(info)
    rec["replay_unparsed"] = st["unparsed"]
    rec["replay_out"] = st["out_off"]
    if not st["unparsed"]:
        w = find_winner(events, P)
        rec["winner"] = w
        # token bytes: dump MATCH events near P
        near = [e for e in events if e["kind"] == "MATCH" and abs(e["out_start"] - P) <= max(64, Ldesc if isinstance(Ldesc, int) else 64)]
        rec["near_matches"] = [
            {"pos": e["out_start"], "len": e["out_len"], "byte": e["tok_byte"],
             "d": e["tok"]["distance"], "via": ("new" if e["tok"]["new_dist"] else f"rep{e['tok']['rep_index']}"),
             "sym": (f"0x{e['tok']['dist_sym']:02x}" if e["tok"]["new_dist"] else None)}
            for e in near]
    else:
        # suffix-needed: try winner-by-sym on first COMP-SUFFIX-NEEDED event
        rec["winner"] = {"at": "UNPARSED", "why": st["unparsed"]}
        for e in events:
            if e["kind"] == "COMP-SUFFIX-NEEDED":
                rec["sym_match"] = winner_by_sym(e["dist_syms"], dlist)
                rec["tok_bytes_hex"] = e["tok_bytes"]
    results.append(rec)
    log(f"CELL {cell_id} {accept} rt={rt} blocks={bsumm} winner={rec.get('winner')}")

def phase_a():
    # (a) equal-length, L 3..32 step? brief says sweep 3..32. Full 30 values x4 pairs =120 cells.
    # Run all, N=300, P=200. Seeds fixed. Depth MAXIMUM -> full sweep.
    Ls = list(range(3, 33))
    pairs = [(1,9),(2,10),(4,20),(8,40)]
    for (d1,d2) in pairs:
        for L in Ls:
            cid = f"a-eq-d{d1}-{d2}-L{L:02d}"
            data = build_equal_contest(300, 200, [d1,d2], L, seed=0x1234)
            do_cell(cid, data, 200, [d1,d2], L, "a",
                    extra={"N": 300, "seed": "0x1234"})

def phase_b():
    # (b) tradeoff cells: near=4 far=40; lengths grid
    cells = [
        (20,12),(12,20),(16,12),(12,16),(20,16),(16,20),
        (24,12),(12,24),(24,20),(20,24),(10,16),(16,10),
        (9,16),(16,9),(9,12),(12,9),(28,12),(12,28),
    ]
    for (Ln, Lf) in cells:
        cid = f"b-trade-near4x{Ln}-far40x{Lf}"
        data = build_tradeoff(300, 200, 4, Ln, 40, Lf)
        do_cell(cid, data, 200, [4,40], f"{Ln}v{Lf}", "b",
                extra={"Ln": Ln, "Lf": Lf})
    # also near8 far40
    for (Ln, Lf) in [(20,12),(12,20),(16,16)]:
        cid = f"b-trade-near8x{Ln}-far40x{Lf}"
        data = build_tradeoff(300, 200, 8, Ln, 40, Lf)
        do_cell(cid, data, 200, [8,40], f"{Ln}v{Lf}", "b",
                extra={"Ln": Ln, "Lf": Lf})

def phase_c():
    # (c) triple contests
    for L in [9,12,16,24,32]:
        cid = f"c-triple-4-20-40-L{L:02d}"
        data = build_equal_contest(320, 220, [4,20,40], L, seed=0x1234)
        do_cell(cid, data, 220, [4,20,40], L, "c", extra={"N": 320})
    # unequal triple: 4x20, 20x16, 40x12? build via equal L=12 then extend? use tradeoff-like:
    # simple: equal 12 + verify (all tie at 12)
    for L in [10, 20]:
        cid = f"c-triple-2-10-30-L{L:02d}"
        data = build_equal_contest(320, 220, [2,10,30], L, seed=0x2222)
        do_cell(cid, data, 220, [2,10,30], L, "c", extra={"N": 320})

def phase_d():
    # (d) block-start vs mid-block. Start: earliest P (d2+1). Mid: P=200 (phase a baseline).
    # Also large-P (mid of big block) P=5000 in N=8000.
    for (d1,d2) in [(4,20),(8,40)]:
        for L in [12, 20]:
            # start
            P0 = d2 + 1
            N0 = 300
            cid = f"d-start-d{d1}-{d2}-L{L:02d}-P{P0}"
            data = build_equal_contest(N0, P0, [d1,d2], L, seed=0x1234)
            do_cell(cid, data, P0, [d1,d2], L, "d", extra={"pos": "start", "N": N0})
            # mid-big
            P1 = 5000; N1 = 8000
            cid = f"d-midbig-d{d1}-{d2}-L{L:02d}-P{P1}"
            data = build_equal_contest(N1, P1, [d1,d2], L, seed=0x1234)
            do_cell(cid, data, P1, [d1,d2], L, "d", extra={"pos": "midbig", "N": N1})

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "a"): phase_a()
    if which in ("all", "b"): phase_b()
    if which in ("all", "c"): phase_c()
    if which in ("all", "d"): phase_d()
    json.dump(results, open(os.path.join(HERE, f"results_{which}.json"), "w"), indent=1)
    # terse summary to stdout
    for r in results:
        print(f"{r['cell']} in={r.get('in_len')} enc={r.get('enc_len')} {r.get('accept')} rt={r.get('roundtrip_match')} blocks={r.get('blocks')} winner={r.get('winner')} unp={r.get('replay_unparsed')}")
    logf.close()
