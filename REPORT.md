# FORKPOOL — fork-safety pid-guard for the chunked-MT persistent pool

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/forkpool/wt/r`,
  branch `lanes/forkpool` off `df2f7f284`. Scratch only under
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/forkpool/tmp-api-tmp/`
  (TMPDIR there; sandbox writable roots are the WT + that TMPDIR).
- Hazard (perfMT2 report): fork after pool init leaves the child
  with `n>0`, jobs counter, possibly-locked `mu`/`job_mu`, and a
  `job` pointer possibly into a dead thread's stack — but no
  worker threads. Next chunked encode in the child hangs forever.

## Result (numbers first)

| check | pre-fix (tip `df2f7f284`) | post-fix |
|---|---|---|
| repro fork-after (12MiB e05, child re-encode) | **HANG**: no exit in 5.01s, SIGKILLed (normal encode 19.7ms) | PASS, child exit 0 in 0.10s, bytes identical |
| repro fork-during (helper mid-encode) | **HANG**: no exit in 5.00s, SIGKILLed | PASS 0.10s, parent+helper identical |
| unit test `test_fork_pool` (11 checks) | 6 pass / **5 FAIL (all child hangs >10s)** in 50.3s | **11 pass / 0 fail in 0.48s** |
| census2 full | — | **564 cells, viols=0, dualfail=0, fullfail=0** |
| tip-vs-fix bytes (port_cli, census inputs ≤16MiB) | — | **556 cells, 0 diffs** (rc+len+SHA256+stderr) |
| `make test` (root) | — | **ROOT-TEST-GREEN**, rc=0 |
| ASan+UBSan spot (unit test + repro during) | — | clean, rc=0, no sanitizer output |
| repro repeats post-fix | — | during ×5 PASS, after ×3 PASS |

Exit-status note: `sample` of the hung pre-fix child failed under
the sandbox (rc=255, no file), so no stack capture; the hang is
proven by timeout+kill (200× normal encode time) and by the same
binary passing in 0.10s post-fix.

## Repro (step 1, pre-fix evidence)

Scratch program: parent reference-encodes 12MiB fixed-seed
incompressible input at e05 (len 12,582,918 = RAW-merged chunked
form, 19.7ms), forks; child re-encodes with caches/buffers
preallocated before fork; parent polls with a 5s deadline and
SIGKILLs on expiry.

- `after` leg, tip build: `HANG child no-exit after 5.01s killed`.
- `during` leg, tip build (helper thread loop-encoding, main
  forks 5ms after helper start): `HANG ... after 5.00s killed`;
  parent helper and parent re-encode still completed normally
  after the child was killed (parent pool untouched by child).

## Fix (step 2): pid-guard lazy reinit, `port/src/lzmesh_enc.c`

Replaces `pthread_once` pool creation (which is exactly what
fork breaks: the once-state is copied as "done") with:

- `lzmesh_mt_pool_pid` (`_Atomic pid_t`, line 2988): owner pid of
  the current incarnation, published (release) only after the
  incarnation is fully built. Fast path in
  `lzmesh_mt_pool_ensure()` (3109): acquire-load == `getpid()` →
  return `p->n` (safe read: `n` writes happen-before publish).
- `lzmesh_mt_pool_claim` (`_Atomic pid_t`, 2989) +
  `lzmesh_mt_pool_claim_acquire()` (3091): elects one initializer
  when several threads of a child race their first chunked
  encode. Claim word = holder pid: `0` → CAS acquire; foreign
  pid → parent-process initializer, dead in this process, steal
  via CAS; my pid → same-process holder, `nanosleep` spin.
  Holder never waits on the claim → no in-process deadlock.
  (Spin/steal branches: child-race leg exercises take+spin
  dynamically; the foreign-claim steal CAS is the same CAS on
  the refreshed word, covered by code path, not by a timed
  fork-during-init race.)
- `lzmesh_mt_pool_reinit()` (3052): `memset` the pool struct
  (drops stale `th[]`, `job` pointer into a dead thread's stack,
  jobs/done counters, and possibly-locked primitives without
  ever locking/destroying them), then stock primitive init +
  worker spawn (CCA-R02 failure semantics preserved: failure
  publishes pid with `n==0` → direct grab loop forever in this
  process, same as the consumed `pthread_once` before).
- `lzmesh_mt_pool_submit()` (3135) also calls ensure; on `n==0`
  it runs the job inline exactly as a worker would
  (`stream` ? grab_loop_stream : grab_loop). The chunked driver
  gate (`pool_size()` at the former line 3720) is unchanged
  except it now goes through ensure.

Why reinit-without-lock is sound (documented inline at 2963):
at fork return the child is single-threaded, so no live thread
in the child holds or waits on the inherited primitives — any
holder was a parent-process thread and does not exist here; the
inherited `job` pointer is never dereferenced, only overwritten
by the memset. Fork during first-time init on another thread
is the same shape (claim=parent pid → steal → build from
scratch; parent unaffected, separate memory). Fork from the
submitting thread mid-submit is impossible: encode is
synchronous with no callbacks. No signals, no atfork handlers.
No-fork cost: one atomic acquire-load + `getpid()` per chunked
encode (ms-scale call). No bytes change (556-cell proof above).

## Audit: other once/statics + stitch spawns (no code change)

