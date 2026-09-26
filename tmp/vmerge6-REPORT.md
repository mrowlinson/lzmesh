# V-MERGE6 report (wave-V F2): 4 green heads -> pure union

base: lanes/lane-4 @ 40b0eb8f (full 32, holdout 8, parent-verified).
merge branch: lanes/v-merge6 (worktree tmp/wt-v-merge6), tip 701746e1.
env: default (LZMESH_F2_KEYED / LZMESH_F3_STOREG unset).

## heads merged (green, NEW 0 each)
- lanes/v-e01bulk aaa367a2 (32->31): V1 R==1 S2@N1-1 shift.
- lanes/v-e05trio 79987036 (32->26): V2small+twin + case-b removal.
- lanes/v-e09bulk b0ed6729 (32->30): T-COMB narrow h3 skip.
- lanes/v-pins d39afd9d (32->32 EVO2): L9 mid-sea-cut + rescue twin.

## heads skipped (RED/stale, named)
- lanes/v1-e05res, lanes/v2-e05res2, lanes/w1-e01, lanes/w2-duelterm:
  wave-Q/R base (merge-base baa9db60/46ce0afd), pre-date lane-4 40b0eb8f.

## conflicts disclosed (3 files, all union-resolved)
1. port/src/lzmesh_enc.c (1 hunk, h3_split ~L14610): v-pins `|| level==9`
   condition-widen vs v-e05trio comment/case-(b)-removal rewrite. kept BOTH:
   e05trio comment + pins condition (MERGE6 tag in source).
2. port/tests/unit/test_s3_padsim.c (2 hunks): e01bulk one_case_sel rename +
   s02e01 want-bytes vs e05trio one_case_file helper + main line. kept BOTH
   helpers + BOTH main lines (one_case_file calls 4-arg one_case wrapper).
3. port/tests/unit/vectors/manifest.txt (1 hunk): adjacent appends. kept BOTH.

## gates
- make -C port -j4: 0 warnings.
- make -C port unit: fail=0 all suites (2 pre-existing XFAILs stand).
  s3padsim 4/4: s06 91B, s12 92B, s02e01 128B, s00e05 3792B.

## FULL battery (tmp/vmerge6-final): 32 -> 23, NEW 0
cells 12784, 863.8s, tier full, seeds 0/16/17, sel e00/e01/e05/e09.
HEALED 9 (each owned by exactly ONE lane, first-hand black-box):
- e05trio 6: s00-e05, s00-e09, s05-e05, s07-e01, s09-n262144-e05, s11-e01.
- e01bulk 1: s02-e01. e09bulk 2: s08-e09, s09-n65536sp-e09. vpins 0.
EVO 10, ALL lane-SAME: e09bulk 8 (s03,s04,s07-n4095,s07-n65535,s09-n16384,
s11-n4097,s12,s13 @e09) + vpins 2 (s05-e09, s15-e09 = vpins EVO2).
merge==owning-lane bytes 19/19 (9 healed + 10 EVO). interaction = 0.

## HOLDOUT battery (tmp/vmerge6-final-hold): 8 = 8, NEW 0
EVO 2, both e09bulk lane-SAME, merge byte-identical to e09 head:
s17-n65537-e09 38148->38166, s18-n65536-e09 38078->38126.

## verdict
PURE ADDITIVE UNION. 9 flips = 6+1+2+0 lane claims, disjoint, no overlap,
no interaction. residue 23. safe for parent merge into lane-4.

## mailbox
- filed: QUESTION-v-merge6-1 (h3 conflict interaction), QUESTION-v-merge6-2
  (EVO adjudication). PARTIAL-v-merge6 touched t0/t1/t2.
- consumed: ANSWER-u-merge5-1 (redundant-merge precedent), ANSWER-u-pins-2
  (legA NEW0), ANSWER-v-e01bulk-2-ADD1 (e01 framing-bug context).
- no ANSWER-v-merge6-* existed at finalize; Q1 resolved empirically
  (union composes, 19/19 EQ), Q2 self-adjudicated from lane binaries.
