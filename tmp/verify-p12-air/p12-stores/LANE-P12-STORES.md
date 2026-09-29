# LANE-P12-STORES (p12-stores; base e89f3a11; DONE)

STYLE: caveman. wall: black-box + own-source only.

## 0. verdicts (numbers first)

- SHIP D5c-hoist (+4 lzmesh_enc.c): span3 joint i5m-check above heq.
  Gate FULL 91=91 NEW=0, holdout 3=3, fresh 9=9, unit 2x1080, oracle 24/24
  sha 1e627ce5. Timing 2 SEP cells both n, 0 slower anywhere:
  text-enc L9 +0.6% n35 / +0.7% n70, mixed-enc L9 +1.9% / +1.9%.
- KILL D5a-full (6-leg identical-store-skip): bed 25-32% redundant writes
  but timing FALSIFIED — text-enc L9 -17.7% n35 / -17.6% n70 SEP slower,
  mixed-L9 -1.7%/-1.9% SEP slower. Per-store branches cost more than L1
  stores save. Family bankrupt (no predicated store on ARM); reverted.
- KILL with data: D5b (vis gaps avg 0.2-4.2B), P1a (ncut 2-4, ~1-2 iters),
  P1b (tier samepos 0/149516), direct/g6/s2link dedup (~0% identical).
- D5d census: W9 walks 0/319600 port runs over FULL+holdout+fresh. qlink
  traffic dead; removal still needs fresh-corpus proof (follow-up).

## 1. beds (Air; takes-IDENT 9/9 bed, 12/12 each variant)

D5a (census2.py, 46 patch groups): writes/identical per leg:
- text-e09 q=257900: d3/d2/d1 ~4/258K (~0%); s3/s2/s1 127360/918K (13.9%);
  f3 107424/1048K (10.2%), f2 447132 (42.6%), f1 752172 (71.7%).
- mixed-e09 q=110720: d_ ~0%; s3/s2 22252/432K (5.1%), s1 160544 (37.1%);
  f3 192340/524K (36.7%), f2 242772 (46.3%), f1 398260 (76.0%).
  Elided-total 25.3% text / 32.4% mixed e09 stores.
- e05 g3/g2/g1 ~20/1048K (~0%) text; g1 138752/521K (26.6%) mixed-only
  (skipped: new load on hot path, corpus-specific). e01 s2l 0 identical.
  zeros: all 0 (single-run input).
- vis: vis2 text-e09 128332 calls gapB 23664 (avg 0.18, 83% zero-gap);
  mixed 23292/72216 (avg 3.1). D5b ceiling ~86KB/enc — dead.
- span3 verdicts: text sp3 918036 end1 128332 end1sk 0 joint 5452 legA/B 0;
  mixed end1 23292 end1sk 32 joint 200508 legA/B 0. kd/f3/ns/tc 0 all legs.
- P1a: ncut in {3,4} text / {2} mixed; it1/eval 2.2/0.7; it2=0. P1b:
  128032+21484 tier calls, samepos 0.
D5c-hoist gate bed (jointbed.py, 12/12 IDENT): joint pass 5452 text-e09 /
200508 mixed-e09; i5m0 5048 (92.6%) / 199684 (99.6%). Hoist skips heq there.

## 2. gates (Air, oracle-gated 24/24 IDENT both venues)

- D5a-full (superseded, evidence kept): FULL 57904 base=91/new=91 NEW=0
  FIXED=0; holdout 3=3; fresh 9=9; unit 1080/0 + 1080/0 scalar. ev/.
- D5c-hoist (SHIPPED tree): FULL 91=91 NEW=0 FIXED=0 (per-shard
  0/0/17/13/24/11/17/9 both sides); holdout 3=3; fresh 9=9; unit 1080/0 +
  1080/0 scalar. ev-hoist/. Base side shared (one base FULL run).
- C3 killed mid-run (SIGTERM x4, w8 pre-battery quiesce ~14:26); reran C34
  at -P4 alongside w8 (correctness load-insensitive, counts exact).

## 3. timing (Air, second slot after w8 done 75dacc66; cmp.py verdicts only)

- D5a-full n35 (load 1.2): 4 SEP — L5 +2.5/+2.7 faster (UNTOUCHED path,
  layout effect), L9 -17.7%/-1.7% SLOWER. n70: 5 SEP, L9 -17.6%/-1.9%
  slower both n agree. KILLED (slower anywhere = no-ship).
- D5c-hoist n35 (load 3.1): 2 SEP / 22 OVERLAP — text-L9 +0.6%, mixed-L9
  +1.9%, 0 slower. n70 (load 2.6-3.0): 2 SEP / 22 OVERLAP — text-L9 +0.7%,
  mixed-L9 +1.9%, 0 slower. Same cells both n. SHIPPED.
- TSVs: gated-ab-n35/n70 (D5a kill record), gated2-ab-n35/n70 (hoist ship).

## 4. consumed / mailbox

- Consumed: HINT-P11-STORES (D5 flip + bed order; D5a bedded/shipped-attempt
  killed, D5c-hoist shipped, D5b/D5d bedded) + HINT-P11-PARSE-NEON (NEON
  closed cited, not re-bedded; P1a/P1b confirmed dead with data).
- QUESTION-p12-stores-1 filed (D5a falsified; branchless-store ask for memo).
  Answers at polls: none (0 p12 answers at open/mid/pre-commit polls).
- Claim filed/removed. No push. Air checkout clean before+after; scratch out.

## 5. provenance

- Base e89f3a11; ship tree = lanes/p12-stores HEAD (hoist +4 only vs base;
  D5a-full in history, reverted in tree).
- Air: base via git-archive (md5-verified), oracle_probe scp'd, trees
  port/ (base) port-new/ (D5a) port-new2 (hoist, SHIPPED).
- This dir: LANE + census2.py/jointbed.py + bed-run.log + batt*.sh +
  cmp-batt.py + oraclegate.py + oracle-{local,air}.pinned + ev/ (D5a gate)
  + ev-hoist/ (hoist gate) + gated*/cmp*/ab* (timing) + unit*/build* logs.
