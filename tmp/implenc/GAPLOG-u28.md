# GAPLOG-u28 — u25-rework: terminator to oracle-32B layout

Owner: enc-u28 (u25-rework). Scope: `lzmesh_enc.c` u25 section ONLY
(term_layout/term_emit + section comment) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG + appendices (S5.3/S5.4/
S5.9.a), portrepo/include/lzmesh.h + DECISIONS.md (MERGE-M28 T5b pin
+ refutation), implenc/lzmesh_enc.c + GAPLOG-u25.md. No port src.
No evidence. No search outside lane. Sibling u27 edits ANOTHER
region — re-read before each edit, small unique-match edits.
C11 -Wall -Wextra clean. NEVER re-flush without decoder proof.

## Task 1 — reads: T5b pin + refutation + u25 hunks + v2 (FLUSHED)

- T5b ORACLE-32B PIN (n39 = 32x23+3xAA+4xBB, e05): tag 01 ds39
  bo21 fo21; lit[9:17] = 23 AA AA AA BB BB BB BB (8B = 1 live
  head + R=7 trailing, ZERO overhang); tok[17:19] = 07 C0
  (term tok 0xC0 MATCHES u25); len[19:21] = 16 04 (live 0x16
  + ONE term extra 0x04, not [06,C0]); footer modes 0x0000
  tokc2 lenc2 litc8 distc0; END. hex 0127000000 15001500
  23aaaaaabbbbbbbb 07c0 1604 00000200020008000000 ff.
  Oracle-self + port-dec-oracle both byte-exact.
- Refutation (M28 T5): u25 COMP35 refused BOTH sides on every
  terminator cell (n39/107/307, oracle uniformly 3B tighter);
  U25-OVH (2 zero overhang) + U25-LENORD ([extra,C0] order)
  both REFUTED (S5.9.a: merge decides). Hand-replay is no
  substitute for real-decoder verification.
- u25 hunks (refuted, REWORK): layout tokc=j+1 litc=j+R+2
  lenC=live+2 ([R-1,0xC0]) dist0 bo==fo; emit lit live+R+2
  zeros, tok live+0xC0, len live+[R-1,C0]. Gating (9B-blocked
  j/sj/R, j==0->0, TIER via comp_keep in u19 region) stands;
  only terminator BYTES change.
- v2 rules: S5.3.a terminator rep0 len-2 tok 0xC0 (class R>=3
  escape+C0 = the TOKEN, not len bytes); S3.10 lit esc3 +
  lit_run=decoded (sum lit_run=litc-1 first block); S4.3 C18
  consumed==litc; S4.4 match trunc2; S2.8 overhang clamp (final
  term needs none); S5.4 9B gate (Q30) for j/sj/R.
- Derived 0x04 semantics (to verify on R-sweep, not one cell):
  term extra = R-3 -> decoded lit 3+(R-3) = R -> lit_run R
  covers trailing R exact, ZERO overhang; litc = j+R (was
  j+R+2); len term adds ONE byte (was 2); "+1 first block"
  in S5.3.a lc wording does NOT add a 2nd term len byte
  (oracle lenC = live+1). Overhang-2 covers non-final terms
  only (S5.3.a "non-final ... MUST be emitted"); final term
  is exact.
- Next: Task 2 rework emit (layout fold + emit arms + comment).

## Task 2 — rework terminator emit (FLUSHED)

- 8 edits, u25 section only (region re-read pre-edit, stable):
  comment rewrite (oracle-32B layout, OVH/LENORD closed) +
  layout len fold 2B->1B (extra R-3) + layout lit fold (drop
  2-zero eq-check, litc=j+R) + emit litc invariant + emit LIT
  (drop 2 zero stores) + emit LEN comment + REPEAT fallback
  R-1->R-3 + RAW arm [R-1,C0]->[R-3].
- Gating untouched (9B j/sj/R scan, j==0->0, u19 TIER branch
  is sibling region). tok path untouched (0xC0 confirmed).
- Post-edit full re-read of layout+emit (lines 3555-3826):
  consistent, no R-1/C0-len residue.
- Next: Task 3 probe (pin + R-sweep + real lane-decode).

## Task 3 — pin + R-sweep + real lane-decode (FLUSHED)

- Throwaway probe (probe.c + binary in tmp/u28probe/, compiled
  lane enc + lane dec black-box + lzmesh.h, zero warnings,
  DELETED after). 78/78 ALL-PASS.
- n39 T5b x e01/e05/e09: layout fires (tokc2 litc8 lenC2 bo21
  fo21 modes 0) + emit 32B BYTE-IDENTICAL to oracle pin hex +
  SELF-DECODE byte-exact via REAL lane decoder (walk ds==39,
  decode 39B memcmp clean) + determinism + cap31->0. PIN32
  bytes themselves lane-decode byte-exact (oracle-shape
  x-check through real dec path, not hand-replay). e00 RAW45.
- R-sweep R=3..9 (r0=32 + trailing runs>=3, e05): layout
  counts tokc2/litc1+R + COMP + term len byte == R-3 (last
  payload byte, RAW len) + self-decode exact, all 7. 0x04
  semantics = R-3 confirmed across full range, not one cell.
- M28 sweep (r0,3,4) e05: n39->32B n107->32B n307->36B =
  oracle sizes EXACT + self-decode exact all 3.
- E2c preserved: n29 layout 0 (litc11 HUF veto) + RAW35 x3;
  F6 n33 layout 0 + COMP27 kept + self-exact.
- Next: Task 4 freeze (same probe) + Task 5 compile.

## Task 4 — byte-freeze check (FLUSHED)

- u19 exact-end frozen: n24 12+12 25B EXACT (bo14, lit 41 42,
  tok 07 47) + self; n30 3x10 27B + self; term_layout 0 both.
- Siblings frozen: run22 e05/e00 23B COMP, enc1 7B RAW,
  bare0/e02 reject 0. u21/u23 disjoint (mn<3 vs mn>=3).
- u26 veto direction: E2b cells now term-COMP (oracle sizes),
  E2c cells HUF/TIER RAW — veto-removal safe, bytes fixed.
- Next: Task 5 compile-check.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` on lzmesh_enc.c:
  PASS, zero warnings. Probe build (enc+dec+probe) also zero
  warnings. Probe dir deleted. No commits.

## VERDICT

- E2b SHAPE-R-TERM REWORKED to oracle-32B layout: lit ZERO
  overhang (litc=j+R), tok 0xC0 kept, len ONE term extra R-3
  (lenC=live+1). U25-OVH + U25-LENORD closed per M28 pin.
- Decoder proof (MANDATORY, real paths both legs): own bytes
  self-decode byte-exact via lane decoder on n39 x3 + R-sweep
  7 + sweep sizes 3 + F6; oracle pin bytes lane-decode exact.
  No hand-replay anywhere. Byte-freeze holds (u19 + siblings).
- Gaps: U25-HUF (litc>10 term HUF open, fail-safe RAW),
  j==0 blocked-first (returns 0, TIER/exact-end fallback),
  R-3 5B branch unreachable (R<=9), U19-REP1/L9S/VIS/R-002
  inherit, k>10/lit-HUF + e00-E1 + seq/text general open.
- C11 -Wall -Wextra clean; only u25 region + this log touched.
