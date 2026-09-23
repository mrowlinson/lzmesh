# GAPLOG-u6q — P1 mechanism hunt (e00-8 REV + ZA-417) — STAGE-6 BUILD

Wall: SPEC-v2 + lane + AUDIT + R6 only. No port-source, no evidence.
Base: impldec/lzmesh_dec.c with u6p wrap-split LANDED (decode_len
wrapped+saturate, lit FAIL on wrap, match saturate). R6 FALSIFIED
wrap-split for both classes (e00-8 persists, ZA set-identical).

## FLUSH1 — Task1 reads (partial)
- R6 verdict: PASS-WITH-KNOWN-REMAINDER null-delta. 107520 mutants.
  REV 8/8 still REV (all plen==raw, e00, R6R1 s01-n100-sparse e00
  swap2 m13 raw100 len51 oracle-refused/port-ok-100B). ZA 417/417
  still ZA (R6R2 s06-n33-run e00 byte1 m39 raw33 len23 oracle-ok-33B/
  port-refused). Breakdown e00 288/e01 50/e05 44/e09 35; byte1
  108/bit3 97/bit1 88/byte4 83/swap2 41. both-ok 27785,
  both-refused 81550, rechecks 425, 0 nondet. No row tables in
  FUZZDEC-R6.md proper — repro IDs + counts only; mechanism hunt
  proceeds from class signatures + v2 clauses.
- v2 accept/reject map (decoder): S2.1 tags 00/01/FF else 0; S2.3
  C2 ds0/C4 bo<9/C5 bo<=fo/C6 fo<ds + D>fo COMP else RAW; S2.4 C6/C7
  strict, sizer END-exact vs decoder ignore-trailing; S2.5 footer
  modes/counts; S2.6 count0-RAW; S3.3 ib1..23/region>index/starts;
  S3.8 bitmap!=0/Kraft1024x2/meta<=7; S3.9 grammar mc0-accept/rep3-
  accept/sel5-7-accept; S3.10 len codec; S3.11 dist codec; S4.1.b
  first-litc>0; S4.2 scratch ceil; S4.3 E1 order C16/C14/C13/C18/
  end C17..C21; S4.4 match-truncate/lit-C18/C21; S4.5 0-only/cap-
  prefix; S4.8 END-return; S6.3 u32 wrap accept iff 1<=d'<=bytes;
  S6.5 per-block C3 + entry gate; S7.2 modes3-7 reject/hi-ignore.
- Falsified (R6): u6p wrap-split (lenbytes u32 wrap) moves ZERO rows.
  e00-8 = NON-WRAP NON-CAP (M20 cap-fix also left R4R5). ZA-417 =
  non-wrap (port over-refuses, oracle accepts).
- Next: read dec.c replay tail + GAPLOG-u6p + AUDIT DELTAs, then
  hypothesize.

## FLUSH2 — Task3 ZA fix LANDED (fetch slack)
- Edit dec.c fetch: off!=br_len -> off>br_len (allow over-long
  [9,bo) slack, ignore trailing; under-long still FAILs in fetch).
  Basis: S3.3 E-decode over-long ACCEPT + S4.6 pads-ignored analogue;
  v2 has NO exact-match clause (G-u6b-FETCH1 was guess). Valid-safe:
  enc emits exact (off==br_len), still accept. Predicts ZA rows with
  bo+ / count/mode-shrink slack flip to both-ok.
- Next: e00 reject + compile.

## FLUSH3 — Task2 e00 fix LANDED (over-long 5B)
- Edit dec.c decode_len: 5B path with u<=254 -> FAIL (C16-class).
  Basis: S3.10 1B covers escape..escape+254, 255 triggers 5B; 5B
  with u<=254 is non-minimal over-long. Valid-safe: enc emits
  minimal (min2 u=16777206, run64/N35 1B). Predicts e00 REV rows
  with 5B-over-long flip to both-refused. SPEC-QUERY owed: v2
  silent on lenbytes minimality (ib explicitly no-minimality S3.3;
  lenbytes unmentioned) — file if R7 keeps REV.
- Next: verify + compile.

## FLUSH4 — Task5 compile green
- `cc -std=c11 -Wall -Wextra -Iportrepo/include -c` OK zero warnings
  (COMPILE-OK).
- Next: verify probes.

## FLUSH5 — Task4 verify FINAL
- Probes 5/5 ALL-PASS post-fix (transient C + binary in repo tmp/,
  rm after, zero kept; forged from v2 S3.10/S3.1):
  P1 over-long 5B (u16 run19 ds20) REFUSES 0; P2 minimal 5B (u255
  run258 ds259) ACCEPTS 259x'A'; P3 slack (bo13 3B+1pad ds20)
  ACCEPTS 20x'A'; P4 exact L0-run20 ACCEPTS 20x'A'; P5 under-long
  (bo11 need3/have2) REFUSES 0.
- Discriminator (reverted copy, 2-hunk revert, rm after): P1 ACCEPTS
  20 (REV plen==raw signature), P3 REFUSES 0 (ZA signature), P2/P4/
  P5 identical. Flips P1 20->0, P3 0->20 are exactly these edits.
- R6-row proof NOT claimable in-lane (bins + oracle outside wall);
  rerun predictions: e00 REV rows with 5B-over-long flip to both-
  refused; ZA rows with byte-region slack flip to both-ok-equal;
  valid unaffected (exact minimal still accept; P2/P4 prove).
- Files: lzmesh_dec.c 2 hunks (fetch slack + decode_len over-long);
  GAPLOG-u6q this file. No commits. Wall kept.
