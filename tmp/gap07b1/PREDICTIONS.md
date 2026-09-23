# GAP07B1 PREDICTIONS — token-caps fail-side hunt (CR-895-U1)

Status: PREDICTIONS ONLY. Committed before any probe runs.
Host: Darwin 27.0.0 arm64 build 26A428 (uname+sw_vers 2026-09-16).
Spec basis (READ-ALLOW only): 02 S5.4a-e/S5.3/S4.2e/S3.9-3.10/S2.3-2.5, 03 §7, GAPTABLE GAP-07 B1 line.
No probe executed at commit time. Harness not built. No Apple bytes observed this session.

## S5.4c target clause (from 02, lines 889-892)

- Parse stops when pos reaches literal_position + remaining_budget.
- Stop point recomputed after each token, ONLY while token_count < 0x4000 AND length_count < 0x4000.
- Two hard caps keep decoder substream buffers in 64KiB scratch.
- Spend per token (S5.4b): literal_count + length_bytes_emitted + 1, +5 if new_dist.
- Budget (S5.4a): start 0x4000, double per block, cap 0xf3f0 (62448).
- Mirror reject (S5.4d): (len+lit+tok+5*dist)/16 > 0xf40 rejects pre-entropy.
- Decoder scratch (S4.2e): sum(rounded32) + 2576 <= 65536.

## Fail-side hypotheses (mutually exclusive verdicts)

- H1-HARD: parse stops at cap. No block with tok>16384 or len>16384. Max observed exactly 16384. Bisection finds 16383→16384 step, never 16385.
- H2-FREEZE: stop-point frozen at cap, parse coasts to frozen point. Tok/len can exceed 16384 by small overshoot (predict +1..+8). 16385+ observable on dense carriers.
- H3-REJECT: S5.4d/scratch mirror rejects would-be over-cap blocks → raw fallback or early split. Compressed blocks never show 16384; max sits below (predict ≤16300) with raw interleaved at boundary.
- H4-UNREACHABLE: budget always exhausts first. Even densest carriers peak far below cap (predict max tok <8000, max len <8000 across all cells). S5.4c unconfirmable black-box.
- H5-SPLIT: tok and len caps behave differently (one hard, one freeze/unreachable). Verdict splits per counter.
- H6-LEVELDEP: cap behavior differs by selector (E00/E01 vs E05/E09). E.g. E01 hits, E05 never; or E00 trivial (tok<=2).

Prior (pre-probe, low confidence): H2 35%, H1 30%, H4 20%, H5 10%, H3 3%, H6-overlay 40% (orthogonal).
E00 pred: tok<=2/block, len<=10/block, never near cap (lit-only + terminator, S5.7c L0 + S5.3a).
E01 pred: 1.2-2x tokens vs E05 same input (greedy, no lazy merge). Best token hunter.
E05/E09: similar; E09 slightly fewer tokens (better parse/longer matches).
Scale pred: max tok/len grows with block index (budget doubling) then plateaus at 0xf3f0 cap. First block (budget 16384, spend>=1/tok) cannot exceed 16384 toks even in theory; later blocks (32768/62448) can bind cap.

## Spend/scratch arithmetic (bounds, exact)

- Min spend 1/tok (lit0 + lenbytes0 + rep, no newdist). Max toks per budget: B/1. B0=16384 → ≤16384 toks (cap-coincident). B1=32768 → ≤32768 (cap binds at 16384). B2+=62448 → ≤62448 (cap binds).
- Spend 2/tok (lit1 + rep, no escape): B0→≤8192, B1→≤16384 (cap-coincident), B2→≤31224 (cap binds).
- Len bytes per tok: 0,1,2 typical (lit-escape + match-escape); 5/10 if value>=255 (S3.10b). To reach len=16384 need ~8k-16k escaping toks (or fewer with 5B escapes).
- Scratch cap with tok=16384+len=16384: 32768 + lit + dist(4x+1x) + 2576 <=65536 → lit+5xdist(sym+u32) <= ~30192. Feasible only with small lit + few newdist. Rep-heavy, lit-light carriers required.
- S5.4d with tok=len=16384: (32768+lit+5*dist)/16 <=3904 → lit+5*dist <= 29696. Same conclusion.

