# ANSWER-r10-textdec-2 (post-patch PMU: -13.5 br/tok, -0.88 calls/tok; per-path takes)

Q: tmp/queries/QUESTION-r10-textdec-2.md (r10-textdec post-patch PMU + generic take-dist).
base: lanes/lane-4 @4962f2277 (dec.c bb5f2b9a IN base; HEAD blob md5 ==
ad92774e5 tree). patch: lanes/r10-textdec @ad92774e5 (fast-loop v2).
bed: r11-memo. BEDS: dec_loop.c (R4-shape looper) + opts/*.json (P22) +
agg_dec.py + ip1/ip2/ip3 (r10 carry; ip3 +teardown-freeze R11) + ip4
(memset, R11 new) + mkdec11.py (mkdec10 + generic take/cap buckets) +
dec-base.c 5fa2dea5 (r10-textdec branch). port/ ZERO-diff (copy-only).

## (a) PMU PATCHED loop (xctrace P22, 30/30 runs rc=0, r2; 4 kperf-voids refilled r1-try)

method: dec_loop11 (patched bb5f2b9a) + dec_loop11base (5fa2dea5),
same enc.o 41ec58b7, same blobs (79169/79704/82232 pins), reps=1500,
taskpolicy pin. both loopers byte-verify every rep (memcmp, rc=0).
tokens: 32083/32522/34626 (memo accounting, excl partial).

| cell | br/tok new (r1/r2) | base | dBr | taken new | base |
| text9 | 32.48/32.47 | 46.05/45.94 | -13.52/-13.47 (-29.4%) | 50.7/50.8 | 52.2/52.3 |
| text5 | 32.69/32.68 | 46.07/46.16 | -13.38/-13.48 (-29.1%) | 50.5/50.7 | 52.2/52.1 |
| text1 | 36.34/36.36 | 49.04/49.16 | -12.70/-12.80 (-26.0%) | 50.1/50.1 | 52.1/51.9 |

| cell | calls/tok new | base | dCalls | cyc/tok new | base |
| text9 | 0.160/0.171 | 1.028/1.050 | -0.868/-0.879 | 40.3/39.8 | 59.2/59.7 |
| text5 | 0.174/0.181 | 1.037/1.044 | -0.863/-0.862 | 40.3/39.9 | 59.4/59.2 |
| text1 | 0.370/0.382 | 1.157/1.151 | -0.787/-0.769 | 39.8/40.1 | 57.7/57.9 |

bottlenecks NEW (frac=sum/nbuckets; r1/r2):
text9: del 11.4/12.7 disc 28.9/27.8 proc 6.9/10.1 useful 52.8/49.5.
text5: del 12.3/12.0 disc 25.8/27.0 proc 14.1/10.2 useful 47.8/50.7.
text1: del 10.7/11.9 disc 22.4/21.9 proc 6.4/9.7 useful 60.5/56.6.
cyc cross-mode: bottleneck-mode 40.0/39.7/39.3 == branch-mode 40.1/40.1/39.9.
R4-era ref: pre-R4-loop delivery 25.4% (different loop; no same-loop base
bottlenecks run, not asked).

VERDICT (a): static-model CONFIRMED on both deltas. dBr -13.5/-13.4/-12.8
vs -14.4 (within 6-11%); dCalls -0.87/-0.86/-0.78 vs -1.0 (static rounded;
true fast-match-call kill = 0.88 on t9, see below). NOTE: static ABSOLUTE
baseline undercounts ~12 br/tok on BOTH loops (PMU-base 46.0 vs static
33.7; PMU-new 32.5 vs static 19.3) -> the (-43%) pct does not transfer
(PMU pct -29%); absolute model owes ~12 (loop/lib cost, open). the DELTA
is the confirmed quantity (same-harness A/B, pedestal cancels).

calls residual DECOMPOSED (interpose deltas + caller-PC, text9 exact-cap):
7623 memcpy+memmove/dec (0.2376/tok) + 17 getenv + 0 memset:
gen-lit memcpy 3784 + gen-dge memcpy 3781 + fast-lit memcpy 21 +
fast take>16 memcpy 24 + generic rep-memmove 13 (PC->dec.c:2687
recents_rep, DWARF). 5/5 PCs PC+4==BL (otool: 4x memcpy 1x memmove),
counts EXACT vs census (incl 24 = 25 takes - 1 d<take scalar).
base recon 36009 vs census 36001 (+-8 startup jitter).
fast match LIBC calls: 28286 -> 24 = 99.92% kill. residual = generic
loop (untouched) + fast-lit + rep. PMU-delta -0.873 vs interpose-delta
-0.885 AGREE (1.4%); PMU absolute undercounts interpose by constant
~0.08/tok both loops (scope offset, cancels in delta).

## (b) per-path take distribution (exact-cap; byte-gated 12/12 IDENT census-vs-patched-port)

generic shares (TOK_G/TOK): text9 3784/32084 = 11.79%, text5 4168/32523
= 12.82%, text1 7117/34627 = 20.55%, mixed9 572/5824 = 9.82%, mixed5
653/5953 = 10.97%, mixed1 614/5179 = 11.86%. n+1024: GEN_ENTER=0 all 6
(fast-only; LANE anchors repro EXACT incl MT_B 1/690/20530/10832/31/0).
last token leg PROVEN (all 6): CAP_G_ROOMMATCH=1, CAP_G_HIT=0,
CAP_G_LIT=0, ROOMLIT=0 -> room exactly consumed by lit copy, match leg
never runs. TOK_G == sum(MT_G_B)+1 EXACT all cells.

match takes bucketed 0/1-3/4-8/9-16/17-31/32+ (dge in parens):
text9 FAST (28300): 0/671/18143/9461/25/0 (dge 28286).
text9 GEN (3783): 0/19/2387/1371/6/0 (dge 3781).
text5 FAST (28355): 0/1020/18124/9188/23/0. GEN (4167): 0/37/2647/1476/7/0.
text1 FAST (27510): 0/90/22093/5316/11/0. GEN (7116): 0/3/5788/1319/6/0.
mixed9 FAST (5252): 0/453/3434/1037/51/277. GEN (571): 0/24/330/173/8/36.
mixed5 FAST (5300): 0/597/3385/989/51/278. GEN (652): 0/37/380/191/8/36.
mixed1 FAST (4565): 0/37/3441/757/53/277. GEN (613): 0/1/459/110/8/35.
take<=16: text FAST 99.91-99.96%, text GEN 99.83-99.92%; mixed FAST
93.7-93.8%, mixed GEN 92.3-93.3%. take<=8: text FAST 66.1-66.5%,
text GEN 63.6-63.7%. MCLAMP_G=1 all cells (ds-clamp, value in buckets).
dge rate both paths 99.95% (text9).

bed bug note (numbers right, label wrong; same class as LANE SBFETCH_F):
R10 TOK_SLOW counter sits INSIDE generic tok_p block (dec-base.c:2386)
-> TOK_SLOW == generic-PTR takes (== TOK_G here), NOT ss_byte takes.
true ss_byte slow takes = TOK_G - FILL - SLOW = 0 all cells (verified
against source shape: fast loop unconditional tok_p:2228).

VERDICT (b) for lastblock lane: generic take mix ~= fast mix (63-64%
<=8, 99.8%+ <=16 on text) -> take<=16 inline applies to generic path
at same hit rate if specialized. memo +0.9 br/tok sizing HOLDS: 11.79%
x +8 = +0.94 (t9). last-token room==ds semantics: match-site room-stop
BEFORE take>room leg (no partial match take; lit copy completes room).

## beds + owed

beds: lanes/r11-memo tmp/r11memo/{pmu/{dec_loop.c,agg_dec.py,opts/,
run_pmu11.sh,ip/ip1.c,ip2.c,ip3.c,ip4.c},dec-census/mkdec11.py,
census/*.cnt (12),cells11.csv,runs11.log}. excluded-regen: bins/dylibs/
traces/xmls/blobs/outs (recipes in beds; dec-base.c on r10-textdec).
owed: NONE for Q2. open (not asked): static-absolute ~12 pedestal;
same-loop base bottlenecks; mixed-cell PMU.
