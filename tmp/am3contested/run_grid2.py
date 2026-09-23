#!/usr/bin/env python3
"""run_grid2.py — am3contested full grid with solver-based winner ID.
Phases a,b,c,d + aux clean pairs + (e) round-trip per cell.
Evidence per cell: ACCEPT/REJECT, winner, token bytes, recent chain, tie sets.
"""
import os, subprocess, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "am3_harness")
sys.path.insert(0, HERE)
from cell_builder import build_cell, mlen, scan_incidentals, ties_at, earliest_tie, plant_equalities
from gen_contested import build_tradeoff
from lzmesh_parse import block_walk, parse_comp_block
from reconstruct import solve_stream

RAWLOG = open(os.path.join(HERE, "rawlog2.txt"), "w")
def log(s): RAWLOG.write(s + "\n"); RAWLOG.flush()

def run_harness(args):
    p = subprocess.run([HARNESS] + args, capture_output=True, text=True, cwd=HERE)
    return p.returncode, p.stdout, p.stderr

def encode_bytes(data):
    inp = os.path.join(HERE, "_c_in.bin"); outp = os.path.join(HERE, "_c_out.lzmesh")
    open(inp, "wb").write(bytes(data))
    if os.path.exists(outp): os.remove(outp)
    rc, out, err = run_harness(["encode", "E05", inp, outp])
    log(f"ENC rc={rc} {out.strip()} {err.strip()}")
    if not os.path.exists(outp): return None, out
    return open(outp, "rb").read(), out

def decode_bytes(enc, cap):
    inp = os.path.join(HERE, "_d_in.lzmesh"); outp = os.path.join(HERE, "_d_out.bin")
    open(inp, "wb").write(bytes(enc))
    if os.path.exists(outp): os.remove(outp)
    rc, out, err = run_harness(["decode", "E05", inp, outp, str(cap)])
    log(f"DEC rc={rc} {out.strip()} {err.strip()}")
    if not os.path.exists(outp): return None, out
    return open(outp, "rb").read(), out

results = []

