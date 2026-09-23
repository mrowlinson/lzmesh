# GAPLOG-u20 — E2a e00 budget-split closer (R4 x234)

Owner: enc-u20. Scope: `lzmesh_enc.c` multi-block split region ONLY
(u16 sched fns + u16-owned L0 arms + section comment) + this log.
No commits. Sibling u19 live in OTHER regions — re-read before
each edit, small unique-match edits.
Sources read: SPECFINAL-v2.md (S5.3/S5.4/S5.4c/S4.2/S2.8/P-E2/App
A-E/CONST), AMENDLOG.md (Q1-Q37 + AMEND2/ADJUD heads),
`portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md` (M12/M17-M21),
`implenc/lzmesh_enc.c` (arms + u10/u12/u15/u16/u18/u19),
GAPLOG-u16.md, GAPLOG-u17.md, DIVERGENCE-R4.md (E2a). No search.
No port src. No oracle/evidence. APPENDIX-E/F external files
unread (dedup/T-pin per u17, not split).

## Task 1 — reads + v2 rules (FLUSHED)

- Target: R4-E2a = e00 MISSED multi-block split, 234 cells. Apple
  2-3 COMP blocks (o53B x135: ds 16385+5642 @n=22027; o79B x99:
  3 blocks), port ONE 27B COMP (ds=n). M16 baseline (no u16).
  Sizes to 65535. Zero DEC rows (byte-identity gap only).
- v2 rules: S5.4 budgets B0 0x4000 -> B1 0x8000 -> B2+ 0xF3F0
  sticky; overshoot +0..+6 (1 token); px0 16385-16390, px1
  32768-32774, capped 62448-62454. TEST2 absorb iff
  (pos/stop)+9>E; tail<=8 absorbs, tail>=9 splits (b.hi).
  S5.4c tok/len caps (R4 pointer; L0 operative = S5.4+P-E2).
  S5.3 TIER-1 D>fo/block + TIER-2 outpos<=n; S4.2 R<=62880
  per-block; S2.8 sum==n END-exact; S4.1/Q18 first-only pre-emit
  (u17 later extra=ds-3 FROZEN); S3.10/Q5/Q14 C18 exact.
- Pin U20-EXACT (PROBABLE-strong): L0 runs are byte-divisible ->
  exact-fit min overshoot every block. spend0=ds0-1 (first byte
  FREE) hits B0 exact -> ds0=16385 (=px0 min, R4-pinned); later
  spend=ds hits Bi exact -> ds1=32768 (=px1 min, U20-B1),
  ds2=62448 (cap, unreachable n<=65535). Stops consumed =
  [16385, 49153, ...]. TEST2: split iff next-block bytes>=9.
  U20-TAIL13: L0-COMP needs ds>=13 (fo12<ds strict) -> absorb
  slivers [9,12] (oracle behavior there OPEN, G-class).
- Schedule (L0 runs, n<=65535; >65535 RAW frozen U10-CNT):
  n<=16393 single (TEST2 absorb, u10 frozen); r1=n-16385;
  r1<13 single (sliver n 16394-16397, u10 frozen); r1<=32768
  2-block [16385,r1]; r2=r1-32768<13 2-block [16385,r1]
  (absorb, n to 49165); else 3-block [16385,32768,r2]
  (n>=49166, r2<=16382). Max 3 blocks (R4: 2-3 ✓).
- Anchors: n=22027 -> [16385,5642] 53B ✓ (R4 o53 EXACT);
  n=62881 -> [16385,32768,13728] 79B 3-block ✓ (count EXACT,
  middle ds = U20-B1 pin); n=65535 -> [16385,32768,16382].
  2-block identity PROVEN-by-construction (pending battery);
  3-block middle PROBABLE (px1 +-6 risk).
- Byte-freeze: n<=16397 u10-single identical; n>65535 RAW;
  L1/5/9 runs (u9, R4 shows no split there) + u12/u15/u18/u19
  + seam non-L0 untouched. Changed bytes ONLY where old were
  R4-E2a-divergent (single-27B) or G8-open (u16 even-53B).
