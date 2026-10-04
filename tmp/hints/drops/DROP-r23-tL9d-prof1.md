# DROP-r23-tL9d-prof1 (decode shape EXACT + profile x2 corroborated: replay ~30%, huf-sym ~19%, build ~12%, substream ~9%, rev ~2.5%)

lane: r23-tL9d | flagship tL9d-DECODE | base 9a4c6fc0c dec db4ae6b7 | rig: NVME waves/r23-tL9d/shape/bench-deccensus (dec copy + counters, warn0, pins EXACT) + xt/ (decbench-g -O2 -g, xctrace CPU Profiler 2 runs, packs verified + raw deleted same run). PMU CONFIRMd + RELEASEd.

## census text-L9 per decode (EXACT, -n 1)

- blocks: 5 comp 0 raw. modes: tok/lit/dist 5/5 huf; len 1 raw + 3 repeat + 1 huf.
- nsum: tok=32084 len=51 lit=5925 dist=31839 laneby=79066. mallocs=16 (mbytes=69889) frees=16.
- huf: calls=16 metasym=1368 mainsym=69889 builds=32 tabcells=16896 lenssyms=4272.
- sym: unchecked=71208 checked=49 (99.93% unchecked).
- replay: 5 fast 0 eq 0 generic. toks=32084 sel_rep=245 sel_new=31839 (99.2% new).
- lit_f: 0=26481 1=5453 2=103 3=47. dl_extra=51 dl_5b=0.
- lit_take: 0=26481 1-3=5581 gt3=22 (memcpy 190B).
- m_take: 0-3=691 4-8=20530 9-16=10832 gt16=31. dge=32068 call=16.
- match_copy: 16 calls, ALL scalar (dge 0, neon 0).
- suffix: sb0=78 fast=31761 slow=0 (slow leg NEVER fires on corpus).
- len_used=51 dist_used=31839.

## phases (counter-inflated replay; shape only)

- tL9d: fetch ~110K (build ~43K nested) vs replay ~370-640K (noisy, load ~200). gates ~0.
- counters sit ~10x/token in replay vs 1x/sym in huf => replay share overstated; profile is truth.

## profile x2 (decbench-g text-L9 3000reps, load ~200, thin but STABLE)

- run1: 3313 rows, 158 framed. run2: 3193 rows, 176 framed. (empty-backtrace under load, same as R22.)
- leaves run1/run2: replay 46/55, unchecked32 30/34, build 17/23, substream 15/14, rev 5/3, lanes_parse 0/5, encode-resid ~4%, malloc-memmove-memset dust ~2%.
- read: replay ~30% (inline frames recovered via -g), huf family ~45% (sym ~19 + build ~12 + substream ~9 + rev ~2.5 + bits), lanes_parse ~1.5%.

## asm (bed-checked, -O2)

- replay: calls memcpy x4 / memset x2 / getenv x2 (cold NEON leg) / replay_eq x1 only. c16/dist inlined. no per-token calls.
- substream: build x2 + sym_fast x1 (checked tail) only. unchecked32 fully inlined (no label).

## priced next (decode micros, PGO stacks)

- P1 build package (~10% cell): rev-table (rev loop 2.5% -> 1 lookup + shift) + scatter restructure (2560-branch double loop -> 2x256 counting passes) + dead-collision-branch read. bytes-identical tables.
- P2 single-alloc-per-block (16 malloc+free/decode ~70KB): one block malloc + carve; OOM-shape identical (any-fail => reject). helps all levels (L5 16, L1 20 pairs).
- P3 lanes_parse div removal (~1.5%): 7xib div/mod bit loop -> u64 shift/mask extraction.
- P4 replay per-token: hard (loop near-minimal); line-map via dSYM only if P1-P3 short.
- context: tL9d PGO +5.5-6.0 EXACT-touch OV standard-rig, +6.2 SEP under drop-rep1 (matrix-3 replication). code +0.5-1% on PGO likely SEP under BOTH.

## consumes

- DROP-r22-matrix-2-pgo (5.5 anchor) | DROP-r23-matrix-3-methodology (drop-1 rule, +6.2 leg) | DROP-r23-memo-climb1 (malloc ceilings, heap-reuse) | BUS-UP + PMU-CONFIRM/RELEASE (dispatcher).
