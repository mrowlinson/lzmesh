# LANE-P14-F2SITES (p14-f2sites; base 12c845b0; DONE NO-SHIP kill)

STYLE: caveman. wall: black-box + own-source only. slot2 RELEASED (no timing).

## 0. verdicts (numbers first)

- NO-SHIP. L9 store-side load-fusion family CLOSED with data (memo-concurred).
- V1/V2 stand falsified (committed): V1 -10.6%/-10.3%, V2 -3.3%/-3.7% L9 SEP n70.
- V3a span loop-split: KILL, flip needs branch+glue >=3.7% enc = >=3.2 cyc/iter
  over 918K/432K iters; cap 1.1-1.2%/cyc, realistic ~0.5%. Cannot clear bar.
- V3b direct 5B+7B ld32-CSE (only fully-disjoint shape): KILL, bedded ceiling
  0.3% (<=1 L1 load x 257.9K/110.7K fires / 84M/35M cyc) << meas floor 2-3%.
- Direct-full nested strip: EXCLUDED (V1 mechanism: w64 across tc_skip+nostore
  bls, asm-confirmed stock layout). Flood-full: EXCLUDED (same, :12232 call).
- Flood-57-only loop-split (closest): KILL, optimistic +2.5% / realistic ~0-1%
  vs floor >=2-3%; memo-undistinguished ("same fuse pattern"). No slot.
- Skipback: KILL, 0-3.3K iters => ceiling ~0.01%.
- Over-read shapes: ILLEGAL (exact-size malloc, no padding; memo: prejudice).
- Ship tree = base (zero port/ diff; bed patched Air COPY only, never committed).

## 1. bed (Air, oracle-gated, IDENT x2)

- Gate: oracle_probe built on Air from base source; 24/24 vecs
  sha=1e627ce5e114d6d7e8d8096a0a6adeb9d5f902f1e2fc60d124dd486bbe858a05
  (= p13 pin prefix) + byte-IDENT vs s3huff live pin (same venue/day).
- Bed: base vs bed port_cli stdout IDENT 6/6 cells, 2 runs identical counts:
- text256 e09: d=257900/257896/257888/257880 s=918036/0/918036/404/918036/918032
  f=1048540 x4(all legs 100%) k=0/0/0
- mixed128 e09: d=110720/110716/110716/110716 s=432516/0/432516/824/432508/432500
  f=524276/524276/524268/524260 k=3340/3340/3340
- zeros64 e09, text256/mixed128 e05: no L9 store-path activity (I5 L9-only).
- text64 e09: d=71008/71004/70996/70988 s=225548/0/225548/96/225548/225544
  f=262116 x4 k=0/0/0
- FIRSTS: flood census (memo: "sibling maps (not read here)"): f=1.05M/524K/
  262K iters, all legs ~100% => flood EXCEEDS span (memo "less volume" wrong;
  verdict unaffected: kill rests on ceiling+bar, not volume). Joint-5B arm
  fires 404/824/96 (~0.05-0.2%; D5c gate kills it; fusing it pointless).
  Strips ~0 (8-20 iters); d_f7 100%; span skip5 ~4 iters/enc (~0%).
- Key: d_n/f3/f5/f7; s_n/rx/f3/f5joint/f5/f7; f_n/f3/f5/f7; k_n/f5/f7.

## 2. asm (Air -O2 enc-stock.s, base flags)

- direct (51351-51854): 3B loads rel39-40, bl nostore rel96, bl tc_skip
  rel115, 5B ld32+byte rel307-308, 7B ld32 rel390 (+ldrh/byte). V1 dw8 (entry-
  computed) live across BOTH bls => spill/fill structural (stock already
  shows Folded Reloads rel266/281/294). Remaining bls env-parse-once +
  slot-trace (cold, default off); hot 5B->7B fall-through bl-free.
- 5B/7B ld32 NOT CSEd (two ldr w9,[x8] survive) => V3b saves exactly 1 L1
  load/fire (0.3% ceiling §0; realistic ~0.1% as parallel issue).
- Whole file: bl heq/tctr/w9_prev_record = 0/0/0 (all inlined) => span hot
  loop call-free on default path; V2 cost = branch + masks + reg pressure
  (no call spills). bl tc_skip = 2 (direct f3 + flood f3 only).

## 3. ceilings (cycle refs: committed n70 TSVs; M1 3.2GHz)

