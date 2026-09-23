# GAPLOG-u26 — encoder E2c superset closer (R5 x120)

Owner: enc-u26. Scope: `lzmesh_enc.c` u19 SHAPE-R take-gate ONLY
(u19_want veto + section note) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG (+E/F/G via AMENDLOG
summaries: dec-side + boundary, no S5.4-take content),
portrepo/include/lzmesh.h + DECISIONS.md (M25),
implenc/lzmesh_enc.c + GAPLOG-u9..u24, DIVERGENCE-R5.md (E2c),
REFRESH10-NOTES.md. No search. No port src. No evidence.
No oracle (merge decides ident). u9-u24 landed — do NOT redo.
Siblings: u24 LANDED (u21 TOKREPEAT, in-file); u25 ABSENT
(ENOENT). Re-read before each edit; small unique-match edits.

## Task 1 — reads + v2 rules + E2c analysis (FLUSHED)

- Target: R5-E2c = 120 cells port-COMP where Apple RAW (NEW,
  M22 DUT). e01/e05/e09 40/40/40 (level-symmetric), n=24..37,
  oracle o=n+6 tag00 vs port SHAPE-R COMP tag01, firstdiff@0.
  Both legs exact (superset emission, G8-class, M22-T5
  predicted). Zero DEC rows (encoder take floor, not decode).
- Witnesses: s03-n29-runs-v1 (10x35+10x0d+9x45): oracle 35B
  RAW vs port 27B COMP (ds29 bo16 fo16 modes 0x40 — u19
  k=3 shape: lit3+tok3+len1(REPEAT, 2x esc-rest 0x00)+9=16).
  s08-n24-runs-v1 n24 o30/p25 (smallest E2c). M22-T5 4x8 n32
  (port COMP, oracle RAW38 — same class).
- Triage10: E2c row = superset below TIER gates; DUT=M22
  (u19-era: all 120 are u19-shape, k>=2 all-r>=3); u21/u23
  unmeasured on battery axis; E2b-459 take-point sibling.
- v2 rules: S5.4 parser 9B look-ahead gate (pos+9<=size;
  both-paths) DOMINATES: rem<9 takes NEVER happen regardless
  of hashing (Q30 PROBABLE). S5.3 TIER-1 D>fo + TIER-2
  outpos<=n (Q37); no size compare. S5.9.a fail-safe RAW
  where shape parse invalid. S5.7c floors rep2 (kept).
- Mechanism (spec-only): u19 takes at 1 + every s_i+1 EVEN
  when rem<9 — direct S5.4 violation. Apple never takes
  there -> different parse (tail lits/terminator inflate fo)
  -> small-n TIER-2 veto -> RAW (E2c); larger-n keeps with
  different packing (E2b: oracle bo24 vs port bo16 on n39).
  E2b/E2c = size-dependent outcomes of ONE parse delta.
  40/40/40 level symmetry SUPPORTS level-independent S5.4
  gate over L1-VIS theories (VIS would hit e01 only).
- Check vs witnesses: n29 (10,10,9): takes 1,11,21, last
  rem=8 <9 -> veto -> RAW35 = oracle size. 4x8 n32: last
  take rem=7 -> veto -> RAW38 = oracle. n24-ident pin
  (12+12): takes 1,13, last rem=11 -> kept COMP25.
- Decision: veto in u19_want (single point, both call sites:
  want_comp arm + encode seam re-check): takes increase so
  rem decreases -> gate LAST take only (take at n-r_last+1,
  rem r_last-1; veto iff r_last<10). Fail-safe RAW.
- Scope u19-ONLY: E2c-120 measured u19-era; u21/u23 share
  the take-everywhere parse but are sibling regions (u24
  landed in u21; u23 golden [A9,X2,B9,C9] n29 last-rem 8
  would flip — sibling-owned re-proof, NOT this task).
  E2b-shape u19 inputs with r_last<10 move E2b->E1
  (count-neutral, still ENC_DIFF; oracle packing needs
  Apple-parse cells, S5.7/S5.8 arbitration territory).
- Freeze plan: u19 goldens with r_last>=10 byte-exact
  (n24 25B memcmp, 3x10 n30, 12+20 n32, 300+12 n312);
  u19 veto pins stay RAW; sibling spots (u9/u10/u12/u15/
  u18/u21-post-u24/u23/u20/u22/enc0/enc1/invalid) exact.

Next: Task 2 implement (u19_want veto + section note).

## Task 2 — implement S5.4 take gate in u19_want (FLUSHED)

- Edit 1 (u19_want, after kk/mn gate): backward scan counts
  r_last (O(r_last)); veto (return 0) iff r_last<10, i.e.
  last take rem<9 violates pos+9<=size. Earlier takes have
  strictly larger rem (positions increase), so last-only
  gating is exact. Unique-match edit (k==1 comment line);
  region re-read pre-edit, stable, no sibling drift.
