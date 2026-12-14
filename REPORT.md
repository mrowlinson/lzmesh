# r7b — opus R7 test/doc findings F9-F11 — DONE

Branch `lanes/r7b`, base `b4a5a7d4f` (`lanes/exact47`, r7a merged).
Verdict: DONE — implemented and proven by the gates below. Local
commit only, no push.

Hard invariant honored: no production byte/behavior change except
the F9 test hook default. Source diff vs base `b4a5a7d4f` (extracted
via `git archive` into scratch, WT untouched) is exactly: the hook
block, two hook-doc comment hunks, one F11 comment hunk in
`port/src/lzmesh_enc.c`, and wording-only hunks in
`port/include/lzmesh.h`. `port/src/lzmesh_dec.c` is byte-identical
to base. Gate 3 proves encoded bytes identical on all matrix shapes.
Scratch (probes, base tree, build dirs, logs) lives under
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/r7b/tmp-api-tmp/`
(`TMPDIR`); host: perflevel0.physicalcpu=6 (default workers 6),
perflevel1=12, ncpu=18.

## F9 — far-repeat segmentation invariance (hook + test)

Hook (test-only, default-inert): in `lzmesh_mt_far_repeat`,
`port/src/lzmesh_enc.c:4770` keeps the existing derivation
`workers = lzmesh_mt_perf_workers();` byte-identical. The new block
`:4771-4779` reads `lzmesh_mt_env_u64("LZMESH_MT_FARSEG")`
(`lzmesh_mt_env_u64` :4086; unset/empty/unparseable reads 0) and
only when the value is >= 2 forces the segment count, clamped to 8
(larger values clamp to 8; 0/unset/invalid and 1 keep the
perf_workers derivation; the existing MT_MAX and `n>>20` clamps
below the block still apply and are no-ops for seg<=8 at n>=8MiB).
Documented in the enc.c env hook list comment `:3304-3306` and the
far-repeat wrapper comment `:4743-4745`. Unset path executes the
same derivation statements in the same order as base (gate 4 diff
below).

Trigger shapes — detector hits established with an instrumented
white-box probe in scratch calling `lzmesh_mt_geometry2` /
`lzmesh_mt_far_repeat_seq` / `lzmesh_mt_far_repeat` directly
(probe1/probe2, not assumed):
- words16 (16MiB words stream, seed 4242): geometry2 cls=8 at
  e01/e05/e09, far verdict 1, lag 4566258 (seq == parallel);
  e05/e09 route FXLARGE-wide chunked (geometry chunk 2MiB).
- words12 (12MiB prefix): cls=8 whole route, verdict 1,
  lag 4566258.
- longrep16 (census2 model, 5MiB words block repeated with 50
  sparse mutations/copy): direct detector verdict 1, lag 4918726
  (seq == parallel), BUT geometry2 cls=2 (long-period detector
  fires first, mean=999 gcd=5242880, `lzmesh_mt_geometry2`
  long-period leg before the far-repeat call at :5183), so public
  encodes never reach far_repeat on this shape. A block-repeat
  variant (A+B+A'+C) probes cls=7 (pool_sig), likewise
  pre-empting. The words shapes reach the detector because
  periodic/long-period/pool_sig/long_repeat all miss (probe:
  pool 0/0, long_repeat 0).

New test `port/tests/unit/test_farseg_invariance.c` (white-box TU
include, wildcard-built): per shape above — direct detector
verdict+lag identical for seg in {unset,2,3,4,5,6,7,8} (setenv/
unsetenv in-test) and vs sequential scan; FARSEQ=1 precedence over
FARSEG; encoded bytes (`encode_ex` e01/e05/e09) identical across
all seg values and vs the FARSEQ=1 sequential reference encode;
explicit pins unset == seg==`lzmesh_mt_perf_workers()` at both
detector and encode level (host value 6); geometry2 cls pins
(words16/words12 cls=8 with lag, longrep16 cls=2). Result:
**96 pass 0 fail**.

## F10 — worker/route/strict/budget matrix (test)

New test `port/tests/unit/test_w16_route_matrix.c` (black-box):
w in {0,8,9,12,16,100} x levels {E01,E05,E09} x
`LZMESH_MT_WORK_BUDGET` in {unset,1,64} (setenv in-test; 216
cells) on:
- (a) chunked16: ramworkclamp `fill_pattern` generator, 16MiB,
  as briefed. Observed route (R11CLS trace at dispatch,
  `port/src/lzmesh_enc.c:5673`): cls=7 want=0 e01/e05 (pool-sig
  whole route), cls=9 e09 (chunked double-keep-best legs).
- (b) periodic251: period-251 tile 16MiB (r7a probe shape).
  Observed: cls=1 want=1 all levels (stitch legs; trace shows
  stitch driver timing lines).
- (c) words16 seed 4242, 16MiB: cls=8 all levels — e01 whole,
  e05/e09 FXLARGE wide-prime chunked legs. Deviation from the
  brief's parenthetical generator, with probe evidence: the
  census longrep generator (5MiB block + sparse mutations)
  routes cls=2 whole-stream and never reaches cls8/FXLARGE
  (probe1), so the words shape carries the FXLARGE/cls8 route
  the brief names; longrep16 is retained in the F9 test as a
  direct-detector shape.
- (d) small200: 200B words, whole route.

Per shape x level (aggregated PASS lines, first failing cell
named on failure): encode_ex bytes identical across all w/budget
(reference budget-unset w=0); `lzmesh_encode_strict` at exactly
`lzmesh_encode_scratch_size_ex(n,level,w)` under every budget
succeeds (nonzero) with bytes equal to encode_ex; decode
roundtrip == source per cell; legacy `lzmesh_encode` bytes
identical under budgets unset/1/64. Result: **60 pass 0 fail**
(216 ex + 216 strict + 216 roundtrips + 36 legacy cells, ~62s).

## F11 — budget wording (sizing guard vs WORK_BUDGET opt-in)

Header (`port/include/lzmesh.h`, encode_ex block): always-on guard
now reads "sizing guard (LZMESH_MT_TRANSIENT_BUDGET, always on)"
at :208-209 and :216-217; opt-in reads "WORK_BUDGET opt-in
budget" at :220-221 and :232-234. No other header text changed.

enc.c "transient budget" sweep (all sites; only :6122 was
genuinely ambiguous and changed):
- :665 define comment "sizing guard" — correct, unchanged.
- :3294/:3296 wrapper doc: sizing guard named, then "opt-in
  RAMWORKCLAMP transient budget on chunked legs only" —
  distinguished, unchanged.
- :3307 env list "opt-in chunked transient budget" — unchanged.
- :3442-3444 work-budget doc "applied ONLY when env
  LZMESH_MT_WORK_BUDGET..." — opt-in explicit, unchanged.
- :3450/:3467 "tip sizing guard" / "keeps the sizing guard
  unchanged" — correct, unchanged.
- :3490 "opt-in transient budget for ONE leg" — unchanged.
- :3879 "transient sizing guard, and (via
  lzm_workers_budgeted) opt-in budget" — contrast explicit in
  the same sentence, unchanged (no churn).
- :3921 "Sizing guard:" derivation comment — correct, unchanged.
- :5543, :6310 "sizing guard" — correct, unchanged.
- :6122 query doc "(env, ex cap, pool size, transient clamp —"
  covered BOTH clamps under one ambiguous name; changed to
  "sizing guard and WORK_BUDGET opt-in budget".
Remaining "transient" hits (:3330, :6178, :6410, :6493, :29631,
:33723, :39063) are temporary-allocation uses (`_transients`,
"own transient tables"), not budget wording; unchanged.

## Gates (exact numbers)

1. `make test` from WT root, clean env (`env -i PATH TMPDIR HOME`),
   `BUILDDIR=$TMPDIR/build` under scratch: **GREEN** —
   `ROOT-TEST-GREEN`, exit 0, 2671 PASS lines, 0 FAIL lines.
   New tests inside the suite: `farseg_invariance: 96 pass 0 fail`,
   `w16_route_matrix: 60 pass 0 fail`.
2. New tests run externally under `LZMESH_MT_WORK_BUDGET=64`:
   `test_farseg_invariance` **96 pass 0 fail** (exit 0),
   `test_w16_route_matrix` **60 pass 0 fail** (exit 0).
3. Bytes vs base `b4a5a7d4f` identical on all matrix shapes:
   base built in scratch from `git archive b4a5a7d4f` (WT not
   disturbed); scratch probe4 linked against base lib and WT lib,
   FNV-1a64 over full encode_ex bytes for 4 shapes x 3 levels x
   w{0,8,9,12,16,100} x budget{unset,1,64} = **216/216 rows
   identical** (diff empty). Per shape x level (all w/budget rows
   share the hash):

| shape | E01 | E05 | E09 |
|---|---|---|---|
| chunked16 | ff9aebfa3d0f2a50 (12610201B) | ff9aebfa3d0f2a50 | 28ce606ef1ad6940 (12611132B) |
| periodic251 | 65f7d29a5b147913 (284B) | 65f7d29a5b147913 | 65f7d29a5b147913 |
| words16 | 660506237dfaf5dc (2857285B) | 19440d423c929c80 (2629026B) | 19440d423c929c80 |
| small200 | a93efb8dbe48d050 (121B) | 5834fadd576932d8 (118B) | 5834fadd576932d8 |

4. F9 hook default-inert proof: `diff` base vs WT
   `port/src/lzmesh_enc.c` shows the derivation line
   `workers = lzmesh_mt_perf_workers();` unchanged at :4770 and
   the only code addition the `:4771-4779` block, which assigns
   `workers` only when the env value parses >= 2
   (`lzmesh_mt_env_u64` :4086 returns 0 for unset/empty/
   unparseable/ERANGE); every other hunk is a comment. With
   FARSEG unset the executed statement sequence is identical to
   base, and gate 3 confirms identical bytes 216/216 rows.

No census run (parent-run, as in r7a). No other production change.
