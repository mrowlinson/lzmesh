# HINT-P23-DIRTY-SEARCH (match-search + early-outs; oracle HOW at 1/9 uops)

SRC: vendor dylib sha256 2067ae85… (1033296 B, iOS-27.0 arm64e, same
binary as dirty-e09) + HOST oracle (macOS 27.0.1 dyld cache,
libcompression 212.0.1.0.0) via own otool/ipsw disasm + xctrace Time
Profiler on own harness. Host-vs-vendor STRUCTURAL IDENTITY verified
(§2) — static transfers. Own corpus (seeded stdlib recipes, §8). No
port/ contact. Box M1 Max 27.0.1, clang 21, ipsw 3.1.666, Ghidra
12.0.4 (pinned + runnable, native symtab sufficed). Box loaded: MINS
are the signal; ratios are the claims. lldb/sample BLOCKED on box
(task-port stall, zero-CPU wedge even on /bin/echo — profiler used
instead). Tags per wall. Counts/sizes/immediates ONLY.

## 0. VERDICTS (P22: HOW 1/9 uops, identical bytes)

V1. TWO ENGINES; LZMESH RUNS THE INLINE ONE (PROFILE-PROVEN). Encode
dispatch feeds TWO engines: an 8012/8028 B single-pass inline engine
(MSH, hot) and a ~13 KB call-heavy optimal-parse + tree-finder engine
(Rav, cold). Time Profiler leaf share on LZMESH e09: MSH 81-88% on
text/alpha16/chainL64; Rav 0 samples on ALL LZMESH beds (5/5 classes).
PMU paradox (131 calls/rep vs static call graph) RESOLVED: the calls
belong to the standby engine. ALL search/early-out behavior below is
MSH unless marked [RAV-STANDBY].
V2. MSH SEARCH = 1 CANDIDATE PER TABLE, ZERO CHAINS (STATIC + PROFILE).
e09/e05 fast path = 13 insn: THREE hash+insert (one 4 B/32-bit lsr20 +
two 8 B/64-bit), single-slot bucket stores (overwrite, no links), NO
compare. Search positions probe ≤3 candidates (one/table): 4 B-tag
gate -> window gate -> 8 B-extend -> bit-scan exact length, all
inline, 0 calls. e01 fast path = 6 insn, ONE hash+insert. Run-skip =
8 insn, NO hash/insert (pure 8 B-advance + compare). Per-position
price: fast ~13 insn, search ~tens, duel ~hundreds — never a call.
V3. MIN-MATCH: e09/e05 = 2, e01 = 3, e00 = SEARCH-FREE (MEASURED).
Len-L-only beds (dist-64, 4096 cands): e09 L1 STORE/rand-rate (346us)
-> L2 COMP +4x time (1396us, taken); e01 L2 untaken (283us, Huffman-
only bytes) -> L3 taken (+550us); e05 = e09 (bytes IDENT -1 B, taken
at 2). e00: 0 MSH samples (Huffman 91% + memcpy: parse ~free, match
source OPEN — possibly Flush-inline).
V4. LEVEL = DISJOINT LOOP BANDS, ALL CALL-FREE (PROFILE). Hot-loop
addr bands (file-relative): e05 LOW, e09 MID, e01 HIGH, zero overlap;
e00 none. Level scaling = WHICH inline legs execute (fast/duel/emit
mix), not finder caps. e01 legs: compact (75/255 insn hottest, 2 muls,
no 6/39 duel compares); e09 legs: full (196-580 insn, 6-12 muls, duel
compares {4,6,39,255}); e05 legs: e09-class (has 6/39/255).
V5. COST = DUEL VOLUME, NOT CANDIDATE COUNT (MEASURED). 16->65536
same-prefix collisions: 3x knee at 256-512 coll (STORE-rate 385us ->
1153us), then FLAT ~1.4-1.6ms (64x more collisions, +0%). Alpha-k
peaks 2.7ms at k=16 (every position ambiguous, ~4 viable each), cliff
5.8x at k=64->128 (matches go rare). Longer common prefix = FEWER
decisions = FASTER (1610->1013us). Periods p=1..4096: flat ~95us
(unambiguous early-out per position, any distance).
V6. STORE VERDICT = POST-PARSE, AFTER FULL HUFFMAN (PROFILE-PROVEN).
rand-256k leaf: Huffman-build 64% (counts 22 + tree + encode 43) +
table-clear 16% + MSH-parse 9% — the decline path builds EVERYTHING
then emits RAW (fo>=ds). 512-collision bed: STORE bytes at COMP-parse
price (1018-1153us). T4 answered: oracle flat across the flip because
the verdict rides the single pass (no recompute); cost class = parse
+ Huffman-build + memcpy emit (~1.4ns/B) + ~8-15us fixed/call.
V7. SPLITS: CONTENT-ADAPTIVE, UNIT 16384, VERDICT PER BLOCK
(MEASURED + STATIC). Head-1k splits at once (-395 B); tail needs ≥2k;
islands earn superlinearly (6k:-302 … 16k:-5526, sub-block islands
dilute into mixed COMP); alternating 16k segs each take own verdict
(~168 kB both orders); pure rand = ONE RAW block (n+6, splits only
where COMP wins). Emit region holds a 0x4000 = 16384 compare (block
unit; prior D0-min 16385 = unit+1 CONFIRMED from inside).
V8. DEGENERATE = TABLE-CLEAR-BOUND (PROFILE). zeros-256k: clear 81%
+ run-skip loop 18% (8 insn, no hash); the ~8 MB touch IS the cost.
e09-only +70us degenerate fixed cost vs e05 (96 vs 26us): mechanism
OPEN (model-init? second attempt?).