## Cell matrix (64 cells, ID + generator + selector + size + PRED)

Generators (to implement in runner, deterministic RNG splitmix64):
- PER_N(P,N,B,T,seed): P-byte period pattern (bytes 0..P-1 mod 251), every N bytes splice B RNG bytes. Rep-distance P hunter.
- GAP(L,G,D,R): repeat: L bytes copy from distance D back + G RNG bytes. Dense-match hunter. Total ≈ R*(L+G).
- RND(A,T,seed): uniform alphabet size A.
- LITRUN(R,M,REPS): R RNG bytes + M bytes copy from 4096 back (newdist first, then rep). Length-escape hunter (R>=3 forces lit escape; M>=33 newdist / >=9 rep forces match escape depending).
- TEXT(T,seed): repeated English sentence bytes + seed noise every 512B.
- RUN(V,T): byte V × T (degenerate control).

Parse: own header/footer walk per S2.8/S2.3/S2.5 (tag, ds, bitoff, footoff, flags, tok/len/lit/dist counts). Record per-block + max. Decode via Apple, MOK = memcmp==0.

Global PRED: decode MOK=1 for every cell (Apple encoder output always decodes). No cell returns enc=0 (inputs all in-range, dst sized).

### T1 E05 periodic+noise (12)

- T1-01 PER_N P8 N32 B1 T256K E05: pred nblocks 5-9, maxTok 4k-9k, maxLen 1k-4k, hit16384 N. Rationale B0/B1 limited, spend~2.
- T1-02 PER_N P8 N16 B1 T1M E05: pred nblocks 18-28, maxTok 8k-14k, maxLen 2k-6k, hit N (close). Later blocks bigger budget.
- T1-03 PER_N P8 N16 B1 T4M E05: pred nblocks 70-110, maxTok 10k-16k, maxLen 3k-8k, hit MAYBE (p0.3, first cap candidate).
- T1-04 PER_N P16 N32 B2 T1M E05: pred maxTok 6k-12k, maxLen 2k-5k, hit N.
- T1-05 PER_N P64 N64 B4 T1M E05: pred maxTok 5k-10k, maxLen 2k-6k, hit N.
- T1-06 PER_N P256 N128 B8 T1M E05: pred maxTok 3k-8k, maxLen 2k-6k, hit N (longer P → more newdist cost).
- T1-07 PER_N P1024 N256 B16 T1M E05: pred maxTok 2k-6k, maxLen 1k-5k, hit N.
- T1-08 PER_N P8 N64 B1 T1M E05: pred maxTok 6k-12k (longer matches, fewer toks than N16), hit N.
- T1-09 PER_N P8 N8 B1 T256K E05: pred maxTok 5k-10k (dense noise → short matches, more toks but more lit spend), hit N.
- T1-10 TEXT T1M E05: pred nblocks ~18-25 (≈53K raw/block S2.9c), maxTok 2k-6k, maxLen 1k-4k, hit N.
- T1-11 RND A4 T256K E05: pred maxTok 1k-4k, maxLen 0.5k-3k, hit N.
- T1-12 RUN 'A' T1M E05: pred nblocks 1-3, maxTok ≤5, maxLen ≤10, hit N (degenerate control).

### T2 E01 same carriers (10) — expect more toks than T1

- T2-01 PER_N P8 N32 B1 T256K E01: pred maxTok 5k-11k (>T1-01), hit N.
- T2-02 PER_N P8 N16 B1 T1M E01: pred maxTok 10k-16k (>T1-02), hit MAYBE p0.4.
- T2-03 PER_N P8 N16 B1 T4M E01: pred maxTok 12k-16.5k, hit LIKELY p0.55 (prime cap candidate). If H2, expect 16385-16392 in some block p0.3.
- T2-04 PER_N P16 N32 B2 T1M E01: pred maxTok 7k-13k, hit N/edge.
- T2-05 PER_N P64 N64 B4 T1M E01: pred maxTok 6k-12k, hit N.
- T2-06 PER_N P8 N8 B1 T256K E01: pred maxTok 6k-12k, hit N.
- T2-07 GAP L24 G1 D8 R20000 (~500K) E01: pred maxTok 8k-14k, hit MAYBE p0.3.
- T2-08 GAP L12 G1 D8 R40000 (~520K) E01: pred maxTok 9k-15k, hit MAYBE p0.35 (shorter L → more toks).
- T2-09 TEXT T1M E01: pred maxTok 3k-7k, hit N.
- T2-10 RND A16 T256K E01: pred maxTok 1k-4k, hit N.

