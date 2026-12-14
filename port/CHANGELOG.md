# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: `X.Y.Z` in the `LZMESH_VERSION_*` macros in
`include/lzmesh.h` (the header is the source of truth). Current
release: [1.0.6] below.

## [Unreleased]

Pivot note (1.0.6): the byte-exact program recorded in this section
is pre-pivot history. The 1.0.6 encoder deliberately emits
smaller-than-Apple bytes where it finds them, so byte-identity
counts below (e.g. Tier-A 240/240) are not claimed at the 1.0.6 tip.
Release gates are now: (1) encoded size <= Apple per input/level,
(2) identical extraction under both decoders. See [1.0.6].

Claim restatement (parity2, tip `ccf08c78d`): gate (1) is absolute
on the census2 bed only (564 cells, 0 violations). On disjoint
real-file holdouts it is statistical: holdout2 30/1248 cells
(2.40%) and 28/312 files (9.0%), worst +9,512 B (+0.233%) and
+0.284% relative; freshhold fresh 43/1260 cells (3.41%) and
43/315 files (13.7%), worst +15,571 B (+0.478%). The pinned
heldout residual bed stands at 14/88 cells (15 at its lane tip),
worst +240 B. Dual-decode failures are 0 on every bed. See
`README.md` Correctness gates for the full table.

Mode-tuple note (tuplecov): the three bed-observed ours-only mode
tuples (0002/0100/2201) are suppressed on Huffman-selection paths
(compile-time `LZMESH_BAN_OURS_ONLY_TUPLES`, default on; not an
environment knob). Trivial-mode legs can still emit 0100, which
Apple's own encoder also emits on the same host (u21 rep-chain
shapes, modes 0x08 oracle pins), so residual tuple risk there
equals Apple's own encoder's. No oldest-OS safety claim is made.

### Byte-exact line: Tier-A 193/240 -> 240/240 (2026-12-09)

Black-box byte-identity program against the recorded Apple
vectors (60 inputs x E00/E01/E05/E09; all 240 decode through
our decoder and stay inside the consumer size rule throughout).
Every encoder change is confined to `port/src/lzmesh_enc.c`
(test files only re-pinned where noted), `-Wall -Wextra` clean,
units 58/58 at the end of every lane below unless noted.

- F1: M-000005 E05/E09 inter-period match-back to 4101 lands
  4139 B identical (was +7 B). 193->195.
- F2/F3: W-rawhtml E01 remain-42 cut lands 88164 B identical
  (was +25 B); E05 tied-duel takes next for 83581 B, 1 B under
  Apple. ->196.
- F4: M-000004 E09 suppresses the L9 F3 peek-store after
  abutting rep-wins; equal-size 180696 B goes identical. ->197.
- G1 (34 cells): new high-level arm reproduces Apple's E05/E09
  parse of short-period text (was uniformly 1 B smaller),
  generalized to periods 36..64 with dist REPEAT. M1E00
  (-9020), W-jpegmix E05/E09 (-7/-6), and W-rawhtml E05
  (identical) land in the same lane. 197->235.
- S2/corpus cells: M-000001 E01 (-79) and E05/E09 (-91) go
  identical through the cut-phase walk model (zero-run edge
  cut drop, take-end span, tail spend-fit). 235->238.
- W-webarchive E05 (-136) and E09 (-186) go identical through
  fill-empty-only hash slots plus the narrowed remain cut;
  the same lane's u19 edge bail also resolves the run-edge
  family (10/12 filed cells identical, 2 kept smaller).
  238->240. Three exact-size unit pins moved to the new
  Apple-identical values (mixseg 230307, watail 127847,
  mixseg-fix4 115424).
- Hunt-2 fuzz (1132 inputs, 372 diff cells in 6 mechanisms):
  orphan-periodic reclaim (245 cells) + G1-template completion
  for periods 35..37 (34 cells) = 279 fixed; 16 stale unit RAW
  pins re-pinned to Apple-identical values. Tier-A unchanged
  (240/240 base-vs-WT byte audit).
- M6 sub-viability short-take arm (levels 5/9): 76/76 probe
  cells identical, Tier-A untouched.
- Huffman legs: lit-Huffman presentation on the u18/u18G1 arms
  (margin band 1..10, 48 flip cells, r2 279/372 -> 327/372) +
  p43 short-skeleton Huffman leg (6/6 cells, scored on the
  180-cell xgrid at 164/180).
- R2 shape-reroute (7 sparse cells) + R1 three-match bridge arm
  gate (2 fuzz cells; 121-cell replay +2, zero other moves).
- Waraw regression cure: the H2a backfill is re-guarded by
  input size so large inputs keep stock behavior — waraw size
  gate 672/672 + invariant 672/672, Tier-A 240/240 intact.
- Residuals: 38 r2-corpus rows still differed at the last
  full-r2 scoring (all ours-smaller keeps or blocked-mechanism
  cells: lit-Huffman decision model, sparse/run finder pacing,
  sub-viability zone, ld-4-1); p124 1-bit slack and AABA43
  28-vs-29 stay open as pre-existing. Full-battery
  (large/webarchive tiers) classification PENDING at write time.