## 1. MSH ENGINE STATIC (vendor 8012 B / 1987 insn; host 8028 / 2007)

113-114 loops / 191 fwd / 8 calls (2 bzero + 4 memcpy-class + 2
block-emit: loop + tail shape) / 0 indirect. Op class: 32-bit mult
x21 + 64-bit hash muls, 8 B-compare + bit-scan extend (rbit/clz),
NEON 16 B bulk copy in emit (16 B/iter token move), 12-bit cmp
census {255x12, 39x3, 9x2, 6x3, 5x2, 4x4, 1x11, 0x8} + 64-bit consts
via movk-quads + 0x4000 block-unit cmp + 0xff escape cmps.
Region profiles (host, samples §7): search-region 196 insn/5 loops
(mul6 rbit/clz4 stores13, cmp{0,1,6}, 1 call); parse/duel complex
~580 insn/17 loops (mul12 rbit10 clz14, cmp{0,1,4,6x4,39,255x4}, 0
calls); fast-path 13 insn (mul3, 0 calls, 0 loops); run-skip 8 insn
(0 mul, 0 stores); e01 hottest 75/255 insn (mul2 each, cmp{0,1} /
{0,1,4,255x4}); e05 hottest 294 insn (mul6, cmp{0,1,4,6x2,39,255x4}).
Masks: 32 B-align x9. Flush 2240 B/24 loops; emit-wrap 192 B/0 loops;
Huffman shared (796+1608+~2892 B).

## 2. HOST ~= VENDOR (own ipsw full-image disasm, 105322 lines)

Whole-image census host-vs-vendor: insn +0.36%; direct-calls 1847 vs
1839; indirect 43/10 vs 43/10; rbit 184 = 184; clz 534 = 534; prefetch
18 = 18; sealed-ret 298 = 298. MSH 8028 vs 8012 B (+16); finder sizes
EXACT (316/16/~210/1192/~640). __text +0.3%, __const ~483 KB both.
Query-routine check (standby): 79 insn, same slots, same 332 cap.
Only known delta = F6 +16 KiB scratch skew (init-fold, not engine).
Static transfers host-ward at HIGH confidence.

## 3. PROFILE TABLES (xctrace Time Profiler, own loop harness, e09)

