# GAPLOG-u5 — enc-u5-RELAUNCH micro-fix (Huffman table-build core)

Role: enc-u5-RELAUNCH. Scope: u4 Huffman region only
(`pm_pass`/`build`/Kraft/`canon`/`w23` + degenerate branch).
Sources read: SPECFINAL.md (S2/S3/S5/App A-E), `lzmesh.h`,
DECISIONS.md, GAPLOG-u4/u4b, `lzmesh_enc.c` (full, before edit).
No other contact. No commits.

## State on read

GAPLOG-u4/u4b reviewed an older revision (rank-filler `pm_pass`,
static `pm_w`/`pm_o`, dead `canon` block, Kraft-absent `build`).
File on read already carries: true KMT package-merge with parent
pointers, caller-owned scratch (`idx`/`items`/`sel`, no mutable
statics in u4 path), `w23` exact, clean canonical `canon`, and
`build` with doubling rebuild — but Kraft gate was `<=` (D2 open)
and the n==1 comment misstated the shape.

## Fixes (2 edits, flagged regions only)

- F1 Kraft EXACT gate (closes D2/D-PM-remainder): `build` now
  requires `kraft16(...) == 0x10000` per S3.7 ("==0x10000 else
  fail"), was `<=`. Correct PM output is complete for n>=2
  (optimal length-limited code cannot be under-full: any short
  codeword shortens further), so the exact gate passes on all
  feasible builds; infeasible returns 0 -> caller rolls back to
  RAW (S5.5). Comment updated.
- F2 Degenerate n==1 (D-DEGEN/G-DEG1): comment fixed — code writes
  a single len-1 code (Kraft 0x8000), NOT "two 1-bit codes" (that
  S3.8 shape is meta-level, needs a dummy symbol). Now rejected
  by the exact gate in `build` -> rollback path. Still
  unreachable via `mode_trivial` all-equal->REPEAT. Mechanics
  unchanged.

## Verified conforming, no edit needed

- V-PM true package-merge: sorted singletons, pair-packaging with
  odd-drop, merge-vs-singletons capped at 2n-2, top-select-all +
  parent-pointer pull-down, len = selected-singleton levels.
  Hand-traced n=2 ({1,1}), n=3 ({2,2,1}); probe-confirmed below.
  Tie-break packages-first (`wa<=wb`) is a free choice: spec pins
  package-merge + canonical-ascending, not tie order.
- V-CANON canonical ascending per-length + `rbit` LSB-first (S3.7);
  no dead block remains (old D4 gone).
- V-THREAD no mutable statics anywhere in file (`static const`
  tables + static fns only) -> M9 thread-safety holds (old
  D-THREAD/D3 gone).
- V-W23 `34-clz(nsym)` capped at maxlen, 0->0 (S3.7).
- V-DOUBLE overflow doubles quantum and rebuilds, clamps at
  maxlen, terminates; plain-Huffman+clamp absent (S3.7).

## Compile + probe

- `cc -std=c11 -Wall -Wextra -fsyntax-only lzmesh_enc.c
  -Itmp/portrepo/include`: PASS, exit 0, zero warnings.
- Throwaway probe (stdin, binary to /tmp, deleted after; 18/18
  PASS): T1 {1,1,10}->{2,2,1} + canon {1,3,0} + Kraft exact;
  T2 n=2->{1,1} exact; T3 n=1->build 0; T4 all-zero->0;
  T5 256-sym skewed maxlen 10 exact + bounded + monotone;
  T6 11-sym maxlen 5 exact + bounded; T7 w23 spot values.

## Carried gaps (not this lane)

- D-COMP/D5 REMAINDER: `want_comp` still stub 0; no COMP
  bitstream/block/header writer, no `lzmesh_encode` wiring.
  Blocked on R-100 (fo model) + G-BOFO/G-HDRBIT; merge remainder.
- G-MAP/G-FOOTEND/G-LENENC/G-MTF/G-SB/G-PADTAB/G-BOFO/G-HDRBIT/
  G-TERM/R-002/R-100/S5.9-labeling: inherited unchanged from u4.
- C-MAXLEN16: `kraft16` counts lens<=16 only; callers MUST pass
  S3.7 maxlens (10/5). Non-spec maxlen>16 would undercount.
  Unreachable via spec; merge to keep helper internal.

## Verdict

Huffman table-build core CONFORMING (S3.7/P-D4/P-E3): true
package-merge + exact Kraft gate + canonical codes + caller
scratch. D1/D2/D3/D4 closed. D-COMP stays merge remainder.
