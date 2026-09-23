# AMORTCOST checkpoint 1 — replication validated
- harness amortenc built, linked libcompression (TARGET_DYLIB unset)
- parser amortparse.py fixed, validates S2 block walk + footer + lane index + distance reconstruct
- rep L3/d4095: probe enc42 lit5 tok3 len7 dist1 tok c7/21/4f dsym4e sb9 suf0 dist4095 lanes6B ib2; ctrl enc37 lit8 tok2 len8 dist0 tok c7 REPEAT EMPTY. MATCH, gain -5. exact sibling match.
- rep L3/d4096: probe enc37 lit8 tok2 len8 dist0 c7 REPEAT EMPTY; ctrl same (5d flip). LITERAL, gain 0. exact match.
- next: (a) 8 cells with BG runs prefix