Leaf share (rows, %): text/1525: MSH 83.8 HuffEncode 5.3 clear 5.1
tree 1.7 flush 1.6 counts 1.4. alpha16/1445: MSH 87.8 HuffEnc 4.2
counts 3.2 clear 2.4. chainL64/1716: MSH 81.4 HuffEnc 9.2 counts 4.3
clear 3.2. rand/1429: HuffEnc 42.5 counts 21.9 clear 16.0 MSH 8.7
tree 4.1 memcpy 3.7. zeros/738: clear 80.9 MSH 17.6. e00-text/1447:
HuffEnc 62.7 counts 28.7 tree/flush/memmove 2.3 each, MSH 0. e01-
text/2628: MSH 80.1 HuffEnc 7.9 counts 3.6 flush 3.0 tree 2.8.
e05-text/2276: MSH 88.1. a16e01/2729: MSH 57.3 HuffEnc 24.5 counts
11.9 (Huffman share 3x vs e01-text: near-incompressible emit cost).
MSH-loop fingerprints (share of MSH): text {search-region 33.5,
parse-fam 21.8+12.1, fast-path 17.2, ambig 3.4}; alpha16 {ambig 24.1,
parse 22.4+19.7, search 15.8, fast 3.5} (ambiguity moves 3.4->24%
into duel/emit, starves fast-path 17->3.5); chainL64 {search 72.1,
companion 14.6}; rand {search 65.6 (of 125), companion 21.6}; zeros
{run-skip 100%}; e01-text {own-300B 49.2, own-1020B 17.5, own-24B
15.3, own-92B 10.8}; e05-text {own-1176B 40.0, own-52B 20.6,
own-296B 16.2}; a16e01 {same e01 legs, mix shifted to parse/emit}.

## 4. CONTENT + AMBIGUITY LAWS (own corpus, min-of-N, us, e09 256k)

zeros 81-96 (27 B) / period64 96-137 (97) / rand 372-395 (262150 S) /
alpha2 947 (45334) / alpha4 1116 (76999) / TEXT 1097-1240 (67429) /
alpha16 2691-4264 best 2691 (153713). Shape text:rand:zeros:period =
3.0:1:0.26:0.37 (P20 Air 3.3:1:0.43:0.33 HOLDS cross-box/corpus).
Marginal/B: text ~4.6ns, rand ~1.4-1.8 (memcpy), zeros ~0 (run-take);
fixed/call ~8-15us. Levels (min): text 9/5/1 = 1155/892/638;
alpha16 = 2691/2262/667; zeros = 81/22/20; rand = 372/295/281
(STORE path level-flat). Alpha-k e09 (min/out): 2:947/45k 3:955/63k
4:1116/77k 5:2536/90k 6:2038/100k 8:1987/115k 10:3412/130k 12:3082/
142k 16:2691-4264/154k PEAK 24:3163/165k 32:3146/169k 64:2466/193k
128:423/215k CLIFF. e01 peaks at k=8 (1302), 6-11x under e09 at k>=16
(min-3 vs min-2 shifts the ambiguity window). LEVEL INVERSION: e01
OUT < e09 OUT on alpha16 by 14% (132467 < 153713: finer e09 splits
cost more than finer matches save).

## 5. CHAIN KNEE + DIE-DEPTH + PERIODS (e09 min us)

Same-3 B-prefix collisions (MT filler): 16:379/S 32:367/S 64:357/S
128:349/S 256:385-393/S 512:1018-1153/S 1024:1425-1518/C 2048:1402/C
4096:1413/C 8192:1436/C 16k:1482/C 32k:1615/C 65k:1242/C. KNEE 256-
512 coll (3x), SATURATED ≥1024 (+0% for 64x). e05 same knee
(337/881/1333/1309): LEVEL-INVARIANT. Die-depth stride-64 P4/P8/P16/
P32: 1610/247k 1485/231k 1340/199k 1013/133k (longer = fewer decisions
= faster). Periods p=1..4096 (true long-p): FLAT 93-109us, out 27..41
39 B; p≥16384 flips first block RAW (cold history) 112-168us. T3
CONFIRMED + extended. Prefix marginal ~4.2-4.8ns/B uniform (no
concentrated region; fine sweep noise-dominated, Air can sharpen).

## 6. VERDICT + SPLIT GRANULARITY (e09 out B vs 262150)

