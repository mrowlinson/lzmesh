# DROP-r27-tL5d-bytes2 (TIER verdict: NEW=0 all tiers, finding sets byte-equal tip; (e) MET)

lane: r27-tL5d | tipbase-r27tL5d.log R27T5D-TIPBASE-DONE (pid 72327 batch capped).
tip CLI (dec-tip.c 0dae2df4) tiers same box/oracle: HOLD 3008/3 + FRESH 3008/8 + d77 57904/90.

## NEW-diff (cell-ID sets, remote + independent local re-verify)

- HOLD: d1=3 tip=3 NEW=0 MISSING=0 SETS-EQUAL. FRESH: 8/8/0/0 EQUAL. d77: 90/90/0/0 EQUAL.
- all 101 fails pre-existing tip-vs-Air-oracle ENC DIVs (oracle-OS-differing, proven).
  d1 (dec-only) introduces ZERO byte divergences on 76K cells x2 CLIs + FULL 0/0 x2.
- (e) FULL/HOLD/FRESH/d77 NEW=0 MET (std-self AND d1pgo CLI).

## (f) units re-run submitted serial (pid 1601, port_cli-first both modes, bar 1083/1076)

## consumes

- DROP-r27-tL5d-bytes1 + tipbase/ ev (committed) + bytes/ ev.