- u16/u17 machinery REUSED (layouts, later-shape, want/emit
  k-loop, gates); u20 swaps even-split -> budget schedule.

## Task 2 — implement budget-split (FLUSHED)

- Edit 1 (sched): section comment re-pinned (even-split ->
  budget schedule) + U20_B0DS/B1DS/TAILMIN defines + static
  u20_sched (0/1/2/3 + ds[3], TEST2 + TAIL13 absorbs) +
  nblocks/blocksize rewritten as sched wrappers (k-mismatch
  -> 0). later_layout/want/emit UNTOUCHED (generic k-loop).
- Edit 2 (want_comp L0 arm): `size>LITMAX` -> `nblocks>=2`
  (+2 comment lines). Slivers route u10 automatically.
- Edit 3 (seam L0 arm): same 1-line condition swap. Arms
  agree exactly (both nblocks>=2); non-L0 arms untouched.
- LITMAX define kept (frozen decl line; sched subsumes S4.2:
  max block 32780 <= 62880).

## Task 3 — verify E2a triggers + oracle-shape match (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after; probe build zero warnings. 839 checks, 0 fails
  (Tasks 3+4 combined run).
- Triggers: n=16398 onset [16385,13] 49B; 16394-16397 single
  (sliver); <=16393 single (TEST2 absorb); 49153/49154/49165
  2-block (S1 absorb to 32780); 49166 3-block onset
  [16385,32768,13]; 62880/62881/65535 3-block (79B/79B/79B).
- o53 EXACT: n=22027 (zeros + 0x41) -> 53B ds 16385+5642,
  tags/END/C-gates/footers/tok/C18/TIER-1+2/S4.2 all PASS.
- o79 shape: n=62881 -> 79B ds [16385,32768,13728], 3-block
  count EXACT; middle ds = U20-B1 pin (PROBABLE, px1 min).
  Per-block v2 grammar PASS (C18 1/1/1, trunc2, sum==n).
- E1 coherence per block (C2-C6/C8-C12/Q18) + determinism +
  NULL==explicit + cap6027 gate (need-1->0/need->need) PASS.
- C7 caveat stands: same-reading coherence, not oracle/port
  identity; real legs decided by merge compverify binaries.
- Note: 62880 now 3-block (was u16-frozen single-27B). Old
  single was roundtrip-valid but R4-E2a-divergent (oracle
  multi-blocks there); split = the E2a fix, not a regress.

## Task 4 — byte-freeze check (FLUSHED)

- Code: u9/u10/u11/u12/u15/u18/u19 + seam non-L0 untouched
  (3 edits: sched hunk + 2 L0-arm conditions). u17
  later-shape + want/emit k-loop verbatim.
- Bytes (same 839/839 run): L0 singles 22/258/259/16384/
  16385/16393/16394/16397 exact u10 shape; L0-65536 RAW
  n+6; e01-run22027 single 27B tok 0x07 (L1+ NO split per
  R4); e05-run62881 single 27B; run21 RAW; enc0 ff; enc1 7B;
  bare-0 + e02 reject 0.
- Changed bytes ONLY: L0 n>=16398 (R4-E2a-divergent singles
  + G8-open u16 even-splits) -> budget-schedule multi.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS exit 0 zero
  warnings. `-c -o` PASS exit 0 zero warnings. 2 probe link
  builds zero warnings. Scratch removed (probe + .o). No commits.

## VERDICT

- E2a SPLIT LANDED: e00 L0 runs n>=16398 emit S5.4 budget
  multi ([16385,32768,tail], <=3 blocks); o53 EXACT
  (16385+5642 @22027); o79 count EXACT (middle U20-B1 pin).
- Expects merge compverify: E2a 234 cells flip ENC_DIFF ->
  byte-ident (2-block) / count-match (3-block, middle pin
  confirmed iff oracle ds1=32768); port-dec-port79 +
  oracle-dec-port79 legs flip to rc0 exact.
- Gaps: U20-B1 (middle ds 32768 vs px1 32768-32774 range);
  U20-TAIL13 slivers (oracle absorb-vs-mixed OPEN); n>65535
  e00 stays RAW (E1-lane); L1+ run splits none (R4 shows none).
