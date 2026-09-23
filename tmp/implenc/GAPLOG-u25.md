# GAPLOG-u25 — encoder E2b take-point closer (both-COMP packing)

Owner: enc-u25. Scope: `lzmesh_enc.c` u19 SHAPE-R region ONLY
(u19_layout/u19_want/u19_emit take-point) + this log. No commits.
Sources allowed: SPECFINAL-v2.md + AMENDLOG + appendices,
portrepo/include/lzmesh.h + DECISIONS.md (M26),
implenc/lzmesh_enc.c + GAPLOG-*.md, DIVERGENCE-R5.md (E2b 459).
No port src. No evidence. No oracle. No search outside lane.
u9-u24 landed work kept byte-frozen except E2b target cells.
Concurrency: u24/u26 siblings edit OTHER regions concurrently.
Re-read before each edit; small unique-match edits; stay in u19.
Prior TWO u25 attempts died pre-flush, NO u25 file — fresh start.

## Task 1 — reads + v2 rules (FLUSHED)

- Target: R5 E2b = 459 cells ENC_DIFF both-COMP different packing
  (was 1; +458 from SHAPE-R). e01/e05/e09 155/152/152, n=30..9504,
  all p<o firstdiff@5 (bo). Port tighter headers (earlier take,
  fewer leading lits). Example s00-n39-runs e01: oracle 35B
  (ds39 bo24 fo24) vs port 27B (ds39 bo16 fo16 modes 0x40).
  Both legs decode exact both sides (459/459 + 459/459):
  byte-identity gap only, no replay impact.
- v2 clauses (R5 pointer): S5.5 (mode tests), S5.6 (pads),
  S2.3/S2.5 (header/footer), P-E3/P-E4; take-point arbitration
  S5.7/S5.8 (cf. M21 p31e01 L1 note: lit31/mc67 vs lit32/mc66).
- u19 SHAPE-R (frozen base): k-run k>=2 r_i>=3, takes at 1 +
  each s_i+1, lit0 first / lit1 rest, rep0 ml=r-1, mc=r-3 esc7,
  dist c0, bo==fo, footer k/lc/k/0. Gaps: U19-REP1 (+1true-rep0
  order), U19-L9S, U12-L1VIS, R-002 F5, U19-R12, e00/HUF open.
- u26 E2c veto present in u19_want (rlast<10 -> RAW, S5.4 9B
  gate). E2b oracle is COMP so veto is wrong direction here;
  fix is take-point (delay), not veto.
- Next: Task 2 pin delay rule per v2, then code hunk-by-hunk.

## Task 2 — root cause + terminator plan (FLUSHED)

- Root: S5.4 9B gate (pos+9<=size, rem<9 never happen, Q30).
  SHAPE-R takes at 1 + s_i+1; trailing takes with rem<9 are
  9B-blocked (Apple skips, port takes). n39 (32,3,4): takes at
  1 (rem38 live), 33 (rem6 BLOCKED), 36 (rem3 BLOCKED). Port
  3-tok exact-end (bo16); oracle 1-tok + terminator (bo24).
  R5 "earlier take / fewer lits" = trailing-9B, not leading.
- Fix: respect 9B (skip blocked takes) + S5.3.a terminator for
  trailing R (R=size-s_j, first blocked s_j). Term: rep0 len-2
  tok 0xC0, lit_run=R+2 (S2.8 overhang+2 clamp), ml=2 (S4.4
  match truncate), len [lit_extra, 0xC0] (S5.3.a escape+C0
  order), lc=2 (1+1 first). Overhang lit bytes = zeros (S4.3
  zero-fill overrun suggests zeros; byte-ident unproven).
- n39 pin: live t0 (lit0/ml31) + term R=7 (lit9/ml2): litc=10
  tokc=2 lenC=3 (22,6,192) modes 0x00 bo=24 fo=24 35B. TIER-1
  39>24 + TIER-2 34<=39 keep. C18 consumed 1+0+9=10 exact.
- u26 veto (rlast<10->RAW) too broad (fires on E2b, makes E1).
  Narrow: remove veto, let terminator layout + TIER decide.
  E2c preserved (terminator TIER veto -> RAW); E2b fixed
  (terminator TIER keep -> COMP). Sibling-noted.
- Freeze: rlast>=10 (all takes live) exact-end verbatim.
- Next: code hunks (layout term path, want veto narrow, emit
  term path), flush per hunk.

## Task 2b — hunks 1-4 code (FLUSHED)