Mutex/cond inventory is exhaustive by grep
(`pthread_mutex|pthread_cond` in both sources): only
(1) pool `mu`/`job_mu`/`cv_work` — fixed above;
(2) chunked job `smu`/`scv` — stack `lzmesh_mt_job`, `init` per
encode call, `destroy` per call: post-fork a child builds a
fresh stack job; the dead copy in a vanished thread's frame is
never touched (pool `job` pointer reset by reinit memset);
(3) workspace header `mu` — `lzmesh_internal_ws_activate`
memsets + `pthread_mutex_init`s the header on every activation,
so a post-fork encode reinitializes it on its caller buffer.

Stitch spawns (4 sites, all per-call, none persistent):
`lzmesh_r11_pmap` (~31070), stitch main worker fan-out
(~31490), r11 parallel validation (~31745), r11 parallel split
arm (~31910) — stack-local `pthread_t` arrays + stack job
structs containing **no mutex/cond** (atomic `next` only),
create→join before return. Post-fork they spawn fresh threads
normally; fork-during-stitch from another thread leaves only
dead stack copies, never referenced by any live pool state.
Verdict: safe as-is; no state is static.

Other statics, by class:

- `_Thread_local` (ws cur/depth, mt_nonfirst/prime, snap
  registry, h3 memos, b64 cache, sim buffers, wa_tiled_*):
  forking thread keeps its own (idle between encodes; encode is
  synchronous so it cannot fork against itself); new threads
  start zeroed; pool workers in the child are new threads that
  borrow per job. Pointers in the forking thread's TLS point at
  child-copied heap (same addresses, copied contents). Safe.
- Env-gate function-local caches (`static int init/on` bodies,
  mxdeep/mxadapt research caches, dec neon atomic gate): plain
  values copied across fork, env inherited identically. Safe.
  (Release build compiles most gates to constants anyway.)
- Plain counters: `lzm_ws_*` (3, __atomic relaxed ops — copied
  values stay consistent within the child); `lzmesh_snapstat_*`
  (6, plain `+=`, print-only under `LZMESH_SNAPSTAT` — benign
  pre-existing drift under MT, no hang, no output effect; not
  touched by this diff); research-only `lzmesh_t4_in_drain`,
  `lzmesh_i5_tr_*`, `lzmesh_veb_ns_*` (trace markers/env
  parse-once; release build stubs them); dec `t9d5_*`/`tspec_*`
  (only under `-DT9D5_D_COUNT`/`-DTSPEC_CENSUS`, destructor
  dumps). None holds a lock or blocks. Safe, unchanged.

## Test (step 3): `port/tests/unit/test_fork_pool.c`

Harness dialect (PASS/FAIL lines, exit≠0 on FAIL), explicit
`-pthread` rule in `port/Makefile` (line 86, mirroring
`test_concurrency`). 12MiB fixed-seed incompressible input,
e05, chunked route forced via documented test knob
`LZMESH_MT_CHUNK=524288` (also routes chunked naturally).
Every child: `alarm(15)` backstop + parent 10s deadline poll
with SIGKILL+reap (hang = FAIL, suite never sticks); children
use `_exit` only, destination buffers preallocated pre-fork.

- virgin race: 4 threads released together race first pool
  creation (claim election, `0`→CAS take + same-pid spin);
  racer 0's output seeds the reference. Decode roundtrip check.
- `fork-after`: child re-encodes byte-identical, then forks a
  **grandchild** that re-encodes again (second pid change →
  reinit must repeat). Parent re-encode identical.
- `fork-child-race`: forked child spawns 4 racer threads that
  race reinit (inherited claim word 0 → take + spin); all
  byte-identical.
- `fork-during` ×3: helper thread loop-encodes (job_mu held,
  pool job in flight on its stack) while main forks; child
  re-encodes identical; helper completes accurate + parent
  re-encode identical each round.

Falsifiability: same test binary built against tip `enc.c`
(`git show HEAD:`) → 5 FAIL (after, child-race, during ×3),
each "child hung >10s (SIGKILLed)", 50.3s wall, rc=1 (parent
legs + virgin race PASS on tip: `pthread_once` handles the
same-process race; only fork legs fail). Post-fix: 11/11, 0.48s.

Bonus (non-gate): TSan build — TSan runtime itself aborts
children ("starting new threads after multi-threaded fork is
not supported"), so TSan cannot validate the child path; its
one race report was the pre-existing `lzmesh_snapstat_saved_bytes`
counter above (grep: absent from this diff). Parent-side pool
paths reported no pool races. ASan is the sanitizer gate.

## Docs (step 4)

`port/include/lzmesh.h` (~line 110), fork-safety paragraph on
`lzmesh_encode`: fork outside an encode call on the forking
thread is safe (pool reinitializes lazily in the child, bytes
identical); forking while an encode is in flight on another
thread leaves no pool hang in the child, but everything else
about that moment is undefined as with any library (locks/TLS/
workspace of the vanished threads) — only "the child's next
encode does not hang on pool state" is guaranteed.

## Files

- `port/src/lzmesh_enc.c`: pid-guard (pool section only,
  +87/−7), `unistd.h`/`sched.h` includes.
- `port/include/lzmesh.h`: fork-safety doc paragraph.
- `port/tests/unit/test_fork_pool.c`: new unit test.
- `port/Makefile`: explicit `-pthread` rule for it.
- `REPORT.md`: this file.

Scratch evidence (not committed): repro + tip/fix CLIs +
census inputs/results under the TMPDIR scratch above.
