# LANE-P16-CLOSE (p16-close; base ad7feace; GATED-GREEN, SLOT-PENDING)

STYLE: caveman. wall: black-box + own-source only. slot3 NEVER
OPENED (finder tool-outage stalled wave: finder BLOCKED, pack
SLOT2-PENDING on finder slot-done; no timing taken, per STRICTLY
SERIAL discipline — no out-of-order slot).

## 0. verdicts (numbers first)

- Candidate A (u19-rescan-fuse, eb3d5209, +21/-18, 3 hot
  layouts): GATED-PENDING-SLOT (NOT SHIP: n=70 owed). Gates ALL
  GREEN (FULL 91=91 0/0, hold 3=3, fresh 9=9, units 1076/0 x4,
  smoke fail=0, 12/12 x2). Mechanism proven (PGO layouts 18% ->
  <1% e05tx). Needs slot-3 SINGLE n=70 new-PGO-vs-base-default
  (cmp.py verdicts) before SHIP.
- NO whale implement (all >=10% whale shapes are finder-FIRST
  territory: catchup 22.6 / parse-self 32 / slot 10.9; coordinate,
  no double-bed). My whale-adjacent beds: qlink 0.5M (park,
  proof-bar, Q filed), split2-agree 2/2 (park, ~2-3% micro),
  P1-fine 0 bench value (P0 fires 6/6, KILL for perf).
- KILL: P1-fine-as-perf (0 bench headroom), tc (0 calls),
  flood/span (p15 stands), W9-row (0 probes, walk OFF),
  always_inline-u19 (18% stays), retrain-noboost (18% stays).
- CLOSE: k2-rule (C1+C2 first-hand: 0 outside-interior spans,
  span=mlen|mlen-1 peek 84-87%, win256 proven; Q3 confirm filed).
- ROUTE: qlink-removal (bench-proof green: trap 0 reads 6/6 +
  NULL 12/12 IDENT; FULL-proof + ship to finder/pack freebie,
  memo design; <bar for this lane).
- PARK: E3 (slow 0/6), S2-chain (13.6% e01, fuse realistic 1-3%,
  u27 run-granular verdict math unfusable), S2-row (p99<=2,
  tail 7>=33, +3-6% <bar), S2-cap DEAD (5 probes >256),
  ALIGN (IDENT 12/12, both mod32=0, curiosity moot),
  split2-skip (agree 2/2, ~2-3% <bar).
- PGO-caveat mechanism CLOSED: u19_runs outlined-cold under PGO
  (0% default -> 10-17% PGO self, L1/L5/L9 enc) while default's
  optimizer eliminates the 3 redundant scans (~1.5%). Per-call
  cost identical (246us both). Fix = source fuse (candidate A),
  not retrain (falsified: noboost still 18%).

## 1. profile (Air ad7feace merged tree, 11.5-13.6k samples/cell)

self% enc (build tot 85-95):

| func | e01tx | e01mx | e05tx | e05mx | e09tx | e09mx |
| parse-self | 27.6 | 24.8 | 20.8 | 17.2 | 32.0 | 33.3 |
| s2_mx_best | 9.6 | 11.9 | - | - | - | - |
| slot_best | - | - | 13.8 | 19.8 | 10.9 | 10.0 |
| k2_drain | - | - | 16.5 | 14.5 | - | - |
| i5_catchup | - | - | - | - | 22.6 | 24.4 |
| i5_direct | - | - | - | - | 3.7 | 3.3 |
| h3_split | 8.9 | 3.5 | 8.0 | 3.8 | 5.8 | 3.2 |
| h3_probe | 10.9 | 7.1 | 8.4 | 5.1 | 4.4 | 2.7 |
| h6_fresh6 | 5.6 | 6.7 | - | - | - | - |
| u27_layout | 8.1 | 6.8 | 8.3 | 6.7 | 3.8 | 2.6 |
| huf-tot | 21.5 | 30.7 | 15.9 | 23.9 | 6.6 | 12.3 |
| p0_fire | 0.6 | 0.2 | 0.8 | 0.2 | 0.3 | - |

Whale (e09tx): parse 32.0 / catchup 22.6 / slot 10.9 / split 5.8 /
memset 4.7 / probe 4.4 / u27 3.8 / i5dir 3.7 / accput 2.1 / huf 2.0.
Finder owns catchup/slot/memset (their PARTIAL NEXT); I bedded
P0/nparses/split2/E3/k2/qlink/S2 + parks + PGO shapes only.

