# GAPLOG-u6t — P1 4th-mechanism hunt (e00-8 REV + ZA-415) — STAGE-6 BUILD

Owner: u6t. Wall: SPEC-v2 + AMENDLOG + appendices + lane + AUDIT + R8
+ h/DECISIONS(M25) only. No port-source, no evidence, no bins.
No commits. C11 -Wall -Wextra. Prior u6t died pre-flush; fresh start.

## Docket (R8 P1 remainder)
- e00 REV-8: carried R7->R8 IDENTICAL SET (all e00 plen==raw).
  R8R1 s01-n100-sparse e00 swap2 m13 raw100 len51 oracle-refused/
  port-ok-100B. Exclusion chain: cap (M20) + wrap lit/decode_len
  (M21/u6p) + wrap match (M23/u6r) + overlong-5B (M24/u6q) + C21
  (M17/u6k, tc1 never hits loop-top) — ALL SILENT on carried rows.
  u6q 5B-overlong FALSIFIED for this class (0 flips either dir).
- ZA-415: R7 417 -> R8 415 (2 slack closes, added 0). Breakdown e00
  288 / e01 49 / e05 44 / e09 34. R8R2 s06-n33-run e00 byte1 m39
  raw33 len23 oracle-ok-33B/port-refused. Slack direction PROVEN
  (2 refuse->accept flips, byte-exact); remainder NON-SLACK per R8
  (slack class ~0.5% of ZA, bulk needs different theory).

## FLUSH1 — Task1 reads done (no code yet)
- Read: FUZZDEC-R8.md (verdict, delta, triage, mechs, repros) +
  full dec.c 1515 lines + SPECFINAL-v2.md S1-S7 + App A/B/C/D/E/G
  + AMENDLOG.md (37 + AMEND2 + ADJUD + EDGE + G-INTEG) + AUDIT.md
  + lzmesh.h + DECISIONS.md M1-M25 + GAPLOG-u6b/u6k/u6l/u6p/u6q/u6r
  + APPENDIX-G-EDGE (partial).
- v2 accept/reject map (decoder) vs code: ALL MAJORs closed
  (D-B1 fetch/Q3, D-B2 len/Q5/Q6, D-B3 suffix/Q7, D-B4 counts/Q12,
  D-B5 first-byte/Q18, D-B7 T-pin, MTF dedup R-E-B8, C21 stop-fill,
  wrap-split u6p/u6r, overlong u6q, slack u6q, fo==bo u6l).
  Code enforces every v2 MUST-reject; accepts every v2 MUST-accept.
  Extra-strict arms (overlong, wrap) are fuzz-neutral (0 moves) and
  battery-held — keep, do not revert.
- Next: (2) e00 4th-mech hypothesis + implement-or-QUERY, (3) ZA
  bulk mechanism (slack extension vs new leniency) + implement-or-
  QUERY, (4) forged probes + no-regress, (5) compile.