### Post-Tier-A follow-up (2026-12-09)

Committed after the entry above (`595f73d4b..8ebf4fd75`,
all 2026-12-08): frontier4 STORED-floor guard, s05
visit-provenance fix with thread-local hardening. No
version bump.

- STORED-transition + p43 remainder: 32/32 Apple-STORED
  cells identical via a sub-viability floor guard on
  bridge-claimed takes (periods 35..47, per-pp floor
  tables including a new e01 table). Tier-A 240/240 at
  -O2 and -O0, units 58/58. The s22 single-filler-bit
  cell is closed wont-fix (no traced guard; question
  queued in the lane).
- s05 webarchive-300K E05 regression: 140244 B -> 140242 B
  Apple-identical through a visit-provenance bitmap on
  the H2a fill paths (fills never overwrite
  visit-established slots); WA E05/E09 stay identical;
  the bitmap is thread-local (C11) with 8-thread stress
  40/40 + 40/40. Tier-A 240/240, units 58/58.
- Battery classification: full 82->80, large 383->374,
  webarchive 1381->1381 (bucket ENC_DIFF only on both
  sides — nothing new). Waraw post-cure runs
  (final2/3/4): 672/672 size PASS + 672/672 invariant OK
  each.
- Still open: ld-4-1 (+1), s21/s24 forks, XL-46 / WA-143 /
  fresh residuals (owner extended-scope question); s22 +
  M4-U37-path cells closed (wont-fix / keep-smaller).
  Reference only: beat line parked 45/-10518 on a
  different branch.

### Post-landing finals (2026-12-09)

Landed after the entries above: keep8 merged to the
exact line, MBP final battery, keepf/WA3 verdicts,
parent gates on the merged tip. No version bump.

- keep8 (`afb183009`, merged `ef0a376ac`): F4 ratio
  guard cdist*2>clen*3 fixes s07-n2097152-alphabet E09
  (361028->361026 smaller-than-Apple); split-remain
  bound 2048->1280 at 3 sites (L5 cut, L9 twin cut,
  L9 twin count) fixes wa750k s28 E09
  (300837->298870), s39 E05 (301157->299240), s44 E05
  (301067->299138), all smaller-than-Apple; bedded
  Tier-A max rem 1088 < 1280 < loser min 1425.
- MBP final battery on `2e39af711` (job exit 0):
  full 57904 cells 82->72 fails, 0 regressions,
  10 fixed; large 3080 cells 383->374, 0 new-diff,
  9 fixed; webarchive 1848 cells 1381->1380,
  0 new-diff, 1 fixed (s21-wa300k E05 = s05 regfix);
  waraw-size 672/672 PASS; waraw-invariant 672/672
  PASS.
- keepf (`lanes/exactkeepf`, no hunk, WT clean): Sol
  frontier-distance predicate REFUTED for the h1 E09
  group (T-empty: s41 F-p32=13 equals keeper 13; s43
  window killed by keepers; Q-F separates but Q
  unknowable at store time); L5 T-window
  (26943,33003] separates numerically but rationale
  falsified (fills never cited, cascade-nonlocal,
  single-point edges) so not promoted. 8 lost keeps
  BLOCKED-with-evidence: s18/s31/s45/s43/s41 E09,
  s09/s33/s57 E05. Pins s07/s28/s39/s44 hold.
- WA3 (`lanes/exactwa3`, no hunk): all 3 finder
  policies disproven (chain-2 over-fires 277:1,
  Tier-A 234/240; victim 20/24; wider matches
  spurious class 13/13); 24 e09 BLOCKED; patch saved
  in lane scratch.
- Parent gates on merged tip: Tier-A 240/240
  identical (-O2 and -O0), units 58/58 exit 0,
  waraw size+invariant 672/672 PASS (local + MBP
  cross-host identical worst cell).

## [1.0.6] - 2026-12-11

Gate pivot plus RAM minimization, MT stitch, cleanliness passes, and
census-v2 size fixes over 1.0.5 (`b72313bad`). Byte-identity with
Apple is no longer the release gate: the encoder deliberately
diverges where smaller. Current gates: (1) encoded size <= Apple
per input/level, (2) identical extraction under both decoders
(port bytes under Apple, Apple bytes under the port). Evidence at
tip `7afc21cf3`: census-v2 564 cells, violations 0, dual-decode
failures 0, full-decode failures 0 (`summary-v2-final.json`;
harness `run_census2.py` + `batch_driver` kept with lane evidence,
not shipped in this tree). The 15792-cell byte-exact battery in
[1.0.5] and the [Unreleased] entries above are pre-pivot history.
Version macros in `include/lzmesh.h` read 1.0.6.

### Changed

- Gates: byte-identity replaced by size + dual-decode (above).
  Keep-best-by-size Huffman emit (readj3 `b8b6d7cda`, readj6
  `7838db048`): candidate tables scored by exact emitted size,
  strictly-smaller wins; never grows vs stock by construction.