## 2. beds (Air; bed==base IDENT every rig; 0 warnings, all builds)

B-A (rig A, 34 anchors: P0/parses/split/E3/qlink/chain/tc/k2):

| cell | p0c/f | skip | dis9 | parse | split | slow | qw | k2span/en | win2 |
| e01tx | 1/1 | L1 | - | 1 | 1 | 0 | 0 | - | - |
| e01mx | 1/1 | L1 | - | 1 | 1 | 0 | 0 | - | - |
| e05tx | 1/1 | L5 | - | 1 | 1 | 0 | 0 | 229036/32537 | 0/5707 |
| e05mx | 1/1 | L5 | - | 1 | 1 | 0 | 0 | 107962/5958 | 830/17939 |
| e09tx | 1/1 | L9 | 0 | 1 | 2 | 0 | 497421 | - | - |
| e09mx | 1/1 | L9 | 0 | 1 | 2 | 0 | 213216 | - | - |

P0 fires 6/6, f1it=0/6, rpus=0 (re-parse loop dead on bench).
P1-fine bench value = 0 (KILL for perf; silent-but-ident lives
only on random-like non-bench cells). split2-agree 2/2 L9 (skip
would save ~half of split 5.8/3.2 ~= 2-3% whale <bar, PARK).
E3 slow=0/6 u36=0 (PARK stands). tc calls=0/6 (KILL stands).
qlink writes 497K/213K e09 only (PARK proof-bar, Q-2 filed).
k2: 0.5 entries/drain, span 7.0/18.1 per entry, win2 0/4.6%
(Q-1 filed; e05 NO-CLAIM; implement needs oracle rule).
Chain timers (loaded-box shares): e01 m6 16.6/24.2% (inflated;
samples rule: u27+h6 = 13.7/13.5%), u27 6.8/6.6%.

B-B (rig B = p15 bed_patch2 verbatim, 10 anchors, S2-row):
e01tx sprobes 43655: win@1 34417 @2 107, D3@1 974, exh@1 8155,
tail 0>=5. e01mx sprobes 25878: win@1 5025 @2 16 @5-8 89
@33-64 1 @65-256 1 @257+ 5, D3@1 1211, exh@1 19530.
p99 <= 2 links both (row-K4 viable, +3-6% <bar, PARK).
Tail 7>=33 incl 5>256 (cap DEAD, any K<257 diverges).
W9 wprobes=0/2 (walk OFF, MOOT stands).

B-C (rig C, 4 anchors: u19_runs/gate calls): runs=2/2/3/3/3/3,
gate=2/6 gate1=0/6 (fail-fast). Bench pays 2-3 full u19 scans
(246us each); default eliminates (~1.5%), PGO keeps (17-18%).

B-ALIGN (-falign-functions=32 vs stock): parse addr mod32 = 0
BOTH (0x1ce0 vs 0x0e20); IDENT 12/12. Curiosity moot on this
tree (layout already aligned) + timing VOID class + <bar PARK.

B-D (rig D, C1-sum + C2): ntok/msum/gapbig/gapmax per cell:
e01 34627/253197/0/161 + 5179/109528/19/542; e05 32523/256430/
0/19 + 5953/113132/19/542; e09 32084/256221/0/19 + 5824/113017/
19/542. C2 PASSES: text gaps 100% <=256, mixed >256 mass (19 takes,
max 542) ⟺ win2>0 (memo win256 rule confirmed first-hand).

B-D2 (rig D2, C1 join, L5): takes 32523/5953, span-entries
32522/5952. 0 outside-interior spans (both cells). mlen-span:
tx {0:5130, 1:27392}, mx {0:784, 1:5168} — span = mlen (15%)
or mlen-1 (85% peek-bit). Entry-less take = terminal (m=size,
mlen=2). Span=len rule REFINED+VERIFIED; k2 CLOSED (no
store-elision lever; fewer-walks below bar, unshaped).

B-E (rig E, qlink trap, grep-locked 4 sprev refs): r1=0 r2=0
on ALL 6 cells (default env). Readers behaviorally dead.
B-E-NULL (alloc+memset skipped): 12/12 IDENT (default env).
Bench-proof GREEN; FULL-proof (poison+NULL+env-on-diff per
memo) + ship (alloc-iff design, ~1-1.5% whale) ROUTED to
finder/pack freebie (<bar for this lane, no dedicated slot).

