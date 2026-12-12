# RAMSTITCHARM (ramHWM R5) — stitch duplicate-arm drop

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramStitchArm/wt/r`, branch
  `lanes/ramStitchArm` off `5a8dc4169`. Scratch (harness, builds, shapes):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramStitchArm/tmp-api-tmp/work/`
  (TMPDIR subtree; sandbox-writable) — inside the lane scratch root, nothing
  in repo tmp/home//tmp.
- Scope: `port/src/lzmesh_enc.c` only. No decoder/API changes. All changes
  below are byte-identical to tip on every gated corpus (proofs in Gates).

## 1. Stitch-phase lifetime map (HWM harness, tip)

Harness (scratch `work/hwm/`): exe-level malloc interposition (escaped
allocs, requested bytes) + ws-carve hooks patched into a scratch enc copy
(requested block caps) + phase marks at stitch fn milestones
(parse/walk/validate/split+measure/emit). Caller-scratch `encode_ex`,
baseline-subtracted. Peak attribution words-16M forced-stitch e05
(`LZMESH_MT_STITCH=1 LZMESH_MT_CHUNK=524288`), `nm=1,560,162` toks:

| buffer | size | live window (tip) |
|---|---|---|
| chunk toks (32 chunks, tokcap presize `cl/7+16K` entries) | ~46MB caps | parse → stitch fn end (all chunks) |
| merged toks (cap grown x2) | ~34MB cap / 25MB used | walk → fn end |
| arm cands[2] (parallel path) | 2x25MB | split+measure+emit |
| cand (stock serial path, loser freed) | 25MB (best kept) | per arm |
| h3_split cost+esc | 12.5MB per split | split body (x2 concurrent in parallel path) |
| h3_split memo_stage (pristine copy) | 25MB transient | split body, when staged |
| h3_split memo pre+post (TLS retained) | 2x25MB after encode (serial) | until next build reset |
| r11 arm memo lanes + emit bufs | ~few MB | measure+emit (both arms) |

Tip peaks: parallel 156.8MB (9.34 B/B; live-at-marks 81.9MB = chunks+merged,
transient +74.9MB = 2 cands + 2x stage/cost intermittent + concurrent
cost/esc). Serial (R11_PAR=0) 185.4MB (11.05 B/B), retained-after 51.5MB
= memo pre+post. Parse-phase peak 58MB (tokcaps + finder tables) is
untouched by this lane. Mutation inventory (audited): h3_split writes toks
only at its single `tk_set_litrun` site (27444 tip numbering); stock
`h3_multi` and r11 sim write only REP->NEW flips; all direct w0/w1 stores
live inside tk_setters/tk_init (parse sites precede the arm baseline).

## 2. Changes (staged A -> B -> C, each byte-checked)

A. Early frees (no semantics):
- Chunk toks freed as consumed in the stitch walk (extension+append read
  only the current chunk + merged), instead of at fn end.
- Parallel r11 path: losing arm (cand+blks+arm memo/ebs) freed before
  winner emit.

B. Memo delta COW in `lzmesh_h3_split` (all callers):
- The pristine staging copy (`memo_stage`, full `n_real` tok copy) is
  replaced by a litrun journal (12B/entry, entries only at sea cuts).
  Publish retains post copy + journal; pristine image is virtual
  (post with journaled litruns reverted, first-of-group wins).
  `lzmesh_h3_memo_pre_match` is the hit check (w1 + w0-high equal,
  litrun vs reconstructed pristine). Journal provenance mirrors the
  other memo buffers in `lzmesh_r10_memo_reset` (CCFIX2 kinds); a
  dropped journal forces a miss (recompute is byte-identical).
  Transient split peak drops by 16B/tok; retained memo halves
  (serial words16 retained-after 51.5MB -> 25.8MB).