- RAM minimization (perfRAM line): retention/presize and bounded
  state — perfRAM1 `ff902e0fa`, perfRAM2 `366870e6d`, perfRAM3
  `262d8e6e8`, perfRAM4+5 `af8e6bf96` (16B token packing), perfRAM6
  `f2e4c1ec1` (MT bounded ring), perfRAM7 `3bc33f03a` (bounded
  landing scratch; cyclic prev[] reverted on perf), perfRAM8b
  `97f25fe6d` (aliased segmented snapshots; dense toks0 retained
  152.9MiB -> 0.04MiB), prev[] ring dispatch `6d79f328f`,
  perfRAM9 `60006d851`. Caller-scratch exact-size API:
  perfS4 `df43f4634`, overflow fix ccfix2 `202e16862`.
- MT stitch: perfRAM10 `cc21fa564` (parallel parse + boundary
  stitch, env-gated), perfRAM11 `93ec070bc` (parallel stitch
  entropy; periodic and pool e01/e05 un-routed to chunked stitch).
  ST hot-spot opts: perfST1 `6141f086f`.
- Cleanliness/safety passes: ccimpldead `57a99eda8` (dead code),
  ccimplsafety `7a3c7521b` (error-path hardening), ccdupdec
  `78d01e73f` and ccdupenc `8265e55d8` (dedup), ccimplineff
  `31edb975f` (inefficiency items), cchyg1 `b592c5726` and cchyg2
  `088efc69a` (repo hygiene), cctests `04f756b56` (test harness;
  byte-pin -> size-gate migration), ccfix1 `79060ee85`, ccfix3
  `b6722fab0` (bench harness).
- Census size fixes (readj line): readj3 `b8b6d7cda`, readj4
  `030bb1fa1` (MT size violations), readj5 `ec356acd3`, readj6
  `7838db048`, readj7 `3e1ff2b7b`, readj8 `ecbc25a36`, readj10
  `4c3227832`, readj11 `95f2faf53`, readj12 `57cbbdf6e` merged
  `7afc21cf3` (census-v2 classes: runs stitch tail-merge +
  run-heavy detector, pool-frag whole-route e05/e09, sparse u35
  keep-best, mixed core exhaustive <=64; viols 11 -> 0).

### Notes

- Known trade: pool-fragment e05/e09 whole-route encoding costs
  single-thread speed vs chunked MT (readj12 measured ~4.4x e05 /
  ~3.5x e09 at 16MiB; sparse e00 keep-best +10% ST at 8MiB). Size
  gate wins in both cases. Current-tip ST speed vs Apple overall:
  TBD (no 1.0.6 gated matrix in tree yet).
- No format change intended by the gate pivot itself; output
  remains decodable by both decoders (gate 2).

## [1.0.5] - 2026-11-15

Robustness patch over 1.0.4 from a review pass (owner
request): hermetic ASan/UBSan mutation fuzz of the decoder
plus encode/decode roundtrip sweeps over seeded synthetic
inputs (run-shaped, sparse, periodic, skewed iid alphabets,
text-like; 1 B-2 MB), every finding confirmed black-box
against the Apple oracle CLI (macOS 27). Five defects, all on
paths the batteries do not reach: the decoder refused valid
streams, two L1 encoder arms wrote undecodable streams,
encode returned 0 on valid input, and one finder loop read a
byte past the source. No format change; every previously
gated cell is byte-identical (full 12784/0, holdout 3008/0,
same 5 fresh diffs, same 46 XL micro-gaps, same 143 WA byte
diffs, waraw 672/672 size + invariant).

### Added

- `tests/unit/test_r105_fable.c`: 34 pins — 8 vectors
  (seeded plains + recorded oracle streams; decode of the
  oracle stream, encode byte-identity, roundtrip), 7 R12
  fold rows, a src+6-capacity sweep (6000 run-shaped
  plains x 4 levels: nonzero, <= src+6, roundtrip), 2 H6
  multi-block pins (oracle size + FNV-1a/64). 26 fail on
  the 1.0.4 library.
- `tests/unit/test_p5_wordload.c`: guard-page pin through
  `lzmesh_encode` (1500 plains x 4 levels ending at a
  PROT_NONE page); faults on 1.0.4.

### Fixed

- Decoder refused valid streams (Q1 gate): the u6v
  lane-head gate (exactly-N active tags + 51B L0 field
  rules, inferred from refused mutants only) fired on
  entropy-coded data. 204 valid streams in 9.4M run-shaped
  cells of 50-300 B were rejected (decode 0) although the
  bytes equal the oracle's encode and the oracle decodes
  them; every FAIL leg of the gate had false positives.
  Gate removed. Malformed lanes still fail closed in
  Huffman build/decode and the end checks; refusal of
  damaged streams is best-effort (no checksum in the
  format).
- L1 single-block lit-HUF multitok (G4/u35m) wrote a lit0
  terminator token when the last take ended exactly at n:
  a token after the block's last byte, refused by every
  decoder including the oracle's (33 cases in the same
  sweep). The terminator is dropped; all 33 are now
  byte-identical to the oracle.
