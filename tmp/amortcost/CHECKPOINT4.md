# AMORTCOST checkpoint 4 — (c) 2 cells done (C collapsed, C2 distinct wins)
- C (same-filler CC): giant-match collapse, single tok3-6, enc47-74, d4095=d4096 identical. invalid for L3 edge (long-match bound, not L3). discarded, kept as C.log (negative control: identical fillers collapse).
- C2 distinct fillers (0x10..0x41): d4095 probe tok101 len252 lit54 dist50 REP 4e region178 enc253; all tok100 dist49 enc257; first tok99 dist48 enc260; mid tok99 dist48 enc260; last tok100 dist49 enc259. ALL TAKEN (first/mid/last all delta, no partial). dist50 all 4e new (no rep use for L3/d4095 even when rep avail).
- C2 d4096 probe tok51 REP c7 len302 lit204 dist0 region229 enc250; all/first/mid/last same counts 51/302/204/0 enc252-253 (Huffman noise +2/+3, counts identical). ALL SKIPPED.
- marginal in 50x: P1 saves 4 (253v257 gain+4) vs isolated costs 5 (gain-5). sign flips, decision same.
- single COMP block all C2 (205k in one block! budget doubles cap? observed, note).
- next: AMORTCOST.md + final
