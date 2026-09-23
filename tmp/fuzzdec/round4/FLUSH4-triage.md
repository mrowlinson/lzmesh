# R4 FLUSH4 — triage: transitions balance to the row (task 4)

- Classes: (DIFF,MUT) 2698 / (REV,MUT) 1976 / (ZA,MUT) 417.
  Zero (DIFF,VALID), zero valid findings of ANY kind (2,240/2,240
  valid agree), zero CRASH/TIMEOUT/NONDET.
- Expansion verdict: GONE. 5/5 R3 rows now both-ok-equal (preview +
  campaign + closure agree); zero R4 rows with plen>olen (max plen
  1024; all DIFFs plen<olen).
- REV verdict: 8/16 closed (all non-e00 -> both-refused, REV-C21
  proven on that class); 8/16 carried (all e00, plen==raw, incl
  R3R5 lineage); +1,968 NEW (R3-port-refused -> R4-port-ok).
  New REV plen: 1,736 at 1024B / 231 at full raw (trunc1-heavy:
  128) / 1 at raw-1 (129->128 bit3).
- TRUNC-1024 (new DIFF class): port emits EXACTLY 1024B on all 2,698
  rows (raw 1025..65536, oracle emits full raw or DECODE_SIZE);
  70/70 sampled port outputs are exact oracle prefixes (pure
  truncation, zero corruption). Ops: append_garbage 1344 +
  dup_concat 1344 + splice_ins 7 + byte4 2 + bit3 1. Trigger =
  length-extending/trailing-data mutants (+3 same-length odd rows,
  same signature). Visible only when oracle output >1024B.
- ZA delta: 1,606 -> 417, strict subset (added 0). Removed 1,189 =
  131 valid + 913 mut -> both-ok-equal, 145 mut -> TRUNC-1024 DIFF.
  Remainder 417 all mut (e00 288 / e01 50 / e05 44 / e09 35;
  byte1 108 / bit3 97 / bit1 88 / byte4 83 / swap2 41).
- Flow books balance exactly: ok -1504 = +1044 ZA->ok +5 exp->ok
  -2553 ok->DIFF; ref -1960 = +8 REV->ref -1968 ref->REV.
- Seeds: 570/570 carried mut rows byte-identical R3->R4 (moved 0).
  R3-pair provenance: 57/60 DIFF sample were R3 both-ok-equal
  (3 ex-ZA); 1968/1976 REV rows were R3-port-refused (8 carried).
  Both regressions are pure M17-introduced, oracle constant.
- Repros: 6/6 live-verified (R4R1 trunc-big 65536->1024, R4R2
  off-by-one 1025->1024, R4R3 rev-fullaccept trunc1, R4R4 rev-1024,
  R4R5 rev-carried-e00, R4R6 za-mut 23B) + manifest.json.