- L1 multi-block lit-HUF multitok (H6/u35m6) wrote the
  terminator literal run one short on a first block that
  holds a take (implicit byte0 subtracted twice): wblk !=
  ds, undecodable (16-140 KB skewed-alphabet inputs, 9 of
  3000 in one seed). Fixed; all 11 captured cases are now
  byte-identical to the oracle. Exact-end blocks (terminator
  run 0) now decline instead of framing a terminator.
- `lzmesh_encode` returned 0 on valid input at 0xE05/0xE09
  (R12/u21): the layout accepted a literal-fold with no
  run-escape byte (every long run <= 9) that emit cannot
  write, e.g. `A`x8 then 5x `" AAAAAA"`. The layout now
  declines the shape; 14 of 21 probed cases become
  byte-identical to the oracle, the rest are valid.
- 1-byte source over-read in the L5/L9 finder span insert
  (`lzmesh_i5_span`): fused 8-byte loads ran to i+7<=size.
  Bound is i+8<=size; the last position takes the 7-byte
  load (same hashes and stores, bytes unchanged). Could
  fault when src ends at an unmapped page.

### Changed

- Last resort in `lzmesh_encode`: a dispatch arm that
  selects COMP but emits nothing now returns the single
  RAW block when `dst_capacity >= src_size + 6`, instead of
  0. Reachable only where 1.0.4 returned 0.
- `lzmesh.h` / `docs/API.md`: capacity contract (encode
  needs working room beyond its output; size dst at
  src + src/8 + 4096; never 0 at >= src + 6), decode
  notes for untrusted input (bounds-checked, best-effort
  rejection, cap the declared size before allocating);
  API.md level values and version block refreshed.

### Notes

- Fuzz evidence (lane scratch, not shipped): decoder
  mutation fuzz under ASan+UBSan, ~24M mutated decodes
  (bit flips, byte sets, truncations, header/footer-biased;
  ~15M of them on the final decoder) over streams from 5
  input families at all four levels, dst exactly sized: 0
  reports. Encoder: tight-capacity
  runs and malloc-failure injection at every allocation
  (~25K injections): no overrun, no leak, every nonzero
  output roundtrips. Roundtrip sweeps on the final tree:
  ~7M cells, 0 failures (1.0.4: 237 in 9.4M on the
  run-shaped family alone).
- Decoder object shrinks (arm64 47416 -> 46440 B); the
  1.0.0-1.0.4 "decoder untouched" streak ends here.
- Open (unchanged): 5 fresh diffs, 46 XL micro-gaps, 143
  WA byte diffs, waraw residuals as in 1.0.4. `make clean`
  removes the tracked `results/` dir in the dev repo
  (export tree unaffected): not changed here.

## [1.0.4] - 2026-11-14

Conformance patch over 1.0.3, driven by a second-consumer
run (interleaved-bplist mid-desert shapes, black-box vs
Apple libcompression, macOS 27) plus an X001 10 MB HTML/text
E05 cell (+1.0099%, ~140 B over bound): A-family E01/E05
size-bound gaps on 300-341 KB plains (+1.36% to +10.75% on
the worst repro cells), one il632 E09 outlier (+53215 B,
1.24x, port falls back to E00 bytes), and E05-only TRW gaps
(+19-30 KB on 10-12 MB template/ref/prose inputs). Root
causes: H3 sea-chunks straddle rnd->structured edges on
50-128K mid deserts (FIX2 gap>128K / FIX3 128K-run gates
blind there); L9 multi REPBAD after a RAW block declines
into an L0 fallback; L5 G6 last-writer thrash (hb18, load 40
at 10 MB) evicts long-match seeds and Zipf hot slots. Fixes
are FIX4/4K/4b edge cuts + keep-best, the FIX6 L9-only
REP->NEW rewrite, and FIX5/XQUAL keep-best hb18-vs-hb21.
Existing gates byte-identical: full corpus (12784/0) and
holdout (3008/0) still green, same 5 pre-existing fresh-slice
diffs, same 46 XL micro-gaps, same 143 WA byte diffs. Battery
grows by 14 shapes (9 interleaved bplists + 4 hermetic TRW +
a 10 MB HTML guard, 8 seeds x 4 levels, 448 cells; tier now
21 shapes / 672 cells): 0 size-bound fails, window-sum
invariant 672/672.

### Added

- `tests/battery` tier extension `webarchive-raw`: 9
  interleaved bplists (HTML/JSON mids between 32-128K rnd
  blobs, HTML main last, 300-341 KB plains + a 160 KB
  anchor), 4 hermetic TRW shapes (template/ref/prose 125 B
  interleave at 10/12 MB, seed-pinned derived-RNG streams,
  no external text), and a 10 MB HTML guard (448 cells;
  corpus-only, smoke/full/large/webarchive untouched).
- `tests/unit/test_wa104_fix4.c`: 11 pins (fire-fixture
  e01/e05 size pins, improvement-fixture pins,
  whole-vs-windows invariant pins, nofire exact-size pins,
  e00/e09 untouched-path exact pins); size pins fail on the
  1.0.3 library.