- Hunk1: u25_term_layout/emit fwd decls after u19 decls.
- Hunk2: u19_want u26 veto REMOVED (too broad, E2b->E1); term
  branch first (term_layout passes -> term keep; else fall
  through to exact-end frozen). E2c preserved via term TIER.
- Hunk3: u19_emit term branch (term_layout passes -> term_emit;
  else exact-end frozen).
- Hunk4a: u25_term_layout appended (~180 lines): run starts,
  first 9B-blocked take j/s_j/R, live takes + terminator
  (tokc=j+1 litc=j+R+2 lenC=live+2 dist0, modes via trivial
  HUF veto, bo==fo). Returns 0 if no blocked (u19 frozen).
- Hunk4b: u25_term_emit appended (~170 lines): header + lit
  (live heads + trailing R + 2 zeros) + tok (live rep + 0xC0)
  + len (live extras + [R-1,0xC0]) + footer + END, invariant
  checked. REPEAT arms included (expected RAW).
- Next: Task 5 compile, Task 3/4 probes.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS, zero
  warnings. No scratch left.
- Next: Task 3 flips + Task 4 freeze probes.

## Task 3 — E2b flips + oracle-accepts (FLUSHED)

- Throwaway probe (probe.c + binary in tmp/u25probe/, deleted
  after). Probe build zero warnings. ALL-PASS.
- n39 (32x23+3xAA+4xBB) e01/e05/e09: term_layout fires
  (tokc=2 litc=10 lenC=3 modes 0x00 bo=24 fo=24) + want=1 +
  emit 35B COMP (tag 01, ds39 bo24 fo24, footer 2/3/10/0,
  lit [23 AAABBBB 00 00], tok [07 C0], len [22 06 C0], END).
  Size matches R5 oracle pin (35B bo24). e00 stays RAW45.
  Level-identical e01==e05==e09. Manual replay (t0 32B +
  term trailing 7B) byte-identical.
- Oracle-accepts DERIVED (no oracle contact): valid COMP per
  v2 (C2-C6/TIER-1+2/Q18/modes/counts/bo identity/footer/
  replay), Class D zero (shared decoder) => oracle decodes.
  Byte-ident vs oracle UNPROVEN (merge COMP-VERIFY decides;
  gaps U25-OVH zeros + U25-LENORD order below).
- n29 (10+10+9) E2c: term_layout 0 (litc=13 HUF veto) +
  want=0 + emit RAW35. E2c preserved (matches R5 oracle RAW;
  u26 veto effect kept via HUF veto, not broad rlast gate).
- Determinism + cap(34)->0 + cap(35)->35 PASS.

## Task 4 — byte-freeze check (FLUSHED)

- u19 exact-end frozen (no 9B-blocked takes): n24 12+12 25B
  EXACT (bo14 fo14, lit 41 42, tok 07 47) + n30 3x10 27B
  (term_layout 0 both, want routes exact verbatim).
- Sibling spots frozen (code untouched, disjoint shapes +
  want order): run22 e05/e00 23B, altAB23 COMP, AABA100 28B,
  p9n100 COMP (fo==bo+5), enc1 7B RAW, bare0/e02 reject 0.
- u26 veto narrowed (removed broad rlast<10 gate): blocked
  cells now term COMP (E2b, e.g., n39) or HUF/TIER RAW (E2c,
  e.g., n29), never exact-end 9B violation. u21/u23 (shorts,
  mn<3) disjoint from u19 (mn>=3), unaffected.
- Total probe: ALL-PASS (flips + freeze + determinism/cap).

## VERDICT

- E2b SHAPE-R-TERM LIVE lane-side: 9B-blocked trailing takes
  skipped (S5.4 Q30) + S5.3.a terminator (rep0 len-2 0xC0,
  lit R+2 S2.8 overhang zeros, len [R-1,C0] escape+C0).
  n39-class flips COMP27->COMP35 (R5 oracle size pin).
- Gaps: U25-OVH (2 zero overhang bytes byte-ident unproven;
  S4.3 zero-fill suggests zeros, merge decides), U25-LENORD
  ([extra,C0] order per S5.3.a wording, unproven), U25-HUF
  (litc>10 terminator HUF open, currently RAW veto -> E2c
  correct but E2b-HUF subclass open), U19-REP1/L9S/VIS/R-002
  inherit, k>10/lit-HUF + e00-E1 + seq/text general open.
- Oracle-accepts leg needs merge compverify (no oracle
  contact from this lane). Byte-ident NOT claimed (S5.9.a).
- C11 -Wall -Wextra clean; no commits; scratch deleted.
