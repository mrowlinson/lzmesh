#!/usr/bin/env python3
"""R18 task 4a: S5.7c L1-row ticket — does M34 move L1 rows?
Probes: p31-periodic e01 (M21 L1 take-point shape), g2b reverse-delta
(M26), u23 interior-G2 + adjacent-lead shapes, e01-vs-e05/e09 deltas."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, dec, runs, parse_comp

SELS = ["e01", "e05", "e09"]
X, Y, A, B, C = "X", "Y", "A", "B", "C"

def show(name, data, pinsel=True):
    outs = {}
    for sel in SELS:
        rc, o = enc(data, sel)
        n = len(data)
        tag = "COMP" if o[0:1] == b"\x01" else "RAW"
        p = parse_comp(o, n) if tag == "COMP" else {"ok": "n/a"}
        rcd, back = dec(o)
        outs[sel] = o
        print(f"{name}/{sel}: {tag} size={len(o)} "
              f"fr={p.get('ok') if isinstance(p, dict) else p} "
              f"self={rcd == 0 and back == data} "
              f"bo/fo={p.get('bo')}/{p.get('fo')}" if tag == "COMP" else
              f"{name}/{sel}: {tag} size={len(o)} self={rcd == 0 and back == data}")
    if pinsel:
        b = [outs[s] for s in SELS]
        print(f"{name}: PINSEL e01==e05==e09 -> {b[0] == b[1] == b[2]}")

# p31 periodic (M21 family tile(bytes(range(p))) n100; port e01 was 60B bo44/fo49)
tp31 = (bytes(list(range(31))) * 4)[:100]
show("p31n100", tp31)
# g2b reverse-delta (M26: port COMP29 x3)
show("g2b", runs([(A,9),(X,2),(B,9),(C,9)]))
# u23 interior-G2 exact-end
show("u23-G2", runs([(A,20),(X,2),(B,20)]))
# u23 adjacent lead shorts
show("u23-adjlead", runs([(X,1),(Y,1),(A,12),(B,12)]))
# u21 lead-short (TOKREPEAT repinned family)
show("u21-lead1", runs([(X,1),(A,30),(B,30)]))
# e01-only small rep shapes (L1-row behavior at small n)
show("rep-ab", runs([(A,12),(B,12)]))
show("rep-abc", runs([(A,9),(B,9),(C,9)]))
