# LANE-R10-TEXTDEC (text-L9-dec residual: match-inline + loop surgery)

verdict: GATED-LOCAL (Air pending matrix release) | base: lanes/lane-4 @0eb167199 (verified, drift 0)
branch: lanes/r10-textdec | worktree: tmp/wt-r10-textdec
territory: text-L9-dec gap -72.1% (new #1); port/src/lzmesh_dec.c ONLY
style: terse, numbers-first.

## 0. HEADLINE

- PATCH: fast-loop v2 (match take<=16 inline + recents/bitpos scalars +
  sel-dedup + check-fusion + suffix reorder, dec.c +129/-37, bb5f2b9a):
  static-model -14.4 br/tok (-43%) + -1.0 calls/tok (-100% match calls).
- Bytes: FULL 12784 DIV=0 + HOLD 3008 DIV=0 + FRESH 3008 DIV=0 (18800/0);
  smoke oracle 1232/0; units default+scalar 1074 PASS-lines 0 FAIL + base
  parity EXACT; failparity 482/0; 6-cell roundtrip IDENT; build warn 0.
- enc.c untouched (41ec58b7). generic loop byte-verbatim. R-014 clean
  (no overrun writes; all inlines exact-count).
- PMU: hardware PMU BLOCKED (disk war: box 100% full, xctrace needs
  ~300MB/trace, freed 10GB stale scratch twice, siblings re-fill).
  priced by validated static model (R4-memo method, 0.15% error) +
  census; memo cross-check asked in Q1.
- Air: PENDING (matrix holds slot; prescreen on release: text-L9-dec +
  text-L5/L1-dec + all touched, cmp.py). SHIP iff >=5 rel pts SEP +
  0 slower affected.

## 1. CENSUS (mkdec10.py; copy-only, port/ untouched for bed)

- method: dec_census10.c + census10_cli, text-256k + mixed-128k L1/L5/L9
  port bytes, cap n+1024. 6/6 BYTE-IDENT vs port_cli; blobs == R3/R4
  pins (82232/79704/79169 + 34181/32799/32708). FAST_ENTER 5/3 per
  decode, GEN_ENTER 0. TSVs: tmp/r10textdec/census/*.cnt.
- R4 anchors reproduced EXACT @tip: TOK 32084, RUN 26481/5453/103/25/
  12/10/0, REP 245 NEW 31839, MC 17, SB0 78, U64==SBFETCH (slow 0).
- NEW (this lane): match-take buckets (take 0/1-3/4-8/9-16/17-31/32+):
  text-L9 1/690/20530/10832/31/0, dge-taken 0/690/20524/10823/30/0.
  take<=8 = 66.1% of tokens, take<=16 = 99.9%. lit memcpy 22 calls
  (dead bet). REPSEL 114/56/75/0 (rep3 = 0 all cells).
- ssh0sb8 = 433/32084 (1.35%, KILLs the sb8-byte bet). sb full hist in
  .cnt (sb 0-14 populated, mass 5-13). MCLAMP=1 (last tok), LITCLAMP=0.
- bed bug note: SBFETCH_F counter sits in the u64-taken block (dup of
  U64_F); true slow-path = sb!=0 - U64 = 0 all cells. numbers right,
  label wrong.

## 2. PRICING (static model, text-L9 baseline ~33.7 br/tok + ~1.0 calls/tok)

- B1 match-inline take<=16 (exact overlapping ld32/ld64 pairs + byte
  stores, take<=8-first dispatch): -8.4 br/tok (-25%), -1.0 calls/tok.
  biggest: kills ALL match memcpys (99.9% take<=16) + 9.5 internal
  branches each. exact bytes, no overrun, R-014 safe.
- B3 sel-dedup (recents+ml into dist legs): -2.0 br/tok (-6%). recent[]
  dead on FAIL (walker returns, no resume) so early push is sound.
- B4 check-fusion (wblk>=ds single; lit_n single via lit_used<=lit_n
  invariant; c13 (d-1)>=w single via cap<=0x7FFFFFFF gate): -3.0 br/tok.
- B6' suffix reorder (window check implies bounds for sb<=31; bounds
  runs only on window miss): -1.0 br/tok. bitpos<=cbits+31 induction,
  no wrap. slow path re-syncs lanes/struct pair.
- B2 recents-scalar + B5 bitpos-local (success-only / never writeback):
  -4 stores/tok + addressing. riders, ~0 branches.
- B6 sb8-byte: KILLED (1.35% scope). lit-inline ext: KILLED (22 calls).
- total patch: -14.4 br/tok (-43%) + -1 call/tok + -4 stores/tok.
  replay static: 343 -> 329 cond branches, +660B __text (+8%).
  BLs still lib-only (6 memcpy + 5 memset + 2 memmove + 3 getenv);
  all helpers inlined; ld32/st32/ld64/st64 lowered (98 ldr/str w).
- KILLS RESPECTED: short-overlap fuse (0.05%), NEON widening (0 text
  bytes), match_copy micros (<=97 calls) — none touched.

## 3. DESIGN (dec.c only, fast loop; +129/-37, bb5f2b9a)

- init: r0-r3 + bitpos[8] locals after guard. top: wblk>=ds (fused).
  lit: bound check kept (R-014), lit_n single. rep leg: scalar
  select+shuffle + ml short/esc. new leg: local-bitpos suffix with
  window-first reorder + slow-path sync + ml + scalar push. c13
  single u32 compare. ml escape unchanged. match: d>=take dispatch
  to byte/ld32-pair/ld64-pair/memcpy(>16)/match_copy(d<take).
  success-only recent[4] writeback; bitpos never written back.
- NOT touched: generic loop (verbatim), match_copy/scalar, substream/
  reader/build/fetch, enc.c (41ec58b7), wire, pre-emit, end checks.

## 4. GATES (LOCAL: bytes/counts only; NO local timing claims, box war)

- build: rc=0, warnings=0 (-Wall -Wextra). log /tmp/r10_build.log.
- units: default 1074 PASS-lines / 0 FAIL; scalar 1074/0; base-tree
  1074/0 (EXACT parity, same tally). logs gates/units-{default,
  scalar,base}.log. (tally method: PASS-line grep incl 6 XPASS.)
- smoke (tier smoke vs fresh oracle_probe): 1232 cells, fail_cells=0,
  PASS, 40.4s. gates/smoke-new/ + smoke-new-driver.log.
- failparity (base-vs-new truncation): total=482 mismatch=0.
  gates/failparity-decres10.tsv.
- roundtrip 6/6 matrix cells IDENT (new CLI vs base bytes).
- FULL/HOLD/FRESH decode prescreen (base-enc once, base-vs-new dec,
  prescreen_dec.py --jobs 8): FULL 12784 DIV=0 (30.4s), HOLD 3008
  DIV=0 (6.1s), FRESH 3008 DIV=0 (6.6s). 18800/0 total.
- box notes: ENOSPC war throughout (box 100% full; freed 8.1GB +
  1.9GB stale /tmp scratch from landed rounds, age-gated 120min,
  no live consumers; windows lasted minutes). worktree index wiped
  by crashed session-start git (stale index.lock); recovered via
  read-tree HEAD, patch md5-verified before/after.

## 5. TIMING (Air prescreen: PENDING matrix release)

- recipe: claim-poll, push dec-base.c (5fa2dea5) + dec-new.c
  (bb5f2b9a) + ab script; gated A/B text-L9-dec (+text-L5/L1-dec +
  all touched cells); cmp.py recompute local; Backblaze/idle procs;
  surgical remote rm.
- criterion: SHIP-CANDIDATE iff NEW=0 + parity + 0 slower affected
  AND text-L9-dec >=5 rel pts SEP; HOLD iff green below bar; KILL
  iff NEW/regression/unsound with proof.

## 6. MAILBOX

- Q1 (PMU triangulation of shipped-tip residual + load-bearer
  confirm) filed <=1h in (main + lane copies).
- answers/ re-check + Q2 (post-patch PMU ask) before finalizing.
- claims: tmp/CLAIM-r10-textdec.md lifecycle (live -> removed at end).

## 7. EVIDENCE (this branch; local-only, never push)

- tmp/r10textdec/: mkdec10.py, dec_census10.c, census10_cli.c,
  dec_loop.c, agg_dec.py, opts/*.json, prescreen_dec.py,
  failparity10.py (+R4 originals mkdec4.py, dec_census.c,
  census_cli.c, failparity.py, newfixed.py), dec-base.c (5fa2dea5),
  census/*.cnt (6), gates/ (units x3, smoke-new, failparity TSV,
  full/hold/fresh summary+div).
- excluded (rebuildable): bins (census10_cli, port_cli-base,
  oracle_probe, *.o), blobs/, census outs/refs, battery vectors/,
  /tmp scratch (looper, PMU pilot, build log).
- box notes: see sec4.

## 8. COMMITS

- (this commit) r10-textdec: fast-loop v2 GATED-LOCAL (code + beds +
  gates + LANE). Air evidence + verdict update follow as commit 2.
