# GAPF3 — finder-micromodel census+trace battery (FINAL)

266 cells (251 black-box mok=1 term=1 + 15 lldb on MOK-verified corpora),
6 waves (A84/B19/C42/D33/E45/F43), host macOS 27.0 26A428, oracle
dlopen("/usr/lib/libcompression.dylib") (cache-resolved, no on-disk file).
Selectors live: E00/E01/E05/E09 only (E02-E04,E06-E08,E0A-E0F enc=0, C5).
Scratch: E05 enc/dec = 1388428/65536; E00 = 323468/65536; E01 = 1372044;
E09 = 8728460. Determinism: byte-identical reruns (W0, COLD x3, c4≡a2m).
Names-only from GAPTABLE (CR bodies never opened). Predictions pre-committed
per wave (WAVE_*_PRED.md); logs WAVE_*_LOG.md; harness gapf3_probe.c + g3.py.

## Per-item verdicts + evidence (gap-table order)

head-miss CLOSED: no miss. a1m Δ=162 (4100 C t3/d2 vs 4262 R). 1B-kill
  lesson: splits match (Δ~3B = extra-token cost); full-kills mandatory.
lottery-odds CLOSED-behavioral: rates L32-near 16/24 (halves 8/12+8/12);
  far-dense L5/L6/L7/L9/L32 = 9%/28%/65%/56%/67% (Δd exact); L32-NEW gap
  sweep FLAT 100% (40/40 @2K/8K/32K/128K, Δ≈1200); L64-REP 100% @100K/1M
  (Δ≈2440). Vector [1,1,1,1,1,0,0,1] (LOCALIZER, Δ_i +23..+29/0/0);
  per-query INDEPENDENT (kill-missed = clean-NOOP, Δ additive); reseed→same
  (not context); swap→position-5 (not needle-hash); shift→index-5,6
  (RHYTHM TTTTTMMT, not absolute-zone; ko6-noop kills zone). Suppression:
  killing taker enables +1 (d6→7). Mechanism OPEN (skip-counter? lazy-state?
  next: 16q-vector + spacing-varied).
short-query CLOSED: floor far-field = 5 (L2/3/4: 0; L5: 9%+); ladder
  L5/L6/L9 = .09/.28/.56 (d=37/112/223 of 399); near (D112 rep-chain) L6
  100% (Δ2158); Q-context floor 3 (aq-L2 d0/293 → aq-L3 d2/299; L∈[3,16]
  identical counts). 02-min9 = ECONOMIC (single-match net-gain), not
  findability. 6B/4B/3B hashes consistent (L6/L5/L3-Q floors).
N>64 CLOSED: 80/80 identical 64B via rep-chain (Δ4756, t86, d3). No cap.
dist-values CLOSED: eviction-free Q-carrier 100/100 to 16M (block3 d=100
  vs kill d0; Δ=-712 INVERTED = greedy hurt-takes). Window flat (02-S4.2.c
  mechanism: finder finds all; parser gates).
Q1-skip CLOSED: skip=1 for match reachability (4/4 L32 takes at gaps
  k=1,2,4,8,16,32; no skip-after-take). k=8 bonus: spacing-equality →
  constant-D → rep-chain (d=1, t=5).
cap-model/band CLOSED: ds1=16826 const x3 sizes (block1 bytes identical);
  ds2=33764 const x2; progression 16826/33764/62748 ≈ doubling (02-S5.4).
  Periodic-64: single-C to 100KB (t=1: budget in encoded bytes). Random: R.
guard-3 CLOSED: decode-output write sites: 5 (even) / 3 (odd), 60/60 each.
  Guard-3 = __text+0xb0b4 (3rd by appearance). Dominant +0xaea8 82%.
  +0xadb0 offset-0-only; +0x34f8 6-7/60 (shared w/ encode F2); +0xaf64 x1.
T4-rare OPEN-data: L5-99q→53; halves 34+41=75>53 (non-additive); shift+1
  53→56 (stable, chaos-dead); 2q→0 (density-enables); s224 40/63; s448
  drowns. Model: multi-window survival + density + rhythm (see lottery).
B-trigger CLOSED: split-flip ∈ (16827,16835] (8B window); block1 ds=16826
  bytes-identical iff input continues; nb=1 ds=n below flip (fuzzy stop).