- text256-e09 10.00MB/s => 26.2ms => 84M cyc; mixed128-e09 12.01MB/s => 35M cyc.
- Meas floor: committed SEP needs |uplift| >=~2-3% (V2 -3.3% SEP; -1.1% OVERLAP
  n70). Ceiling <1% => no SEPARATED verdict possible even if perfect => no slot.
- V3b: 257.9K/84M = 0.31% (mx 110.7K/35M = 0.32%) @1cyc/load (generous).
- V3a: V2 -3.7% + removed(branch+csel); cap 918K/84M = 1.09%/cyc,
  432K/35M = 1.24%/cyc; flip needs >=3.2 cyc/iter from predictable branch +
  folded glue (absurd; realistic ~0.5%) => lands ~-2.5..-3%, still SEP-slower.
- F57: saves <=4 narrow/iter x 1.05M = 4.2M (5.0% @1cyc, optimistic: loads
  were parallel) minus 2 ANDs x 1.05M (2.5%) minus split overhead => +2.5%
  optimistic / ~0-1% realistic; + duplicates f3-verdict body (risk).
- Cross-pos shift-carry: mechanism-DEAD (memo: take-jumps invalidate carry,
  serial chain kills OOO). SIMD/heq: DEAD (HINT-P11-PARSE-NEON P2).
- C2 contrast (why query won, store lost): same have8+ternary SHIPPED +7..23%
  query-side (:11141-11179) with early-exit legs (t1 hits 75.7% => 1 fuse use,
  short-circuit); store-side all 3 chains always execute + stores + call-
  containing verdicts. Site economics, memo-predicted site-sensitivity.

## 4. consumed / mailbox

- Consumed: HINT-P13-SPANFUSE2 (full: S1 site map, S2 CSE, S3 fission, S4
  leftovers) + HINT-P12-SPANFUSE (F1/F2/F3/F4) + p13-spanfuse verdicts/beds
  (V1/V2 n35+n70, F1 cofire 0, F3 moot) + ANSWER-p14-f2sites-1 (family CLOSED,
  V3a/V3b concur, L5 NOT released, route HINT-P14-STRUCT) +
  ANSWER-p13-spanfuse-1 (same verdict).
- QUESTION-p14-f2sites-1 filed 20:23 (pre-bed); both answers landed 20:33,
  read in full before close (polls: open 20:30 none, mid 20:35 two answers,
  final pre-close re-polled).
- Polls: open/mid/final; 2 answers consumed (>=1 bar met).
- NOTE d_n vs memo 386850: different denominator (386850 > 262144B text256 =>
  not per-encode on bench cell; memo S0 pre-D5c/query-denominated). Mine are
  per-encode bench-cell counts, replicated 2x.

## 5. slot / gates / provenance

- Slot: NONE taken (kill; byte gate N/A — no timing claim). PARTIAL-p14-f2sites
  = SLOT-NOT-NEEDED, unblocks struct (third) to sequence after s3huff directly.
- Gates: none owed (tree = base; no ship). Bed validity = oracle gate (§1) +
  6/6 IDENT x2. Units/FULL/holdout/fresh required only to ship.
- Air: base via git-archive md5 648a9d955066ba6b4971cb55adf08b57 (verified both
  ends); checkout @ed9443a8 untouched + clean before/after; scratch
  /tmp/p14f2sites + /tmp/p14f2-bed-* REMOVED at end. No reboot in window
  (up 11:06->11:13+, load 1.4->14.5 s3huff batteries; 0 bench procs at my runs;
  bzfilelist idle). All compiles on Air; local = text/asm inspection only.
- Dev overlapped s3huff dev/units/batteries only; never an active slot (none
  existed during lane: no PARTIAL-p14-* throughout).
- Base 12c845b0; branch lanes/p14-f2sites; this dir: LANE + f2bed.py/bedrun.sh/
  oraclegate.py + patch-bed/build-*.log + oracle-*.log/pinned + bed-run.log +
  enc-stock.s + air-state.log. Claim filed/removed. No push.

## 6. salvage (for parent/memo; not this lane)

- HINT-P14-STRUCT S1 (P11-B want/emit build fusion, +35-45% derived) + S2
  (want-chain census): whole-parse scale, the structural answer (memo route).
- qlink-removal: subsystem removal (~1-2% traffic), needs mechanism proof +
  fresh-proof; follow-up lane. L5 g6: NOT released (memo: inherits V2,
  expected -1..-4%; bed-only at most, no slot).