def do_cell(cell_id, data, P, dlist, L, phase, meta, seed):
    N = len(data)
    actual = {d: mlen(data, P, d) for d in dlist}
    tiesL = ties_at(data, P, L if isinstance(L, int) else 9)
    ties9 = ties_at(data, P, 9)
    inc = scan_incidentals(data, P, dlist, L if isinstance(L, int) else 9, meta)
    et = earliest_tie(data, P, dlist, L if isinstance(L, int) else 9)
    enc, enc_out = encode_bytes(data)
    rec = {"cell": cell_id, "phase": phase, "P": P, "dlist": dlist, "L": L,
           "seed": seed, "N": N, "helpers": meta.get("helpers"),
           "actual": actual, "ties_at_L": tiesL, "ties_at_9": ties9,
           "n_inc": len(inc), "incidentals": inc[:12], "earliest_ties": et}
    if enc is None:
        rec.update({"encode": "FAIL", "enc_out": enc_out})
        results.append(rec); log(f"CELL {cell_id} ENCODE-FAIL"); return
    rec["enc_len"] = len(enc)
    try:
        blocks, term = block_walk(enc)
    except ValueError as e:
        rec.update({"parse": f"WALK-FAIL {e}"}); results.append(rec); return
    infos = []
    for b in blocks:
        if b["type"] == "raw":
            infos.append({"type": "raw", "pos": b["pos"], "decoded_size": b["decoded_size"]})
        else:
            try: infos.append(parse_comp_block(enc, b))
            except Exception as e: infos.append({"type": "comp", "pos": b["pos"], "parse_error": str(e)})
    info = {"blocks": infos, "term": term}
    bsumm = []
    for b in infos:
        if b.get("type") == "raw": bsumm.append(f"RAW({b['decoded_size']})")
        elif "parse_error" in b: bsumm.append("COMP-ERR")
        else: bsumm.append(f"COMP(dec={b['decoded_size']} modes={','.join(b['mode_names'])} t={b['token_count']} l={b['length_count']} lit={b['literal_count']} d={b['distance_count']} bs={b['bitstream_size']})")
    rec["blocks"] = bsumm
    dec, dec_out = decode_bytes(enc, N)
    rec["accept"] = "ACCEPT" if dec is not None else "REJECT"
    rec["roundtrip"] = (dec is not None and bytes(dec) == bytes(data))
    if any(b.get("type") == "raw" for b in infos) and len(infos) == 1:
        rec["solved"] = "RAW-FALLBACK"
        rec["winner_at_P"] = {"at": "RAW-BLOCK-NO-TOKENS"}
        results.append(rec); log(f"CELL {cell_id} RAW-FB {rec['accept']} rt={rec['roundtrip']}"); return
    ok, res, events = solve_stream(bytes(data), info)
    rec["solved"] = ok
    rec["solve_detail"] = res
    if not ok:
        results.append(rec); log(f"CELL {cell_id} UNSOLVED {res}"); return
    # matches near/in span
    lo, hi = P - max(dlist) - 8, P + (L if isinstance(L, int) else 16) + 8
    inspan = [e for e in events if e["kind"] == "MATCH" and lo <= e["out_start"] <= hi]
    rec["matches_in_span"] = [
        {"pos": e["out_start"], "len": e["out_len"], "nom": e["mlen_nom"],
         "clamp": e["clamped"], "d": e["d"], "via": e["via"], "byte": e["tok_byte"],
         "sym": e["sym"], "suf": e["suf"], "blk": e["block"],
         "recent_after": list(e["tok_full"]["recent_after"])}
        for e in inspan]
    # winner at P
    w = None
    for e in events:
        if e["kind"] == "MATCH" and e["out_start"] == P:
            t = e["tok_full"]
            # recent before = need previous token's recent_after or init
            w = {"at": "MATCH-START", "pos": P, "len": e["out_len"], "nom": e["mlen_nom"],
                 "d": e["d"], "via": e["via"], "byte": e["tok_byte"], "sym": e["sym"],
                 "suf": e["suf"], "blk": e["block"], "tok_i": t["i"],
                 "lit_run": t["lit_run"], "mcode": t["mcode"],
                 "recent_after": list(t["recent_after"])}
            break
    if w is None:
        for e in events:
            if e["kind"] in ("MATCH", "LIT", "RAW", "FIRST-BYTE"):
                s = e["out_start"]; l = e["out_len"]
                if s <= P < s + l:
                    w = {"at": f"INSIDE-{e['kind']}", "cover_start": s, "cover_len": l,
                         "blk": e.get("block")}
                    if e["kind"] == "MATCH":
                        w.update({"cover_d": e["d"], "cover_via": e["via"], "cover_byte": e["tok_byte"]})
                    break
    rec["winner_at_P"] = w if w else {"at": "NOT-COVERED"}
    # first match in span (earliest decision)
    ms = sorted([e for e in events if e["kind"] == "MATCH" and e["out_start"] >= lo and e["out_start"] <= hi],
                key=lambda e: e["out_start"])
    if ms:
        e = ms[0]
        rec["first_match_in_span"] = {"pos": e["out_start"], "d": e["d"], "via": e["via"],
                                      "len": e["out_len"], "byte": e["tok_byte"]}
    results.append(rec)
    log(f"CELL {cell_id} {rec['accept']} rt={rec['roundtrip']} solved={ok} winner={w}")

