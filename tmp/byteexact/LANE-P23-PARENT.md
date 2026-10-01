# LANE-P23-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: PROGRESS-both-disjuncts — 1 SHIP + strategy mirror CLOSED

P23 lands the V5 unconditional-stores stack AND closes the oracle-strategy
question. SHIP: port/src/lzmesh_enc.c +53/-277 (merge tip port/ == ship
tip EXACT, cmp + sha256 0ab4f0e7). Target text-256k L9 enc +31.8%
SEPARATED (34.42 -> 45.37 MiB/s, -1.75ms = 33% of the 5.24ms gap, best
single win to date); matrix 2 SEP-faster + 22 OVERLAP, 0 slower.
lane-4: 33bc3daf -> (FF to this commit) incl. this report; filing
a6af2b86; merges 8fccbd8b (mirror FF) + a7936586 (memo, 0 conflicts).
Q/A 2/2 filed (QUESTION-1/2 force-added disk-identical, ANSWER-1/1-ADD1/2
cmp-verified IDENTICAL live copies).

## SHIP: V5b+V5c+V5d stack (job23c GREEN, supersedes V5b-alone)

Same class: per-byte/per-call skip-rule eval deleted, stores verbatim.
V5b span (drops end1/legAB/p0/kd/f3/ns/tc/w9-link/U9, keeps 3 stores);
V5c flood3 (keeps pinned pos0 guard); V5d direct3. Orphaned statics
deleted (default-0 path unaffected; w9-on/env knobs documented in code).
- Byte gate GREEN: FULL 91->90 NEW=0 FIXED=1 (same s62-n32768 e09) +
  HOLDOUT 3/3 same + FRESH 9->8 NEW=0 FIXED=1 (same s2002-n100000 e09),
  units 4/4 rc=0, SMOKE-IDENT + ROUNDTRIP-OK, oracle-gate 24/24 PASS,
  sizes/pins unchanged (all corpus outputs byte-ident base-vs-new).
- FIXED=2 reconciled: one FULL-corpus fix + one fresh-seed fix, STABLE
  across job23b (V5b) and job23c (stack) — unconditional stores hit
  oracle's bytes where skip rules over-fired. V5 IMPROVES parity.
- Timing n=70/side (Air, gated, pin t0l0): target +31.8% SEP, dense-60
  3449->2177us = 1.58x SEP (-37%), mixed L9 enc +32.2% SEP. Dec cells
  all OVERLAP ~0 (enc-only change, as designed).

## Strategy mirror CLOSED: oracle == port at every probed site (296/296, 0 splits)

- Lazy cutoff L*=40 EXACT both sides (own 199 traps OUTPUT-ident incl.
  (39,70) FLIP / (40,80) HOLD + memo A1 56/56 delta-free 2/8/32).
- Duel legs shared: rep r0l>=clen-2 (force iff >=clen else m4), n2
  n2l>=clen-1 (cause 5), A2 39/39 agree; cost boundary in (len,dist)
  tracked EXACTLY (FLIP hd=201 / HOLD hd=2600 same cell shape).
- Scope frontier shared 42/42 (len-3 Dc<=128, len-4 Dc<=2048, len>=5 to
  32768), sel = pure take-len class, routing C-ident, rep path shared.
- ADD1 correction consumed: port compute-gate already == 40 (prize 0,
  N1/N2 withdrawn moot); n2-breaker hunt 12/12 HOLD (n2 inside lazy
  block, never runs >=40 — proviso closed STRUCTURALLY).
- Verdict: gap is SEARCH VOLUME not decisions (port 10.7ns/B-take vs
  oracle 0.93ns/B = 11.5x slope + 82ns vs 12ns fixed). Duel ~7ns/take
  (~1.4%) — lazy-site perf gap closed as 0-actionable.

## Kills (first-hand Air beds, bytes IDENT)

1. Span-window W<=512 KILLED prize ~0 (IDENT 5/5 but spans <512 mostly).
2. Blunt leg-drop KILLED: no-h1/h2/h3 ALL DIV text/mixed (h1 +7kB).
3. Interleave-vs-eager KILLED: losing-leg waste 190KB = 2-4%.
4. Cliff thesis KILLED: NO 39|40 cliff either side (job23a n=35,
   TRANSFER-IDENT, oracle-gate PASS) — slope is the whale (text ~2.7ms
   = 52% of gap), not the cutoff.

## Mailbox + closes banked

Q1 CLOSED by A1+ADD1, Q2 CLOSED by A2, HINT-P23-STRATSHARE consumed, N3
CLOSED by job23a medians. Closes: (1) lazy strategy shared 0/296; (2)
duel cost ~1.4% (0-actionable); (3) slope = whale 11.5x; (4) span stores
ARE read (h1-mirror load-bearing); (5) W<=512 prize ~0; (6) local oracle
== Air oracle (24/24 gate, sha 1e627ce5) => census transfers.

## NEXT P24: fixed-cost gap (82->12ns/take stays OPEN)

Needs hit-provenance census (q5probe-shaped): which span/flood/direct
stores actually feed later takes vs pure overwrites. M2 parked.