C. Arm-copy elimination by in-place journal (stock serial block only):
- `lzmesh_jcap_*` capture: armed around stock-block arm evals, appends
  at the split litrun site, the memo-hit restore, and both REP->NEW
  flip sites. Each arm evaluates split+measure directly on the shared
  `merged` stream, then undo (reverse-old) restores pristine exactly;
  winner journal replay (forward-new) reproduces the winner's
  post-split+flips state for emit — the same state tip's kept `cand`
  held. Capture OOM abandons the stitch pre-emit (dst untouched,
  caller falls back). Parallel r11 path keeps per-arm cands: its two
  splits run concurrently (measured 19.7ms overlapped on words16 e05;
  serializing splits for journaling adds ~+20ms/+23% > 3% gate — see
  Perf), so journaling there is a measured no-go, not shipped.

## 3. HWM before/after (medians x3, ex mode; B/B vs input)

| cell | tip | new | delta |
|---|---|---|---|
| words-16M e05 force-par (headline) | 156.8MB 9.34 | 109.3MB 6.51 | -30.3% |
| words-16M e05 force-serial | 185.4MB 11.05 | 63.0MB 3.76 | -66.0% |
| words-16M e01 force-par | 166.9MB 9.95 | 120.2MB 7.16 | -28.0% |
| words-4M e05 force-par | 40.4MB 9.63 | 27.9MB 6.66 | -30.9% |
| runs-16M e05 routed | 71.6MB 4.27 | 54.2MB 3.23 | -24.3% |
| runs-16M e05 force-par | 76.3MB 4.55 | 57.1MB 3.40 | -25.2% |
| per7-16M e05 force-geo | 51.8MB 3.09 | 51.8MB 3.09 | -0.0% (parse-peak bound) |

Remaining parallel-path peak = merged cap + 2 cands + 2x cost/esc
concurrent splits. Cells whose peak sits in parse/whole phases are
unchanged (matrix below). Small-cell peaks jitter +-9% from ws
carve-layout slack; headline deltas dwarf it.

## 4. Gates

- Byte-identity vs tip: 99-cell matrix (words/runs/per7 x 1M/4M/16M x
  e01/e05/e09 x routed/force-geo/force-chunk + serial/w1 cells):
  99/99 IDENT, dec_ok everywhere.
- Cross-decode: new-enc->tip-dec and tip-enc->new-dec, 36/36 exact
  (16M shapes x e01/e05/e09 x force/serial).
- Determinism: workers 1/2/4/8 invariant, 24/24 cells new build.
- Census-equivalent (census2 harness is not in-tree; parent re-run
  requested): battery.py vs Apple oracle — full tier (1504 cells,
  seeds=2) findings identical tip=new (34 pre-existing ENC_DIFF, 0
  new); large tier identical (18=18); forced-stitch full identical
  (16=16); gate_waraw PASS both (seeds=2). Zero new violations.
- `make test` (root, BUILDDIR in scratch): ROOT-TEST-GREEN.
- ASan: 48-cell stitch subset (shapes x levels x par/serial/w1/plain)
  clean; full port unit suite under ASan green.
- Perf ABBA (bench.c, interleaved 5 rounds x median-of-7 per round,
  27 cells words/runs/per7-16M x e01/e05/e09 x force-par/force-serial/
  routed): worst +2.19% (per7 e01 force-par, 2.6ms noise cell);
  headline words-16M e05 force-par +0.90%, force-serial +0.41%;
  rn/words routed within +-1.3%. All inside the 3% gate. Load ~9
  during measurement; interleaving is authoritative.

## 5. Dispositions / follow-ups

- cow=ship (B). armelim=ship in stock serial path (C); parallel r11
  path journal = no-go on time (+23% est. from split serialization,
  measured split overlap 19.7ms of 86ms words16 e05).
- Decline/fallback semantics unchanged: stitch declines, r11
  hard-fail stock rebuild, and capture-OOM abandon all pre-emit.
- Follow-ups (not shipped): split cost/esc arrays (8B/tok per split;
  audit shows `esc[i]` is read after a possible same-i mutation, so
  recompute-on-demand is not drop-in); merged cap shrink-to-fit;
  measure_L5 cand copy in chunk0 parse; chunk tokcap presize owns the
  parse-phase peak (58MB words16).

RAMSTITCHARMDONE cow=ship armelim=ship stitch_peak_d=-30 identical=yes
