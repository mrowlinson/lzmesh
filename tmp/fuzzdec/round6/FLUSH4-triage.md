# R6 FLUSH4 — triage: M21 null-delta, full carry, zero new rows (task 4 DONE)

- Classes: (DIFF,MUT) 0 / (REV,MUT) 8 / (ZA,MUT) 417.
  Zero (DIFF,VALID), zero valid findings of ANY kind (2,240/2,240
  valid agree), zero CRASH/TIMEOUT/NONDET.
- Row-identity R5->R6: EVERY bucket added=0 removed=0 (ZA 417,
  REV 8, DIFF 0, CRASH 0, NONDET 0). R5-only rows 0, R6-only
  rows 0 — closure redrive vacuous. Transitions: ZA->ZA 417,
  REV->REV 8, nothing else.
- e00 REV-8 verdict: NOT CLOSED. 8/8 still REV, all plen==raw
  on R6 port; R5 port rc=0 on all 8 (same behavior both
  rounds). M21 wrap-split falsifies the wrap hypothesis for
  this class — non-wrap, non-cap mechanism (REV-C21-gap lane,
  P1). Silent acceptance of oracle-refused corrupt streams.
- ZA-417 verdict: NOT CLOSED. Set-identical R5->R6 (added 0
  removed 0; same op/sel breakdown: e00 288 / e01 50 / e05 44
  / e09 35; byte1 108 / bit3 97 / bit1 88 / byte4 83 / swap2
  41). 10/10 smallest re-probed ZA-CONFIRMED (oracle ok full
  raw_len bytes, port refused). Decoder-leniency lane, P1.
- TRUNC verdict: stays GONE. DIFF bucket empty over all
  109,760 pairs (no both-ok divergence anywhere).
- Expansion verdict: stays GONE. DIFF empty; all 8 REV
  plen==raw (explicit re-probe); ZA port-refused. Zero
  plen>olen rows.
- Seeds: 425/425 carried mut rows byte-identical R5->R6
  (moved 0); both repros byte-identical to R5 (R6R1==R5R1,
  R6R2==R5R2).
- Flow books: R5 ok 27,785 -> R6 27,785; ref 81,550 -> 81,550.
  Exact standstill at every level (shard agrees identical too).
- Repros: 2/2 live-verified (R6R1 rev-carried-e00 51B: oracle
  refused / port ok 100B; R6R2 za-mut 23B: oracle ok / port
  refused) + manifest.json.
- Next: FUZZDEC-R6.md (task 5).
