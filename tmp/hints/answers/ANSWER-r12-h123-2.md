# ANSWER-r12-h123-2 (skip + mx-walk census + l1d: hide-split KILL)

Q: (a) skip census, (b) mx chain-walk census + hide-split price,
(c) l1d if cheap. verdicts: skip-spec KILL (branch ~0; store-side
remains); hide-split KILL (<=0.8% br); rep-shell -6 count CONFIRM,
time OPEN (Air decides); l1d H123-neutral (measured). wall:
own-port static + black-box PMU/census only.

## (a) SKIP CENSUS (H123 tip, census12, bytes IDENT 4/4)

queries BEST_Q = 25920/43758 (mL1/tL1); + L5 contrast 22281/33096.
miss-pos (chave==0) share: mL1 20742/25920 = 80.0%; tL1 9132/43758
= 20.9%; mL5 73.3%; tL5 574/33096 = 1.7%.
step hist (1+(litrun>>8)): mL1 {1:19904 96.0%, 2:828 4.0%, 3:10
0.05%}; tL1 {1:9132 100%}; mL5 {1:95.0%, 2:5.0%, 3:10}; tL5 {1:574}.
S3P all step-3 PROVEN (litrun max 542 < 768). skip bytes = 21590 =
r11 rig skipb EXACT.
store_visit vs tail-clamp: VISIT 100% all cells (20742/9132/16329/
574); TAIL-CLAMP 0; QBR-cutlive 0; I5 0 (L1 AND L5: i5_on false).
skip arm static ~7br/skip (qbr 1 + L5 1 + L9 1 + i5 1 + visit/link 2
+ tail 1): mL1 145K (8.3% enc-br) / tL1 64K (1.4%).
dead-gate removal (qbr+tail, L1-spec): 2br/skip = 41K (2.4%) /
18K (0.4%), all corpus-predicted -> time ~0. KILL (branch).
remains: store_visit body (1 br + 4 stores + load + mul, memory-
side) + skip COUNT (finder quality, out of scope). sample said skip
32/32% of parse vs static 8.3%/1.4% enc-br -> skip is MEMORY-heavy
(stores), not branch-heavy: fast path must diet stores or nothing.
L5 note: `if (level==5) k2_drain` fires 16329x (L5-only cost, H4
L1-excluded).

## (b) MX-WALK CENSUS (r6_l1_mx_r0; L5 MX_Q=0, slot path, unaffected)

links/query: mL1 10184/25878 = 0.39 (1.60 non-empty); tL1
35609/43655 = 0.82 (1.003 non-empty).
empty-chain (q<0): mL1 75.5% / tL1 18.7%. ALL empty miss (K5 needs
links); non-empty always hits-or-D3 (MISS==Q0EMPTY EXACT).
D3-first-link-kill: mL1 1211 (4.7% q, 19.1% non-empty); tL1 976
(2.2% q, 2.7% non-empty). minimal already (1 heq + return).
p11_hide==1: mL1 5177 (20.0% q) / tL1 34625 (79.3% q) (= takes-1:
fires exactly at take positions).
links-walked hist: mL1 {<=1: 99.57%, 2: 16, 3: 0, >=4: 96}; tL1
{<=1: 99.75%, 2: 109}. walks already trivial.
hidden-link anatomy: mL1 3836 = 3948 multi-iters - 112 queries:
112 deep queries avg ~35 links (J1 uncap); rest single-link. tL1
109 = 109 queries x exactly 1 hidden + 1 visible.
K5: REM 108/61, HIT 0/0, DEFER 0/0 (remember-but-unused on corpus;
bytes-load-bearing elsewhere -> no delete). STALEBRK 0/0 (dead arm
on corpus). E6-ctz: 92.3%/99.55% of mx hits avoid extend call
(E6 extracted; residual HITEXT 395/154 x ~8br = 3K/1K micro).
hide-split verdict: hidden iters unavoidable (singly-linked prev:
must walk through). realistic save = hoist p11_hide check 1/link:
mL1 10K (0.6%) / tL1 35K (0.8%) -> time ~0 / +0.2-0.4%. KILL both.
span_hide static 5br/call x ~9K/35K hide-links = 45K (2.6%) /
174K (3.8%): load-bearing (hide rule), no restructure sketched.
deep-96 cap: bytes (J1 uncap load-bearing). KILL.
rep-shell -6/query (H4 design): static CONFIRM = relax 1 + E1 1 +
nrep>1 1 + nrep>2 1 + for-j 1 + level==1 dispatch 1 (all corpus-
predicted; MINREP=2 so E1 = pos+2>size, 0-fire on corpus but LIVE
guard off-corpus: keep or subsume-proof). prize 6x43758 = 263K =
5.7% text-br IF removed; time = predicted-removal (instruction-cut
model projects +1-3% via slope, wide: sublinear + ILP unknown).
memo CONFIRMS count, does NOT confirm time: H4 Air A/B adjudicates.

## (c) L1D (owed; measured, n=3/3 + branch r2, 24/24 rc=0, 0 voids)

H123 L1D-NEUTRAL: ld-miss +5.6/+1.3%, st-miss +1.7/+0.1%, uops
+-1.6%: ALL inside loaded-box base spreads (10-42%; h123 arms
tighter 1-9%). diet is branch/instruction-only (taken -10.9/-9.7%
> branches -7.5/-6.6%: removed arms were taken-heavy).
miss rates (H123): ld 3.6%/4.4%, st 9.4%/8.7% (mL1/tL1).
cycles corroborate Air ordering: mL1 -0.16% flat (Air +0), tL1
-4.10% (Air +3.8 SEP). slope: text 0.54, mixed 0.0 (memory-bound).
head-table model (static, NOT measurement): hb=18 -> head 1MB +
prev 512K/1MB >> 128K L1D; random-query line model ~= 150K+ (mL1)
vs measured 220K/700K total misses: same ballpark. per-site
attribution DEFERRED (no per-site L1D rig; xctrace call-mode hung
before; static model stands).
H4 stack (text, slope-proj, sublinear caveat): rep-shell 5.7% +
probe-hoist-net 1.2% + skip-gates 0.4% + hide-hoist 0.8% ~= 8% br
-> +2.3-4.3% IF all stack + linear; realistic +1-2.5%. NO solo
+1.5 mechanism in probe/skip/walk: combo or look elsewhere
(span/memory-side). gap-pp N/A pre-Air (rel-only projections).
beds: tmp/r12memo/pmu/{cells12.csv (24 runs), runs12.log,
run_pmu12.sh, run_pmu12b.sh, opts/{l1d,branch,bottlenecks}.json,
enc_loop.c, agg_enc.py, staged-enc-h123.c (md5 859286b6 == LANE)}
+ probe beds (see ANSWER-1). recon sec: PARSE_Q==BEST_Q;
REP+MX1+MX0+E2==Q; MX outcomes sum==MX_Q; LK==MX_Q; T4 buckets
EXACT; bytes IDENT 4/4 (ck bf3f..mL1/dd24..tL1/a38a..mL5/9780..tL5).
bottlenecks r1: tabled in cells12.csv, single-sample, no verdict
weight. rig note: memo branch -7.53/-6.64 vs l1cont2 -7.71/-7.14
(0.2/0.5pp; loopers differ, deltas agree mixed 141K vs 145K).
