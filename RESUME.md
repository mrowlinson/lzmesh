# LZMESH Cleanroom — Session Resume

## Byte-exact line LANDED 193->240 (2026-12-09)

The byte-identity program (gaps note 2026-12-07: Tier-A 193/240
identical, 47 diffs in groups G1/G2/G3/G4) is DONE on Tier-A:
240/240 byte-identical to Apple, 240/240 roundtrip ours + 240/240
roundtrip Apple + 240/240 size-bound on every landing run, units
58/58, in 17 commits `10a482ef9..557676f58`. Every encoder hunk is
confined to `port/src/lzmesh_enc.c` (test files touched only by the
two pin lanes), `-Wall -Wextra` clean on every build, no build
outputs anywhere (docs only from here). What landed per lane, with
gate numbers:

- F1 (`bi-g2`): M-000005 E05/E09 4146 B (+7) -> 4139 B identical
  (sha `5c7f93c5...`). Identical 193->195. Guards fire E05 x1 /
  E09 x2, zero elsewhere. Diff +49/-4.
- F2/F3 (`bi-wraw`): W-rawhtml E01 88189 B (+25) -> 88164 B
  identical; E05 83585 B (+3) -> 83581 B (-1, strictly smaller,
  roundtrip + size-bound green). Identical ->196. Diff +17/-3.
- F4 (`bi-m4eq`, Outcome C): M-000004 E09 180696 B equal-size
  bytes-differ -> identical (sha `5a36bedd...`). Mismatch rows
  47->46. Identical ->197. Diff +12/-1.
- `exact47` (S1/S2/S3/S5): 197->235 (+38 = G1 34 + M1E00 +
  jpegmix E05/E09 + W-rawhtml E05). G1: new P11_U18G1 arm emits
  Apple's 2-token parse on 34 periodic cells (ours was 1 B
  smaller), generalized to periods 36..64 with dist REPEAT.
  M-000001 E00 (-9020) via zero-run edge cut union. W-jpegmix
  E05/E09 (-7/-6) via LONG take-end fill at content edges.
  W-rawhtml E05 (-1 -> 83582 identical) by reverting the F3
  take-next flip (exact ties take now) plus J4 single-skip
  backextension. Units 58/58. Diff +276/-12. Fuzz S5 (1600
  probes): 34 foxvar cells fixed + s24-n49 side-effect fix, 50
  frontier cells filed. Battery S4: local smoke 1232 E05 cells
  0 fails; remote full/large/webarchive tiers submitted, still
  PENDING (see open items).
- `exact5` (B1/B2): M-000001 E01 (-79), E05/E09 (-91) ->
  identical via the cut-phase walk model (3 guards: fx cut drop
  at zero-run edges, G1 take-end span, XL tail spend-fit).
  235->238. Units 58/58. Diff +44/-4. WA still differs
  (-136/-186, unchanged). B4 rule proven on scratch (10/12
  identical) but NOT landed (enablement gate unmet).
- `exactWA` (B3/B4): W-webarchive E05 59897 -> 60033 identical,
  E09 59797 -> 59983 identical, via fill-empty-only hash slots
  (first-claimed sources survive for J4 backextension) plus the
  narrowed remain cut; the u19 edge bail lands B4 (10/12 filed
  cells identical, 2 smaller-kept, Tier-A-neutral by
  stock-want-gated audit). 238->240. Diff 139 changed lines
  (+106/-33). Units 56/58: 3 exact-pins need re-pin (values
  below), no Apple-identity conflict.
- `exactWA-pin`: 3 pins re-pinned (mixseg E05 230323->230307,
  watail E05 127848->127847, mixseg E05 115425->115424); after:
  240/240 + units 58/58.
- `exacthunt2` (hunt round 2 on the 240 tree): retest of 86
  prior fuzz inputs (57 already identical, 12 changed-still-diff
  via the new lit-Huffman presentation, 17 still-diff); fresh
  hunt of 1132 inputs filed 372 diff cells in 6 mechanisms.
  Landed Hunk A orphan-periodic reclaim (245 cells -> identical
  + 16 stale unit pins flip to Apple-identical) and Hunk B
  G1-template completion for periods 35..37 (34 cells ->
  identical, incl. len-REPEAT). 279 fixed total. 4 mechanisms
  stay frontier (lit-Huffman 57 cells, sparse/run pacing 53,
  sub-viability zone ~36, ld-4-1 +1). Tier-A base-vs-WT audit:
  all 240 bytes unchanged. Units 56/58 (2 stale RAW pins ->
  next lane). Diff +123/-16.
- `exacthunt2-pin`: 16 stale RAW pins re-pinned to the
  Apple-identical values (AABA n40/n42 29 B, AAAB n40 26 B,
  AABABA n40 E01 30 / E05-E09 28, AABCDEFGA n40 38 B; AABA43
  28-vs-29 stays open, pre-existing); after: 240/240 + 58/58.