## FLUSH2 — Task2 e00 4th-mech: NO v2 MECHANISM, QUERY FILED (no code)
- Hunt: enumerated all v2 MUST-reject gates (tags/C2/C3/C4/C5/C6/
  trunc/modes-3-7/count0-RAW/C8-C12/REPEAT-ceil/scratch/fetch-
  underlong/ib/region/starts/bitmap/meta/Kraft/maxlen/first-litc/
  C16/C18-pre/C14/C13/C21-stop/end-C17-C21) — port enforces ALL.
  Accepts all v2 MUST-accepts (pads/hi-bits/trailing/over-long/
  unused-nonempty/single-Huffman/wrap-d'/sb0-31). Extra arms
  (wrap u6p/u6r, overlong u6q) fuzz-neutral (0 moves), battery-
  held. G-u6h-DUP over-accept is Huffman-only (L0 has no Huffman)
  and DIFF-shaped, not REV. C21 never fires on tc1 (u6p docket).
- Conclusion: 4th reject mechanism NOT in v2. v2 lacks data.
  NO IMPLEMENT (never guess). SPEC-QUERY SQ-u6t-1 filed below.
- SPEC-QUERY SQ-u6t-1 (e00 REV-8 gate): R8 REV-8 carried, all e00
  plen==raw, oracle-refused/port-ok; excluded cap+wrap+overlong+
  C21. Ask: which Apple gate refuses R8R1-family (s01-n100-sparse
  e00 swap2 m13 raw100 len51)? Need CR battery: (ret,prefix) vs
  Apple on R8R1 + minimal forges (ds-only/tok-only/lenbytes-only/
  lit-only/footer-only mutants of R8R1 base). Is there a v2-
  unlisted exactness/minimality rule for L0 tc1/dc0 shapes, or a
  gate port misimplements (not missing)?

## FLUSH3 — Task3 ZA bulk: SLACK COMPLETE, REMAINDER NON-SLACK, QUERY (no code)
- Slack extension audit: u6q [9,bo) slack is complete for its
  class (trailing ignored, under-long fails closed in fetch).
  Lane region (L7=remainder), suffix/Huffman tails (pads ignored)
  already tolerant by construction. Counts/ds exact per C17-C21
  (not slack). R8 proves remainder 415 non-slack (2/417 hit rate).
  Nothing further to extend — slack theory CLOSED for its class.
- ZA bulk prime suspect: S3.3.d index-check-when-unused. Port
  parses+validates [bo,fo) even when region fully unused
  (dist==0, no-Huffman, fo>bo mutant; u6l unused-nonempty). If
  Apple skips parsing there (ignores [bo,fo) entirely), port
  over-refuses -> ZA (matches e00-majority 288/415 + oracle-ok-
  full-raw signature). BUT v2 mandates the check as written;
  skipping would violate v2. NO IMPLEMENT. SPEC-QUERY SQ-u6t-2.
- SPEC-QUERY SQ-u6t-2 (ZA bulk leniency): does Apple validate lane
  index when entire region unused (dist==0 AND no-Huffman)? Or
  skip (ignore [bo,fo))? Cell: dist==0/no-Huffman COMP, fo>bo,
  invalid index (starts>payload/ib0/region==index) vs valid,
  byte-compare port vs Apple. If skip, S3.3.d narrows to unused
  lanes within a USED region. Also sweep R-018 trunc / R-010
  count0-HUFFMAN / R-119 reserved+count0 leniency for bulk.

## FLUSH4 — Task4 verify + no-regress (FINAL u6t, no code)
- Zero code delta: NO edits to lzmesh_dec.c this session (SPEC-QUERY
  outcome, never-guess rule) -> no-regress BY CONSTRUCTION. File
  bytes as read (u6q M24 state + M23-stale 1-line comment).
- Arms re-verified present by full 1515-line re-read: fetch slack
  (off>br_len), overlong u<=254 FAIL, match wrapped||mc>MAX-2 FAIL,
  C21 loop-top wblk==ds FAIL, fo==bo accept-iff-no-Huffman.
- Standing in-lane proofs cited (not re-run; bytes unchanged):
  u6q 5/5 (P1 overlong refuse / P2 minimal accept / P3 slack accept
  / P4 exact / P5 underlong refuse + discriminator), u6r 8/8
  (match-wrap refuse + lit-hold), u6k 7/7 (C21 + cap-prefix), u6l
  5/5 (fo==bo sb0 accept / sb>0 refuse), u6h 25/25 (Huffman),
  u6i V1/V2 (MTF dedup). R8 falsification (exclusion chain) is the
  verify-lane verdict on these arms for carried rows.
- Task5 compile: `cc -std=c11 -Wall -Wextra -c` OK zero warnings
  (COMPILE-OK, this session).
- Files: GAPLOG-u6t this file ONLY. lzmesh_dec.c untouched. No
  commits. Wall kept (SPEC-v2 + lane + AUDIT + R8 + h/M25 only;
  no bins, no oracle, no port-source).
