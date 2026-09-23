# Q3-ANSWERS — QUERYPROBE-Q3 oracle answers (ORACLE-ONLY, STAGE-6 VERIFY)

Owner: cleanroom-re (this session). Wall: oracle-harness probes ONLY (oq.py:
own ctypes dlopen of /usr/lib/libcompression.dylib). NO port-source reads,
NO port binaries, NO lane .c, NO base search, NO evidence dirs. Reads:
P1-ANSWERS, SPECFINAL-v2 (grep only), AMENDLOG (grep), REFRESH13-NOTES,
COMP-R14 (COMP-VERIFY + FLUSH3 + E2B-R13 + R12CD-R14 + SUMMARY), DIVERGENCE-R5.
TRIAGE-R10 not found (absent from tmp/triage/). Writes: q3/ only. No commits.

Oracle decodes this batch: 4975 (QA 4851 + QE 87 + QC 35 + QB 2; +~35 encodes
uncounted). UB/nondet: NONE (0 crashes, 0 timeouts, deterministic re-runs).

## QA — N-rule OPEN (p100 N=7) — ANSWERED (as content-keyed regime table)

The N-rule is NOT fixed-N-per-shape. Per-shape (form, N, active-class,
bit1-rule) measured (e00, modes 0x4a tc=1 lc=1 dc=0 throughout):

| shape | L0-led | lanes | form | N | class/bit1 | proof |
|---|---|---|---|---|---|---|
| R8R1/s01 | 09 | 10+2B | low2 | 1 | {01,10} | P1 |
| runs100/ab100 | 09 | 10+2B | bit0 | 2 | bit1 FREE (11 ok) | joints: kill ref, move DIFF-ok, 3/1-odd ref |
| sparse128 | 09 | 11+3B | bit0 | 1 | free (L5->11 ok) | move ok |
| period4-100 | 41 | 12+4B | bit0 | 4 | — | kill ref, move ok, kill2 ref |
| abc100 | 91 | 11+3B | bit0 | 3 | bit1 PINNED L1-3 (0,1,1); L4-7 free | moves ok, L1->11 ref, L6->01 ref |
| mix128 | 91 | 12+4B | bit0 | 3 | pinned L1-3 (1,1,0); L4-7 free | same |
| p100/p128/p150/p200 | 01 | 14-18+5-10B | low2 | 7 | {01,10} | all-0110 maps |
| period16-128 | 01 | 17+9B | low2 | 7 | {11} ALL heads | all->01/10 ref |
| period12-120 | 02 | 16+8B | STRUCTURED non-count | — | L1-4 pin-10; L5-7 {01,10} + joints | no linear count fits |

Key bytes (51B-09, transplant-proven both directions): regime selected JOINTLY
by L0[8] (dominant) + L0[4,5,6] context. runs100-context L0[8]-low3 COMPLETE:
N=2 iff low3 in {0,1,4} (00,01,04,0c,10,20 ok-pattern); N=1 iff low3 in
{2,3,5,6} (02,03,05,0a,06-HIT); DEAD iff low3==7 (07,ff). R8R1-context:
L0[8]=02 -> low2/N=1/{01,10}; L0[8]=00 -> bit0/N=1 + odd-follows-base bit1-pin
(L5->01 ref, L5->03 ok). Same L0[8]=00 => N=2 (runs100-ctx) vs N=1 (R8R1-ctx):
NO clean factorization; 2x2 joint table measured, full key OPEN.

P1-UNSAFE (must fix impl guidance): P1 (i) "tag-11 refuse TRUE MUST" REFUTED
(runs100 11-tags ok; p16 REQUIRES 11; abc/mix 11 native). P1 (ii) shape-gated
N=1 REFUTED (runs100/ab100 match (L0len10,2B,dc0) gate but are bit0/N=2 —
port would refuse VALID Apple blobs). P1 A2/A3/A4-A6 s01-context-only
(runs100 carries L0[4]=00, L0[5]=02, L0[6]=00 — all P1-refused). Fail-closed:
do NOT apply P1 (i)/(ii) outside s01-exact L0. Same single-context caveat hits
P1's 59B/75B N=2. Also: idx parse MUST use 8B for ib>=5 (35 bits; 4B corrupts
L6/L7 — caught + fixed mid-Q3).

Still OPEN (a): full L0-key function (4D+); mechanism; abc pin-positional vs
deeper; p12 structured rule; non-51B multi-context.

## QB — narrow skip-iff-unused — UNTESTED (capped, 1 script, LOW-VALUE stands)
R8R1 m1 2->0 forge refused; no natural shape (P1) + forge dead. Closed as
untestable-in-budget, not as answered.

## QC — s313-maxlen re-probe — ANSWERED (advisory decision data)
Exact s313 refused all 4 algs (R5 CONFIRMED). Boundary measured (e05):
REFUSE iff u32 > 0xFFFFFFF6 (knife-edge F6-ok/F7-ref; 17 u32 points; gate =
u32+9 wraps). Below edge (even 2G u32): ACCEPT + full-ds clamp-render
(16777216B). extra!=FF / tok!=07 / small-u32: refused (short-output). ds=64
wrap: refused (gate ds-independent). Accepted-giant bytes = same shape as
port's over-accept => over-accept is exactly the top slice
(0xFFFFFFF6, 0xFFFFFFFF]. REFINES S3.10 (FD/FB refuse without +2 wrap).

## QD — u6p-suspect + M23 confirm-or-close — CONFIRMED (oracle-side)
Expected behavior CONFIRMED (refuse top-slice, clamp below); u6p direction
correct; M23 must implement u32 > 0xFFFFFFF6 refuse (this shape, outpos=1;
outpos-shift followup flagged). Port-side CLOSE owed to battery R6
(post-M23 binary outside oracle-rig wall).

## QE — E2b-R1/R2 terminator legs (M32 T5) — ANSWERED
R1 (modes 0x0040): oracle ACCEPTS SAME-output on F5, LR (native), R=1, R=2
trailing-short emits. R2 (modes 0x0080): oracle REFUSES everywhere (also
0x00c0). LR->00 refused (40-native strict). 0x40 = LENIENT (skips off20
len-hi check: F5 off20 {00,01,03,04,05} all SAME-ok under 40 vs {04,05} under
00). Trailing-len: F5 off18/ LR off17 structural (any change ref); F5 off19
only 15-ok (modes00, DIFF ret=39); LR off15 cf-ok; LR off18 {00,04}-ok.
Oracle EMITS modes-00 (never 40/80) for (32,3,R) R=1..4 (tok 07 c0 16 0R,
full hex per R in res_qe.txt). M32: emit 0x40 freely (oracle-identical);
NEVER 0x80; port decoding 0x40-input must skip len-hi check.

## QF — triage-P1 <=30-decode questions — NONE in-wall
ZA footer[1]/hdr[3] need ZA corpus (fuzzdec, outside read-allow); U25-HUF/
g2b/TOKREPEAT encoder-side; trailing-shorts covered by QE.

## VERDICT
ANSWERED: QA (regime table + key bytes + P1-UNSAFE), QC (knife-edge gate),
QD (oracle-side confirm), QE (R1-ACCEPT/R2-REFUSE + leniency map).
UNTESTED (capped): QB. NONE: QF. Still-OPEN: full L0-key function; p12 rule;
abc pin basis; 59B/75B multi-context; u32-gate outpos-shift; M23 port-close
(R6). 4975 oracle decodes, 0 crash/nondet. Files: probe_q{a,b,c,e}_*.py +
res_* + FLUSH1-4 in q3/.