- `exactfront` M6 (sub-viability short-take arm, levels 5/9):
  76/76 probe cells identical (periods 35..47 ex 43), 19 silent
  by design (p43 + STORED-transition cells), Tier-A 240/240
  before and after with 0 guard fires. Units 58/58. Diff
  +176/-0.
- `warawfix`: exactWA's H2a backfill served stale sources on
  large inputs (+1.7% on 750K/1.5M waraw E09). Re-guarded by
  input size (`o2 == EMPTY || (size > 524288 && o2 <= p32)`):
  waraw size gate 672/672 PASS + invariant 672/672, Tier-A
  240/240 intact (the WA win cell preserved). Units 58/58.
  Diff +7/-1.
- `frontier2b` (lit-Huffman legs on the u18/u18G1 arms, margin
  band 1..10): 48 filed flip cells identical, r2 corpus
  279/372 -> 327/372 with zero larger-than-base and zero new
  mismatches. Tier-A 240/240. Units 58/58. Diff +162/-0.
  Finding for all lanes: encoder output is build-layout
  sensitive somewhere (same source -O0 vs -O2 flips one
  sparse cell), so wins are proven on the landed binary
  as-built plus an -O0 cross-check.
- `frontier3` (R2 shape-reroute + R3 p43 short-Huffman leg):
  7 larger-or-equal sparse cells identical (r2 327->334, zero
  other moves) and 6/6 p43-73/74/75 E05/E09 identical (xgrid
  164/180; the 16 residual are all ours-smaller STORED-vs-COMP,
  kept per owner rule). Tier-A 240/240. Units 58/58. Diff
  +97/-8. R1 stayed BLOCKED here (no discriminator among 15
  same-signature cells).
- `frontierR1` (R1 three-match bridge arm, gate p==51 +
  size-win): 2/2 target fuzz cells identical, 121-cell replay
  105/121 -> 107/121 with zero other moves, fuzzvec 15/15,
  Tier-A 240/240 at both -O2 and -O0, units 58/58. Diff
  +169/-1.

Fuzz/hunt totals as reported per lane (distinct corpora):
hunt-2 filed 372 / fixed 279; M6 76 fixed; Huffman legs 48;
R2 7 + R3 6; R1 2. Residual r2 rows at last full-r2 scoring: 38
(all ours-smaller keep or blocked-mechanism cells).

Open frontiers (no promises, queued only): (1) full battery
classification is PENDING at write time — the remote
full/large/webarchive tiers had not reported back, so XL-46 +
WA-143 unchanged-ness is unverified on the final tree; (2) Sol
second-opinion batches queued for parent dispatch (hunt2
Q1a/Q1b/Q1c lit-Huffman model, finder pacing, sub-viability
zone; frontier2b B1 Q1 arm selection / Q2 pacing controls / Q3
p43 probes; frontier3 Q1 bridge-arm shape / Q2 rep-vs-cold
arbitration); (3) owner extended-scope question, open.

---

## Post-Tier-A follow-up (2026-12-09)

Three commits after the handoff entry above
(`595f73d4b..8ebf4fd75`, all 2026-12-08): `0842c2a2a`
frontier4 STORED-floor guard, `2298008ea` regfix s05
visit-provenance guard with thread-local hardening,
`8ebf4fd75` merge. Encoder changes stay confined to
`port/src/lzmesh_enc.c`; `-Wall -Wextra` clean on every
build; no version bump, no export, no new promises.

- `frontier4` P1 (DONE): 32/32 Apple-STORED cells
  identical (24 filed p43/STORED-transition + 8 new e01
  from the floor survey). Guard: bridge-claimed takes at
  levels 1/5/9 with period 35..47 and size below the
  per-pp floor table fall back to RAW/STORED (landed M6
  table at 5/9, new traced table at e01). Tier-A 240/240
  zero rows at -O2 and -O0 with 0 guard fires on Tier-A;
  532-cell no-move sweep clean; s22 output byte-unchanged
  by the guard. Units 58/58. Diff +39/-1. P2 (s22 e01
  lane-filler bit): no traced guard exists in the probed
  family — CLOSED wont-fix, second-opinion question left
  queued in the lane.
- `regfix` s05 (DONE) + `regfix-tls` (DONE): the H2a
  fill-empty-only gate served a stale fill on seed-5
  webarchive 300K E05 (140244 B, +2 @96736). Fix:
  visit-provenance bitmap — fills never overwrite
  visit-established slots — restoring 140242 B identical
  (sha `1072381d...`); WA E05 60033 B and WA E09 59983 B
  stay identical. Tier-A 240/240 before and after; units
  58/58. Diff +48/-15, plus the one-line thread-local
  hardening (`static _Thread_local`, C11) proven by
  8-thread x5 same-input stress 40/40 and mixed-input
  stress 40/40.