- Edit 2 (u19 section header): 2-line note (rem>=9 takes,
  r_last<10 -> RAW). No other function touched.
- Both call sites covered consistently: want_comp !is_run
  arm + encode seam u19 re-check (vetoed shapes: u21/u23
  also 0 by disjointness -> want 0 -> frozen u1 RAW path).

Next: Task 5 compile-check, then Task 3/4 probes.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -I ../portrepo/include
  -fsyntax-only` PASS + `-c -o /dev/null` PASS, zero
  warnings. Probe link build zero warnings. No scratch left.

## Task 3 — flips + oracle-accepts (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo
  tmp/, deleted after. 8630 checks total (Tasks 3+4 one
  run), 0 fails, first run green.
- F1 R5 witness (10x35+10x0d+9x45) n29 x e01/e05/e09:
  layout==1 bo16 fo16 modes 0x40 (= R5 port bytes) +
  prefix-COMP==1 (pre-fix 27B) + want==0 (veto) + encode
  RAW35 = R5 oracle size. FLIP PROVEN per level.
- F2 M22-T5 4x8 n32 x3: prefix-COMP + want 0 + RAW38 =
  oracle RAW38. F3 (15,9) n24 x3: layout bo14 fo14
  (pre-fix 25B = R5 p25) + want 0 + RAW30 (= o30).
  F4 (12,12,9) n33 x3 -> RAW39. F6 contrast (9,12,12)
  n33 (r_last=12) KEPT COMP 27B golden memcmp (proves
  last-run gating, not min-run).
- F5 E2b-move (32,3,4) n39 x3: layout bo16 fo16 0x40
  (= R5 E2b port bytes) + want 0 + RAW45. Class move
  E2b->E1, count-neutral; oracle packing needs
  Apple-parse cells (S5.7/S5.8 arbitration, open).
- Sweep 2132 cells (k=2 3..20, k=3 3..10, k=4 3..8):
  observed COMP == (prefix-COMP && r_last>=10) on EVERY
  cell (want==expected, routing u12/u15/u18==0, kept COMPs
  pass framing+C-gates+TIER-1/2, vetoed are canonical
  RAW). prefix 316 -> post 143, flips 173, ALL 173 in
  n=24..37 (== R5 E2c band exactly), min r_last kept 10.
- Oracle-accepts DERIVED (no oracle contact per wall):
  flips emit canonical RAW (tag00+u32+payload+END) via
  the frozen u1 path; R5 establishes oracle decodes port
  RAW correctly (E1 legs); S2.2/S1.7. Merge battery
  decides the 120-cell ident count.
- Caps (F1: cap34->0, cap35->35) + determinism PASS.

## Task 4 — byte-freeze check (FLUSHED)

- Code: only u19_want veto block + u19 header note
  touched (2 edits); all other functions verbatim. Veto
  fires only where pre-fix u19_want==1 (pure u19-shapes);
  u21/u23 shapes return before the veto (mn gate first);
  run shapes + earlier arms never reach it.
- Bytes (same 8630/0 run): u19 n24 25B memcmp e05+e01 +
  e00 RAW30; 3x10 n30 27B; 12+20 n32 26B; 300+12 n312
  30B (5B esc); veto pins 3+3/10+10/5+5+5/12+2+12/
  11+11 stay RAW; u9 run22 23B; u10 run22 23B; run21
  RAW; u12 altAB23 24B (slots guard 1); u18 p9n100
  fo==bo+5; u21 n25 25B post-u24 modes 0x48 + e00 RAW31;
  u23 n30 29B modes 0x0000; o53 53B [16385,5642] +
  o79 79B + sliver 16394 41B (block walks END-exact);
  enc0 ff; enc1 7B; bare5/e02 reject 0.
- VERDICT: all prior paths byte-frozen except the
  intended E2c flips (+ known E2b->E1 class moves).

## VERDICT

- E2c VETO LIVE: u19 takes gated by S5.4 9B look-ahead
  (r_last<10 -> fail-safe RAW). R5 witnesses flip to
  oracle sizes (35/38/30); sweep boundary exact
  (173/173 flips in n24..37, min kept r_last 10);
  8630/0 lane checks; C11 -Wall -Wextra clean; no commits.
- Expects merge battery: E2c 120 -> RAW-ident (port RAW
  == oracle RAW byte-exact); E1 grows by E2b->E1 moves
  (count-neutral vs E2b, still ENC_DIFF); zero other rows
  move (veto scoped to pre-fix u19-COMP shapes).
- Gaps: u21/u23 rem<9 analogs (sibling-owned; u23 n29
  golden would flip, needs sibling re-proof); E2b oracle
  packing (Apple-parse cells, S5.7/S5.8); k>10/lit-HUF +
  e00-E1 + seq/text (Huffman lane); R-002/U12-L1VIS/
  U19-REP1/U19-L9S inherited. Byte-identity NOT claimed
  beyond the veto (S5.9.a).
