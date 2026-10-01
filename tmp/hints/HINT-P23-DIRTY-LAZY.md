# HINT-P23-DIRTY-LAZY (oracle lazy/duel decision rules; host-vendor static + oracle-only beds)

SRC: live host oracle (dlopen, macOS 27.0.1) + own read-only static scan of
host libcompression (__TEXT mem-dump sha 6ec4fe36… 907360 B; ipsw extraction
sha 000a4b1c… 6549504 B, headers corrupt, TEXT verified vs live). No port/
sources read; census via prebuilt-tool RUN only; own-harness memory reads
only (no tracers). Tags per DERIVATION-CLEANROOM.md. Ghidra 12.0.4 pinned
+ located (Cellar), unused — capstone-on-dump sufficed. ipsw 3.1.666.
Base lanes/lane-4 @33bc3daf (tip verified, drift 0).

## 0. VERDICTS (territory: LAZY/DUEL DECISION RULES)

V1. Cutoff rule producing oracle's side: current-match len >= 40 -> TAKE
immediately, +1/+2 never evaluated. 39|40 EXACT, delta-free. Static
(host, first-hand) + B-CUTOFF-ORC 52/52 oracle-only. Port's gate == 40
(ADD1) -> lazy-site mirror gap = 0 in decisions AND compute gating.
V2. Skip-vs-duel-and-hold above 40: SKIP (no +1/+2 probe at all).
Static immediate-take + B-PMU-CLIFF sign (+3.9% branches, 30x spread).
Duel-and-hold predicts <=0, EXCLUDED. N3 properly CLOSED (job23a pair
compared rep-bypass vs len-skip, both ~zero lazy -> flat EXPECTED;
its "duel ~1.4%" is VOID).
V3. Duel rules (all 3 legs): fixed ORDER rep0@+1 -> hash@+1 -> rep0@+2,
win SHORT-CIRCUITS (later legs never run, margin-independent), all-lose
-> take current. Cost model cost(d)=0/36-clz(d+7) PREDICTS clean-side
empirical edges EXACTLY (r0 L-2, n2 L-1, h-flip 201/2600).
V4. 1/9 read: lazy/duel contributes ZERO remaining difference (oracle
PAYS the +1 probe: same decisions + same stores + same gates). The 9x
is finder-side (per-query candidate volume) + store discipline (oracle
1x/pos lazy-backfill vs port 6x/pos eager) -> HANDOFF to dirty-search.

## 1. R1 CUTOFF 39|40 (MEASURED stat+bed)

Gate (INFERRED-host, first-hand): hash-candidate len L at P: L<=39 ->
run lazy (backext check first); L>=40 -> take at P immediately (no
rep0@+1, no hash@+1, no rep0@+2, no duel arithmetic). Rep-path takes
bypass lazy at ANY len (rep hit len!=0 -> immediate take, no gate).
L1: no lazy machinery at all (census: 0 gate/cost/duel idioms). L0:
literals only.
B-CUTOFF-ORC (MEASURED, oracle-only, text-carrier plants, K=2/cell):
gate-len G<=39 FLIP 20/20; G>=40 HOLD 32/32; deltas 8+32 both; 0 VOID,
0 SHORT, HOLD lens exact (40..45), FLIP takes full challenger (46/70).

## 2. R2 COST MODEL cost(d) = d==0?0:36-clz32(d+7) (INFERRED-stat; PREDICTS beds)

Bitlen form: bitlen(d+7)+4. d=201->12, 600->14, 2000->15, 2600->16.
Vs clean-side empirical (A1/A2/Q2-own, all EXACT, zero-fit):
- r0 edge @d2000 (cost0=15): 4(L-len1)+4<15 -> len1>=L-2. A2: r0l>=
clen-2. MATCH. (A2 force-vs-m4 = port cause labels on one static win.)
- n2 edge @d2000: 4(L-len2)+8<15 -> len2>=L-1. A2: n2l>=clen-1. MATCH.
- h pair (clen4,cdist600,cost0=14): hd201 (cost1=12): 12-4+4=12<14
FLIP; hd2600 (cost1=16): 16-4+4=16<14 HOLD. Q2-own: FLIP/HOLD. MATCH.

## 3. R3 STAGE RULES + BLOWOUT-vs-CLOSE (INFERRED-stat; bed-sized)

Order fixed; each WIN takes immediately (later legs never run —
blowout and close wins cost the same path; margin only decides
win/lose). All-lose -> take current at P.
- Stage A rep0@P+1 (2B head): WIN iff len1!=0 AND 4(L-len1)+4<cost0.
- Stage B hash@P+1: WIN iff len1!=0 AND cost1+4(L-len1)+4<cost0.
- Stage C rep0@P+2 (3B head): WIN iff len2!=0 AND 4(L-len2)+8<cost0.
Close loss runs all 3 stages + 3 extends. Miss-fast path: A 2B-miss ->
B probe-miss -> C 3B-miss -> restore (cheapest full path).
B-PMU-CLIFF v2 (MEASURED): full-duel (lose) vs skip ~= 15-35 branches
(naive 32/plant; range covers take-len/backfill/cascade decomposition;
B-BLOWOUT-SPEC stages the exact split: same-bytes X/Y paired PMU).