## 3. PGO-caveat mechanism (CLOSED) + candidate A

- Stock-PGO profile (Air, 3 cells): u19_runs self 17.3/14.5/10.0%
  (e05/e01/e09tx), 0 mentions in ALL default samples. Callers:
  u29/u30/u32 layouts (794/790/750). slot_best/s2/flood deltas
  are attribution churn (inline flips, neutral).
- Loop asm equivalent (branchless csel both builds); micro-bench
  interleaved 3x: 246us/call BOTH (k=516920000 IDENT). Delta is
  CALLER-side: default GVN-eliminates 3 identical pure calls
  (~1.5%), PGO-use blocks it (3 full scans = 17-18%).
- FALSIFIED: retrain PGO_L0_BOOST_REPS=1 (noboost): u19 inlined
  but layouts 6.1/6.0/5.9 = 18.0% (same work, re-attributed).
  FALSIFIED: always_inline u19_runs: layouts 18.0% (inlined,
  GVN still blocked under PGO-use).
- CANDIDATE A (u19-rescan-fuse, eb3d5209): delete u19 call at 3
  hot layouts; capped rescan (nb<21846) derives kk=nb. Proof by
  case on true k (script header): k<=21845 exact; k>21845 cap
  exits nb=21846 -> same >21845 return-0 arm; buf[21846] holds
  max index 21845. New work <= old work on ALL inputs (bench
  high-k: 1 capped prefix-scan vs 1 full scan; low-k: 1 vs 2).
- Mechanism proven by profile: fused-PGO e05tx layouts 18%-><1%
  (gone from table), u19 0 mentions. Fused-default e05tx:
  structure preserved (parse 21.3/slot 14.6/k2 15.5), layouts
  negligible. Default disasm differs (expected); work-dominance
  argues no-regress (default A/B not owed under SINGLE-n70;
  profile sanity + dominance cited).
- 12/12 IDENT: default-new==base + PGO-new==base (all e00/e01/
  e05/e09 x text/mixed/zeros).
- Cold 6 sites (wants/emits/mn) untouched: 0 bench hits (PGO
  graph + rig C). Follow-up, not this lane.

## 4. bar math (ceiling vs >=10% structural implement-bar)

| item | ceiling | cells | verdict |
| u19-fuse (PGO) | ~15% PGO-enc | 5 caveats | GATED-PENDING-SLOT (n=70 owed) |
| u19-fuse (default) | ~1% | - | no-op (already optimal) |
| P1-fine | 0 bench | - | KILL (P0 6/6) |
| split2-skip | ~2-3% | whale | PARK (<bar, needs purity proof) |
| S2-fuse | 1-3% real | e01 NO-CLAIM | PARK (u27 run-verdict unfusable) |
| S2-row K4 | +3-6% | e01 NO-CLAIM | PARK (<bar) |
| k2-rule | 0 (minimal) | e05 NO-CLAIM | CLOSED (C1+C2 first-hand) |
| qlink-del | ~1-1.5% | e09 | ROUTED (bench-proof green; ship=finder freebie) |
| E3/tc/W9/cap | 0 | - | KILL/PARK stands |
| ALIGN | moot | - | PARK (mod32 already 0) |

## 5. consumed / mailbox

- HINT-P15-TRIAGE (routing: close owns WINS remainder; E1 kill,
  store CLOSED, MICRO parks). HINT-P15-FIXPT (P0 context; P1
  scoped-to-zero here). HINT-P14-STRUCT (S1/S2 context, park
  bars used). ANSWER-p14-struct-1 + ANSWER-p14-f2sites-1 +
  ANSWER-p13-spanfuse-1 (store CLOSED, no re-bed).
- LANE-P15-PACK (pack scope respected; want-chain handoff noted;
  u27 theirs-pick, h6 mine-counted in chain 13.6%).
- LANE-P15-PARSE (P1-fine + k2 routed from parse Qs; P0 census
  corroborated: fires 6/6 bench here).
- LANE-P15-CLOSE (beds re-run on merged tree: E3/S2/ALIGN/tc/W9;
  all verdicts stand with fresh numbers; bed_patch2 verbatim).