- `tests/unit/test_wa104_xqual.c`: 7 pins (tiled-5M fire
  e05 size pin, 8 MB-html + 2 MB-tiled nofire exact pins,
  e00/e01/e09 untouched exact pins, skew-guard pin); the
  fire pin fails on the 1.0.3 library.

### Fixed

- A-family E01/E05 mid-desert gaps (WA104-FIX4/4K/4b): a
  3x16K-high-run + 3x16K-low-follower scan cuts H3 GEN
  blocks (L1/L5/L9, L9 cuts-only) at refined rnd->structured
  edges where FIX2/FIX3 stay blind; fix4-fired inputs also
  run the FIX2 keep-best fixpoint (wa103=1, L1 p0skip
  bypass), fix3-covered interleaves run keep-best with no
  new cuts (FIX4b), and e00 takes fix3+fix4+fix4k union cuts
  on a 4K grid (FIX4k). il128-s06 E01 +30666 -> -3110,
  il632-s01 E01 +5968 -> -510, il70/il80 E05 gaps beaten;
  55 -> 0 tier fails with the other fixes.
- il632 E09 outlier (WA104-FIX6): L9-only REP->NEW rewrite
  + re-probe + retry inside the h3_multi loop (terminates:
  >=1 REP consumed per retry; slot>3 still declines) ends
  the REPBAD->decline->L0-fallback chain. il632-s05 E09
  +53215 (1.24x) -> -3206.
- X001/TRW E05-only gaps (WA104-FIX5/XQUAL): a qualifier
  (64B-gram period votes T=16, or h1-slot skew >=220, floor
  4 MB) keep-bests hb18-vs-hb21 L5 tables (min nonzero,
  ties hb18; declines are clean 0s so validity is by
  construction). Never-hurt proven: a synthetic skew shape
  where hb21 runs +30 KB keeps hb18 (pinned). X001 c250
  +18429 -> -801912, r211 +13517 -> -479806; tw shapes
  +21-30K -> beaten by 600-940 KB.

### Notes

- Speed (fix CLI medians, loaded box, high variance — method
  caveat, no strong claims): exact-750K e01 51.2 -> 53.5
  MiB/s; e05 interleaved 20.5 -> 20.1 ms (-2.3%, IQR
  overlap); own-10M tiled e01 151.7 -> 142.4 (fix4 scan),
  e05 160.3 -> 136.2 (XQUAL+hb21 inherent); c250-TRW e05
  78.8 -> 82.2 MiB/s FASTER. Gated R28 text/mixed matrix
  untouched (identical code path there).
- Open: same 5 fresh diffs, 46 XL micro-gaps, 143 WA byte
  diffs; waraw-old identity holds except 1 sanctioned diff
  (s05-wrraw1 e01 337268 -> 334800, smaller than Apple
  336474, SELF+ORC OK — like 1.0.3) plus an s04-wrraw4 e09
  invariant winsum +8 B FIX6 side-effect (OK); e09 canary
  (+515/+987 hunt) untouched by design; scratch (E05 peak
  9.3-58 MB vs 1.39 MB declared) HOLD, no code change.

## [1.0.3] - 2026-11-14

Conformance patch over 1.0.2, driven by a raw-webarchive
consumer run (bplist00 files holding RAW NSData, black-box vs
Apple libcompression, macOS 27): whole-stream E01/E05 losses
of 16-49 KB vs Apple on 750 KB inputs while 64 KiB windows
match. Root cause: pass-1 parse goes take-blind after long
(580 KB+) random deserts (skip stride + landing-only inserts),
framing tens of KB of HTML as RAW; the fixpoint re-parse finds
the takes but stock cap=2 / rich-only cuts / conv-or-blind
fail-safe discards them; residual straddlers come from
whole-file blocks spanning desert->structured transitions.
Existing gates byte-identical: full corpus (12784/0) and
holdout (3008/0) still green, same 5 pre-existing fresh-slice
diffs, same 46 XL micro-gaps, same 143 WA byte diffs. New
`webarchive-raw` battery tier (8 seeds x 7 shapes x 4 levels,
224 cells incl. an 8 MB pure-HTML shape) gates the fixes:
0 size-bound fails, window-sum invariant 224/224.

### Added

- `tests/battery` tier `webarchive-raw`: bplist00 webarchives
  with raw NSData subresources (4 random blobs, JSON pair,
  near-incompressible pair, binary blob, 102674 B HTML main),
  exact/0.5x/2x/html-first/blob-sweep/no-json shapes plus an
  8 MB pure-HTML shape, e00/e01/e05/e09
  (corpus-only, smoke/full/large/webarchive untouched).
- `tests/battery/gate_waraw.py`: committed size-bound gate
  (port <= Apple x1.01 or +512 B per cell) + window-sum
  invariant gate (whole <= own 64 KiB windows +1%).
- `tests/unit/test_wa103_desert.c`: 17 pins (qualifier
  distinct/b64/post-gap geometry, midfire + raw3like rescue
  paths, roundtrips); pins fail on the 1.0.2 library.
