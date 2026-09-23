#!/usr/bin/env python3
"""R16 analyze: architectural census tables from census.jsonl."""
import json
from collections import Counter

WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work"

def shape(row, side):
    nb = row[side + "_nblk"]
    raw = row[side + "_allraw"]
    if not row[side + "_ok"]:
        return "UNPARSE"
    if nb == 1:
        return "RAW1" if raw else "COMP1"
    return "MULTI(%d)" % nb

def main():
    rows = [json.loads(l) for l in open(WORK + "/census.jsonl")]
    print("N=%d" % len(rows))
    # T1: o_shape x p_shape
    t1 = Counter((shape(r, "o"), shape(r, "p")) for r in rows)
    print("--- T1 o_shape x p_shape (top 20)")
    for k, v in t1.most_common(20):
        print("  %s x %s: %d" % (k[0], k[1], v))
    # T2: by selector x o_shape x p_shape
    print("--- T2 selector x o x p")
    t2 = Counter((r["selector"], shape(r, "o"), shape(r, "p")) for r in rows)
    for k in sorted(t2):
        print("  %s %s x %s: %d" % (k[0], k[1], k[2], t2[k]))
    # T3: by shaper x o x p
    print("--- T3 shaper x o x p")
    t3 = Counter((r["shaper"], shape(r, "o"), shape(r, "p")) for r in rows)
    for k in sorted(t3):
        print("  %s %s x %s: %d" % (k[0], k[1], k[2], t3[k]))
    # T4: size buckets x o_nblk>1?
    print("--- T4 sizebucket x o_multi x p_multi (counts)")
    def bucket(n):
        for b in (100, 1000, 4096, 16393, 65536, 1 << 31):
            if n <= b:
                return "<=%d" % b
    t4 = Counter((bucket(r["size"]), r["o_nblk"] > 1, r["p_nblk"] > 1)
                 for r in rows)
    for k in sorted(t4):
        print("  %s o_multi=%s p_multi=%s: %d" % (k[0], k[1], k[2], t4[k]))
    # T5: oracle multi-block geometry: first-block ds distribution
    print("--- T5 oracle-multi first-block ds (top 15)")
    t5 = Counter(r["o_blocks"][0][1] for r in rows if r["o_nblk"] > 1)
    for k, v in t5.most_common(15):
        print("  ds0=%d: %d" % (k, v))
    print("--- T6 port-multi first-block ds (top 15)")
    t6 = Counter(r["p_blocks"][0][1] for r in rows if r["p_nblk"] > 1)
    for k, v in t6.most_common(15):
        print("  ds0=%d: %d" % (k, v))
    # T7: both-COMP1 byte-diff: size/selector spread (fixable-shaped residue)
    both = [r for r in rows if shape(r, "o") == "COMP1"
            and shape(r, "p") == "COMP1"]
    print("--- T7 both-COMP1 N=%d by selector/shaper" % len(both))
    print("  sel:", Counter(r["selector"] for r in both))
    print("  shaper:", Counter(r["shaper"] for r in both))
    print("  sizes:", sorted(Counter(r["size"] for r in both).items())[:20],
          "...")
    # T8: oracle block-count histogram by selector
    print("--- T8 o_nblk hist by selector")
    t8 = Counter((r["selector"], r["o_nblk"]) for r in rows)
    for k in sorted(t8):
        print("  %s nblk=%d: %d" % (k[0], k[1], t8[k]))
    # T9: port RAW1 vs oracle COMP: the general-COMP gap size
    gap = [r for r in rows if shape(r, "p") == "RAW1"
           and shape(r, "o") in ("COMP1",)]
    multi_gap = [r for r in rows if r["o_nblk"] > 1 and r["p_nblk"] == 1]
    print("--- T9 portRAW1-oracleCOMP1 N=%d; oracleMULTI-portSINGLE N=%d"
          % (len(gap), len(multi_gap)))
    print("  multi_gap by sel:",
          Counter(r["selector"] for r in multi_gap))
    print("  multi_gap by shaper:",
          Counter(r["shaper"] for r in multi_gap))

if __name__ == "__main__":
    main()
