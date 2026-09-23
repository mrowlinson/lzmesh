#!/usr/bin/env python3
"""diff_tok.py — token-stream diff E05 vs E09 for one input (PROVEN hdec replay).
Usage: diff_tok.py <e05bin> <e09bin> <inputbin> [--dump N]
Decodes both (clamp replay), verifies both, prints: counts/symsha per block per level,
first-differing-token per block with full rows, total differing rows, span check.
Exit 0 both verified (even if DIFFER); 1 verify fail.
"""
import sys, hashlib
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tchan import parse_blocks
from hdec import decode_block_full, sha8

def dec_all(enc, exp):
    blocks, ok = parse_blocks(enc)
    assert ok, "container walk fail"
    out, off, recent = [], 0, [1, 1, 1, 1]
    hist = bytearray()  # cross-block window (S4.2.a matches reach prior blocks)
    for blk in blocks:
        if blk["tag"] == 0:
            seg = enc[blk["pos"]+5:blk["pos"]+5+blk["ds"]]
            out.append({"raw": True, "blk": blk, "match": seg == exp[off:off+blk["ds"]]})
            hist += seg
            off += blk["ds"]; continue
        r = decode_block_full(enc, blk, off, bytes(hist))
        assert "err" not in r, r.get("err")
        if True:  # chained recompute with history window (clamped)
            lits = r["syms"]["lit"]
            ob = bytearray(); lcur = 0; rec = list(recent)
            if off == 0:
                ob.append(lits[0]); lcur = 1
            for row in r["rows"]:
                room = blk["ds"] - len(ob)
                ob += bytes(lits[lcur:lcur + min(row["lr"], max(room, 0))]); lcur += row["lr"]
                if row["nd"]: d = row["dis"]; rec = [d] + rec[:3]
                else:
                    d = rec[row["rep"]]; s = row["rep"]
                    for j in range(min(s, 3), 0, -1): rec[j] = rec[j-1]
                    rec[0] = d
                row["dused"] = d
                room = blk["ds"] - len(ob)
                for k in range(min(row["ml"], max(room, 0))):
                    src = len(hist) + len(ob) - d
                    win = hist + ob
                    ob.append(win[src])
            r["replay"] = bytes(ob); r["lit_used"] = lcur; r["recent_out"] = rec
            r["ok"] = (len(ob) == blk["ds"] and lcur == len(lits))
        r["match"] = (r["replay"] == exp[off:off+blk["ds"]])
        r["blk"] = blk
        recent = r["recent_out"]; hist += r["replay"]; off += blk["ds"]
        out.append(r)
    return out, off == len(exp)

def fmt_row(r):
    d = f"ND d={r['dused']}(sym={r.get('dsym',0):02x}/{r.get('sb',0)}b)" if r["nd"] else f"rep{r['rep']} d={r['dused']}"
    return f"t{r['i']}: tok={r['tok']:02x} lr={r['lr']} {d} ml={r['ml']}(c{r['mc']})"

def main():
    N = 6
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--dump" in sys.argv: N = int(sys.argv[sys.argv.index("--dump") + 1])
    e5, e9, inp = (open(a, "rb").read() for a in args[:3])
    A, oka = dec_all(e5, inp); B, okb = dec_all(e9, inp)
    va = all(x.get("match") and (x.get("raw") or x.get("ok")) for x in A)
    vb = all(x.get("match") and (x.get("raw") or x.get("ok")) for x in B)
    print(f"verify E05={va} E09={vb} total_ok={oka and okb} nblocks={len(A)}v{len(B)} out={len(e5)}v{len(e9)}")
    if not (va and vb and oka and okb): return 1
    if len(A) != len(B):
        print(f"BLOCK-COUNT-DIFF {len(A)} vs {len(B)}"); return 0
    for bi, (a, b) in enumerate(zip(A, B)):
        if a.get("raw") or b.get("raw"):
            print(f"blk{bi}: raw={a.get('raw')}v{b.get('raw')} ds={a['blk']['ds']}v{b['blk']['ds']}")
            continue
        ba, bb = a["blk"], b["blk"]
        ca = (ba["tok"], ba["lenc"], ba["litc"], ba["disc"])
        cb = (bb["tok"], bb["lenc"], bb["litc"], bb["disc"])
        sa = tuple(sha8(a["syms"][k]) for k in ("lit", "tok", "len", "dis"))
        sb = tuple(sha8(b["syms"][k]) for k in ("lit", "tok", "len", "dis"))
        same = "SAME" if (ca == cb and sa == sb) else "diff"
        print(f"blk{bi}: ds={ba['ds']}v{bb['ds']} bl={ba['bl']}v{bb['bl']} counts{ca}v{cb} symsha{sa}v{sb} -> {same}")
        if same == "SAME": continue
        ra, rb = a["rows"], b["rows"]
        # span check: cumulative starts
        def starts(rows):
            o, s = 1 if bi == 0 else 0, {}
            for r in rows: s[r["i"]] = o; o += r["lr"] + r["ml"]
            return s
        # compare token-by-token while aligned
        nd = 0; first = None
        for x, y in zip(ra, rb):
            if (x["tok"], x["lr"], x.get("dused"), x["ml"]) != (y["tok"], y["lr"], y.get("dused"), y["ml"]):
                nd += 1
                if first is None: first = (x, y)
        print(f"  rows {len(ra)}v{len(rb)}, differing rows: {nd}")
        if first and N:
            print(f"  E05: {fmt_row(first[0])}")
            print(f"  E09: {fmt_row(first[1])}")
            # show ±2 context rows
            i0 = first[0]["i"]
            for k in range(max(0, i0-2), min(len(ra), len(rb), i0+3)):
                mk = ">" if k == i0 else " "
                print(f"   {mk} E05 {fmt_row(ra[k])}")
                print(f"   {mk} E09 {fmt_row(rb[k])}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
