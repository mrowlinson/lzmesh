# R5 FLUSH4 — triage: M20 closes TRUNC + REV-1024, zero new rows (task 4)

- Classes: (DIFF,MUT) 0 / (REV,MUT) 8 / (ZA,MUT) 417.
  Zero (DIFF,VALID), zero valid findings of ANY kind (2,240/2,240
  valid agree), zero CRASH/TIMEOUT/NONDET.
- TRUNC-1024 verdict: GONE. 2,698 -> 0, DIFF 0 on every shard;
  closure: all 2,698 now both-ok-equal. No truncation anywhere.
- REV verdict: 1,976 -> 8 (added 0). The 8 are the carried e00
  (plen==raw on both R4 and R5 port, non-cap mechanism, R3R5
  lineage). All 1,968 M17-new (1,736 plen-1024 + 231 full-accept
  lookalikes + 1 raw-1) now both-refused. REV-1024 subclass GONE.
- ZA verdict: 417 IDENTICAL SET (added 0 removed 0, same op/sel
  breakdown: e00 288 / e01 50 / e05 44 / e09 35; byte1 108 /
  bit3 97 / bit1 88 / byte4 83 / swap2 41). Untouched by M20,
  as predicted (bigger cap cannot flip refuse->accept).
- Expansion verdict: stays GONE. DIFF bucket empty (no both-ok
  divergence on any of 109,760 pairs); all 8 REV plen==raw
  (explicit re-probe); ZA port-refused. Zero plen>olen rows.
- Closure: 4,666 R4-only rows redriven vs R5 pair — 2,698 DIFF ->
  both-ok-equal, 1,968 REV -> both-refused, zero surprises.
- Seeds: 425/425 carried mut rows byte-identical R4->R5 (moved 0);
  both repros byte-identical to R4 (R5R1==R4R5, R5R2==R4R6).
- Flow books balance exactly: ok +2698 = DIFF->ok; ref +1968 =
  REV->ref. (R4 ok 25,087 -> R5 27,785; ref 79,582 -> 81,550.)
- Repros: 2/2 live-verified (R5R1 rev-carried-e00 51B: oracle
  refused / port ok 100B; R5R2 za-mut 23B: oracle ok / port
  refused) + manifest.json.
- Next: FUZZDEC-R5.md (task 5).