- Battery classification (remote tiers, base vs tip):
  full 82->80 ENC_DIFF of 57904 cells; large 383->374 of
  3080; webarchive 1381->1381 of 1848 (seeds 0/76/77 —
  seed 5 sits outside the battery seeds, so the s05 cure
  does not move this tier). Buckets are ENC_DIFF only on
  both sides: 0 new violation classes.
- Waraw gates: the pre-fix baseline (`waraw-final`) still
  shows the 5 bad cells (size 671 PASS + 1 FAIL, invariant
  668 OK + 4 VIOL). Post-cure runs `waraw-final2/3/4`
  are each 672/672 PASS + 672/672 OK (four distinct
  `port_cli` builds by sha; per-run tree attribution is
  not recorded in the sources read here).
- Reference only, different branch: the beat line is
  parked at 45/-10518 (parent record, not this tree).
  Sanitizer units gate 58/58 likewise per the parent
  record; no row for it appears in the lane REPORTs read
  for this update.
- Remaining frontier (honest): ld-4-1 still +1 (e09);
  s21/s24 parse forks open; XL-46 + WA-143 + fresh-tier
  residuals sit under the owner extended-scope question;
  s22 and the M4-U37-path sparse cells are closed
  (wont-fix / keep-smaller per the owner rule).

Fuzz-cell totals to date (distinct corpora): 279 (hunt-2)
+ 76 (M6) + 48 (Huffman legs) + 13 (R2/R3) + 2 (R1) + 32
(P1) = 450, plus 16 re-pinned unit pins. Residual r2 rows
at the last full-r2 scoring: 38.

---

## Robustness patch 1.0.5 LANDED (2026-11-15)

