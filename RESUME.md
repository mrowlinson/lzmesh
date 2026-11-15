# LZMESH Cleanroom — Session Resume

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
