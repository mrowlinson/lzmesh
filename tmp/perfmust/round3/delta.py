#!/usr/bin/env python3
"""R2->R3 join: per-cell absolute deltas on identical-byte cells (stdout)."""
import csv

def load(p):
    rows = list(csv.DictReader(open(p), delimiter="\t"))
    d = {}
    for r in rows:
        for k in ("seed", "size", "a_enc_med", "a_dec_med", "p_enc_med", "p_dec_med",
                  "a_encB", "p_encB"):
            r[k] = int(r[k])
        d[(r["seed"], r["size"], r["fam"], r["level"])] = r
    return d

r2 = load("../round2/perfmust.tsv")
r3 = load("perfmust.tsv")
assert set(r2) == set(r3), "cell key mismatch"
print("cells=%d" % len(r3))

# port-absolute ratio R3/R2 (>1 faster) on cells where port bytes identical R2==R3
import statistics as st
for op, fam, cond in [
    ("enc", "zeros", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"] == 27),
    ("dec", "zeros", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"] == 27),
    ("enc", "random", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"]),
    ("dec", "random", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"]),
    ("enc", "text", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"]),
    ("dec", "text", lambda r2c, r3c: r2c["p_encB"] == r3c["p_encB"]),
]:
    pr, ar = [], []
    for k in sorted(r3):
        a, b = r2[k], r3[k]
        if b["fam"] != fam or not cond(a, b):
            continue
        if a["p_%s_med" % op] > 0 and b["p_%s_med" % op] > 0:
            pr.append(a["p_%s_med" % op] / b["p_%s_med" % op])
        if a["a_%s_med" % op] > 0 and b["a_%s_med" % op] > 0:
            ar.append(a["a_%s_med" % op] / b["a_%s_med" % op])
    print("%s %s port-ident cells=%d portR3/R2 med=%.2f min=%.2f | appleR3/R2 med=%.2f min=%.2f"
          % (op, fam, len(pr), st.median(pr) if pr else 0, min(pr) if pr else 0,
             st.median(ar) if ar else 0, min(ar) if ar else 0))

# port byte-change cells R2->R3 (same input, different port output)
print("\nport byte changes R2->R3:")
n = 0
for k in sorted(r3):
    a, b = r2[k], r3[k]
    if (a["p_encB"], a["p_hash"]) != (b["p_encB"], b["p_hash"]):
        n += 1
        print("s%u-n%u-%s-L%u pB %d->%d %s->%s" % (b["seed"], b["size"], b["fam"], b["level"],
              a["p_encB"], b["p_encB"], a["p_st"], b["p_st"]))
print("changed=%d/288" % n)
print("\napple byte changes R2->R3 (expect 0):",
      sum(1 for k in r3 if (r2[k]["a_encB"], r2[k]["a_hash"]) != (r3[k]["a_encB"], r3[k]["a_hash"])))