- `tests/unit/test_fix3_cut.c`: 25 pins for the
  entropy-transition cuts (edge geometry, all four levels,
  roundtrips); size pins fail on the pre-fix3 library.

### Fixed

- E01/E05 whole-stream blindness after raw deserts
  (WA103-DESERT + FIX2): a pristine-takes qualifier (longest
  true gap >128K, desert-inside, gap-start non-b64,
  tail-or-substantial-post-gap) runs the fixpoint harder on
  L1/L5 only (all-cuts / synthetic window cuts, cap 2->6,
  keep-best-valid by emitted bytes with roundtrip check;
  L9/decoder/small inputs stock-exact). Exact 750 KB shape:
  E01 702043 -> 655000 byte-identical to Apple, E05 701999
  -> 651006 (-0.27%); 2x-scale and html-first shapes fixed
  the same way (63 -> 0 tier fails).
- Window-sum invariant 14 -> 0 (WA103-FIX3): an
  entropy-transition scan (128K+ high-entropy span followed
  by a low span, edge refined to ~150 B) cuts H3 GEN blocks
  (L1/L5/L9 sea T-cuts + tail subdivision) and the e00 u20
  schedule at desert->structured boundaries, qualifier-gated
  to desert-head shapes (raw3/html8m/all gated tiers
  byte-identical). Whole-file blocks no longer straddle the
  transition windows cut. Tradeoff, sanctioned: exact-shape
  e00/e01 byte-identity yields to smaller-than-Apple
  (e01 655000 -> 650440, -0.7%); size bound holds on all
  224 cells.
- Window-sum invariant: whole-file vs own 64 KiB windows
  79 -> 0 violations (strict PASS on all 224 cells).

### Notes

- Speed (exact 750 KB shape, same box, in-process): e05
  encode 61.6 -> ~69 MiB/s (recovered, was 80.0 pre-fix3;
  transition scan + cuts cost a few ms); e01 169.5 ->
  ~108 MiB/s (fixpoint + cut cost, bounded to desert-blind
  inputs — non-desert inputs measure 0.92-1.17x, noise).
  Gated R28 text/mixed matrix untouched (identical path).
- Open: the consumer 10 MB pure-HTML +140 B instance did not
  reproduce in ~1400 encodes (stock <= Apple+2.5 KB on every
  HTML-class input tried); the 8 MB html8m tier shape guards
  the class (32/32 green). 10 MB raw-desert E05 (+1.49% at
  fix1) closed by the fix3 cuts too (now -1344 B vs Apple;
  E01 -3091, E09 +0.15%): no adaptive cap needed.

## [1.0.2] - 2026-11-14

Conformance patch over 1.0.1, driven by a webarchive-shape
consumer run (base64-plist webarchive payloads, black-box vs Apple
libcompression, macOS 27): E01/E05 size-bound gaps fixed, dense
desert parse for L1/L5. Existing gates unchanged: full corpus
(12784/0) and holdout (3008/0) still green, same 5 pre-existing
fresh-slice diffs, same 46 XL micro-gaps. New `webarchive`
battery tier (8 seeds x 6 shapes x 4 levels, 192 cells) gates the
fixes: 0 size-bound fails (143 byte diffs allowed under the
consumer size rule; e00 48/48 IDENT).

### Added

- `tests/battery` tier `webarchive`: binary-plist webarchives
  (HTML prose + inline rnd->b64 blob + css/png subresources),
  200k/300k/500k/750k/1m/1.5m x e00/e01/e05/e09
  (corpus-only, smoke/full/large untouched).
- `tests/unit/test_wa_b64_e01.c`: tail-subdivision pins (edge
  tails 62896/62897/60000 roundtrip, 70KB b64 tail pre 70094
  STORED -> post 52707 COMP).
- `tests/unit/test_wa_residual.c`: 3 cases pinning the
  blob-end/desert fails pre-fix, passing post-fix.
- `tests/unit/test_wa_regress.c`: 3 LCG alphabet seas pinning
  the dense-arm regression pre-narrow, passing post-narrow.
- `tests/unit/test_wa_e05.c`: 2 cases pinning the E05 desert
  fails pre-fix (257624/222113), passing post-fix
  (253092/217794).

### Fixed

- E01 b64 tail STORED collapse: L1 take-end tails over the
  probe budget now subdivide (take-end cut + budget-chunk
  loop, twin of the L5/L9 tail subdivision) instead of
  emitting the whole tail STORED (66KB b64 plist tail:
  +15KB -> within bound; 267KB repro E01 160557 -> 144404
  vs Apple 145568).
- Blob-transition table dilution (WA-B64END): tokenless
  seas/tails now cut at ends of >=4096 b64-alphabet runs
  before budget-chunking (L1+L5; L9 stock-exact) instead of
  straddling the b64-blob->subs transition with one mixed
  HUF table (+4-13K).
- L1 take-blindness past 64K+ deserts (WA-DESERT2): parse
  dense (step 1) until takes resume; uniform deserts have no
  len>=6 matches so gated tiers stay byte-identical.
