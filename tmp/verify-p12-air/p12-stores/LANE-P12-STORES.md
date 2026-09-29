# LANE-P12-STORES (p12-stores; base e89f3a11; DRAFT — batteries running)

STYLE: caveman. wall: black-box + own-source only. bed 9/9 IDENT, Air 12/12
IDENT, oracle gate 24/24 IDENT (sha 1e627ce5 both venues).

## 0. verdict (bed)

- D5a SHIP-CANDIDATE: identical re-store 25.3% text-e09 / 32.4% mixed-e09
  table writes (flood1 72-76%, flood2 43-46%, span1 14-37%, span3/span2
  5-14%, flood3 10-37%). direct/g6/s2link ~0% (untouched).
- D5b DEAD: vis gaps avg 0.2-4.2B, 82-89% zero-gap calls. memset ~86KB max.
- D5c HOIST-FILED: joint passes 200508 mixed-e09, legA/legB fire 0. i5m-hoist
  bedded as follow-up (not this change).
- D5d PENDING: qlink_wr 2.0M/0.85M per enc, walks 0 bench; full-battery W9
  census rides gate run (w9wrap stderr).
- P1a DEAD: ncut in {2,3,4} everywhere, iters/eval 0.7-2.2. P1b DEAD:
  tier samepos 0/149516 calls.
- CHANGE: 6-leg identical-store-skip (span3/span2/span1/flood3/flood2/flood1),
  +27/-10 lzmesh_enc.c. takes-identical by construction (value-preserving;
  qlink no-op when cur==i; traces/else-branches untouched).

## 1. bed numbers (Air, census2.py, takes-IDENT 9/9)

writes/identical per leg (W/I):
- text-e09 q=257900: d3 257896/4, d2 /4, d1 /4; s3 918036/127360,
  s2 918032/127360, s1 /127360; f3 1048540/107424, f2 /447132, f1 /752172.
- mixed-e09 q=110720: d_ 110716/~0; s3 432484/22252, s2 /22252,
  s1 432500/160544; f3 524276/192340, f2 524268/242772, f1 524260/398260;
  w2 3320/3316 (tiny absolute, skipped).
- text-e05: g3/g2/g1 1048K/20 each (~0%). mixed-e05: g1 520980/138752
  (26.6%, corpus-specific, skipped: new load on hot path).
- e01 s2l: 1048548/0 text, 520900/0 mixed. zeros: all 0 (single-run input).
- vis gaps: vis2 text-e09 calls 128332 gapB 23664 (avg 0.18);
  mixed 23292/72216 (avg 3.1). vis0 e01 similar. D5b ceiling ~86KB/enc.
- span3 verdicts text-e09: sp3 918036 end1 128332 end1sk 0 joint 5452
  legA/B 0; mixed: end1 23292 end1sk 32 joint 200508 legA/B 0.
  kd/f3/ns/tc fires 0 all legs both cells. heq 5508 text / 200856 mixed.
- P1a: e1 it/eval 2.2 text (ncut 3-4), 0.7 mixed (ncut 2); e2 it2=0 all.
- P1b: text-e05 128032 calls samepos 0 (t7 74%); mixed 21484 samepos 0.

## 2. gate (PASSED, Air, oracle-gated 24/24 sha 1e627ce5)

- FULL 57904 cells: base=91/new=91 ENC_DIFF, NEW=0 FIXED=0 (cmp-batt.py).
  per-shard s0:0 s1:0 s2:17 s3:13 s4:24 s5:11 s6:17 s7:9 both sides.
- Holdout 3008: 3=3 NEW=0. Fresh 2000-2003: 9=9 counts match.
- unit new: default 1080 PASS 0 FAIL rc=0; scalar 1080/0 rc=0.
- D5d full-battery W9 census (rides gate run): 319600 port runs,
  walks=0 total. qlink traffic dead on full+holdout+fresh (removal still
  needs fresh-corpus proof — filed as follow-up, not this change).
- C3 killed mid-run (SIGTERM x4, w8 pre-battery quiesce ~14:26); reran as
  C34 at -P4 alongside w8 battery (correctness load-insensitive).

## 3. timing (PENDING — second slot, after w8 slot-done PARTIAL)

- gated A/B n=35 then n=70, cmp.py SEPARATED/OVERLAP only. TBD.

## 4. consumed / mailbox

- Consumed: HINT-P11-STORES (D5 flip + bed order) + HINT-P11-PARSE-NEON
  (NEON closed, P1a/P1b likely-dead — both confirmed dead with data).
- Mailbox: 0 p12 QUESTIONs/ANSWERs at open/mid polls; nothing abandoned,
  no QUESTION filed. (z-wave answers Sep 27-28, unrelated.)

## 5. provenance

- Base e89f3a11 (lanes/lane-4); new = lanes/p12-stores (D5a diff, 1 file).
- Air checkout ed9443a8 verified clean before/after; scratch /tmp/p12stores
  (base port/ via git-archive, md5-verified; oracle_probe scp'd).
- This dir: census2.py + bed-run.log (bed), batt.sh, cmp-batt.py,
  oraclegate.py + oracle-{local,air}.pinned, w9patch.py, ev/ (TBD).