### T3 E00 controls (8) — expect tiny tok, tight budget, small blocks

- T3-01 PER_N P8 N16 B1 T256K E00: pred nblocks MANY (small budget-cut blocks), maxTok ≤2, maxLen ≤6, hit N (p0.98).
- T3-02 TEXT T256K E00: pred maxTok ≤2, maxLen ≤6, hit N.
- T3-03 RND A256 T64K E00: pred blocks raw or tiny comp, maxTok ≤2 (if comp), hit N.
- T3-04 RUN 'A' T256K E00: pred nblocks small (highly compressible even lit-only? Huffman lit), maxTok ≤2, hit N.
- T3-05 PER_N P8 N16 B1 T1M E00: pred same as T3-01 scaled, maxTok ≤2, hit N.
- T3-06 GAP L24 G1 D8 R20000 E00: pred maxTok ≤2 (E00 ignores matches), hit N. Key level-dependence cell.
- T3-07 RND A2 T64K E00: pred maxTok ≤2, hit N.
- T3-08 TEXT T64K E00 vs E05 size compare: pred E00 bytes > E05 bytes ≥1.5x (S5.7c ratio), both MOK.

### T4 random alph E05 (6) — low tok controls

- T4-01 RND A2 T1M E05: pred maxTok 2k-6k, maxLen 1k-4k, hit N.
- T4-02 RND A4 T1M E05: pred maxTok 1k-5k, hit N.
- T4-03 RND A16 T1M E05: pred maxTok 0.5k-3k, hit N.
- T4-04 RND A64 T1M E05: pred maxTok 0.2k-2k, hit N (near-incompressible → raw blocks, few comp toks).
- T4-05 RND A256 T1M E05: pred mostly raw blocks, comp maxTok ≤1k if any, hit N.
- T4-06 RND A4 T4M E05: pred scaled T4-02, maxTok 1k-5k, hit N (scale alone without structure does not hit cap).

### T5 dense-match GAP (12)

- T5-01 GAP L32 G1 D16 R15000 (~495K) E05: pred maxTok 6k-12k, hit N.
- T5-02 GAP L16 G1 D16 R30000 (~510K) E05: pred maxTok 8k-14k, hit MAYBE p0.3.
- T5-03 GAP L9 G1 D16 R50000 (~500K) E05: pred maxTok 9k-15k (min-useful-len 9 S3.9c, densest fresh), hit MAYBE p0.35.
- T5-04 GAP L9 G1 D16 R50000 T~500K E01: pred maxTok 10k-16k, hit MAYBE p0.45.
- T5-05 GAP L9 G0 D16 R50000 (~450K) E01: pred FEWER toks than G1 (G0 coalesces into long matches) maxTok 2k-7k, hit N. Anti-coalescence test.
- T5-06 GAP L40 G2 D64 R12000 (~504K) E05: pred maxTok 5k-10k, hit N (long L → fewer toks).
- T5-07 GAP L12 G2 D8 R30000 (~420K) E09: pred maxTok 7k-13k, hit N/edge. E09 ≈ E05.
- T5-08 GAP L12 G1 D8 R120000 (~1.56M) E05: pred maxTok 9k-16k, hit MAYBE p0.4 (scale).
- T5-09 GAP L12 G1 D8 R120000 E01: pred maxTok 11k-16.5k, hit LIKELY p0.5. Cap candidate #2.
- T5-10 GAP L10 G3 D32 R30000 (~390K) E05: pred maxTok 6k-11k, hit N.
- T5-11 PER_N P8 N12 B2 T2M E05: pred maxTok 10k-16k, hit MAYBE p0.4.
- T5-12 PER_N P8 N12 B2 T2M E01: pred maxTok 12k-16.5k, hit LIKELY p0.55. Cap candidate #3.