def build_tradeoff_cell(N, P, dn, Ln, df, Lf, seed=0x1234):
    base = build_tradeoff(N, P, dn, Ln, df, Lf, seed=seed)
    buf = bytearray(base)
    # helpers after max end
    Lmax = max(Ln, Lf)
    hend = P + Lmax + 1
    hps = []
    Hp = hend + 8 + 4
    for hi, (dh, Lh) in enumerate([(8, 16), (8, 16)]):
        if hi == 1: Hp = Hp + 16 + 12
        assert Hp - dh - 1 > hend and Hp + Lh + 1 < N, f"helper {hi} bounds"
        hg = [[Hp + k, Hp - dh + k] for k in range(Lh)]
        plant_equalities(buf, hg, 0xD0 + hi)
        if buf[Hp + Lh] == buf[Hp - dh + Lh]:
            buf[Hp + Lh] ^= 0x5A
        hps.append((Hp, dh, Lh))
    meta = {"helpers": hps, "contest_span": list(range(P - max(dn, df) - 1, P + Lmax + 2))}
    return buf, meta

def phase_a():
    for (d1, d2) in [(1, 9), (2, 10), (4, 20), (8, 40)]:
        for L in range(3, 33):
            b, m = build_cell(300, 200, [d1, d2], L)
            do_cell(f"a-d{d1}-{d2}-L{L:02d}", b, 200, [d1, d2], L, "a", m, 0x1234)

def phase_b():
    for (Ln, Lf) in [(20,12),(12,20),(16,12),(12,16),(20,16),(16,20),(24,12),(12,24),
                     (24,20),(20,24),(10,16),(16,10),(9,16),(16,9),(9,12),(12,9),(28,12),(12,28)]:
        b, m = build_tradeoff_cell(300, 200, 4, Ln, 40, Lf)
        do_cell(f"b-n4x{Ln}-f40x{Lf}", b, 200, [4, 40], f"{Ln}v{Lf}", "b", m, 0x1234)
    for (Ln, Lf) in [(20,12),(12,20),(16,16)]:
        b, m = build_tradeoff_cell(300, 200, 8, Ln, 40, Lf)
        do_cell(f"b-n8x{Ln}-f40x{Lf}", b, 200, [8, 40], f"{Ln}v{Lf}", "b", m, 0x1234)

def phase_c():
    for L in [9, 12, 16, 24, 32]:
        b, m = build_cell(320, 220, [4, 20, 40], L)
        do_cell(f"c-4-20-40-L{L:02d}", b, 220, [4, 20, 40], L, "c", m, 0x1234)
    for L in [10, 20]:
        b, m = build_cell(320, 220, [2, 10, 30], L)
        do_cell(f"c-2-10-30-L{L:02d}", b, 220, [2, 10, 30], L, "c", m, 0x2222)

def phase_d():
    for (d1, d2) in [(4, 20), (8, 40)]:
        for L in [12, 20]:
            P0 = d2 + 1
            b, m = build_cell(300, P0, [d1, d2], L)
            do_cell(f"d-start-d{d1}-{d2}-L{L}-P{P0}", b, P0, [d1, d2], L, "d-start", m, 0x1234)
            b, m = build_cell(8000, 5000, [d1, d2], L)
            do_cell(f"d-midbig-d{d1}-{d2}-L{L}-P5000", b, 5000, [d1, d2], L, "d-mid", m, 0x1234)

def phase_aux():
    for (d1, d2) in [(9, 40), (12, 40), (16, 48)]:
        for L in [9, 12, 16, 20]:
            b, m = build_cell(300, 200, [d1, d2], L)
            do_cell(f"x-clean-d{d1}-{d2}-L{L:02d}", b, 200, [d1, d2], L, "aux", m, 0x1234)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "a"): phase_a()
    if which in ("all", "b"): phase_b()
    if which in ("all", "c"): phase_c()
    if which in ("all", "d"): phase_d()
    if which in ("all", "x"): phase_aux()
    json.dump(results, open(os.path.join(HERE, f"results2_{which}.json"), "w"), indent=1)
    for r in results:
        print(f"{r['cell']} enc={r.get('enc_len')} {r.get('accept')} rt={r.get('roundtrip')} "
              f"blk={r.get('blocks')} solved={r.get('solved')} winner={r.get('winner_at_P')} "
              f"ties9={r.get('ties_at_9')} ninc={r.get('n_inc')}")
    RAWLOG.close()
