# R8 FLUSH4 — triage: 2-row slack delta, REV-8 holds, zero new rows (task 4 DONE)

- Classes: (DIFF,MUT) 0 / (REV,MUT) 8 / (ZA,MUT) 415.
  Zero (DIFF,VALID), zero valid findings of ANY kind (2,240/2,240
  valid agree), zero CRASH/TIMEOUT/NONDET.
- Row-identity R7->R8: ZA added=0 removed=2
  (('03','s06-n64-alphabet','0xe09',2) bit3;
  ('05','s10-n63-sparse','0xe01',37) bit1); REV 8 added=0
  removed=0; DIFF/CRASH/NONDET 0/0. R7-only 2 redrive to
  both-ok-equal; R8-only rows 0. Transitions: ZA->ZA 415,
  REV->REV 8, nothing else.
- e00 REV-8 verdict: NOT CLOSED. 8/8 still REV, all plen==raw
  on R8 port; R7 port rc=0 on all 8 (same behavior both
  rounds). M24 extends the exclusion chain to the 5B-overlong
  arm: cap (M20) + wrap lit/decode_len (M21) + wrap match
  (M23) + overlong-5B (M24) ALL move zero carried REV rows —
  mechanism is non-cap, non-wrap, non-overlong (REV-C21-gap
  lane, P1). Silent acceptance of oracle-refused corrupts.
- ZA verdict: 415 remain (e00 288 SAME / e01 49 / e05 44 /
  e09 34; byte1 108 / bit3 96 / bit1 87 / byte4 83 / swap2
  41). The 2 flips are slack-hunk closes by arm-direction
  elimination (overlong hunk only ADDS refuses, slack hunk
  only ADDS accepts — a refuse->accept flip MUST be slack)
  + port-side probe (oracle ok 64B/63B constant, R7-port
  refused, R8-port ok byte-exact). Remainder is non-slack,
  decoder-leniency lane, P1.
- TRUNC verdict: stays GONE. DIFF bucket empty over all
  109,760 pairs (no both-ok divergence anywhere).
- Expansion verdict: stays GONE. DIFF empty; all 8 REV
  plen==raw (explicit re-probe); ZA port-refused. Zero
  plen>olen rows.
- Seeds: 423/423 carried mut rows byte-stable (moved 0);
  both repros byte-identical to R7 (R8R1==R7R1, R8R2==R7R2).
- Flow books: R7 ok 27,785 -> R8 27,787 (+2 flips);
  ref 81,550 -> 81,550. Sanity exact.
- Repros: 2/2 live-verified (R8R1 rev-carried-e00 51B: oracle
  refused / port ok 100B; R8R2 za-mut 23B: oracle ok / port
  refused) + manifest.json.
- Next: FUZZDEC-R8.md (task 5).