## 4. R4 PROBE SHAPE = THE VOLUME (INFERRED-stat; MEASURED-shadow)

L9 stage-B +1 eval = FULL 3-hash probe: 3 table reads + gap backfill +
3 stores, THEN duel. 7B-head unfiltered; 5B/3B via maxdist filter
(len capped 6, take iff dist<table[len]). L5 stage-B = ONE 7B-head
read-only peek (no backfill, no store, no filter) — the ONLY L5/L9
lazy difference. Rep probes (A/C) never store. Take path stores
NOTHING (no span sweep anywhere — port's span/flood eager sweeps have
no oracle counterpart). Take-interior coverage = NEXT-query backfill
(stores gap (last,P], each pos ~1x).
B-SHADOW40 (MEASURED): +1 occupant downstream-VISIBLE 6/6 below AND
6/6 above cutoff -> VOID as skip-vs-hold discriminator (backfill
equalizes stores in both arms). EXPECTED under skip-model; proves
backfill coverage, not duel execution.

## 5. R5 BACKEXT PRE-EMPTS LAZY (INFERRED-stat; MEASURED 8/8)

Preconditions: dist+8<=pos AND litpos<pos AND the 2 bytes just
before P both equal their match-side counterparts. Rule: extend the
match backward while bytes agree (cap = bytes since last take end);
take at the extended start + skip lazy entirely.
B-BACKEXT (MEASURED, G=30 + winning +1 len-40): control FLIP 4/4
(take@+1 len 40 exact); 4B-backmatch COVERED-BY-(P-4) 4/4 (take len
34=30+4 exact). Flip suppression = pre-emption proof.

## 6. R6 NO-MATCH SKIP (INFERRED-stat)

All 3 match levels (L1/L5/L9): P += 1+(litrun>>8). Tail guard pos+9>
len -> flush/endgame. Levels {0,1,5,9} only; 2,3,4,6,7,8,>9 refuse.

## 7. R7 JOB23A REINTERPRETATION (MEASURED census)

Dense-K oracle takes: K=39: 99.1% sel-0 REP (lazy bypassed, len 38);
K=40: 95.3% sel-7 HASH len-40 (lazy skipped). job23a K=39/40 = bypass-
vs-skip (BOTH ~zero lazy evals) -> flat TIMING expected; per-take
-1.4% is trend, not duel cost. "Duel ~1.4%" VOID. Decisive bed is
planted-lens PMU (B-PMU-CLIFF v2): A38 (2068 clean len-38 hash duels)
vs B42 (2029 clean len-42 skips), common filler: +65,589 retired
branches/rep (+3.9%, spread 0.13%, n=3), taken +3.2%, calls +2 (noise;
lazy has no calls). Text anchor reproduces P22 (5.19 branch/B).
Sign = SKIP; duel-and-hold (<=0) excluded at 30x spread.

## 8. BEDS (status + specs)

DONE (oracle-only, load-robust; scripts in lane scratch, withheld):
B-CUTOFF-ORC 52/52; B-SHADOW40 12/12 (VOID-discriminator, backfill
proof); B-PMU-CLIFF v2 (14/14 rc0, sign verdict); B-BACKEXT 8/8.
STAGED (designs, predictions): B-BLOWOUT-SPEC: same-bytes X (stage-A
win) vs Y (stage-B win, rep@+1 2B-killed, same +1 take/dist) paired
PMU -> stage-B full-probe cost, predict ~10-20 branches; downstream-
identical verifiable via census. B-TRIPLE-SPEC: fixed-placement
A(38)/A'(34)/B(42) triple -> exact duel cost via (A-B)+(A-A').
HANDOFF finder lane: oracle store census ~1x/pos (backfill) vs port
~6x/pos (direct+span+flood); per-query candidate volume unmeasured
here (black-box-blind) — the remaining 9x hunt ground with N3' (Air
sub-40 per-class timing, still the only window into oracle eval cost).

## 9. CONSUMED + AGREE

GHIDRAENC E9 + ghidra-lazy-R2 (sim shape; host re-verified first-hand
idiom-by-idiom, all match) + HINT-P20-DIRTY pair (method priors) +
HINT-P22-PMU (1/9, lazy-1/5) + ANSWER-p23mirror-1/ADD1/2 + Q2-own h-grid
(cost boundary) + HINT-P23-STRATSHARE (D-SCOPE/sel) + PARTIAL-p23-mirror
(job23a numbers, reinterpreted here). 0 splits with any consumed bed.
