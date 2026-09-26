# LANE-W-MERGE7 (wave-W merge, Job F2)

BASE: ea59f563 (full-22/hold-8, tmp/verify-v/merged-*).
BRANCH: lanes/w-merge7. WT: tmp/wt-w-merge7. STYLE: caveman.

## heads
- green merged (NEW 0 all): w-pins dbe1496a (19), w-e01bulk ba55ea67 (21),
  w-store 095faa8d (21), w-e09bulk f2f7b03b (22=22, W9 default-off).
- red skipped: w1-e01 cc5c2017 + w2-duelterm a4b925b4 (wave-R base baa9db60, stale).
- memo excluded (not fix): w-memo2 f698ff44.
- conflicts: 0 (4/4 clean). w-e09bulk slot_best sig refactor composes (build clean).

## score
- full-4sel 17 seeds: 22->17 NEW 0. healed 5/5 predicted: s01-e01, s04n1000-e01,
  s09n16384-e01, s06-e09, s16-e09. union exact, no interaction loss.
- holdout 4 seeds: 8=8 NEW 0.
- EVO full 13/13 lane-SAME: 5 store (e01), 8 pins (e09, converging); 4 IDENT
  (s05/s09n262144/s14/s15 e09, all lanes == base). 0 interaction.
- EVO hold 4/4 lane-SAME: 2 store (s17/s18 e01), 2 pins (s17/s18 e09); 4 IDENT-base.
- s11-e09 sole len-ident EVO (o2393 p2397 b2397) -> QUESTION-w-merge7-2.
- gates: build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 6/6 incl new
  w-s04n1000 pin, xfails pre-existing); default env.

## mailbox
- Q1 (L1-overlap s09 risk): moot post-battery, s09 heal kept, no conflict.
- Q2 (s11 len-ident EVO): open. no ANSWER-w-merge7-* yet at commit time.
- consumed: none (no memo answer existed for merge7 threads; lane ANSWERs
  pre-date merge and were lane-consumed, not merge-consumed).

## residue (17)
e01x5: s03-n16384al s04-n100000al s07-n65535al s12-n65536al s13-n65535al.
e09x12: s03-n16384al s04-n100000al s05-n65537al s07-n4095al s07-n65535al
  s09-n16384al s09-n262144al s11-n4097al s12-n65536al s13-n65535al s14-n32768al
  s15-n262144al.
