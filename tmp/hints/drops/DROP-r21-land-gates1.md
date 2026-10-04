# DROP-r21-land-gates1 (land re-derived every R21 number; 0 ships; PROGRESS)

lane: r21-land | base 5947e2456 (H9 tip 3fec8aa3).
matrix: recompute IDENTICAL x2 arms + MATRIX EXACT-24/24 + DIV 5d68b09c +
RECONFIRM -0.057%/-0.022pp to the digit + PGO 5/19 0-slower 12th straight.
tL9: prescreen cmp 24/24 consistent (tL9e +0.5 OV, 5 SEP faster, 0 slower) +
pp +0.5/+0.2 + V1vsV2 171/12 re-diffed + V3 md5s re-hashed + bytes tiers read +
units 1076/0 x2 counted. HOLD (T2+PGO killed 3rd prescreen, dust exhausted).
mL9: prescreen cmp 24/24 consistent + TSV medians to the digit (mL9e -5.8 OV,
mL5e -3.5 SEP-slower) + pp -5.8/-2.0 + -3.5/-1.4 + bytes tiers read + units
1076/0 x2 counted. HOLD lane + KILL M1 (bar violated, L5 failed by dead vehicle).
rulings: PGO-ship ALLOWED applied (S37 CLOSED; physics kills stand, no re-open);
non-flagship >=5 never ships alone (moot, held R22).
merged-tree units x2 re-run: 1076/0 + 1076/0 rc0 warn0, IDENTICAL hunter-tip.
comms A: 106/106 triples, 105/105 epoch-scored sub-15s, Q/A diff 0, Air clean.
footgun: make-clean wiped merged port/results/*; restored via checkout.
evidence: tmp/r21land/ (this branch) + banked lanes/r21-tL9 @550938e4f (V3) +
lanes/r21-mL9 @aaf0c6e66 (M1 datum 812a784d0, src reverted).