index-derivation CLOSED: ib formula + lane parse verified 2/2 (acgt ib8
  lanes max202 pred8✓; mixed ib7 max115 pred7✓); qrun region=0.
D-A-sites CLOSED: 8 per-u32 decode-scratch writers __text+0xa9fc:+0x30:
  +0xab50 (span 0x150); qrun-control: only +0 via +0x3604. NULL-scratch
  lesson (x4=0; explicit-scratch mode added).
L8-anomaly CLOSED: no anomaly. E08=0; only E00/E01/E05/E09 nonzero (x2
  inputs). E01=28355 vs E05=E09=28343 (dense); all-4102 (random).
d64-gap1 CLOSED: halves taken @pos5000 (Δ56, t+2/d+1 = same-D rep ✓).
  D64 fine, abut fine; C6-miss = EARLY-POSITION miss-zone (~1100 miss vs
  5000 take, same D64/L32), not D/abut.
selection-traps CLOSED: no near/far preference (Δ32≈31); +1B dist-cost
  (sb5-vs-sb8 ✓); super-additive both-input (+89 = query+head-head).
  distinct-far ≈100% (64/63, 63/63) vs chained-same-near 40%/24%/~0%
  (s128/s256/s512+; same-content-near SUPPRESSED, mechanism OPEN;
  A6-tension: L6-chain 100% vs L64-chain 40%).
FRSF/FRSF4 CLOSED: block-local C/R; all-C to s4096; mixed RC @s8192+
  (first-R); stream-all-R ⟺ takes≈0 (s16384: 40893<40960 keeps C+R).
  C-block-with-d=0 exists. (FRSF4 = 4th-decade boundary pkt, same rule.)
DSYML-55/63/71 CLOSED-data: enc 6014/6214/6413 monotone (+92..115B over H);
  E00<E05 by 34 (hurt-takes); E09≡E05 byte-equal. L3-spurious seed-variant
  d∈{0,1,19,28} (L3col≈140 const, L5col=0) vs L3-planted 0/800 (even+odd;
  parity-dead) → 3B-path context-gated (Q/A63 take, A256 reject). Mech OPEN.
BNDPO-L3/L4 CLOSED (pivot: L3/L4 selectors DEAD per C5; live-level
  boundary needles): straddle@16826 taken (Δ156); ds1 16826→16973 (+147).
H1@L8 CLOSED: tok-mode RAW @counts 10,11,12,13 → HUF @14. Single-step
  boundary (13,14]: S5.5-test-3 (≤10) + test-4 (11-13 RAW, 14 HUF).
L3-needle CLOSED (L1 fast-path): E01 takes L200@D4K (Δ193, t+1/d+1);
  E01-kill ≡ E05-kill byte-equal (11753).
E01-parse-body CLOSED: find-parity L32-near (d=16=16, block1 identical,
  block2 ±11B, totals 28355/28343). E01 scratch +0x30/+0xC0 = 0/0
  (lldb hitret=1 confirmed). E00 = input-derived (near24 0x2def1f983f5a8
  x2; qrun 0x9090009000900/0x808080808080800); CRC32-excluded;
  INFERRED-weak: hash-table state. Regs x5/x4/x3 ✓. Step-over lesson.
L5-take/decoy CLOSED-data: 1gap-L20x2: 0; 3gap-L20x4: +1/d+1 (Δ17).
  Density-enables; skip-over-head model.
mod-pattern CLOSED-data: per8 36B / per64 97B (t1/d1/L8/L64, single-match).
  Q-run-asymmetry (t1/d0 literals) → F1.
eviction-fit CLOSED: capacity-eviction REJECTED (flat 100% to 128K NEW /
  1M REP). L5: ~50% in-block1 + terminal-zone miss; 0% in-situ-late
  (4B-path LOAD SHUTOFF); fresh-takeable (inversion Δ=+171). R-HIDES-
  TAKES x5: kill-compare REQUIRES C; inverted-Δ = hurt signature.
HUFFMAN-mode-matrix CLOSED-data: E01 all-HUF 0x492 (t500/d433, 1295B);
  E05 0x412 (t804/d771, 1437B); E09 0x412 (t760/d736, 1419B). Modes NOT
  level-independent (E01 len-HUF≠RAW); takes E01<E09<E05 (E05 over-takes).
tie-full-rule CLOSED-data: exact sb5-tie (D300+D400): Δ118, t+2/d+2
  (query+head-head, both NEW). Break-direction OPEN-by-construction
  (identical needles ⟹ head-head confound; sketch logged).