Small-n: text 1k/4k/16k COMP 494/1424/4718 (11/25/75us); rand STORE
n+6 (8/15/37us). Head-T: 1k:-395 2k:-1080 4k:-2504 8k:-5472 (immedi-
ate, tag0 COMP). Tail-T: 1k:+0 (absorbed, single STORE) 2k:-137 4k:-
1677 8k:-3737. Island-w@98k: 1k:+0 4k:-54 6k:-302 8k:-631 10k:-1178
12k:-2625 16k:-5526 (superlinear dilution). Alternating 16k: ~168kB
both orders (per-block verdicts). Rule: blocks ≥~16k, verdict/block
by fo<ds, splits content-adaptive where COMP wins locally (thresholds
~2k tail / ~16k island at 256k scale).

## 7. [RAV-STANDBY] NUMBERS (vendor static; 0 LZMESH samples)

Kept because the structure is real and the path (0xD05 leg) is live
for its algo — but COLD on every LZMESH bed: do NOT apply to LZMESH
search. Optimal-parse 4936-4944 B/1236 insn/26 loops/3 calls (search
call GUARDED by best-of-4-rep vs threshold, 1 site, nested in 3
loops incl 4332-B outer; 2 sites outside loops); block 4480-4504 B/
1126 insn/6 loops/7 calls (parser-pointer per-chunk via indirect);
finder query 316 B/79 insn (same-pos repeat cache; gap catch-up via
skip-slot; 332 max-len (0x14c); 8 B-extend + bit-scan); walk 1192 B/
298 insn/6 loops (per-node countdown from halfword cap + id-floor
exit; 4-way pos&3-interleaved trees; prefetch x9); skip 636-640 B
(same hash front-end, insert-only, prefetch x9); create (bzero
4345032 B + calloc(n,8) node table + mask (1<<23)-1 + indirect
call slots). Create ARGS ARE CALL-SITE IMMEDIATES (ONE site): table-
bits 23, walk-cap 48, threshold min(arg,64) — universal across levels
of ITS path. Hash 0x97654321>>12 masked; NEON 8x16-bit cost ops x40
pairs in block; masks 0x3fff x15/x31 (14-bit). Zeros profile showed
2/738 (0.3%) in one refresh routine — probable range-edge noise.

## 8. BED REPRO (scratch-runnable, public API only)

Harness: otime.c (timing, ORACLE_LIB override, reused scratch,
determinism-checked) + oone.c (single) + oloop.c (profile loops) +
seeded corpus recipes + tpattr2.py/tploop.py/mshprof.py/census.py/
imm.py (counts-only analyzers). Inputs sha256-16: text adde1af9033e
cfd6 / rand 60143d2d7f2b320f / zeros 8a39d2abd3999ab7 / period64 a06
45dc6704bd89e / alpha16 6c9a419663b837f5 / chainL4 30987c0770c898bd /
dieP4 1951421acf0cdcab / minL2 567266fd53e73492 (+ full shas in run
logs). Beds: bed1-content-{e09,e05,e01} bed2-period bed3-{chain2,
die2,chain-e05} bed4-alpha-{e09,e01} bed5-splice bed6-smallramp
bed7-gran bed8-{prefix,fine} bed9-confirm bed10-minL-{e09,e01,e05,
L1} tp-{text,alpha16,chainL64,rand,zeros,e00,e01,e05,a16e01}. BROKEN-
BED LOG: chain/die v1 (hand LCG filler) hid period-256 self-similar-
ity (fake 53x) — REGENERATED MT, v1 DISCARDED (kept as neg control).
Extracted vendor builds refuse dlopen (iOS platform / malformed
flags) — behavior is host-oracle; vendor contributes static only.
Vendor disasm NEVER committed (scratch, ignored).

## 9. OPEN / OWED

Q1: saturation mechanism above ~1024 match-positions (second pass?
budget? needs PMU-on-chainL64 or block-census drill).
Q2: e09-only +70us degenerate fixed (model-init?).
Q3: e00 match source (0 MSH samples yet 6 COMP blocks — Flush-inline?
needs e00 loop fingerprint at higher sample count).
Q4: static cmp-6/39 roles in MSH (lazy/nice/duel? min-match is 2/3
behaviorally, so 6/39 are NOT min-match — needs byte-drill).
Q5: Air re-run (alpha-peak + knee + marginal + minL, quiet box).
Q6: rav-path behavior (0xD05 inputs) if raven ever matters — untouched.
