# GAPLOG-u22 — E2a-remainder closer (7/36 non-ident split cells)

Owner: enc-u22. Scope: `lzmesh_enc.c` split region ONLY
(u16/u20 section + sched fns + u16-owned L0 arms + section comment)
+ this log. No commits. Sibling u21 live in OTHER regions
(want_comp non-L0 arms + u21 section) — re-read before each edit,
small unique-match edits, stay in split region.
Sources read: SPECFINAL-v2.md (S5.3/S5.4/S2.8/S2.9/S4.1/S4.2/S3.10/
S2.2/P-E2/App A-E/CONST), AMENDLOG.md (Q1-Q37 + AMEND2/ADJUD heads),
APPENDIX-E-AMEND2.md (no split content), `portrepo/include/lzmesh.h`,
`portrepo/DECISIONS.md` (M12/M17-M23), `implenc/lzmesh_enc.c` (full,
2660 lines), GAPLOG-u16/u17/u20/u21, COMP-VERIFY-R7.md. No search.
No port src. No oracle/evidence. u20 o53/B1 FROZEN — do NOT redo.

## Task 1 — reads + v2 rules + 7-cell analysis (FLUSHED)

- Target: COMP-R7 E2a ident 29/36 (M22). 7 non-ident = sliver
  windows r1/r2 in 9..12 (n 16394-16397 + 49162-49165 class).
  Port frames legal (self + oracle-accepts PASS); shape-only gap.
- R7 §3 verdicts (frozen, do NOT redo): o53 PIN EXACT (n=22027
  53B [16385,5642]); U20-B1 CONFIRMED (3-block middle ds 32768,
  `01 00800000`, 49166/49170 75B + 62880/62881/65535 79B ident);
  onset 16398 49B + 16400/32768/32780/49153/49154 ident;
  r1=8 single + r2=8/r2=1 2-block ident; L1/5/9 guards 6/6 +
  small singles ident; n>65535 RAW = carried U10-CNT open.
- U20-TAIL13 FALSIFIED (R7 §3, precise): oracle has NO tail
  minimum beyond TEST2. Tails 9..12 SPLIT with RAW tiny-tail:
  16394-16397 -> 41/42/43/44B 2-block; 49162-49165 ->
  67/68/69/70B 3-block; tail-12 hex tag `00` + 12 literals.
  Port absorbs tail<13 (single-27B / 2-block 53B). Fix =
  absorb tail<=8 only (v2 TEST2) + RAW tiny-tail.
- v2 rules: S5.4 TEST2 absorb iff (pos/stop)+9>E (tail<=8);
  S2.9 tails 1-8 absorb, >=9 split; S2.2 RAW shape
  tag00+u32+payload; S2.8 sum==n END-exact; S5.3 TIER-1
  D>fo COMP-only + TIER-2 outpos<=n; S4.1/Q18 first-only
  pre-emit (u17 later extra=ds-3 FROZEN); S3.10/Q5/Q14 C18.
  Tail COMP impossible for ds<13 (L0 shape fo12, C6 strict).
- Oracle shape math (predicted, probe must confirm): blk0
  ds16385 COMP 26B (bo16 fo16, lenB5); blk1 ds32768 later
  26B; RAW tail 5+tail; END 1. 2-block sliver 32+tail =
  41/42/43/44 ✓; 3-block sliver 58+tail = 67/68/69/70 ✓.
