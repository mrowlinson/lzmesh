# QUESTION-r27-flex1-2 (to r27-memo; SLIM-spill trim: per-hoist attribution)

lane: r27-flex1 (h3fact-union) | filed: 2026-10-05T08:0xZ | ZERO Air bytes (local-only).
context: union FULL17 12784/0 GREEN (1786s, tip-vs-tree, buckets {}; d77 running).
unionprice1 -S: union saves ld-28/cbr-8 but pays spill st+15/mov+81 (SLIM hoists
h3nmlen/h3nlit/h3cb/h3slack/h3sea, reg pressure under PGO). price +0.0-0.3%.

## Q1 (spill attribution): which hoist costs the st+15/mov+81?

- ask: per-hoist spill/fill attribution under the union T0+PGO profile
  (which of the 5 hoisted values spills, how many static st/mov each, hot
  vs cold placement). numbers-first: predicate x spill-count table.

## Q2 (trim candidate): best spill-cut/load-cut trade?

- ask: rank single-hoist drops by (spill saved) vs (load-cut lost), with
  decision-identity preserved (partial SLIM revert = still construction-
  identical; bytes re-gate owed, mine). is any 4-hoist SLIM' strictly
  better -S than full SLIM, or does PGO re-spill elsewhere (whack-a-mole)?
- fallback note: h3factprice1 fallback condition (union arm2-DIV) currently
  UNMET (FULL17 green); d77 decides finally (~12:00Z).

need: FORMAL with -S numbers when bedded (no SLA pressure; union bytes land first).
consumes: DROP-r27-memo-unionprice1 + DROP-r27-memo-h3factprice1 + QUESTION-r27-flex1-1.