Owner request 2026-11-15 ("quick pass on lzmesh-cleanroom and
fix or enhance anything it finds ... then integrate the newer
version into all the apps") is DONE on the codec side in 1 fix
commit + docs, on a detached worktree (removed after the
fast-forward into the main checkout's detached HEAD; no
branch points at the tip yet):

- `b72313bad` R105-FIX (GATED HEAD; version 1.0.5 inside):
  decoder Q1 lane-head gate removed (refused 204 valid streams
  in a 9.4M-cell sweep), G4 exact-end terminator dropped (was
  undecodable), H6 first-block terminator run off-by-one fixed
  (was undecodable), R12 fold-without-escape declined (encode
  returned 0), RAW last resort in `lzmesh_encode`, i5_span
  8-byte load bound (1-byte over-read). New
  `tests/unit/test_r105_fable.c` (34 pins, 26 fail on 1.0.4)
  + guard-page encode pin in `test_p5_wordload.c`.
- Gate at `b72313bad`: full 12784/0 PASS, holdout
  3008/0 PASS, fresh 5 pre-existing 0 NEW, XL same 46, WA
  same 143, WA-RAW 672 0 size fails + invariant 672/672 —
  every findings/rows file byte-identical to the 1.0.4
  anchors (`/Volumes/NVME/lzmesh-cleanroom-ws/wa104/sweep/`
  `tip-631635446/`). Units 58/58, 1217 PASS, 0 warnings.
  Symbols 5. arm64 enc.o 239184 / dec.o 46440; wasm32
  218153 / 64488; android dec 47120. wasm32 56/56 suites
  (wasmtime 50.0.1), parity 96/96 enc + 96/96 dec.
- Export: `port/release/export.sh f6ace338b` → 1997
  files, tree `28641feb...5e803c6`, re-export byte-identical,
  units green inside.
- Evidence (lane scratch, NVME):
  `/Volumes/NVME/articlekit-ws/lanes/lzmesh-fable-1115/`
  `gates/run1/` (battery + waraw rows), `gates/unit*.log`,
  `wasm/` (build/run scripts + parity cell logs; suite
  binaries pruned), `fuzz/` (hermetic harness sources
  dfuzz/efuzz/zhunt*.c, captured failing plains).
- How the defects were found (repeatable): mutate/roundtrip
  seeded run-shaped, sparse, periodic, skewed-iid and
  text-like inputs in-process; confirm each failure with the
  oracle CLI (encode identity, cross-decode). The batteries'
  shape wheels miss these arms (u21 fold, u35m/u35m6, 51B
  lane geometry).
- Open frontiers (unchanged): 5 fresh diffs, 46 XL
  micro-gaps, 143 WA byte diffs, X001 +1.0099%, e09 canary,
  k5t27 keeps, K5-hidden, NDK-on-device, BE, scratch HOLD.
  New: small run-shaped inputs show more valid byte diffs
  vs Apple (hand family 847/1200 IDENT); wire the scratch
  fuzzers as release-checklist gate 6; `make clean` removes
  tracked `port/results/` in the dev repo.
- Integration into ArticleKit / Cleaner / Android / Web is
  owned by those sessions (export dir in RELEASE-NOTES.md).

---

## Interleaved/TRW conformance 1.0.4 LANDED (2026-11-14)

Owner request 2026-11-14 (second-consumer run vs Apple
on macOS 27: interleaved-bplist mid-desert E01/E05 gaps +
X001 10 MB HTML/text E05 +1.0099%, ~140 B over bound;
1.0.3's FIX2 gap>128K / FIX3 128K-run gates blind on
50-128K mids) is DONE in 1 fix commit + battery (+ version
+ docs) on lanes/104docs:

- `185cc0c93` battery tier extension (9 interleaved + 4 TRW
  + 10 MB guard shapes, 448 cells; tier now 21 shapes / 672)
  + committed size/invariant gates (unchanged semantics),
  `17897e429` WA104-FIX (FIX4/4K/4b edge cuts + keep-best,
  FIX6 L9-only REP->NEW rewrite, FIX5 XQUAL keep-best
  hb18-vs-hb21: 55 -> 0 tier fails, invariant 672/672),
  `a1e340206` version 1.0.4, this docs commit (release
  notes; docs/export HEAD). Merges `5708dd810` (battery) +
  `631635446` (fix; GATED HEAD, gates ran here first-hand).
- Gate at `631635446` (= docs HEAD, version bump + docs
  are behavior-neutral, units green post-bump): full
  12784/0 PASS, holdout 3008/0 PASS, fresh 5 pre-existing
  0 NEW (byte-identical to 1.0.3), XL same 46 micro-gaps
  (byte-identical), WA same 143 byte diffs 0 size fails
  (byte-identical), WA-RAW 672 cells 0 size fails (worst
  e09 +0.85%, same old-shape cell as 1.0.3's worst),
  invariant 672/672 strict PASS (0 viol), 57/57 unit
  binaries exit 0 (55 + fix4 11/11 + xqual 7/7 pins).
  Per-level worsts: e00 +0 (0 bigger), e01 +1360 (+0.20%),
  e05 +1606 (+0.24%), e09 +5660 (+0.85%).
- Export: `port/release/export.sh 8d1b18fbf` → 1996 files,
  tree `c3f6cbe4...9412620`, re-export byte-identical,
  units 57/57 green inside, 0 warnings.
- wasm32: 55/55 runnable suites pass (wasmtime 50.0.1; node
  22.23.3: 53/55 — 2 host-runner V8 crashes, RCA'd to
  uvwasi FdWrite/GC, identical bytes green), 96/96 enc +
  96/96 dec vs native (24 inputs incl. 9 1.0.4-geometry
  vectors; green under both runners). NDK absent (decoder
  codegen 48344 B re-measured, same as 1.0.3). Concurrency
  1184/0. ASAN+UBSAN 0 stderr. Speed (fix CLI medians,
  loaded box, high variance — no strong claims): exact-750K
  e01 51.2 -> 53.5; e05 interleaved 20.5 -> 20.1 ms (-2.3%,
  IQR overlap); own-10M tiled e01 151.7 -> 142.4 (fix4
  scan), e05 160.3 -> 136.2 (XQUAL+hb21); c250-TRW e05 78.8
  -> 82.2 FASTER.
- Fuzz evidence (lanes' scratch, NVME): fix lane ~700
  probes (cap 8000) + ~120K port-only identity encodes;
  batt lane 3426/4000 invocations with full ledger;
  waraw-old identity holds except 1 sanctioned
  smaller-than-Apple diff (s05-wrraw1 e01 337268 -> 334800
  vs Apple 336474, SELF+ORC OK) + 1 s04-wrraw4 e09
  invariant winsum +8 B FIX6 side-effect (OK).
- Open frontiers: 5 fresh diffs, 46 XL micro-gaps, 143 WA
  byte diffs (allowed), X001 +1.0099% unchanged (hermetic
  TRW tier guards the class, 128/128 green), e09 canary
  (+515/+987, untouched by design), tiny STORED gap
  (needs repro), k5t27-class keeps, K5-hidden (theoretical),
  NDK-on-device run, BE execution. Scratch HOLD (E05 peak
  9.3-58 MB vs 1.39 MB declared — no code change).
  Scratch dir: `/Volumes/NVME/lzmesh-cleanroom-ws/`
  `wa104/` (batt, fix, hunt, sweep, merge gates, docs).
- Next session: pick up at the docs commit on lanes/104docs
  (this tree's HEAD; root docs land on top).

---

## Raw-webarchive conformance 1.0.3 LANDED (2026-11-14)

Owner request 2026-11-14 (raw-webarchive consumer run vs Apple
on macOS 27: whole-stream E01 +6.39% / E05 +3.20% on a real
750889-byte bplist00-with-raw-NSData plain while 64 KiB windows
match; 1.0.2's E05 change never fired — no base64 anywhere) is
DONE in 3 fix commits + battery (+ version + docs) on detached
HEAD:

- `74adeb206` battery tier webarchive-raw (exact 750K bplist +
  0.5x/2x/html-first/blob-sweep/no-json + 8 MB html8m, 224
  cells; corpus-only) + committed `gate_waraw.py` (size rule
  + window-sum invariant), `b2f8722a9` WA103-DESERT
  (qualified fixpoint rescue), `ef8d2e7e3` WA103-FIX2
  (pristine qualifier + keep-best-valid: 63 -> 0 tier
  fails), `54c8e9f47` WA103-FIX3 (entropy-transition cuts:
  invariant 14 -> 0), `f5fc63b31` version 1.0.3,
  `a2c378523` fix3 close docs (docs/export HEAD). Merges
  `a4e32a105` (battery) + `6b710c5bb` (fix1/2) +
  `ffba1ac93` (fix3; GATED HEAD, gates ran here first-hand).
- Gate at `ffba1ac93` (= `a2c378523`, version bump + docs
  are behavior-neutral, units green post-bump): full
  12784/0 PASS, holdout 3008/0 PASS, fresh 5 pre-existing
  0 NEW (byte-identical to 1.0.2), XL same 46 micro-gaps
  (byte-identical), WA same 143 byte diffs 0 size fails
  (byte-identical), WA-RAW 224 cells 0 size fails (worst
  e09 +0.85%), invariant 224/224 strict PASS (0 viol),
  55/55 unit binaries exit 0 (53 + desert + fix3cut).
  Exact shape: e00/e01/e05 smaller than Apple (-0.46% to
  -0.70%), e09 +0.30% (e01-IDENT yielded for the invariant
  bar, sanctioned).
- Export: `port/release/export.sh a2c378523` → 1994 files,
  tree `3fc11f2e...c63f633`, LICENSE 0BSD, units green
  inside, re-export byte-identical.
- wasm32: 53/53 runnable suites pass (node, per-process —
  one-process runner SIGSEGVs past ~38 sequential instances,
  host-side, documented), 192/192 enc + 192/192 dec vs
  native (48 inputs incl. 8 waraw). NDK absent (decoder
  codegen 48344 B, same as 1.0.2). Concurrency 1184/0.
  Speed (exact shape, same box, in-process): e05 61.6 ->
  ~69 MiB/s recovered; e01 169.5 -> ~108 (fixpoint + cut
  cost, bounded to desert-blind inputs; non-desert
  0.92-1.17x).
- Fuzz evidence (lanes' scratch, NVME): fix lane ~1400
  3-way encodes hunting the second-consumer 10 MB pure-HTML
  +140 B instance — UNREPRODUCED (stock <= Apple+2.5 KB on
  every HTML-class input; html8m tier shape guards the
  class, 32/32 green); fix2 ~2400 + fix3 ~5600 fuzz encodes
  for qualifier/cut tuning. 10 MB raw-desert E05 (+1.49% at
  fix1) closed by the fix3 cuts too (parent-measured: e01
  -3091, e05 -1344, e09 +0.15%): no adaptive cap needed.
- Open frontiers: 5 fresh diffs, 46 XL micro-gaps, 143 WA
  byte diffs (allowed), 10 MB HTML +140 B instance
  unreproduced (html8m guards the class), tiny STORED gap
  (needs repro), k5t27-class
  keeps, K5-hidden (theoretical), NDK-on-device run, BE
  execution. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/`
  `wa103/` (repro, oracle probe, lane reports, merge gates,
  export verify).
- Next session: pick up at `a2c378523` (docs/export HEAD;
  root docs land on top).

---

## Webarchive conformance 1.0.2 LANDED (2026-11-14)

Owner request 2026-11-14 (webarchive-shape consumer run vs Apple
on macOS 27: E01/E05 size-bound gaps on b64-plist payloads) is
DONE in 5 fix commits (+ version + docs) on detached HEAD:

- `ee4052dd9` battery tier webarchive (200k-1.5m x 6 shapes,
  192 cells; corpus-only), `83c2d0df7` L1-TAIL (take-end tail
  subdivision; 267KB repro E01 160557->144404 vs Apple 145568),
  `7cf69663f` WA-B64END blob-end cuts + WA-DESERT2 L1 dense arm
  (WA 36/36 within bound, was 30/36), `b4be58469` WA-QUALIFY
  (b64-qualified dense; alphabet e01 regression narrowed),
  `b9f21d5cc` L5-DESERT (parse_L5 dense arm; s06-wa1.5m
  608388->593171 vs Apple 598564), `c88720c56` version 1.0.2,
  `59cc62a06` port README gate (docs HEAD), `ff01790c5` docs-v1
  merge (GATED HEAD; gate code `64b7bc0d6`).
- Gate at `64b7bc0d6` (= `ff01790c5`, version bump + port README
  are behavior-neutral, units green post-bump): full 12784/0
  PASS, holdout 3008/0 PASS, fresh 5 pre-existing 0 NEW
  (byte-identical to 1.0.1), XL same 46 micro-gaps (byte-
  identical), WA 192 cells 0 size fails (143 byte diffs
  allowed; e00 48/48 IDENT; e05 port<=Apple everywhere),
  53/53 unit binaries exit 0 (49 + 4 new WA pins).
- Export: `port/release/export.sh ff01790c5` → 1991 files,
  tree `c6fcef90...84c127`, LICENSE 0BSD, units green inside,
  re-export byte-identical.
- wasm32: 51/51 runnable suites pass (node), 160/160 enc +
  160/160 dec vs native. NDK absent (decoder codegen 48344 B,
  re-measured; encoder needs sysroot — same as 1.0.1).
  Concurrency 1184/0. Speed not tuned (not a blocker).
- Fuzz evidence (lanes' scratch, NVME): ~60K+ oracle cells total
  across fix lanes (multiple full-corpus passes, WA tiers,
  rnd/tail sweeps; exact per-lane counts in lane scratch dirs);
  tiny-input STORED-vs-COMP gap NOT reproduced (200+ tiny seeds
  fuzzed) — not fixed, not a blocker.
- Open frontiers: 5 fresh diffs, 46 XL micro-gaps, 143 WA byte
  diffs (allowed), tiny STORED gap (needs repro), k5t27-class
  marginal keeps, K5-hidden in H6-SHADOW (theoretical),
  NDK-on-device run, BE execution. Scratch:
  `/Volumes/NVME/lzmesh-cleanroom-ws/` (`wt-fix-*` lanes,
  `docs-root-scratch/` host objects + symbols).
- Next session: pick up at `ff01790c5` (gated HEAD; root docs
  land on top).

---

## Conformance patch 1.0.1 LANDED (2026-11-14)

Owner request 2026-11-14 (consumer conformance run vs Apple on
macOS 27: large-input encoder collapse + 65/348 byte diffs +
possible parse stall; decode fine) is DONE in 10 commits on
detached HEAD:

- `cbd1011d9` battery tier large (XL 256K-2M x 13 shapes, 320
  cells; corpus-only), `ac24edffd` XL-SEACUT/XL-SEANEW (giant/
  long-NEW sea splits), `8bf833b64` XL-RAZOR (dead pad rule
  removal), `280b6dca3` XL-G1T2 (TIER-2 on actual G1 bytes),
  `6e621f20f` H6-SHADOW (visibility fresh6 + NMAX 2M),
  `66d034365` XL-RECLAIM (k-runs to u37 GEN) + m22 pin flip,
  `f68bf9a01` XL-AASP (pad tok-last scope), `acf95537b` XL-J1CAP
  (4096-link chain cap) + test_parse_bound, `517b3e1b7` version
  1.0.1 (GATED HEAD), `50b4d7303` port README gate (docs HEAD).
- Gate at `acf95537b` (= `517b3e1b7`, version bump is
  behavior-neutral: macros unused, units green post-bump): full
  12784/0 PASS, holdout 3008/0 PASS, fresh 5 pre-existing 0 NEW
  (byte-identical to 1.0.0), XL 274/320 IDENT with 46 small
  ENC_DIFFs (<=329 B, 0 STORED; baseline 83 incl 38 STORED),
  49/49 unit binaries exit 0.
- Export: `port/release/export.sh 50b4d7303` → 1987 files,
  tree `3fed11d1...f3fd4fc8`, LICENSE 0BSD, units green inside,
  re-export byte-identical.
- wasm32: 47/47 runnable suites pass (node), 160/160 enc +
  160/160 dec vs native. NDK absent (decoder codegen 48344 B,
  encoder needs sysroot — same as 1.0.0). Concurrency 1184/0.
- Fuzz evidence (scratch `$TMPDIR/lg1114`, mine): krunfuzz 238
  cases x3 levels (478 fixed transitions, 0 regressions, 0
  residues), H6 planted-fresh6 90/90 IDENT, K5-probe 39/40
  (1 pre-existing 7B marginal), tail-sweep 50 cases 0 collapses,
  J1CAP census 4789 e01 encodes (max 389 links/query).
- Open frontiers: 46 XL micro-gaps (finder long-tail), 5 fresh
  diffs, k5t27-class marginal keeps, K5-hidden in H6-SHADOW
  (theoretical), NDK-on-device run, BE execution. Scratch:
  `$TMPDIR` (`/Volumes/NVME` backed); wasi-sdk 24 unpacked there
  (reusable); wasm101/ + export101/ build records kept there.
- Next session: pick up at `50b4d7303` (docs HEAD).

---

## Production cut 1.0.0 LANDED (2026-11-14)

Owner request 2026-11-14 (finish for ArticleKit: Apple/Android/Web)
is DONE. Implementation agent (cleanroom track) delivered B1-B5 +
cross-compile + perf report in 8 commits on detached HEAD:

- `7e7920c80` B1 research compile-out, `8c1c756d2` B2 thread-safety
  + concurrency test, `1f95a1856` B3 static symbols,
  `59847e86d` B4 API prefix, `f3c43f784` 32-bit decoder fix (wasm
  found), `965bab709` B5 version 1.0.0 (GATED HEAD), `6a2f9230b`
  port README gate (docs HEAD).
- Gate at `965bab709`: full 12784/0 PASS, holdout 3008/0 PASS,
  fresh 5 pre-existing 0 NEW (findings identical to `10e4ee30d`
  baseline), 48/48 unit binaries exit 0.
- Export: `port/release/export.sh 6a2f9230b` → 1986 files,
  tree `85dab160...f58211d2`, LICENSE 0BSD, units green inside.
- wasm32: 46/46 runnable suites pass (node), 160/160 vs native.
  NDK absent (decoder object codegen-checked only). Perf: port
  encode ~1/3-1/2 Apple speed, all 8 cells SEPARATED (see
  `RELEASE-NOTES.md`); -O3/PGO evaluated, none shipped.
- Next session: pick up at `6a2f9230b`. Open frontiers: 5 fresh
  diffs, encode finder redesign (parse-bound 73%), NDK-on-device
  run, BE execution. Scratch: `$TMPDIR` (`/Volumes/NVME` backed);
  wasi-sdk 24 unpacked there (reusable).

---
Owner order 2026-09-18: previous session handed off here. New session starts here.
Repo root: `/Users/mrowlinson/Projects/LZMESH-cleanroom/`
Standing owner orders: EVERY agent at MAX effort; hold 6+ agents running at all times;
don't stop until complete. Do NOT spawn agents until the owner says resume.

## Lane positions (latest LANDED, verified first-hand at cutoff)

| Lane | Landed | Key facts |
|---|---|---|
| Triage | R297 FULL 377L `tmp/triage/REFRESH297-NOTES.md` | 0+114, STAGE-1..114, A293 1st-NEW scope-CONFIRMED, V215 HOLD cited |
| Audit | A382 SOUND `tmp/audit/AUDIT-R382.md` | A381-only, 115L shape, 2 carried minors, 0 new, 0 forks, split 0+39 |
| Verdict | V223 HOLD 11/21 NO-GO ~98% 0 flips `tmp/verdict/VERDICT-R223.md` | 385L, pins-1..223, G21-96/20; R11-29TH + Q100-FULL + R296/R297 folded |
| Publish | P344 NO-GO 0 flips `tmp/publish/PUBLISH-R344.md` | 45L; R297-FULL-377L + Q100-FULL-1766L folded HERE |
| XWall | X294 FULL 422L `tmp/derivation/XWALL-R294.md` | Completed via PARTIAL-adopt after 5 infra deaths; shorter than X293-939L, chain by reference intact |
| Hunter | Q100 FULL 1766L `tmp/u34/U34-Q100-LOG.md` | 2630 probes / 5260 encodes, 1+63+3 clean sweep, HUNT44 CLOSED (gap-38-x5, STALL-71-x6), HUNT45-TOE intake |
| EncBatt | ENC-R11 COMPLETE 195L `tmp/encbatt/ENC-BATT-R11.md` | DIFF 3,957; FIXED-1 (s58 e01) / REGRESSED-0; FIX-L + FIX-M landed UNCOMMITTED in `tmp/portrepo/src/lzmesh_enc.c`; T2 NEGATIVE final |
| Spec | SPEC-VERIFY-R74 `tmp/specfinal/SPEC-VERIFY-R74.md` | 308L; v12 UNCHANGED (1363L, sha `210edec0…cea44b`); V223 folded; cert STAYS R9 |

Global: verdict HOLD 11/21, 0 flips all session; publish NO-GO, 0 flips all
session. Mailbox `MAILBOX.md` ends L5310, R167 latest, zero new rows all session.
Completion (HOLD→GO + publish GO) is NOT close — see note at bottom.

## In-flight at cutoff (die with old session — VERIFY each file before treating as landed)

- triage-r298-retry → `tmp/triage/REFRESH298-NOTES.md` PRESENT 380L, tail looks
  FULL (377+3 shape, first-stage-carry line). Verify Split+Gaps + no further
  growth: if FULL, next is R299; else R298-retry (adopt partial).
- verdict-v224-retry2 → `tmp/verdict/VERDICT-R224.md` PRESENT 354L, tail cut
  mid-sentence → PARTIAL likely (V223 was 385L). Verify: if FULL 0-flips, next
  is V225; else V224-retry (adopt partial).
- publish-p345-retry2 → `tmp/publish/PUBLISH-R345.md` ABSENT. Dispatch P345 fresh.
- spec-r75-retry → `tmp/specfinal/SPEC-VERIFY-R75.md` ABSENT. Dispatch R75 fresh.
- audit-r383 → `tmp/audit/AUDIT-R383.md` ABSENT. Dispatch A383 fresh.
- hunter-q101 → `tmp/u34/U34-Q101-LOG.md` PRESENT 728L. Header claims FULL but
  length says PARTIAL (Q100 was 1766L). Verify tail + probe tally: if truly
  FULL, next is Q102; else Q101-retry (adopt partial, re-grade ONLY completed
  probes).
- encbatt-r12 → `tmp/encbatt/ENC-BATT-R12.md` PRESENT 76L INTERIM header
  (QM-GAP3 + PAD-L5/L9 + T2 multi-parse). Adopt-and-complete as R12-retry,
  NOT R13.
- xwall-r295 → NEVER SPAWNED (X294 landed at cutoff). Dispatch X295 fresh
  (basis: X294 422L FULL + triage R297/R298 + mailbox tail).

## Resume order

1. `ls` + head/tail each in-flight file above. FULL-shape + closed tail =
   landed; absent/partial = re-dispatch that SAME number as RETRY with
   adopt-partial brief (never a duplicate number).
2. Refill every lane to next: R298/R299, V224/V225, P345, R75, A383,
   Q101/Q102, R12, X295.
3. Target 8/8 slots, 6+ minimum at all times. `root_capacity_exhausted` means
   a stale just-finished slot — retry with a NEW command_id on next landing.
   Trust the registry over the owner's UI on live counts (disagreed before).
4. First verification: re-read this file's "latest LANDED" row per lane and
   confirm each file still matches (wc -l + tail) before dispatching.

## Standing conventions (do not renegotiate)

- Sibling-project cleanroom wall: agents get read_file-ONLY allow-lists, NEVER
  base search, NO main LZMESH source, NO evidence, NO .c files (exceptions:
  enc-batt edits `tmp/portrepo/src/lzmesh_enc.c` only; U34 uses `oq.py --batch`
  only). Zero main-LZMESH contact, all lanes, every round.
- Adopt-wholesale + carry-+1 + never-pre-grade + never-fault-a-race
  (PARTIAL/ABSENT reads are restraint, supersede-not-flip, never flips).
- Hunter-grade-ONLY Q folds; intake-verify-only claims NEVER graded.
- Flush FAST; storm kills long turns — keep judge flushs SMALL; xwall/hunter
  flush progressive PARTIALs first, then FULL. If the file tool wedges, flush
  via shell heredoc (Q76 precedent).
- NO commits from lane agents. No exceptions.
- Each lane carries its own mailbox tail watermark; mailbox EOF L5310 R167.
- BACKOFF-ON-INSTANT-DEATH (adopted 2026-09-18): a `runtime_turn_task_lost`
  cluster killed ~10 children in an hour across xwall/verdict/publish/triage/
  spec (X294 needed 6 attempts). A lane that dies instantly parks ~2 min
  before respawn; hold 6+ with healthy lanes meanwhile. Retry briefs always
  check the target file for a PARTIAL first and adopt-and-complete it.
- Owner correction 2026-09-18: NO prior session ever claimed "almost done"
  (verified by grepping all Muse session logs 09/16–09/18). The `~98%` stamped
  on every verdict is standing text, not a progress metric. Do not report
  round counters (R/V/P/A/Q numbers) as progress toward GO.

## Completion note (for the owner's question "how close?")

Terminal condition is verdict HOLD→GO + publish GO (needs B1+B5 CLOSED, P0
GREEN, H2/H3 resolved). Across 60+ rounds 09/18: HOLD 11/21 every round, 0
flips; NO-GO every round, 0 flips; blockers static; mailbox zero-new;
enc-r11 took 29 SAME re-reads to complete. Only novelty is hunter law-moves
(HUNT44 closed, gap-law 37→38), which verdict folds as record-only. The loop
is steady-state with no convergence trend — round numbers are iterations, not
progress. Do not tell the owner completion is near unless a gate actually moves.