### T6 length-escape hunters (8)

- T6-01 LITRUN R10 M40 REPS8000 (~400K) E05: pred maxLen 3k-9k, maxTok 3k-8k, len-hit N.
- T6-02 LITRUN R50 M40 REPS6000 (~540K) E05: pred maxLen 4k-10k (every tok lit-escape), hit N.
- T6-03 LITRUN R300 M100 REPS2000 (~800K) E05: pred maxLen 2k-6k (R300 → 5B escape? value 297 ≥255 → 5B per S3.10b, fewer toks fit budget), hit N.
- T6-04 LITRUN R10 M40 REPS8000 E01: pred maxLen 4k-11k (>T6-01), hit N/edge.
- T6-05 LITRUN R10 M200 REPS4000 (~840K) E05: pred maxLen 3k-8k (match-escape too, 2 lenbytes/tok), hit N.
- T6-06 LITRUN R4 M12 REPS20000 (~320K) E01: pred maxLen 6k-13k, maxTok 8k-14k, len-hit MAYBE p0.3.
- T6-07 LITRUN R4 M12 REPS80000 (~1.28M) E01: pred maxLen 8k-16k, len-hit MAYBE p0.4. Len-cap candidate #1.
- T6-08 LITRUN R4 M12 REPS80000 E05: pred maxLen 7k-14k, hit N/edge.

### B bisection + fail-side (8, conditional on max cell)

Procedure (fixed before results): take top-2 maxTok cells + top-1 maxLen cell. For each, bisect total length (or REPS) to approach 16384 from below/above in ±1..±128 steps. Record per-block tok/len at each step. Then single-byte/phase nudges (±1B total, noise-phase shift) for ±1 tok/len resolution. All decode+MOK.

- B-01: topTok#1 × total-sweep 8 pts: pred monotonic tok growth then plateau at 16384 (H1) or 16384+overshoot≤8 (H2) or early split (H3) or plateau far below (H4). MOK all.
- B-02: topTok#1 ±1..±8 fine: pred find 16383 AND 16384 if H1/H2; never 16385 if H1 (p0.9 under H1); 16385+ at least once if H2 (p0.7 under H2).
- B-03: topTok#2 repeat coarse: pred same plateau value ±2 (cap universal, not input-specific).
- B-04: topTok#2 fine ±1: pred same boundary shape as B-02.
- B-05: topLen#1 coarse: pred len plateau at 16384 (H1) or overshoot (H2) or below (H3/H4).
- B-06: topLen#1 fine ±1: pred 16383+16384 both found iff len-cap binds.
- B-07: stop/recompute observable: within bisection, record block raw-size (decoded_size) vs tok/len at boundary. Pred under H2: raw-size keeps growing past cap (coast to frozen stop), toks grow +1..+8 past cap. Under H1: raw-size AND toks freeze together. Under H3: raw-size drops (split/raw) at boundary.
- B-08: E00/E01/E05 same-input triple at boundary input: pred E00 tok≤2 (level-dep), E01 ≥ E05 toks, cap value same across E01/E05/E09 if binds (cap universal).

## Verdict criteria

- CAPS-RULE-H1 if: ≥1 block tok==16384 or len==16384, zero blocks >16384 across ≥60 cells + bisection, 16383 observed, H1 boundary shape in B-07.
- CAPS-RULE-H2 if: ≥1 block >16384 (record max overshoot + distribution), freeze signature in B-07 (raw-size coasts).
- CAPS-RULE-H3 if: no 16384, but raw/split signature locked to would-be-cap inputs + S5.4d arithmetic predicts split.
- NARROWED-H4 if: global max tok AND len both <12000 despite dense+scale carriers; report argmax cells + why caps unreachable (spend math).
- NARROWED-H5/H6 if: split/level evidence meets above per-counter/per-selector.
- Every claim needs pred=meas + bytes (exact enc sizes + footer counts) + transcript (cmd + gitless log hash).

## Checkpoint plan

1. This file (pred deck). 2. Harness + parser build log. 3. T1-T4 run log. 4. T5-T6 run log. 5. B bisection log. 6. GAP07B1.md verdict.
