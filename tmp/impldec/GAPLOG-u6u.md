# GAPLOG-u6u — s313-maxlen closer (R5 adv 4 over-accepts) — STAGE-6 BUILD

Owner: u6u. Wall: SPEC-v2 + AMENDLOG + lane + AUDIT + R5-battery +
h/DECISIONS(M25) only. No port-source, no evidence, no bins.
No commits. C11 -Wall -Wextra. Sibling u6t on e00/ZA (FLUSH1,
zero code at u6u start) — re-read dec.c before each edit, s313/
maxlen region only, small unique-match edits.

## Docket (R5 Class A, dec-lane-owned)
- Vector `dec-s313-maxlen` (run/vectors/, 27B, identical all sels):
  tag01 ds16777216 bo16 fo16, lit `41` tok `07` len `ff ff ff ff ff`,
  modes 0x0009 t1/l5/lit1/d0, END. tok07 = rep0 + len-short 7 (rep
  escape) -> extra 255 -> u32 0xFFFFFFFF -> escape+u32 wraps u32
  (match_code+2 class). Oracle (DECODE_SIZE=16778240): rc=10
  refused, 0B. Port M22 (u6p saturate): rc=0, 16777216B all-`41`,
  sha `e6c907c2...` = S2.7 min2-ACCEPT bytes exactly.
- Direction: port OVER-ACCEPTS (saturate-where-Apple-rejects).
  Clauses: S3.10 (lenbytes ff->u32 chain, wrap MUST refuse), S4.3
  C16 (len decode before any copy), P-D3. S6.3 ACCEPT-on-wrap
  covers DISTANCE suffix only (sb29+); LENGTH wrap has no accept
  rule. R5 prime suspect: u6p match_len-saturate-on-wrap (M21).
- Target: refuse exactly where oracle refuses (all sels, 4 adv
  cells) + prove 4/4 flip to both-refused + no ZA regressions
  (accept-side untouched) + compile.

## FLUSH1 — Task 1 reads done (no code yet)
- Read: DIVERGENCE-R5.md Class A (4 adv cells, vector bytes, clause
  map) + v2 S3.10/S3.13/S4.3/S4.4/S6.3/P-D3 + AMENDLOG (Q5/Q6,
  C-NEW1 interim: FAIL on wrapped||mc+2-overflow both paths) +
  AUDIT.md + lzmesh.h + DECISIONS.md M1-M25 + dec.c full 1515
  lines (D-B2 region 952-1051 + replay + fetch) + GAPLOG-u6p
  (saturate landed M21) / -u6q (slack+overlong M24) / -u6r (#53
  match-FAIL M23) / -u6s (planning-only) / -u6t (FLUSH1, zero code).
- Gate status: u6r arm LANDED in-tree (match_len 1045-1048:
  wrapped||mc>MAX-2 -> *mlen=0 + FAIL, C16-class before copy;
  lit_run FAILs on wrap 1018; decode_len reports wrapped 996-999).
  R5 battery ran M22 (pre-u6r); M23 merge proof already shows
  P2/P4 wrap-accept-pins flipped to refuse BY DESIGN. u6u does
  NOT re-land (docket: u6a-u6t landed, do NOT redo) — u6u closes
  the R5-adv loop: byte-exact R5-vector refuse proof (4/4) +
  flip discriminator + accept-side freeze + compile.
- Trace (current tree, R5 27B): COMP gates pass (bo16/fo16/ds16M);
  fetch exact (REPEAT lit `41` + REPEAT tok `07` + RAW len 5B);
  pre-emit `41` wblk=1; tok07 lit_f0/sel0/rep0 d=1 C13 ok (w=1);
  match_len esc7: extra=ff -> u32=0xFFFFFFFF -> u>MAX-7 ->
  wrapped=1 -> u6r FAIL -> C16 refuse -> dec 0. Oracle refuses
  too -> both-refused. Accept-twin min2 (`ff f6 ff ff 00`,
  u=16777206, mc=16777213, no wrap) unaffected by arm.
- Next: (2) gate assessment + compile, (3) 4/4 + flip + ZA
  spot-checks, (4) no-regress, (5) compile final.

## FLUSH2 — Task 2 gate assessment (NO code change) + compile green
- Re-read D-B2 region pre-decision: bytes identical to FLUSH1
  (u6r arm 1045-1048 intact; sibling u6t still FLUSH1 zero code).