- Dense-arm regression on alphabet seas narrowed by
  blob-qualification: dense fires only past b64-qualified
  deserts (>=75% b64 over trailing 64K, once per run), so
  skewed ~165-symbol inputs keep skip-walk bytes.
- E05 twin of the L1 desert gap (WA-DESERT3): parse_L5 gets
  the same blob-qualified dense arm (s06-wa1.5m
  608388 -> 593171 vs Apple 598564).

## [1.0.1] - 2026-11-14

Conformance patch over 1.0.0, driven by an independent consumer
conformance run (black-box vs Apple libcompression, macOS 27):
large-input encoder collapse fixed, byte diffs fixed, parse bounded.
Byte-identical to 1.0.0 on the full corpus (seeds 0-16), holdout
(17-20) and all previously-green cells (0 new diffs); the 5
pre-existing fresh-slice diffs are unchanged. New `large` battery
tier (256 KiB-2 MiB x 13 shapes, 320 cells) gates the fixes.

### Added

- `tests/battery` tier `large`: 256 KiB, 512 KiB, 768 KiB, 1 MiB,
  2 MiB x run/period/alphabet/random/textlike/sparse plus
  krun/longrun/html/json/mixedseg/repnoise/prose (corpus-only,
  smoke/full untouched).
- `tests/unit/test_parse_bound.c`: J1CAP corrupt-chain pins
  (self-loop/cycle terminate with cap==exhaustion semantics, K5
  pins) plus adversarial completes-fast encodes (periods,
  tiled+noise, 2-letter alphabet, sparse, k-runs to 2 MiB).

### Fixed

- Large-input STORED collapse: clean k-runs no shape owner claims
  now fall through to u37 GEN (XL-RECLAIM) instead of STORED at any
  size (1 MiB k-runs: STORED -> ~2.5K oracle-identical).
- L5/L9 giant seas with long takes now split mid-sea (XL-SEACUT for
  provably-unframable joins; XL-SEANEW for long-NEW seas over the
  full budget) instead of STORED (repnoise-2M e05/e09 fixed).
- H6 (L1 multi-block litonly) range raised 1M->2M and its fresh6
  gate scoped to MX-visible hits (H6-SHADOW, D3-stop mirror);
  shadowed far matches no longer decline (alphabet-2M e01 fixed).
- G1 keep/emit mismatch: TIER-2 re-checked on actual G1 bytes
  (XL-G1T2); G1's per-stream rollback ignores lane round-up + idx.
- Dead X-E01RAZOR pad rule removed (0 correct firings on
  full+smoke+XL; live k-run contras); AA-SPARSE pad scoped to
  tok-last lanes (XL-AASP).
- L1 finder walk bounded: XL-J1CAP caps both J1 walkers at 4096
  links/query (10x observed max); a corrupted chain can no longer
  spin the walk (the 14-minute stall class).

## [1.0.0] - 2026-11-14

First shippable release: production cut of the byte-exact clean-room
LZMESH port for Apple (iOS/macOS below 27), Android (NDK) and Web
(wasm). Gated byte-identical to the Apple oracle on the full corpus
(seeds 0-16), holdout (17-20) and all unit suites; the fresh slice
(21-24) carries the 5 pre-existing diffs, 0 new (see README.md).

### Added

- `LZMESH_API_PREFIX`: optional compile-time prefix for the five
  public symbols, so the library links beside another LZMESH
  implementation during migration. Default names unchanged.
- `tests/unit/test_concurrency.c`: 8 threads x levels E00/E01/E05/E09
  over shared and private inputs, byte-identical to the
  single-threaded reference (also clean under ThreadSanitizer).
- Version macros set to 1.0.0 (resolves the RELEASING.md section 1
  OPEN item per owner request 2026-11-14).

### Changed

- All `LZMESH_*` research knobs and stderr traces now compile out of
  the default build; `-DLZMESH_ENABLE_RESEARCH` restores them.
  Release output is byte-identical to the research build with a
  clean environment.
- Only the 5 public API symbols are exported; ~200 internal symbols
  are file-static (`nm -g` verified).
- Encode/decode are reentrant and thread-safe: no mutable
  process-global state in the release build (verified: zero bss/data
  symbols, no cached statics, no non-reentrant libc calls).
- Three 175KB stack buffers moved to the heap; worst static stack
  nesting is ~400KB (documented in `lzmesh.h`: 512KB minimum,
  1MB+ recommended thread stacks).

### Fixed

- 32-bit decoder fail-open (found via wasm32): the lit-bound check
  `(size_t)lit_used + (size_t)run` wrapped on 32-bit `size_t` and
  accepted forged giant lit runs; all 11 replay copies now compare
  in 64-bit. 64-bit behavior unchanged.

### Decoder-complete candidate 2026-09-19 (NOT a versioned release)

