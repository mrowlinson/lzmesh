# S34EXACT — second-level fallback trigger exactness [MEASURED + INFERRED]

Trigger: discard loop output iff `sum(block_lens) > input_size` (strict; sum EXCLUDES
terminator ff). Equivalent: `ENC_incl_ff > input+1`. Kept iff sum <= input (ENC <= input+1).
Part A S5.3-step-4 CONFIRMED modulo ff accounting (claim text omits ff; see V1).

## V1. Exact inequality [MEASURED both sides, 2-block + 3-block]

- Kept max (multi): ENC == IN+1 (D=+1, sum==IN). 2-block: 43 cases e00 + 30 each
  e01/e05/e09 (e.g. IN=45000 ENC=45001 R16385>16390+C28615>28610 S=5;
  IN=44650 ENC=44651 C28265>28260 S=5). 3-block R+R+C: IN=78595 ENC=78596
  R16385+R32768+C29442>29432 S3=10 (D=+1), also 78596..78600.
- Discarded min (loop, hidden bl via compressible-prefix/sandwich probe [INFERRED+chain,
  chain validated: probe bl == observed bl on kept controls]):
  2-block seed6 IN=44833: probe bl(28448)=28444 S=4, loop=16390+28444+1=44835=IN+2,
  final single-raw 44839. Kept neighbor IN=44834: C28449>28443 S=6 loop=44834=IN (D=0).
  3-block IN=78594: probe bl(29441)=29432 S3=9, loop=16390+32773+29432+1=78596=IN+2,
  final single-raw 78600. Kept neighbor IN=78595 D=+1.
- No kept multi with D>=+2 anywhere (2-block R+C sweep 12+8x3 seeds x25 IN, max +1;
  3-block R+C+R uniform 100 seeds max D=-2; single-block sweep max D=+1 run22).
  Threshold T=IN+1 (ENC) / T=IN (sum). Adjacent:
  kept +1 (==T) vs discarded loop +2 (>T), 1-byte gap. [MEASURED/INFERRED]
- `discard iff ENC>=IN` FALSIFIED: ENC==IN (D=0) kept (IN=44834, IN=79000).
  `discard iff ENC>IN` FALSIFIED: ENC==IN+1 kept (43+ cases). CONFIRMED:
  discard iff ENC>=IN+2, i.e. iff ENC>IN+1, i.e. iff sum_blocks>IN.

## V2. Comparand verdicts

- vs input (sum>IN): CONFIRMED (V1). [MEASURED+INFERRED]
- vs input+6 (single-raw size, sibling suspicion): FALSIFIED. Discarded loops +2
  (44835 vs 44833; 78596 vs 78594) are <=IN+6 yet discarded; IN+6 rule would keep.
  Sibling observation "multi slightly over input KEPT" TRUE for +1 (kept) but comparand
  wrong (+1, not +6). [MEASURED+INFERRED]
- vs first-block-raw: FALSIFIED. Kept totals (e.g. 44851, 78596) >> first raw block
  (~16390); first-raw rule would discard all kept multis. [MEASURED]
- Single-raw size = IN+6 exactly; fallback payload byte-identical to input
  (rand60k e00, rand100k e05 payload_identity=True). [MEASURED]

## V3. Per-block vs step-4 (two levels, both exist)

- Per-block: keeps compressed iff bl < ds+5 (beats raw block), i.e. S>=-4. Observed
  S=-3 kept per-block (A252 middle C32768>32771; also inside kept final sneg D=-10812
  R+C32771+C26). 757 kept-final compressed blocks all bl<=ds (S<0 rare in finals:
  step 4 usually discards those loops). [MEASURED]
- Step-4 (this task): sum>IN over loop blocks. Fires on marginal mixed (+2: S=4/R+C,
  S3=9/R+R+C), expanding mixed (+9 k1 S=2; +14 A252 R+C32771+R full loop measured
  16390+32771+10852+1=60014), multi-raw (+11 2-block R+R probed; +16 3-block; +21
  4-block 120k consistent). [MEASURED+INFERRED]
- Single-block: max kept D=+1 (run22 IN=22 ENC=23 C22>22 S=0 sum==IN kept, consistent
  with sum>IN, no exempt needed). Single S<0 (sum>IN) discarded by same rule (final
  single-raw; per-block vs step-4 ambiguous for single, behavior same). [MEASURED]

## V4. Level dependence: NONE [MEASURED]

- Flip pairs byte-identical at 0xE00/01/05/09: 44833 SR=1 / 44834 kept D=0 all levels;
  78594 SR=1 / 78595 kept D=+1 (e00+e05 checked, e01/e09 same by random-data identity).
- Max kept multi D=+1 at all four levels (e00:43, e01/e05/e09:30 each, same block bytes).
- Threshold level-independent (random-data levels byte-identical; with-matches levels
  differ in blocks but check is post-loop generic — see OPEN-2).

## V5. Walk verification (own framing, first) [MEASURED]

- 17 corpora x4 selectors = 68 cases, fails=0 (WALK=1, MATCH=1, ff final, no trail).
  Plus 0 bad WALK across all threshold .out TAG lines. Degenerates match S2.7
  (empty->ff; 1B->7B; run21 raw / run22 compressed threshold reproduced all levels).

## Evidence index (files in this dir)

- enc_probe.c (own harness+walk), walk_verify.py/out (V5), sweep_sum.py, insweep.py
  (2-block flip step1: insweep_251_step1.out 44833/44834), hunt_plus1.py
  (hunt_251_e0*.out max+1 all levels), prefixprobe_hidden.out (bl 28444, loop+2),
  probe_3block_flip.out (loop+2), probe_3block_k1.out (+9), probe_a252_full.out +
  sneg_kept.out (S=-3), probe_multiraw.out (+11), sweep_3tun_step1.out (78594/78595),
  shuffle_3block.out (3-block R+C+R max -2/-3), seed3b_100.out, hunt_single.out,
  payload_check.out, final4b.out (120k single-raw).

## OPEN / unresolved

- OPEN-1 per-block min S: -3 observed; -4 allowed by bl<ds+5 but unobserved. Needs
  crafted S=-4 block (marginal). Does not affect step-4 verdict.
- OPEN-2 with-matches levels: threshold pinned on no-match data (levels identical).
  With-matches blocks differ by level but post-loop sum check presumably identical;
  no contradictory case found. Targeted with-matches near-boundary case unbuilt.
- OPEN-3 4-block threshold: 120k A256 single-raw consistent (loop +21 inferred
  multi-raw, unprobed). Pinned for 2/3-block; 4+ assumed same check.
- OPEN-4 code shape: `sum>IN` (pre-ff) vs `ENC>IN+1` (post-ff) behaviorally identical;
  mid-loop abort vs post-loop indistinguishable black-box. Behavior pinned; mechanism open.
- OPEN-5 R+C+R kept +1: not found (max -2, 100 seeds); threshold for 3-block pinned
  via R+R+C pattern (same check). No contradiction.