- Count note (7-vs-8): R7 §3 names an 8-window class but
  corpus ident is 29/36 (7 non-ident) — corpus samples 7 of
  the 8 windows (exact subset in e2a.jsonl, forbidden). Fix
  closes the FULL 8-window class (superset, harmless: every
  window matches R7's oracle shape statement). n>65535
  U10-CNT stays RAW (frozen, out of scope).
- Byte-freeze plan: changed bytes ONLY n in 16394-16397
  (single->2blk) + 49162-49165 (2blk->3blk). All other n:
  identical schedule + identical emission (arms need NO edit:
  nblocks>=2 already routes; slivers just flip k 1->2/2->3).
- Next: Task 2 implement (sched TEST2-only + RAW tail
  want/emit branches in split region only).

## Task 2 — implement TEST2-only + RAW tiny-tail (FLUSHED)

- Edit set (13 small unique-match edits, split region only):
  section comment re-pin (TAIL13 -> RAW tail) + TIER note;
  TAILMIN define -> SPLITMIN 9 + RAWMAX 12; sched doc + 2
  absorb floors 13->9; new static u22_tail_raw (multi + last
  ds<=12); want + validate + write RAW-tail branches
  (outpos/need += bs+5, write tag00+u32+payload); L0-arm
  comment re-pin (code `nblocks>=2` UNCHANGED - slivers just
  flip k 1->2/2->3, auto-route to multi path).
- later_layout/want-COMP/emit-COMP/u10/u9/u12/u15/u18/u19 +
  seam non-L0 + all gates UNTOUCHED. No arm logic change.
- Syntax gate: -fsyntax-only PASS zero warnings (Task-5 full
  gate still owed). Region re-read post-edit, no u21 overlap.
- Next: Task 3 verify (sliver shapes + oracle-shape match).

## Task 3 — verify slivers + oracle-shape match (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after; probe builds zero warnings. 1787 checks, 0
  fails (Tasks 3+4 combined run, 2 textures x 35 cells + pins).
- Slivers (THE fix, both textures): 16394-16397 -> 41/42/43/44B
  2-block [16385,9..12] COMP+RAW; 49162-49165 -> 67/68/69/70B
  3-block [16385,32768,9..12] COMP+COMP+RAW. ALL 8 windows match
  R7 oracle sizes; tail-12 hex tag00+u32(12)+literals+END exact.
- Oracle-shape match: COMP blocks reuse o53/B1-identical bytes
  (blk0 ds16385 = o53 blk0; blk1 ds32768 = B1 middle `01
  00800000` re-pinned); RAW tail canonical tag00+u32+payload.
  Per-block C2-C6/TIER-1/TIER-2 + walk sum==n + END-exact PASS.
- Predicts E2a 29/36 -> 36/36 at compverify (all 7 in-corpus
  slivers flip ident; corpus subset of the 8 proven windows).
  Caveat (u20 C7-class): same-reading coherence, not oracle
  byte-compare — real legs decided by merge compverify binary.

## Task 4 — byte-freeze check (FLUSHED)

- Code: u9/u10/u11/u12/u15/u18/u19 + seam non-L0 + arm logic
  untouched (13 edits confined to split region + 1 arm comment).
- Bytes (same 1787/1787 run): o53 53B + o79 79B + onset 49B +
  16400/32768/32780/49153/49154/49161 2-block + 49166/49170
  75B + 16393/16384/16385/22/258/259 singles + run21 RAW +
  65536 RAW + L1/5/9 27B guards + enc0/enc1/invalid +
  u12-ab35 25B + u19-k2 25B ALL exact frozen shapes.
- Changed bytes ONLY: n in 16394-16397 + 49162-49165
  (R7-divergent absorbs -> oracle-shape splits). Determinism +
  NULL==explicit + cap40->0/cap41->41 PASS on sliver.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS exit 0 zero
  warnings. `-c -o` PASS exit 0 zero warnings. 2 probe link
  builds zero warnings. Scratch removed (probe + 2 .o). No
  commits. Probe round-1 40 fails were probe-side only (u9
  tok07/litc1 shape + RAW-only TIER-2 skip); code untouched
  between rounds, round-2 1787/0.

## VERDICT

- E2a REMAINDER CLOSED lane-side: TEST2-only absorb + RAW
  tiny-tail for r1/r2 9..12; all 8 sliver windows emit
  R7-oracle shapes (41/42/43/44 + 67/68/69/70) with v2-clean
  grammar; everything else byte-frozen; C11 -Wall -Wextra
  clean.
- Expects merge compverify: E2a ident 29/36 -> 36/36 (7
  sliver cells flip True, zero other rows move); self +
  oracle-accepts + p_dec_o legs hold on slivers.
- Gaps: 7-vs-8 corpus subset (e2a.jsonl unread, forbidden —
  fix covers full class either way); n>65535 U10-CNT stays
  RAW (out of scope); real byte-identity decided by oracle
  legs, not this lane probe.