- Verdict: reject gate already LANDED (u6r #53, M23) and correct
  per v2 S3.10/S4.3-C16/P-D3 + C-NEW1 interim (FAIL on wrapped||
  mc+2-overflow both paths). Both decode_len callers (lit_run,
  match_len — only two, whole-file confirmed) check wrapped.
  Re-landing is forbidden (do NOT redo) and any duplicate edit
  risks sibling conflict. u6u changes ZERO bytes of dec.c.
- `cc -std=c11 -Wall -Wextra -c` OK zero warnings (COMPILE-OK).

## FLUSH3 — Task 3 verify: 4/4 both-refused + flip + accept-side
- Probe 10/10 ALL-PASS, current tree (transient C + binary in
  repo tmp/u6u-scratch/, rm after; vectors forged from R5 + v2):
  A0 walker=16777216 (framing-valid, decoder-only refuse per
  S1.8/Q9); A1-A4 R5 27B refuse ret=0 under all 4 sel-labels
  (e00/e01/e05/e09; decode is selector-blind S1.4, same bytes) —
  oracle refused all 4 per R5 (rc=10, 0B) => 4/4 BOTH-REFUSED.
  C1 min2 twin (`ff f6 ff ff 00`, mc16777213) ACCEPTS 16777216
  all-41, sha e6c907c2d418... (matches R5's pinned `e6c907c2`
  prefix — forge bytes confirmed). C2 exact-fill ds20 byte-exact
  (41 42 43 + 17x43). C3 lit-giant C18 refuse, C4 two-token C21
  refuse, C5 lit-wrap refuse. (C2 forge fixed mid-run: bo/fo
  13->14; code untouched.)
- Flip discriminator: scratch copy with ONLY the u6r arm reverted
  to u6p saturate (2-line hunk, rm after) decodes the R5 27B to
  16777216B, cmp-IDENTICAL to C1 min2 bytes, sha e6c907c2d418...
  — reproduces R5's recorded M22 port behavior exactly. The u6r
  arm is precisely the 4-cell accept->refuse mechanism.
- ZA spot-checks (accept-side untouched): C1 min2 (nearest
  non-wrap giant, oracle-accepts per S2.7) + C2 exact-fill both
  accept byte-exact; wrap arm fires on wrap-class only.

## FLUSH4 — Task 4 no-regress (FINAL u6u annotated below)
- Zero dec.c bytes changed => no behavior delta possible outside
  the already-merged u6r/u6q arms. In-lane freeze pins: C1/C2
  accepts byte-exact, C3/C4/C5 gates still fire, A0 walker exact.
  Unit/smoke/full re-green is merge-lane scope (port-source
  outside wall); M23 already absorbed the u6r pin flips (m21
  P2/P4 refuse BY DESIGN), M24/M25 green (691/0, smoke PASS).
- Gaps: (a) decode_len header comment line 959 still says "match
  clamps" — stale (port carries M23 fixed line; lane sync is
  merge-lane one-liner, zero behavior); (b) R5-row-level close
  needs battery R6+ rerun (verify lanes); (c) mc in {MAX-1,MAX}
  non-wrap mc+2-overflow FAIL direction is C-NEW1-interim only
  (spec-query with COMP-R6 vectors still owed, coordinator-owned).
- Files: GAPLOG-u6u this file ONLY. dec.c untouched. No commits.
  Wall kept. No u6t contact (zero-code FINAL, see FLUSH5).

## FLUSH5 — Task 5 final compile + close (FINAL u6u)
- Sibling check at close: u6t went FLUSH1 -> FINAL (FLUSH4) during
  this run with ZERO dec.c edits (SPEC-QUERY outcome SQ-u6t-1/2,
  never-guess rule); u6t independently re-verified the u6r arm
  present. No overlap, no conflict, no contact.
- Arm bytes re-read at close (1045-1048): u6r FAIL arm intact.
- Final `cc -std=c11 -Wall -Wextra -c` on closing bytes: OK zero
  warnings (FINAL-COMPILE-OK). Scratch tmp/u6u-scratch/ removed
  (probes + bins + 16MB dumps, zero files kept).
- Outcome: R5 Class A closed in-lane — gate = landed u6r arm (no
  duplicate edit), 4/4 both-refused proven, flip mechanism proven
  by discriminator, accept-side frozen (min2 + exact-fill), no
  regressions by construction (0 bytes changed). Row-level close
  awaits battery R6+ rerun (verify lanes).