- PARTIAL-p16-finder (FIRST slot profiling; territory split:
  catchup/slot/memset theirs, no double-bed).
- Filed: QUESTION-p16-close-1 (k2 rule), -2 (qlink proof),
  -3 (C1/C2 report + close-confirm). Consumed: ANSWER-p16-close-1
  (span=len rule + C1/C2 design; p15-parse-2 pointer corrected),
  ANSWER-p16-close-2 (qlink 2-reader audit + B-QLINKDEAD design),
  ANSWER-p16-close-3 (k2 triple-locked CLOSE: span=len-peekbit exact
  to 2 decimals both cells, 0-outside, B-SPANTUNC expect-close run
  skipped below-bar). Polls: open/bed/impl/gate/D/E/A3/final (3/3
  answers consumed; Q3 confirm = ANSWER-3).
- Claim filed (THIRD slot), removed at close. No push.

## 6. gates (Air, oracle 24/24 IDENT sha 1e627ce5) ALL GREEN

- FULL 57904: base 91 = new 91 (shards 0/0/17/13/24/11/17/9 =
  p14 exactly), cmp-batt NEW=0 FIXED=0 row-level.
- Holdout 3008: 3=3 NEW=0. Fresh 2000-2003 3008: 9=9 NEW=0.
  TOTAL NEW=0 FIXED=0 (cmp-batt.txt; local repro EXACT).
- Units 1076/0 x4 (base+new, default+scalar, rc=0 all).
- Smoke: 12/12 OK + 99 smalls, SMOKE-DONE fail=0.
- 12/12 IDENT (default-new==base, PGO-new==base) x2 builds.

## 7. timing (Air slot3: NEVER OPENED, handoff filed)

- Wave stalled: finder BLOCKED-TOOL-OUTAGE (their PARTIAL) ->
  pack SLOT2-PENDING on finder slot-done -> slot3 never opened.
  No timing taken (STRICTLY SERIAL: no out-of-order slot).
- SLOT HANDOFF (continuation/next wave, when pack slot-done +
  Air quiet): rebuild (~10 min, scratch was removed per scheme):
  git-archive ad7feace -> /tmp/p16slot/ ; apply impl_p16_u19fuse.py
  to a port-new copy (== branch eb3d5209, md5 38721288...eae);
  make bench (base) + make pgo (new, stock L0_BOOST=200);
  12/12 ident re-verify; then slot.sh smoke (fail-fast) +
  slot.sh n70 (RUNS=10 REPS=7, new-PGO vs base-default) +
  cmp.py verdicts. SHIP iff >=1 caveat flips/closes + 0 slower.
- Pre-staged slot.sh in this dir (paths /tmp/p16close/*; adjust
  to rebuild dir). Oracle re-gate 24/24 before batteries if the
  tree is rebuilt (pins in this dir).

## 8. provenance / Air protocol

- Base ad7feace (tgz md5 5134f30e, 607MB) via git-archive;
  Air checkout ed9443a8 verified clean BEFORE + AFTER,
  never switched.
- Builds (0 warnings all): base port_cli/bench/oracle_probe,
  PGO stock/nb/ai/new, bed A/B/C/D/D2/E/ENULL, align, new
  default/bench. Timestamp-race sleep+touch used throughout.
- Air residue: NONE (all /tmp/p16close* + tarball REMOVED at
  close; air-state.log kept here).
- Branch lanes/p16-close, local-only, never pushed. Commits:
  eb3d5209 implement + beds/evidence/gates commits (log in
  PROVENANCE below).
- This dir: LANE + bed_p16{a,b,c,d,d2,e,e_null}.py +
  impl_p16a_u19.py (KILLED always_inline) + impl_p16_u19fuse.py
  + oraclegate.py + oracle-air.pinned + run_prof.sh +
  prof_harness.c + batt.sh/jobs-full/jobs-hf/cmp-batt.py +
  slot.sh/smoke.sh/unit-close.sh + batt-full/hf.log + ev/
  (20 shards, vectors excluded) + cmp-batt.txt + unit-*.log
  x4 + smoke.log + build-al1.log + bed{A,B2,C,D,E}.txt +
  d2-{tx,mx}.txt (C1 join inputs) + u19micro.c + air-state.log +
  prof/ (6 cells) + prof-pgo/ (mechanism series).
