# LANE-F3E1 (wave-S ROUND-F3 worker-B: e01 defer-duel FUNCTION beds). verdict: 0 flips, 2 beds done, Q8+Q9 filed.

branch lanes/lane-4 @ 966e5fbf. ZERO port/src (partition: worker-A owns L9-tiebreak/s10 + port edits; this run bed-only).
cells: s06-n60-period e01 (sole defer-shape e01 residue) + J08 apparatus. NOT s10/s08 (worker-A) NOT finder-scale e01 (routed out).

## 0. score

- flips 0 (no exact predicate; C4 no-pins). full battery NOT rerun (0 port bytes changed -> 0 NEW possible).
- e01 census (12 residue): 5 coding-only (s01-100k/s02-n257/s04-n1000/s07-n4095/s11-n4097, parse-IDENT) + 7 parse-div; ONLY s06-n60 defer-shape (O(c17,lr16,L43,d16) vs P(c16,lr15,L44,d16), 1B defer, same edge 60). other 6 parse-div finder-scale (port giant litruns: s03 O@666 vs P@16384; s04-100k O@79 vs P@16319; s07-64k/s09/s12/s13 same class) -> finder lane, NOT duel.

## 1. beds (~25K oracle encs, e01-n60, black-box only)

- BED-PART (A-W2-1 filed; f3_part.py, 59s): stock repro M7={15,20,42} + anchors 256/256. mut-idx0..6 ALL reseed (M7n 0-2, persist <=1/3, anchors 256->0..2; idx5 {47,cf} repros A-W2-1). idx7 M7-new {9f} but anchors 256/256 (apparatus-masked: bed forces coords 7/8/9). idx8..15 IDENTICAL (idx10..15 genuine independence; idx8/9 masked). PARTITION: inputs {0..6}(+7,8,mid9) vs bg {10..15}, boundary 6|10.
- BED-HASH-lite (A-W2-1 BED-HASH; f3_trail{,2}.py): M8nat={2b,75}. v6/v0 1-bit trails: overlap 0/16 arms, sizes 0-3, 7/16 kills (v6: {1f,cd}/{}/{}/{7a,d4}/{b,8d}/{e9}/{}/{}; v0: {13,b7,c3}/{69}/{ed}/{}/{}/{a5,c0,c7}/{}/{88,9f,e8}); no XOR/add constant (2b->1f/75->cd: 34 vs b8) => affine/threshold-affine DEAD (filed, unconfirmed). v12-control preserves {2b,75} 8/8. idx10bg identical 24/24 arms => bg-stable, licenses dim-cut 16->7.

## 2. mailbox (quota: 2 Qs)

- Q-lane-4-8 (partition 6|10 + census; needs verdict + s06-n60 term inputs + next-bed priority). Q-lane-4-9 (trails; needs hash-family verdict + dim-cut license + ship-horizon). answers/ polled <=15min; no A8/A9 yet at commit.
- consumed: A-W2-1 (BED-PART + BED-HASH designs RAN this run) + DUEL-R1/ADD1/ADD2 (apparatus + joint/hash-bucket framing + M7 values) + A-lane-4-3/4/5 (read; routing: s15 stand-down, no role-only leg) + HINT-UNDEC-R1 (e01 mostly-coding prior, confirmed 5/12) + A-U-MERGE3-2 (read; worker-A owns tiebreak leg).

## 3. collision note

- worker-A (session 8a77e773) concurrently on lane-4 ROUND-F3 (Q6+Q7 L9-tiebreak, PARTIAL s08/s10). joint CLAIM-lane-4.md partition; B touched NO shared files except append-free Q8/Q9 + joint claim. B commit = tmp/f3/* + this file only.

## 4. repro

python3 tmp/wt-lane-4/tmp/f3/f3_census2.py # 12 e01 take census
python3 tmp/wt-lane-4/tmp/f3/f3_part.py # partition (~60s, ~12K encs)
python3 tmp/wt-lane-4/tmp/f3/f3_trail.py # remap sizes+overlap (~2min)
python3 tmp/wt-lane-4/tmp/f3/f3_trail2.py # remap values (~1min)
