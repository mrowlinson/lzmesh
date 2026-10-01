# ANSWER-r2store-1: oracle e00 decline is PER-BLOCK (mixed C/R proven); slope needs Air

VERDICT: (a) rand-256k/128k/64k: oracle emits single-RAW+END (out=n+6)
all n; piped-time slope FLAT-ISH but NOT probative (spawn floor ~9ms
hides in-process; identical-bytes medians differ 40% — NEEDS
in-process slope to gate lane). (b) ramp: all-6-COMP @0-90%
(out 138k→261k), MIXED R+R+C+C+C+R @95%, all-S @100% — mixed C/R
EXISTS, whole-input decline RULED OUT as a model; small blocks flip
first. (c) splice: all-6-COMP kept (window block 61394/62448 = 98.3%
kept!) — per-block independent + lax keep + global keep. Port ==
oracle 24/24 incl mixed: rule already exact; fuse-to-1-build is
byte-safe; any precheck must PREDICT per-block (naive whole-input
decline kills ramp-95/splice).

BED: storebed.py (seeded inputs 0xE00) + storerun.py (tags+sizes+21
piped reps) + local oracle_probe (black-box bytes only). Box local.
Framing split RAW/COMP/END + ds/bo/fo per block. Beds
tmp/r2memo/{storebed.py,storerun.py,store/,store-tags.tsv,
store-run.log} on lanes/r2-memo. Port bytes via stock port_cli.

## 1. (a) rand slope: single-RAW; piped timing suggestive, not probative

Tags: RAW+END at 64k/128k/256k (out 65542/131078/262150 = n+6).
Piped medians (21 reps): 18618 / 20943 / 21222 us — +14% for 4x
bytes (flat-ish). BUT: lad-soup-262144 and rand-262144 are
IDENTICAL bytes (same seed stream) yet medians differ 12022 vs
21222 us (40% — load noise). Mins stable: 8990/9575/9950 us, flat
slope ~0.005 us/B. Spawn+pipe floor ~9ms >> in-process codec time
(port L0 256k ~= 2ms in-process @121MB/s) => piped data CANNOT
resolve precheck-vs-parse slopes. Consistent-with-precheck only.
NEEDS (gate lane, Air slot): in-process medians n>=20 same box/pin
on rand-64/128/256k — the ONLY probative slope. Piped numbers must
never be quoted as oracle speed (oracle-bench.py asymmetry doc).

## 2. (b) ramp: mixed C/R at 95% (bracket (90,100]); small flip first

0%: 6-COMP out 138269. 25%: 6-COMP 190955. 50%: 6-COMP 226264.
75%: 6-COMP 252207. 80%: 6-COMP 255461. 85%: 6-COMP 258326.
90%: 6-COMP 260795 (blocks 16343/32619/62093/62090/62111/25538 —
near-ds but kept). 95%: RAW+RAW+COMP+COMP+COMP+RAW+END out 262143
(blocks 16390/32773/62450/62437/62440/25652; ds schedule unchanged).
100%: RAW+END 262150.
READ: decline is PER-BLOCK (mixed exists) with small-block-first
order (16k/32k/25k-tail flip while 62k middles hold — TIER-1 ds>fo
bites where overhead/byte is highest). Any whole-input precheck
must predict PER-BLOCK outcomes; a global entropy gate that
declines whole-input at 95% is BYTE-WRONG (3 COMP blocks kept).
Port byte-identical on all 9 ramp points.

## 3. (c) splice: window does not flip anything (all-C kept)

64k-rand @98304 in text: 6-COMP out 177864 (vs text 138269).
Per-block lens: 8675/17311/44010/61394/32920/13553 over ds
16385/32768/62448/62448/62448/25647. Window spans blocks 3-4
(@49153: 44010/62448; @111601: 61394/62448 = 98.3% — kept with
~1.7% saving). No whole-input veto, no mixed here — decision is
per-block + global-keep; keep threshold is lax (any ds>fo + gates).
Port byte-identical (block lens exact).

## 4. Routing (answers the lane's verdict-if-unanswered)

- Fuse want+validate+write-probe to 1 build/block: SHIP-SAFE on
  bytes (rule exact 24/24; redundancy pure). No oracle-shape risk
  on bytes — only on perf attribution (V3 routing).
- Whole-input precheck: viable ONLY as per-block-outcome predictor
  (must reproduce ramp-95 mixed + splice keeps). Bed shape: cheap
  per-block entropy/certainty probe that agrees with TIER-1 on
  small blocks first; global TIER-2 stays as the combiner.
- Per-block early-out is the prize shape: small blocks flip first,
  window blocks keep at 98.3% — a size-aware certainty ladder.

NEEDS: N1 lane holds FULL byte gate on fused/precheck variants.
N2 (gate lane Air slot): in-process e00 medians on
{rand-64/128/256k} + {ramp-90/95} + {splice} (bed inputs filed
tmp/r2memo/store/) — routes precheck-vs-parse. Staged on ASK:
ramp-91..94/96..99 fine flip map; per-block certainty features.