L9-scan-T4 CLOSED: E09≡E05 on L32-near (byte-identical); E09-L5 d=53
  (+16 over E05-37: +1-search helps SHORT only). L9-dynamic: nil here.
lazy-internals CLOSED-data: encode write sites x20: E05≡E09 (+0xd42c x1
  + +0x34f8 x19). +0x34f8 shared enc/dec.
U4-otherP CLOSED: src-read sites x8: E05 2 (+0xb620/+0xb7b0 4/4);
  E00 1 (+0x3500 x8, disjoint). Read-watch OK.
D00 CLOSED: 1B→7B, empty→1B, exact S2.7 bytes (xxd-verified).
octet-backfill CLOSED: 8/8 mod-8 alignments take (Δd=8, Δ99). No effect.
Q1a/Q1b/Q2/COLD CLOSED-data: Q1a-L7 65% (non-monotone L7>L9; late-
  inversion block2 68%>51% → F1-preemption); Q1b-plus2rep takes (Δ30,
  d+0, t+1 exact); Q2-L10-single takes (d=11); COLD byte-≡ x3.
take-trigger/multi CLOSED: L9-single: E00 R-miss; E01/E05/E09 C-take
  (d=11, ALL byte-identical). Multi: localizer (above) + rep-chains
  (N>64, E4d 40/40, D2c 100%).

## Unresolved list (OPEN, with next probe each)

1. lottery-rhythm mechanism (skip-counter-after-5? lazy-state?): 16q
   vector (period?) + spacing-varied 8q (takes-vs-bytes rhythm?).
2. T4-rare residual (= lottery_FREE-long-tail? L5-load-shutoff constant?):
   4B-path load curve (takes vs table-load direct).
3. same-content-near suppression mechanism (taken-bytes-not-inserted?):
   insert-visibility probe (take-then-query-same-needle timing).
4. L6-chain-vs-L64-chain inversion (100% vs 40%): L-sweep in chains
   (L6/16/32/64 @s128, d/nq each).
5. 3B-path gating rule (Q/A63 take, A256 reject): alphabet-gradient
   (A=4/8/16/32/64/128/256, d each) + E00/E01 matrix.
6. Q-run counts puzzle (L=258 irreconcilable; baseline D1-never-taken):
   token-dump tooling (GAP-07-B2) then recount. → F1.
7. A6-query1-vs-C6b (L6@D4032 takes, L32@D112-early misses): early-miss-
   zone map (pos x D grid, single-query + fillers).
8. tie-break direction (exact-tie): impossible-by-construction for
   identical needles; near-tie (L64-vs-L63 cost-tie?) still open.
9. E00-scratch word semantics (+0x30/+0xC0 patterned-vs-magic):
   table-geometry bridge (GAP-05, not F3).
10. per8/per64 single-match vs S5.3.a-terminal (t=1/d=1: match-1592?):
    token-dump to identify the single token. → F1/S5.3.a wording.
11. ds1-fuzz (flip-window 8B: token-granular stop rule): sub-token
    bisection (1B steps 16827..16835) + budget-spend audit.
12. L7>L9 late-inversion mechanism (lazy-preemption?): +1/+2-content-
    controlled pairs (F1-trap-matrix input).

## Methods locked (for F1/F2/port lanes)

full-region kills (1B-kill splits: Δ~3B); dense planting for short L
(isolated drowns: random→R-fallback); low-entropy carriers isolate
distance (Q: 100% to 16M); E00-marginals = literal-cost control;
R-HIDES-TAKES (kill-compare needs C: distributed fillers; inverted-Δ =
hurt-takes); d-count + t-count primary, Δ secondary; kill-missed =
clean-NOOP check (validates vectors); lldb: re-arm watches (output
written once), explicit scratch (NULL→x4=0), step-over runs callee;
offsets-only (no disasm kept).

## F1 carryovers (parser, out of F3 scope)

greedy hurt-takes (A5n Δ-712 d100; D3 E00<E05-34; E4f2c Δ+171);
Q-run D1-never-taken vs periodic-D8/D64-taken; baseline-Q-as-literals
(t1); L-lazy-preemption (L7>L9 late); suppression (ko4 d6→7);
E05-over-takes-ACGT (804 vs E01-500); terminal-with-new-dist? (per8 t1d1).
