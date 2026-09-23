# GAPLOG-u6p — dec RACER-P (e00 REV-8 reject + ZA-417 accept, R4 P1)

Owner: u6p. Sources: SPECFINAL-v2 + AMENDLOG + App-E-AMEND2, lzmesh.h,
DECISIONS.md (M20), lzmesh_dec.c (full re-read), GAPLOG-u6b/u6h/u6k/u6l,
AUDIT.md, FUZZDEC-R4.md. No other reads. No commits. C11 -Wall -Wextra.
RACE: sibling racer-O on u6o (gaplog absent at u6p start; regions unknown
— re-read file before each edit, small unique-match edits, decode_len /
lit_run / match_len region only).

## Docket (P1 accept-side hunter)
- e00 REV-8: carried R3->R4, all e00, plen==raw, C21 did not touch (tc1
  L0 shapes never hit loop-top wblk==ds with ti<tokc except ds==1).
  M20 closed TRUNC-1024 + REV-1024 (cap-side); R4R5-type remains.
- ZA-417: strict R3 subset (added 0), e00 288 / e01 50 / e05 44 / e09 35.
  R4R6-type (port refuses, oracle decodes).
- R4 row .bins + findings.jsonl unreadable from this lane (wall); proof
  here is forged-vector mechanism demos + rerun predictions, not row
  replays. Fuzzdec rerun with stable seeds decides counts.

## Flush 1 (Task 1: reads + analysis, no code yet)
- Read: R4 (FAIL-regression, M17 delta, 6 repros, lane action) + u6k
  (EXP/C21 landed, held: lenbytes/mc+2 u32 wrap, G-u6h-DUP dummy) + u6l
  (fo==bo FETCH2-supersede landed) + u6b F1-F4 + u6h design/DUP-revision
  + full dec.c 1480 lines + v2 S1-S7 + App A/B/C + AMENDLOG (37 + AMEND2
  + ADJUDICATION) + App-E-AMEND2 + AUDIT + h/DECISIONS incl M20.
- Mechanism verdicts:
  (a) LAND lenbytes/mc+2 u32-wrap split (S3.10 + S4.3 matrix + S4.4
      "any amount" + S6.3-contrast): port wraps escape+u32 and mc+2 mod
      2^32; Apple has no length-wrap clause (S6.3 blesses wrap ONLY for
      distance d', accept-iff-1<=d'<=bytes) so wide arithmetic governs:
      LIT wrap -> true run giant -> C18 refuse (port wrapped-small
      accepts plen==raw => REV-8 class); MATCH wrap -> true ml giant ->
      S4.4 term-clamp to ds (accept if end checks pass; port
      wrapped-small C21-refuses => ZA class). Fix: decode_len reports
      wrap; lit_run FAILs on wrap (reject-only REV fix); match_len
      saturates ml to UINT32_MAX on wrap or mc+2 overflow (clamp-accept
      ZA fix). Valid-safe: largest valid mc is min2 16777213, far from
      2^32; saturated ml takes the existing match_take clamp path.
  (b) HOLD G-u6h-DUP dummy flip: direction unknowable without oracle
      dummy-pattern vector (dummy index decides which 1-bit pattern is
      used; wrong pick ZA-regresses valid single-value Huffman); e00-L0
      conduit speculative (no-Huffman shapes); u6h S3.2-robustness stands.
  (c) HOLD Huffman overread-consume (S3.4 refill-vs-consume unpinned;
      real-bytes model guessed), R-018 trunc tolerance (spec: leave to
      Apple comparison), C21/Q14/counts/suffix/starts (spec-mandated or
      ret-0-identical per App C). ZA suspects #1-2 for oracle-side lane.
- Next: (2) land wrap split + (3) ZA side is same edit (match saturate)
  + (4) forged probes P1-P5 + (5) compile.

## Flush 2 (Tasks 2+3: wrap split LANDED)
- 6 small unique-match edits, decode_len/lit_run/match_len only (u6b D-B2
  region; u6k/u6l/fetch/Huffman/suffix/replay untouched):
  decode_len gains int *wrapped (+ saturate UINT32_MAX on escape+u32
  overflow); lit_run FAILs when wrapped (e00 REV-8 reject); match_len
  saturates mlen=UINT32_MAX when wrapped or mc>MAX-2 (mc+2 overflow;
  ZA clamp-accept via existing match_take). No other caller of
  decode_len exists (whole-file re-read: lit_run + match_len only).
- R4R5/R4R6 rows themselves unreplayable in-lane (bins + oracle outside
  wall); Task 4 forges spec-derived analogues instead.
- Next: (5) compile now (fail fast), then (4) probes.

## Flush 3 (Task 5: compile green)
- `cc -std=c11 -Wall -Wextra -c` OK zero warnings (COMPILE-OK).

## Flush 4 (Task 4: verify, FINAL u6p)
- Probe 8/8 ALL-PASS post-fix (transient stdin-C + binary in repo tmp/,
  rm after, zero files kept; vectors forged here from v2 S3.10/S4.4):
  P1 lit-wrap (u32=0xFFFFFFFF esc3, ds20 2-tok) REFUSES rc=0;
  P2 match-wrap (u32=0xFFFFFFFE esc7, ds18) ACCEPTS 18x'B';
  P2b exact-fill 18x'B' accept + P2c C21 refuse (shape sanities);
  P3 lit-boundary u=MAX-3 (mc=MAX, no wrap) refuses via C18 leg;
  P4 match mc=MAX-1 (mc+2-overflow arm) ACCEPTS 18x'D';
  P5 L0-run 22x'A' byte-exact (no-regress); P6 min2-mc 16777213
  clamp-accepts 18x'E' (big-legit u32 untouched).
- Discriminator: wrap-neutralized transient copy (3 sed sites,
  grep-verified, rm after) -> P1 ACCEPTS 20x'A' (REV-8 plen==raw
  signature), P2/P4 REFUSE (ZA signature), other 5 identical.
  Flips P1 20->0, P2 0->18, P4 0->18 are exactly this edit.
- R4-row proof NOT claimable in-lane (row bins + oracle outside wall);
  rerun prediction: e00 REV rows with lenbytes-u32 wrap flip to
  both-refused; wrap-class ZA rows flip to both-ok-equal; valid rows
  unaffected (max valid mc min2 16777213 << 2^32).
- Files: lzmesh_dec.c +6 hunks (decode_len/lit_run/match_len only);
  GAPLOG-u6p this file. No commits. Wall kept. No u6o contact
  (gaplog absent all run; edits confined to D-B2 region).
