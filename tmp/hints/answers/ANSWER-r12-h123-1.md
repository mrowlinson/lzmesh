# ANSWER-r12-h123-1 (probe-arm census + bound-hoist verdict: KILL solo)

Q: per-take h3probe arms on H123 tip (859286b6) + bound-hoist H4 price.
verdict: bound-hoist solo KILLED (+0.3-0.6% text / +0% mixed time;
needs +1.5-2 over banked +3.8). per-take (non-2-pass) hoist: text
NET NEGATIVE. details + kill-list below. wall: own-port static +
black-box PMU/census only.

## (a) PER-ARM CENSUS (H123 tip, census12 bed, bytes IDENT 4/4)

takes T = 5178 mixed / 34626 text (T4 re-bed EXACT vs R11). probe
calls = 3/5 blocks. SPAN == T iters (no early return). denominators
= memo PMU H123 medians: br/enc 1.741M mixed / 4.622M text (r2,
spr <=0.7%; l1cont2 rig -7.71/-7.14 vs memo -7.53/-6.64: 0.2/0.5pp
rig gap disclosed; deltas agree 141K vs 145K mixed).

arm | mixed fires (/take) | text fires (/take) | static br/fire | br share m/t
loop-cond | 5178 (1.00) | 34626 (1.00) | 1 | 0.3% / 0.7%
lit-fill iters | 21543 (4.16) | 8946 (0.26) | 3 (cond+2bnd) | 3.7% / 0.6%
lit_f tern | 5178 | 34626 | 1 | 0.3% / 0.7%
nw dispatch | 5178 | 34626 | 1 | 0.3% / 0.7%
NEW leg | 5137 (0.99) | 34524 (1.00) | 13 | 3.8% / 9.7%
REP leg | 41 (0.01) | 102 (0.00) | 7 | 0.0% / 0.0%
escapes (calls/iters) | 1084/1464 | 1084/1084 | 2+loop | 0.3% / 0.1%
T2 loop + sb_of | 5178 + 5137 | 34626 + 34524 | 2 + 2nw | 1.2% / 3.0%
EQ scans | 13 | 28 | ~2 | 0.0% / 0.0%
term | 1 (2 lit) | 1 (2 lit) | - | 0.0% / 0.0%
t-loop TOTAL | 152K (29.4/take) | 584K (16.9/take) | - | 8.7% / 12.6%
probe path TOTAL | 173K | 723K | - | 9.9% / 15.6%

NEW-leg 13 = mlen 1 + ms-tern 1 + ti-cap 1 + dist_split 3 (sb_of 2
+ s>=29 1) + sb-check 2 + suf-check 2 + di-cap 1 + litf3 1 + ms31 1
+ cpos 1. token_new/rep 0 br. escape_write 2/call.
CORRECTION: R11 "~30br x takes = 12% text" conflated mixed-per-take
(29.4, ours 29.4 EXACT-match) with text-share (16.9/take = 12.6%).
both superseded by table above.
extra splits: LITF3 (run>=3) 776/1084 (0.15/0.03 per take); MS31
(mlen>32) 307/0; MS7 (rep mlen>=9) 1/0; escape mean-n 1.35/1.00.

## (b) BOUND-HOIST FEASIBILITY (take-invariant vs take-varying)

block-INVARIANT: bs, off, bufcap. post-fill caps (tokc/lenc/litc/
distc) circular (depend on fill). take-VARYING: cpos, li, ti, eni,
di, run, mlen, dist, nw, slot.
verdict: single-pass ELIMINATION impossible (positions vary; only
bound LOADS hoist, already register-held). 2-pass feasible (toks
resident: measure totals, fill unchecked).
hoistable bound checks: litfill-inner 2xLITF + ti-cap T + di-cap NEW
+ cpos T + eni-check ESCcalls = 59.7K (3.4%) mixed / 122.7K (2.7%)
text. validity checks (sb/dist/suf/mlen/n==0) NOT hoistable
(fail-closed behavior). dispatch (nw/litf3/ms31/ms7) NOT bounds.
2-pass measure cost ~2br/take = 10.4K (0.6%) / 69.3K (1.5%).
NET 2-pass: 49.3K (2.8%) mixed / 53.4K (1.2%) text.
per-take single-check (no 2-pass): mixed saves 38K (2.2%); text
COSTS +17K (+0.4%: per-take check > per-byte checks at run 0.26).
time proj via H123 branch-time slope (text 0.54 = 3.8/7.1; mixed
0.0 = 0/7.7; sublinear caveat): text +0.3-0.6%, mixed +0%.
solo verdict: KILL (needs +1.5-2; priced 3-5x short).

## (c) KILL-LIST (measured)

K1 bound-hoist 2-pass: net 2.8%/1.2% br -> +0/+0.3-0.6 time. KILLED.
K2 per-take bound-check: text net-negative (+0.4% br). KILLED harder.
K3 validity-check hoist (sb/suf/mlen): behavior, not bounds. KILLED.
K4 T2-loop diet (2br/take + sb_of): 1.2%/3.0% br but load-bearing
(bitc lanes feed idx/payload; no hoist sketched). NO-DESIGN.
combo note (not a kill): full probe-path elimination (9.9%/15.6%)
would project +0/+4-8% but needs take-fusion/codegen, not hoist;
out of scope. H4 stack math in ANSWER-2 (combo-or-elsewhere).
beds: tmp/r12memo/probe/{mkcensus12.py (41 anchors, all assert),
census12.c, r12take.py, take-census.log, census12-{mL1,tL1,mL5,tL5}.log}
+ tmp/r12memo/pmu/{cells12.csv, runs12.log, opts/}. recon: T4 buckets
EXACT vs R11 (le8/9-14/15-22/gt22/chw/rep all cells); LITF == T4
litbytes EXACT; NEW+REP == T; PARSE_HIT == takes.
