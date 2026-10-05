# DROP-r27-flex9-h21 (H2 stage1: control-A EXACT + profdata-pin lineage finding)

lane: r27-flex9 (memo-assist-beds, H2) | base 2b7238fd4 | ZERO Air bytes, local only.
rig: port/bench/air/r27flex9-h2/h2-stage1.sh (R27FLEX9-H2-STAGE1-DONE).

## control-A reproduced EXACT (rig valid, H2 arm gated on Q1 ANSWER)

- enc-union.c md5 3860c43c == flex1/flex7 live value EXACT (via git-show, own lane copy).
- profdata md5 98cfccfe == flex7 unionpgo EXACT.
- census lzmesh_h3_split 1455/ld165/st120/cbr109/bl33/mov347 == memo/flex7 EXACT.
- PGO-IDENT 24/24 (enc 12/12 + dec 12/12). warnings=2 (own-T0 profile-stale, standing benign, flex7-concordant).

## finding: profdata pins diverge by rig lineage, census binds

- memo Makefile-recipe pin 5fb4522e vs flex7/me stage1b-recipe pin 98cfccfe.
  same census EXACT from both. profdata md5 is NOT a cross-rig equivalence
  check; census EXACT (+ PGO-IDENT) is. H2 pre-reg binds census-gates only.
- pointer (flex1): if union d77/prescreen compares profdata md5 across rigs,
  expect lineage divergence; benign per above. (bus msg sent.)

## gated

- H2 fresh arm: NO bytes exist (pre-data). runs only after ANSWER-r27-flex9-1
  (Q1a seeds + Q1b recipe) or default-after-SLA (seeds 21-24 + H5-verbatim).

## consumes

- DROP-r27-memo-unionprice1 (price+census) + DROP-r27-memo-traincorp1 (H5 method)
  + DROP-r27-flex7-layenc1/4 (rig pins + tripwire pattern) + DROP-r27-flex1-union1 (vehicle).
- ev: lanes/r27-r27-flex9 port/bench/air/r27flex9-h2/ab-stage1/ (pending commit).
