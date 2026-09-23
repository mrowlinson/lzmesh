# ENCPERF3 — T1/T2 exact forms + port decision (clean-room black-box)

Style: terse fragments. Numbers first. Verdict per cell. Full sha/walks in
matrices/*.csv + logs/*.log; bytes in out/*.bin; inputs in inputs/*.bin.
Provenance: own harness (`ep3.c`, built here) dlopening Apple
`/usr/lib/libcompression.dylib`; `clock_gettime` timing; own container walk
(`walk3.py`, S2 grammar from allowed spec window); own full Huffman-lane decoder
(`hdec3.py`, S3.3-S3.12 — replay PROVEN byte-exact vs input on all 86 matrix
cells x2 levels = 172/172 plus ~30 ad-hoc, zero FAIL); own diff (`diff_tok3.py`,
first-diverging-token per block, split-shift aware); own generators (all content
embedded below, seeds noted). No Apple code read. No LZMESH-doc search
(allow-list windows only, read_file). No sibling reads except ENCPERF2.md
windows. No disassembly, no symbols. No commits.

Host: macOS 27.0 arm64. Dylib: /usr/lib/libcompression.dylib.
Harness: `ep3 <sel> <in> <out> [trials]`; 1 warmup + N timed; min/med/mean/max;
roundtrip check (rt=1 all cells). Sels: e05 (L5), e09 (L9) only. Trials=7 default.
Caveat: gain_txt matrix INVALID (gen bug wrote `b` not `o`: 10 files all
byte-identical to g_a8_s19; 0 new info; excluded from analysis; 77 unique matrix
cells remain). Text-family gain data comes from depth + seeddep instead.

## (a) T1 EXACT FORM — p+1 deferral depth + gain threshold

### Depth sweep: p+1 vs p+2 vs p+3 (period filler, IDENT base, unique 0x80+ plants)

Plants: weak W len9 at Qw=2000 (d4000 from P=6000); strong S len40 at Qs=4000;
query at P with weak at p, strong at p+k. Period filler (0..63) disjoint from
plants (0x80+), stable IDENT base (pile 18/18 IDENT). Token bytes = raw + decoded.

| cell | P layout | E05 t@P | E09 t@P | verdict |
|---|---|---|---|---|
| p1ctrl (k=1) | 0x60 + S40 | t8 raw=0x7f lr1 ND d2001 len40 | SAME | IDENT DEFERRAL (both defer) |
| p2hash (k=2) | 0x80,0x81 + S40 | t8 raw=0x27 lr0 ND d4000 len9; t9 raw=0x3f lr0 ND d2002 len33 | SAME | IDENT NO-DEFERRAL (both take weak) |
| p3hash (k=3) | 0x70,0x71,0x72 + S40 | t8 raw=0x27 lr0 ND d4000 len9; t9 raw=0x3f lr0 ND d2003 len34 | SAME | IDENT NO-DEFERRAL |

Sizes: p1ctrl 180v180, p2hash 185v185, p3hash 186v186. Replay True/True all.
p1ctrl positive control: gain +31 len (9->40) triggers p+1 deferral in BOTH levels
(lr1, raw 0x7f). Method works. p2/p3: same-magnitude gains (+31/+32 len) IGNORED —
both take weak len9 (raw 0x27), strong remainder follows (len33/34). Neither L5 nor
L9 defers to p+2 hashed or p+3. Depth = p+1 ONLY (hashed). p+2 rep0 (S5.8 step 7)
untested here (no engineered rep cell; 0/42 wild +2 — see U9).

Wild census (all logs, blk0+blk1 firstdiffs, n=42): lr_delta +1:35, +0:3, -1:3,
-5:1, +2:0, +3:0. Zero +2/+3 in wild (a4/a8/a16/a32/text/code/l6seed). P2:26 in
naive index-aligned cascade census (a8) are offset-desync artifacts post-divergence,
not true deferrals (token indices misaligned after first diff; input offsets differ).

### Gain threshold: min gain triggering p+1 (weak len9 d4000 fixed, period base)

Length ladder (strong d2001 fixed, len L varies; token at P=6000):

| L | E05 t@P (E09 SAME, all IDENT) | take? |
|---|---|---|
| 09 | raw=0x27 lr0 ND d4000 len9 | KEEP weak |
| 10 | raw=0x68 lr1 ND d2001 len10 | DEFER |
| 11 | raw=0x69 lr1 ND d2001 len11 | DEFER |
| 12 | raw=0x6a lr1 ND d2001 len12 | DEFER |
| 14 | raw=0x6c lr1 ND d2001 len14 | DEFER |
| 16 | raw=0x6e lr1 ND d2001 len16 | DEFER |

Flip between L9 and L10. +1 len (with 1-bit distance saving 4000->2001) suffices.
Same-len (L9) with 1-bit saving keeps. Both levels flip together (unique pattern,
single probe finds it; no divergence). Threshold is lazy cost-model, not T1-divergence.

Distance ladder (same len9 both, weak d4000, strong d varies; token at P by offset):

| strong d | bits saved (12->b) | t@P | take? |
|---|---|---|---|
| 2001 (b11) | 1 | raw=0x27 lr0 d4000 len9 | KEEP |
| 1001 (b10) | 2 | raw=0x27 lr0 d4000 len9 | KEEP |
| 501 (b9) | 3 | raw=0x27 lr0 d4000 len9 | KEEP |
| 101 (b7) | 5 | raw=0x67 lr1 ND d101 len9 | DEFER |
| 9 | — | INVALID (Qs=5992 plant overwritten by P=6000: strong corrupted to len8 < weak len9, correctly keeps; construction flaw, exclude) |

Same-len threshold in (3,5] bits. Take iff gain > 4 (consistent with S5.8.a +4
penalty). Fit: take p+1 iff 4*(len1-len0) + (bitlen(d0)-bitlen(d1)) > 4. Checks:
L10: 4*1+1=5>4 defer. L09/D2001: 0+1=1 keep. D101: 0+5=5 defer. D501: 0+3=3 keep.

Wild M1 min margins (gain_a8 14 clean M1, all E05 len3; token bytes in App.A):
same-len takes need +6-7 bits (s01 d367->d5 raw 0x21->0x61; s02 d250->d2 raw
0xe1->0xe1 lr6->7); +1 len takes with cheaper/similar d (11 cases, e.g. s08
raw 0xa1 lr2 d163 len3 -> raw 0xe2 lr3 d13 len4); +2 len takes even if farther
(s04 d102->d225 len3->5 raw 0xa1->0xe3; s10 d228->d250 len3->5). No wild take below
fit threshold (min wild diff: s01 0+6=6>4). E05 len3 ND in all 14 — see FINDING below.

FINDING (spec contradiction): encoder emits fresh-distance (ND) matches of len3
routinely (14/14 wild M1 E05 side len3 ND, e.g. raw 0x21/0x61/0xa1/e1 with nd=1
len3; replay-proven). S3.9.c claims "never selects a fresh-distance match shorter
than 9". Falsified on L5/L9 alpha8/text. Either S3.9.c is level-specific (L1?) or
wrong. Needs spec-side review (U11). Does not affect T1/T2 thresholds (relative
gains hold regardless of absolute min).

## (b) T2 LOTTERY — first-hit/table determinism, seed dependence, winner rule

### Determinism: same input 10x E09 (1 trial each, sha256 full bytes)

| input | out size x10 | sha256 (10/10 identical?) | verdict |
|---|---|---|---|
| smoke_a8_4k (T1 cell) | 1974 x10 | a20e4954...1387c44ed7 (10/10) | DETERMINISTIC |
| t_pile_P1_K4_sp2000 (pile-up) | 168 x10 | 6ab581bf...2d11768 (10/10) | DETERMINISTIC |
| t2_l6guess (M2 cell) | 9855 x10 | 36a94cf8...bdbb56d49 (10/10) | DETERMINISTIC |

Lottery is deterministic (same winner 10x), not random. State-dependent (seed/filler),
not stochastic. Matches ENCPERF2 determinism (G1.DETERMINISTIC).

### Seed/state dependence: filler-seed sweep (l6seed structure fixed, mixed/text seeds +10/step; 64K; 2 blocks)

| seed | E05vE09 | delta | blk0 firstdiff (raw + decoded) | class |
|---|---|---|---|---|
| s0 | 9853v9855 | +2 | t1362 raw 0x28 lr0 ND d129 len10 vs 0x28 lr0 ND d11 len10 | M2 |
| s1 | 9869v9861 | -8 | t1229 raw 0x24 lr0 ND d36 len6 vs 0x24 lr0 ND d21 len6 [SPLIT-SHIFT 50700v50694] | M2 |
| s2 | 9860v9852 | -8 | t1422 raw 0x27 lr0 ND d462 len9 vs 0x27 lr0 ND d10 len9 [SPLIT 50754v50757] | M2 |
| s3 | 9873v9874 | +1 | t2988 raw 0x25 lr0 ND d12451 len7 vs 0x68 lr1 ND d12858 len10 [SPLIT] | M1 |
| s4 | 9827v9825 | -2 | t1236 raw 0x23 lr0 ND d45 len5 vs 0x23 lr0 ND d11 len5 [SPLIT] | M2 |
| s5 | 9697v9697 | 0 | t1513 raw 0x68 lr1 ND d6 len10 vs 0x29 lr0 ND d6 len11 [SPLIT] | OTHER (same d, E09 earlier+longer) |

6/6 DIFFER. Winner flips with filler seed (different d pairs, different classes
M2/M2/M2/M1/M2/OTHER, deltas +2/-8/-8/+1/-2/0). s5 delta 0 but bytes differ (split
shift 50760v50751; same-size-differ-bytes). Filler seed controls which table wins
(via chain occupancy / bucket pile-ups). Confirms state dependence.

### Table-identity rule: pile-up K/pattern/spacing (period filler, IDENT base, 18 cells ALL IDENT)

Plants: K copies of 16B pattern P at spacing sp from 1000, query at 1000+K*sp+1000.
Patterns P1=ABCDEFGH12345678, P2=ZYXWVUTS87654321, P3=0x80..0x8F. All 18 IDENT
(E05==E09 bytes; period filler too clean to diverge). Winners (query token, E05==E09):

| K | sp | copies at | query at | winner d (->pos) | which copy? | P1/P2/P3 same? |
|---|---|---|---|---|---|---|
| 2 | 1000 | 1000,2000 | 4000 | 2000 (->2000) | nearest (most recent) | yes |
| 2 | 2000 | 1000,3000 | 6000 | 3000 (->3000) | nearest | yes |
| 4 | 1000 | 1000..4000 | 6000 | 4000 (->2000) | SECOND copy | yes |
| 4 | 2000 | 1000,3000,5000,7000 | 10000 | 7000 (->3000) | SECOND copy | yes |
| 8 | 1000 | 1000..8000 | 10000 | 8000 (->2000, len1000 = plant+trailing period) | SECOND copy | yes |
| 8 | 2000 | 1000..15000 | 18000 | 15000 (->3000) | SECOND copy | yes |

Token bytes (example K4 sp2000 E05==E09): t5 raw 0x2e lr0 ND d2000 len16 (2nd copy);
t9/t13 raw 0x17 lr0 rep2 d2000 len16 (3rd/4th via rep); t17 raw 0x2e lr0 ND d7000
len16 (query -> 2nd copy). K8 sp1000 query t33 raw 0x3f lr0 ND d8000 len1000.
Rule: K=2 -> most recent (nearest) wins. K>=4 -> SECOND copy wins (positional,
not nearest, not oldest, not hash-value-dependent: P1/P2/P3 identical winners
despite different hashes). Both levels agree on clean filler. Divergence (T2 M2 in
wild: d129v11, d36v21, d462v10, d45v11 — same lr/len, different d) needs noisy
filler perturbing chains differently per table width (2^18 vs 2^21 -> different
bucket assignment / retention). Hash function + chain order + eviction still
unresolved (U1); winner rule above constrains any candidate (must predict 2nd-copy
for K>=4, nearest for K=2, pattern-independent).

Rep-vs-newdist adjacent (wild s5 OTHER, F015-like): same d6 both, E05 lr1 len10 vs
E09 lr0 len11 (E09 matches earlier + longer at same distance). Not a table tie —
parse-position tie (E05 emits 1 lit first). Separate from first-hit.

## (c) INTERACTION — cells where BOTH fire

Wild co-occurrence confounded by cascade. Index-aligned per-token census (same-split
blocks only; token i vs token i) on 6 cells:

| cell | first | full census (index-aligned) |
|---|---|---|
| g_a8_s08 | M1 t19 0xa1 lr2 d163 len3 -> 0xe2 lr3 d13 len4 | M1:132 M2:783 OTHER:96 P2:26 |
| g_a8_s00 | M2 t12 0x21 lr0 d131 len3 -> 0x21 lr0 d2 len3 | M2:772 M1:158 P2:24 OTHER:98 |
| s_l6seed_s0 | M2 t1362 d129v11 len10 | M2:1 (contained; blk1 IDENT) |
| t2_l6guess | M2 t1362 d129v11 len10 | M2:1 (contained) |
| d_a4_1 | M1 t33 0x21 lr0 d142 len3 -> 0x63 lr1 d7 len5 | M1:210 M2:1040 P2:5 OTHER:96 |
| s_l6seed_s3 | M1 (split shift; skipped) | {} (offsets differ) |

P2 (lr+2) in cascade census are offset-desync artifacts (after first diff, token
indices cover different input offsets; lr comparison meaningless), NOT true p+2
deferrals (engineered p+2/p+3 prove absence; wild blk0-first census 0/42 +2/+3).
Post-divergence M1/M2 counts likewise confounded (different p, different state).
Contained singles (l6 M2:1, blk1 IDENT: recent reconverges, splits same) show one
mechanism firing alone with resync. No clean dual-independent cell observed (two
contained diffs with resync between; wild is either single-contained or full
cascade). Engineered singles fire independently (p+1 ladder deferral without M2;
pile-up winners without M1). Both-present wild outcome (a8): cascade without resync
(1000+ token diffs, single block), E09 wins -18..-40 on a8-4K (20/20 negative) but
loses elsewhere (ENCPERF2 +132 tw64K; here depth a16 4/4 REGRESS +6..+17, a4 mixed
-85..+9). Myopic cost model (per-token, ignores Huffman/cascade) explains regress.
Dual-isolation with resync barrier remains unresolved (U10; proposed: two plants
separated by block-boundary-forcing IDENT run or long resync; block splits shift
under divergence, so barrier must be split-stable).

## (d) PORT DECISION — must / cost / when L5-only suffices

MUST implement T1+T2 exactly for byte-identity. Evidence: DIFFER on all match-rich
families (a4 4/4, a8 20/20, a16 4/4, a32 3/4 incl 2 delta-0-byte-diff, l6seed 6/6;
only degenerate (zeros/period/code-IDENT/text-IDENT mixes) stay IDENT). Single-path
port fails byte-identity on every family above. Non-identity port still decodes
(valid LZMESH; all our E05/E09 outputs replay byte-exact to input via independent
decoder), but fails conformance gating (S5.9.b: MUST label, MUST NOT gate).

Cost estimate (algorithm each path must implement):

T1 (p+1 lazy + cost model) — MODERATE. Per position p with match: probe p+1
(L5: single hash lookup + rep0 check; L9: full hashed search = all candidates in
p+1 bucket(s) across three hashes + rep0 check), score both via cost inequality
(fit: score = 4*len - (bitlen(d)+5); take p+1 iff score1 - score0 > 4; plus 39B
take-all, backext <=7, rep penalties +4/+8 per S5.8 — constants need per-clause
validation), defer (emit 1 lit) or take. L9 search cost measured by ENCPERF2 §e:
~+70us fixed (small inputs) + 1.1-1.7x per-match (fires on IDENT too; searching is
the cost, taking is free). Port mirrors that (bucket scan per match position).

T2 (hash table + first-hit) — HIGH (blocked on U1). Table sizes: hash_bits =
floor(log2(size+1))+5 clamped 18 (L5) / 21 (L9) (S5.7.d; size-dependent -> prefix
bytes depend on total size); hash function UNKNOWN (8-byte words per S3.9.c);
chain/insert/evict UNKNOWN (must reproduce: K=2 nearest-wins, K>=4 second-copy-
wins, pattern-independent; off-by-one on runs; adjacent d6v7; far d~32K retention
differences). Deriving hash needs collision forcing (engineered bucket pile-ups
with first-hit readout via our period-filler terminator-probe method) — U1 next.
Without hash, T2 cells (6/6 l6seed, 2/20 a8 M2-first, zeros/runs/far) cannot match.

L5-path-only acceptable WHEN (correctness-vs-identity tradeoff, precisely):
- Correctness (decodes to same bytes): YES, any parse suffices (S5.9.a). L5-only
output is valid LZMESH (replay-proven), decodes on Apple + any conformant decoder.
Use for size/speed-optimized encoder; label clearly (S5.9.b).
- Byte-identity (bytes == Apple per selector): NO. L5-only fails on 49/77 unique
matrix cells (all match-rich). Conformance gating MUST be byte-compare vs Apple
(S5.2.b: parser bugs pass round-trip/fuzz/ratio; only byte-compare catches them).
Mixing L5-only output into Apple-parity test corpus silently voids the gate
(S5.9.b). E09-loses cases (+132 tw64K ENCPERF2, +6..+17 a16 here) prove single-path
ratio reasoning inverts: a port matching only one level mis-predicts the other.
- Decision rule: need Apple's bytes (compat, tests, determinism across implementations)
-> implement both paths exactly. Need a working encoder (product, speed) -> one parse
suffices, label it, gate conformance separately on Apple bytes.

## VERDICT

T1 exact form: p+1 lookahead ONLY (both levels; E05 single-probe, E09 full-search).
No p+2 hashed (engineered +31 gain ignored, weak taken, both levels IDENT), no p+3
(+32 ignored). Gain threshold: take p+1 iff 4*Dlen + Ddistbits > 4 (measured flips:
+1 len +1b defers; same-len +1..3b keeps, +5b defers). p+2 rep0 (S5.8 step 7)
unobserved (0/42 wild; no engineered cell) — may be absent or ultra-rare (U9).
T2 lottery: deterministic (10/10 identical sha x3 inputs), state/seed-dependent
(6/6 flip class/delta/winner on filler-seed sweep), positional winner rule on clean
filler (K=2 nearest, K>=4 second copy, pattern/spacing-independent, both levels
agree); wild divergence (same lr/len, d129v11 etc.) needs noisy filler x table-width
interaction. Hash/chain/evict still unknown (U1). Interact: wild co-occurrence =
cascade without resync (index census invalid post-divergence); no dual-independent
contained cell (U10); myopic cost explains regress. Port: MUST both for identity
(T1 moderate: bucket search + >4 inequality; T2 high: hash+table reverse); L5-only
suffices for correctness (S5.9), never for gating.

## UNRESOLVED

- U1 Hash function + chain order + eviction (M2 internals): winner rule constrained
(positional 2nd-copy K>=4, nearest K=2, pattern-independent) but function not derived.
Next: collision forcing (same 8B word, N copies, varied spacing/order) + first-hit
readout via period-filler probe (query token d); hash-bit sweep (vary input size
across hash_bits steps per S5.7.d, watch winner flip).
- U2 Cost inequality exact (rep penalties, backext, 39B, +5): >4 fit covers ND-vs-ND
p+1 only. Next: rep-vs-new ladders (vary rep len at fixed new; find +4/+8 boundaries);
backext ladder (vary pre-match lit equality 0..8); long-match take-all (vary len
35..45 at fixed p+1 gain).
- U3 Far retention curve (E05-blind/E09-sees boundary ~32K): our unique far plants
(D8K..32K L12/32) all IDENT (no pile-up -> no divergence). Next: far pile-up (K copies
at 30K+ spacing with noisy filler), sweep D 16K..48K + L 5..64.
- U9 p+2 rep0 (S5.8 step 7): 0/42 wild +2; no engineered cell (recent control hard
black-box). Next: set recent via forced ND match (unique plant), then rep candidate
at p+2 (same distance) vs weak new at p; watch lr+2. If still absent after 3+ designs,
conclude step 7 absent in shipping L5/L9 (spec query).
- U10 Dual-independent interact (two contained diffs + resync): none observed (single-
contained or full-cascade only). Next: two plants separated by split-stable IDENT
barrier (long period run? block-boundary forcing via budget?); offset-aligned diff
(replace index-aligned census).
- U11 S3.9.c contradiction (min-match 9 vs observed ND len3): 14/14 wild M1 E05 len3
ND + depth/a4 len3 ND throughout. Next: spec-side review (level-specific? heuristic
misread?); probe L1/L0 min-match (selectors 0xE00/0xE01) to bound claim.
- U4/U5/U6 ENCPERF2 carryovers (L6 count rule, lad2 nested edges, F015 t999 anatomy):
not re-probed here (families differ; seeddep replaces lad2-non-nested partially).
- U7 Second Apple build (R3.41): single-build (host 27.0) throughout. Next: rerun
anchors+flips (ladder/dlad/pile/det cells, all fast <1ms) vs sim/ramdisk when lane
publishes.
- U12 gain_txt matrix invalid (gen bug `b` vs `o`; 10x s19 dup). Excluded. No rerun
(text covered by depth/seeddep; alpha8 gain stands on 20 unique).

## RAW LOG + OUTPUT INDEX

- Matrices (9, 86 rows): matrices/{gain_a8,gain_txt(INVALID dup),pile,seeddep,depth,
depth23,p1ctrl,ladder,dlad}.csv (cols: name,inb,e05_out,sha,min,e09_out,sha,min,
verdict,delta,trat,replay). Unique 77 (minus 9 txt dups).
- Logs: logs/{gain_a8,gain_txt,pile,seeddep,depth,depth23,p1ctrl,ladder,dlad}.log
(raw ep3 + walks + diffs) + per-cell token bytes (firstdiff raw/lr/d/len/class).
- Tools (own, built here): ep3.c + ep3 (`xcrun clang -O2 -o ep3 ep3.c -ldl`),
walk3.py, hdec3.py, diff_tok3.py, run3.py. Inputs: inputs/*.bin (~120 files).
Outputs: out/*.bin (~250 files incl det 10x).
- CLEANROOM-LOG.md (inputs consulted/not-consulted). No commits (probe track).

## App.A — PER-CELL TOKEN BYTES + VERDICT (86 rows; gain_txt 10 = s19 dup, marked *)

| matrix | cell | verdict | delta | sizes | firstdiff token bytes |
|---|---|---|---|---|---|
| depth | d_code_0 | IDENT | 0 | 909v909 | IDENT-TOKENS |
| depth | d_code_1 | IDENT | 0 | 910v910 | IDENT-TOKENS |
| depth | d_code_2 | IDENT | 0 | 950v950 | IDENT-TOKENS |
| depth | d_code_3 | IDENT | 0 | 941v941 | IDENT-TOKENS |
| depth | d_code_4 | IDENT | 0 | 918v918 | IDENT-TOKENS |
| depth | d_code_5 | IDENT | 0 | 942v942 | IDENT-TOKENS |
| depth | d_a16_0 | DIFFER | 8 | 4630v4638 | t48/1670v1656 E05 raw=0x21 lr=0 ND44 d=247 len=3 / E09 raw=0x63 lr=1 ND44 d=713 len=5 class=M1-cand(p+1 |
| depth | d_a16_1 | DIFFER | 17 | 4624v4641 | t218/1681v1668 E05 raw=0xe1 lr=5 ND216 d=1024 len=3 / E09 raw=0xe2 lr=6 ND216 d=514 len=4 class=M1-cand(p+1 |
| depth | d_a16_2 | DIFFER | 12 | 4623v4635 | t96/1684v1662 E05 raw=0xe1 lr=3 ND95 d=226 len=3 / E09 raw=0xe3 lr=4 ND95 d=321 len=5 class=M1-cand(p+1 |
| depth | d_a16_3 | DIFFER | 6 | 4635v4641 | t187/1658v1638 E05 raw=0x61 lr=1 ND179 d=680 len=3 / E09 raw=0xa2 lr=2 ND179 d=267 len=4 class=M1-cand(p+1 |
| depth | d_a32_0 | IDENT | 0 | 5237v5237 | IDENT-TOKENS |
| depth | d_a32_1 | DIFFER | -1 | 5264v5263 | t175/438v438 E05 raw=0xe1 lr=23 ND170 d=2058 len=3 / E09 raw=0xe1 lr=24 ND170 d=19 len=3 class=M1-cand(p+1 |
| depth | d_a32_2 | DIFFER | 0 | 5263v5263 | t159/429v429 E05 raw=0xe1 lr=5 ND158 d=3032 len=3 / E09 raw=0xe1 lr=6 ND158 d=18 len=3 class=M1-cand(p+1 |
| depth | d_a32_3 | DIFFER | 0 | 5257v5257 | t200/412v411 E05 raw=0x21 lr=0 ND198 d=2303 len=3 / E09 raw=0x61 lr=1 ND198 d=12 len=3 class=M1-cand(p+1 |
| depth | d_a4_0 | DIFFER | -24 | 2691v2667 | t22/1441v1399 E05 raw=0x61 lr=1 ND19 d=65 len=3 / E09 raw=0xa2 lr=2 ND19 d=4 len=4 class=M1-cand(p+1 |
| depth | d_a4_1 | DIFFER | -85 | 2714v2629 | t33/1442v1384 E05 raw=0x21 lr=0 ND27 d=142 len=3 / E09 raw=0x63 lr=1 ND27 d=7 len=5 class=M1-cand(p+1 |
| depth | d_a4_2 | DIFFER | -37 | 2668v2631 | t12/1434v1373 E05 raw=0x21 lr=0 ND7 d=24 len=3 / E09 raw=0x63 lr=1 ND7 d=40 len=5 class=M1-cand(p+1 |
| depth | d_a4_3 | DIFFER | 9 | 2660v2669 | t23/1428v1381 E05 raw=0x21 lr=0 ND20 d=73 len=3 / E09 raw=0x62 lr=1 ND20 d=30 len=4 class=M1-cand(p+1 |
| depth23 | t1_p2hash | IDENT | 0 | 185v185 | IDENT-TOKENS |
| depth23 | t1_p3hash | IDENT | 0 | 186v186 | IDENT-TOKENS |
| dlad | t1_dlad_D0009 | IDENT | 0 | 138v138 | IDENT-TOKENS |
| dlad | t1_dlad_D0101 | IDENT | 0 | 143v143 | IDENT-TOKENS |
| dlad | t1_dlad_D0501 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| dlad | t1_dlad_D1001 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| dlad | t1_dlad_D2001 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| gain_a8 | g_a8_4k_s00 | DIFFER | -26 | 2001v1975 | t12/1159v1095 E05 raw=0x21 lr=0 ND11 d=131 len=3 / E09 raw=0x21 lr=0 ND11 d=2 len=3 class=M2-cand(first-hit) |
| gain_a8 | g_a8_4k_s01 | DIFFER | -20 | 2000v1980 | t75/1168v1117 E05 raw=0x21 lr=0 ND68 d=367 len=3 / E09 raw=0x61 lr=1 ND68 d=5 len=3 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s02 | DIFFER | -40 | 2001v1961 | t57/1156v1091 E05 raw=0xe1 lr=6 ND53 d=250 len=3 / E09 raw=0xe1 lr=7 ND53 d=2 len=3 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s03 | DIFFER | -34 | 2002v1968 | t25/1175v1100 E05 raw=0x61 lr=1 ND23 d=42 len=3 / E09 raw=0x21 lr=0 ND23 d=2 len=3 class=OTHER |
| gain_a8 | g_a8_4k_s04 | DIFFER | -29 | 2009v1980 | t29/1171v1110 E05 raw=0xa1 lr=2 ND28 d=102 len=3 / E09 raw=0xe3 lr=3 ND28 d=225 len=5 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s05 | DIFFER | -23 | 1990v1967 | t12/1157v1100 E05 raw=0x62 lr=1 ND8 d=106 len=4 / E09 raw=0x21 lr=0 ND8 d=2 len=3 class=OTHER |
| gain_a8 | g_a8_4k_s06 | DIFFER | -23 | 1995v1972 | t114/1157v1098 E05 raw=0x40 lr=1 rep0 d=22 len=2 / E09 raw=0x21 lr=0 ND108 d=2 len=3 class=OTHER |
| gain_a8 | g_a8_4k_s07 | DIFFER | -28 | 1996v1968 | t24/1161v1100 E05 raw=0x61 lr=1 ND23 d=64 len=3 / E09 raw=0xa2 lr=2 ND23 d=52 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s08 | DIFFER | -20 | 1989v1969 | t19/1150v1096 E05 raw=0xa1 lr=2 ND18 d=163 len=3 / E09 raw=0xe2 lr=3 ND18 d=13 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s09 | DIFFER | -18 | 1993v1975 | t13/1171v1108 E05 raw=0xe1 lr=6 ND10 d=93 len=3 / E09 raw=0xe2 lr=7 ND10 d=23 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s10 | DIFFER | -31 | 1999v1968 | t43/1172v1105 E05 raw=0xe1 lr=3 ND39 d=228 len=3 / E09 raw=0xe3 lr=4 ND39 d=250 len=5 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s11 | DIFFER | -30 | 2003v1973 | t22/1160v1090 E05 raw=0x61 lr=1 ND20 d=91 len=3 / E09 raw=0xa3 lr=2 ND20 d=40 len=5 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s12 | DIFFER | -26 | 2002v1976 | t96/1166v1097 E05 raw=0x21 lr=0 ND94 d=217 len=3 / E09 raw=0x62 lr=1 ND94 d=91 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s13 | DIFFER | -20 | 1995v1975 | t38/1162v1115 E05 raw=0x21 lr=0 ND38 d=186 len=3 / E09 raw=0x21 lr=0 ND38 d=3 len=3 class=M2-cand(first-hit) |
| gain_a8 | g_a8_4k_s14 | DIFFER | -29 | 2008v1979 | t42/1169v1110 E05 raw=0x61 lr=1 ND36 d=193 len=3 / E09 raw=0xa2 lr=2 ND36 d=64 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s15 | DIFFER | -35 | 2001v1966 | t32/1173v1102 E05 raw=0xe1 lr=5 ND30 d=202 len=3 / E09 raw=0x21 lr=0 ND30 d=2 len=3 class=OTHER |
| gain_a8 | g_a8_4k_s16 | DIFFER | -23 | 1991v1968 | t53/1156v1105 E05 raw=0x21 lr=0 ND49 d=154 len=3 / E09 raw=0x62 lr=1 ND49 d=75 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s17 | DIFFER | -30 | 1994v1964 | t24/1163v1113 E05 raw=0x21 lr=0 ND22 d=74 len=3 / E09 raw=0x62 lr=1 ND22 d=36 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s18 | DIFFER | -25 | 1990v1965 | t78/1169v1099 E05 raw=0x61 lr=1 ND76 d=189 len=3 / E09 raw=0xa2 lr=2 ND76 d=53 len=4 class=M1-cand(p+1 |
| gain_a8 | g_a8_4k_s19 | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s00 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s01 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s02 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s03 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s04 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s05 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s06 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s07 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s08 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| gain_txt | g_txt_4k_s09 * | DIFFER | -29 | 1992v1963 | t106/1160v1105 E05 raw=0x21 lr=0 ND99 d=197 len=3 / E09 raw=0x63 lr=1 ND99 d=90 len=5 class=M1-cand(p+1 |
| ladder | t1_ladder_L09 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| ladder | t1_ladder_L10 | IDENT | 0 | 148v148 | IDENT-TOKENS |
| ladder | t1_ladder_L11 | IDENT | 0 | 150v150 | IDENT-TOKENS |
| ladder | t1_ladder_L12 | IDENT | 0 | 151v151 | IDENT-TOKENS |
| ladder | t1_ladder_L14 | IDENT | 0 | 153v153 | IDENT-TOKENS |
| ladder | t1_ladder_L16 | IDENT | 0 | 155v155 | IDENT-TOKENS |
| p1ctrl | t1_p1ctrl | IDENT | 0 | 180v180 | IDENT-TOKENS |
| pile | t_pile_P1_K2_sp1000 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| pile | t_pile_P1_K2_sp2000 | IDENT | 0 | 147v147 | IDENT-TOKENS |
| pile | t_pile_P1_K4_sp1000 | IDENT | 0 | 167v167 | IDENT-TOKENS |
| pile | t_pile_P1_K4_sp2000 | IDENT | 0 | 168v168 | IDENT-TOKENS |
| pile | t_pile_P1_K8_sp1000 | IDENT | 0 | 183v183 | IDENT-TOKENS |
| pile | t_pile_P1_K8_sp2000 | IDENT | 0 | 185v185 | IDENT-TOKENS |
| pile | t_pile_P2_K2_sp1000 | IDENT | 0 | 152v152 | IDENT-TOKENS |
| pile | t_pile_P2_K2_sp2000 | IDENT | 0 | 152v152 | IDENT-TOKENS |
| pile | t_pile_P2_K4_sp1000 | IDENT | 0 | 175v175 | IDENT-TOKENS |
| pile | t_pile_P2_K4_sp2000 | IDENT | 0 | 175v175 | IDENT-TOKENS |
| pile | t_pile_P2_K8_sp1000 | IDENT | 0 | 190v190 | IDENT-TOKENS |
| pile | t_pile_P2_K8_sp2000 | IDENT | 0 | 190v190 | IDENT-TOKENS |
| pile | t_pile_P3_K2_sp1000 | IDENT | 0 | 152v152 | IDENT-TOKENS |
| pile | t_pile_P3_K2_sp2000 | IDENT | 0 | 152v152 | IDENT-TOKENS |
| pile | t_pile_P3_K4_sp1000 | IDENT | 0 | 175v175 | IDENT-TOKENS |
| pile | t_pile_P3_K4_sp2000 | IDENT | 0 | 175v175 | IDENT-TOKENS |
| pile | t_pile_P3_K8_sp1000 | IDENT | 0 | 190v190 | IDENT-TOKENS |
| pile | t_pile_P3_K8_sp2000 | IDENT | 0 | 190v190 | IDENT-TOKENS |
| seeddep | s_l6seed_s0 | DIFFER | 2 | 9853v9855 | t1362/5618v5618 E05 raw=0x28 lr=0 ND102 d=129 len=10 / E09 raw=0x28 lr=0 ND102 d=11 len=10 class=M2-cand(first-hit) |
| seeddep | s_l6seed_s1 | DIFFER | -8 | 9869v9861 | blocks E05=2 E09=2 sizes 9869v9861 / blk0 STRUCT COMP50700 vs COMP50694 (split shift) / blk1 STRUCT COMP14836 vs COMP14842 (split shift) |
| seeddep | s_l6seed_s2 | DIFFER | -8 | 9860v9852 | blocks E05=2 E09=2 sizes 9860v9852 / blk0 STRUCT COMP50754 vs COMP50757 (split shift) / blk1 STRUCT COMP14782 vs COMP14779 (split shift) |
| seeddep | s_l6seed_s3 | DIFFER | 1 | 9873v9874 | blocks E05=2 E09=2 sizes 9873v9874 / blk0 STRUCT COMP50613 vs COMP50619 (split shift) / blk1 STRUCT COMP14923 vs COMP14917 (split shift) |
| seeddep | s_l6seed_s4 | DIFFER | -2 | 9827v9825 | blocks E05=2 E09=2 sizes 9827v9825 / blk0 STRUCT COMP50679 vs COMP50688 (split shift) / blk1 STRUCT COMP14857 vs COMP14848 (split shift) |
| seeddep | s_l6seed_s5 | DIFFER | 0 | 9697v9697 | blocks E05=2 E09=2 sizes 9697v9697 / blk0 STRUCT COMP50760 vs COMP50751 (split shift) / blk1 STRUCT COMP14776 vs COMP14785 (split shift) |
* = gain_txt invalid dup of g_a8_s19 (gen bug; excluded from analysis).