No version number is claimed: the versioning scheme, tag, host, and
license are coordinator-OPEN (`docs/RELEASING.md` §1, D10/O1 — "do not
invent values"). This entry freezes the proven decoder state plus the
candidate snapshot in `release/` for review.

Proven at HEAD (evidence: `release/evidence/`, `release/MANIFEST.md`):

- Decoder COMPLETE: agrees with Apple on all 116,612 neighborhood
  mutants (gaps=0, over_accepts=0), suspect-seed gate divs=0/4608,
  valid corpus 384/384 identical; fixes: input-cap rule (#1) and
  lit-run bound `lit_used+run <= tokc+round32up(litc)-1` (#2).
- Battery: `make smoke` PASS 1232 cells buckets EMPTY (200.5s);
  4-selector smoke e00,e01,e05,e09 PASS 4928 cells buckets EMPTY
  (841.1s); `make unit` RC=0 35/35, 950 PASS + 6 XPASS + 13 XFAIL;
  `make selftest` OK. Build: `make all` RC=0, zero warnings.
- Cross-Apple-build proof (4 distinct libcompression builds —
  host macOS 27.0, iOS-sim 26.5/27.0, tvOS-sim 27.0): 5-way × 116,612
  unanimous, all 8 agree/diverge pairs 0, Apple-Apple variance zero.
- Platform builds, all rc=0 zero warnings libc-only: iOS
  device/sim-arm64/sim-x86_64, tvOS 3 slices, watchOS arm64/sim-arm64/
  arm64_32, macOS-x86_64; sim slices run (units 34/35, gap is
  TEST-ONLY `system()` unavailable on iOS/tvOS SDKs). Linux unbuilt
  (Docker daemon unavailable; expected-trivial pure C11+libc).
- Encoder OPEN (encbatt lane owns it; ~3,957 ENC_DIFF): full-tier
  verdict FAILs on encoder buckets only. Zero decoder buckets anywhere.
- Provisional `LZMESH_VERSION_*` (0.0.0-dev) marker added to
  `include/lzmesh.h` for downstream feature-gating; replaced by the
  real version at release-prep time. Not a version claim.

### Skeleton stage (prior)

First public release of the standalone clean-room LZMESH port (skeleton
stage; codec sources land via implementer lanes). Facts below are drawn
from `README.md`, `DECISIONS.md`, `docs/`, `Makefile`, and
`include/lzmesh.h` only.

### Added

- Public buffer-only C API in `include/lzmesh.h` (declarations only;
  lanes provide definitions): `lzmesh_encode` with level 0/1/5/9 (parse
  effort only, no grammar change), `lzmesh_decode` with no selector (one
  decoder handles all levels), `lzmesh_encode_scratch_size`,
  `lzmesh_decode_scratch_size`, and the `lzmesh_decoded_size` framing
  walker for sizing decode destinations. Deterministic encode; no
  checksum anywhere in the format; undersized decode destinations
  truncate with no error signal (DECISIONS.md D4–D6).
- Single-`Makefile` build: stock `cc`, C11, no dependencies, macOS +
  Linux. Targets `all` (`liblzmesh.a` + `port_cli`), `port_cli`,
  `selftest`, `smoke`, `full`, `unit`, `clean` (DECISIONS.md D1–D2).
- Battery CLI contract: `port_cli enc|dec <selector-hex>` stdio byte
  pipe, exit 0/10 discipline, `DECODE_SIZE` sizing, determinism, no
  chatter (`tests/battery/README.md`; DECISIONS.md D9, D14).
- Vendored, pinned divergence-battery framework under `tests/battery/`
  with `VENDORED.md` pin (file shas, date, resync rule); resync is
  wholesale copy plus re-pin (DECISIONS.md D7).
- `tests/unit/` shell for fast unit tests plus `make unit` wiring
  (DECISIONS.md D12).
- Documentation shells: `docs/BUILD.md`, `docs/TESTING.md` (tiers,
  oracle setup, zero-tolerance verdict, planned fuzzers), `docs/API.md`,
  `docs/PERF.md` (method plus empty results tables).
- Clean-room shells: `docs/CLEANROOM-LOG.md`, `docs/DERIVATION.md`,
  `spec-queries/` one-way channel; `.gitignore` covers `research/` +
  `tmp/` from the first commit plus build artifacts (DECISIONS.md D3,
  D8).
- No Apple binary linkage: no Makefile target builds `oracle_probe`
  here; the oracle builds only in the battery lane and the port must
  build with Apple libraries absent (DECISIONS.md D13).

### OPEN (undecided at release-prep time)

- License choice (DECISIONS.md D10/O1) — no `LICENSE`/`NOTICE` text and
  no file headers until the coordinator names the license.
- Version number and versioning scheme for this release.
- API shape confirmation: simplified (level on encode only) versus
  Apple-exact 6-arg mirror (O3).
- Level representation: bare int versus header enum (O4).
- Bench scope: black-box via `port_cli` versus in-process timing (O5);
  all `docs/PERF.md` tables empty until settled.
- Lane fill model: fork-per-lane versus fill-in-place (O6).
- Verdict-threshold confirmation for `smoke`/`full` wiring;
  zero-tolerance default assumed (O7).
- Final spec path plus freeze hash lanes may read (O2).
- Repository host, name, and publication location: no directive found.
