# Q22-ANSWERS — DEF-2 hunt round 2 (seed sweep + sub-25:1 skews; 3 NEW dc=0)

Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. Wall: sibling ONLY (U34-Q21-APPLY §5 G1 + U34-DEFS
+ Q21-ANSWERS + MAILBOX tail). No LZMESH/ contact. No commits. KEY RULE
(kept): every leg files INPUT bytes alongside OUTPUT (full hex in
res_q22_{s,m}.json; recipe-notation in-text for inputs; full out_hex
in-text for vecs <=750B, head/tail above; full lane_hex in-text for
lanes <=100B, head/tail otherwise, full in JSON; lane_hex+ib+idx on
EVERY HUF vec).
Status: Final — 2 legs (s/m), 9 vectors, budget spent 20/20.

## Budget

Used: 20 encodes = 2 rig-smoke (tiny roundtrip E01+E05, both rt-ok) +
9 vecs x2 (initial + rerun-ident each, ALL 9 reruns byte-ident).

## Recipes (exact, in-wall ex run_q21.py verbatim)

xs32/shuf/runs = run_q21.py verbatim. NO stride (refuted Q21).
SK1R = runs([(1,7,200),(8,0x2C,10)]) n=1770 (sk1 20:1 multiset);
SK21/22/23/24 = runs([(1,7,c),(8,0x2C,10)]) c=210/220/230/240
n=1840/1910/1980/2050 (21:1/22:1/23:1/24:1). All u=44 (asserted
in-runner; shuf is a permutation).

## Leg (s) — seed sweep — DONE (2/5 dc=0: f17 + f42 NEW candidates)

Two fresh dc=0 deals over the sk1 20:1 codebook. NOTE the shape
difference vs Q20/Q21 dc=0 cells (M-sk1/S-sk1b were m=2100
lit-HUF-only): both new cells are m=2200 (m1=2,m2=2) with litc
1738/1724 of n=1770 — parent-side listed-hit hunt material, decode
rides parent-side. S-sk1f17 is the FIRST ib=8 dc=0 sk1-class deal
(ib=8/idx=8); S-sk1f42 is ib=7.

S-sk1f3: n=1770 u=44 alg=E01 COMP out=976 modes=530 m=2201 tc=19 lc=23
litc=1730 dc=1 bo=33 fo=965 ib=7 idx=7 laneB=932 rt-ok rerun-ident
sha256=6ccfebb9d8ead42c85258ddad9ed04f0dc0dcba1f605085e28abd8a07181a06a
IN_HEX[1770B]: shuf(SK1R,3) (full: res_q22_s.json)
OUT[976B] head64: 01ea0600002100c5037301220a74c7643a0605796926d82044860eff2c01000023044640017e0000000e02e06a668816d8657c3dfe155c6c922f3cc8452fef52
OUT tail64: 948b3cccefff65da5b3ccd5d5ee281f750af41f0239b129875453d3c3c63c6b7a9dde2019f1c122c395c790a8c017d39fd3d9fc339120213001700c2060100ff (full: res_q22_s.json)
LANE[932B] head48: 044640017e0000000e02e06a668816d8657c3dfe155c6c922f3cc8452fef52cc4d39e96c5f79c7f1cc781cf531c8955b
LANE tail48: ff65da5b3ccd5d5ee281f750af41f0239b129875453d3c3c63c6b7a9dde2019f1c122c395c790a8c017d39fd3d9fc339 (full: res_q22_s.json)
S-sk1f17: n=1770 u=44 alg=E01 COMP out=974 modes=18 m=2200 tc=16 lc=20
litc=1738 dc=0 bo=29 fo=963 ib=8 idx=8 laneB=934 rt-ok rerun-ident
sha256=8d69f8969ad8eeabdb8730cc5f3c3eb283b6a3fa0d42438bcbd40882c2108f84
IN_HEX[1770B]: shuf(SK1R,17) (full: res_q22_s.json)
OUT[974B] head64: 01ea0600001d00c3039a15c116d65152618c5d2513243eff990100001d044640017e0000000eea78fe9ef407adae676f2fe832e62343250472add7e00d1e6330
OUT tail64: 60a06ceb5457378d3b101d2ee087c833498d4ba1a435992e67ca3cbe5cf09bb7ca7d7db9cbeadee5f0c6196b0d8176716b756e7640120010001400ca060000ff (full: res_q22_s.json)
LANE[934B] head48: 044640017e0000000eea78fe9ef407adae676f2fe832e62343250472add7e00d1e633016a5153611c6e39334e9998874
LANE tail48: 57378d3b101d2ee087c833498d4ba1a435992e67ca3cbe5cf09bb7ca7d7db9cbeadee5f0c6196b0d8176716b756e7640 (full: res_q22_s.json)
S-sk1f42: n=1770 u=44 alg=E01 COMP out=976 modes=18 m=2200 tc=22 lc=26
litc=1724 dc=0 bo=35 fo=965 ib=7 idx=7 laneB=930 rt-ok rerun-ident
sha256=e2d40bb0fb5f4047cf9f04d2aeedbf700a48f106c15041819679f5da36729566
IN_HEX[1770B]: shuf(SK1R,42) (full: res_q22_s.json)
OUT[976B] head64: 01ea0600002300c5031d0103541dcff2ff0d01000026270e044c2d9500006b780b922c044640017e0000000eca4cd3e21f571af5a835ec3a6790bc84c02198a1
OUT tail64: 9c79b58ddfd3cceb38010388f7e160504e93e8f394d71812035090e3740acfba9369b8d353cf34d4de012c420410f839deeea6d339120016001a00bc060000ff (full: res_q22_s.json)
LANE[930B] head48: 044640017e0000000eca4cd3e21f571af5a835ec3a6790bc84c02198a1a1474aa83d9996a0d131d28a3399302e2c2087
LANE tail48: d3cceb38010388f7e160504e93e8f394d71812035090e3740acfba9369b8d353cf34d4de012c420410f839deeea6d339 (full: res_q22_s.json)
S-sk1f777: n=1770 u=44 alg=E01 COMP out=976 modes=530 m=2201 tc=16 lc=20
litc=1735 dc=1 bo=30 fo=965 ib=7 idx=7 laneB=935 rt-ok rerun-ident
sha256=f8cd0c19781585838a89455522e9394a7db5fcc92b1e871e678e56bcee4589b7
IN_HEX[1770B]: shuf(SK1R,777) (full: res_q22_s.json)
OUT[976B] head64: 01ea0600001e00c5035c8996a037ff650100002222ad3315ad3b862b0d39044640017e0000000ecac0e52b970a3d7fee7a4892679caac0c0123c7adeb15091a3
OUT tail64: c30eff42647928665da5f6b4510dce0066094e2e79dcfee5451946fa91b257ff709df2b19ffec7f98f7f6748cf00ffb81c2f87bf39120210001400c7060100ff (full: res_q22_s.json)
LANE[935B] head48: 044640017e0000000ecac0e52b970a3d7fee7a4892679caac0c0123c7adeb15091a3c6e4e856fd521bcc509692d75da1
LANE tail48: 7928665da5f6b4510dce0066094e2e79dcfee5451946fa91b257ff709df2b19ffec7f98f7f6748cf00ffb81c2f87bf39 (full: res_q22_s.json)
S-sk1f31337: n=1770 u=44 alg=E01 COMP out=975 modes=18 m=2200 tc=22 lc=22
litc=1719 dc=2 bo=33 fo=964 ib=8 idx=8 laneB=931 rt-ok rerun-ident
sha256=e9498cd6a39f9c7430e0a01b77181ec09c0a368d70b0357331f0c3221b7a1966
IN_HEX[1770B]: shuf(SK1R,31337) (full: res_q22_s.json)
OUT[975B] head64: 01ea0600002100c40315610ae22216373fbb9a0ed2ab130d0c031f803d7306033e044640017e0000000efac1f91c5406efc1e0c9b7dd88bf04371cfe4ee762c6
OUT tail64: 0b20fbeab191487cc1935a2466047a582531304fe07684ff887c07082aed1eaf8abb11bf2e33d3626ec3fb16b0846f747771706f40120016001600b7060200ff (full: res_q22_s.json)
LANE[931B] head48: 044640017e0000000efac1f91c5406efc1e0c9b7dd88bf04371cfe4ee762c67351d4d4cb8cfffb76585da98945cdc1a3
LANE tail48: 91487cc1935a2466047a582531304fe07684ff887c07082aed1eaf8abb11bf2e33d3626ec3fb16b0846f747771706f40 (full: res_q22_s.json)
Verdict: (s) DONE. 2 NEW dc=0 discriminator-input candidates (f17
ib=8, f42 ib=7, both m=2200); f3/f777/f31337 = near-miss bytes
(dc=1/1/2). 20:1 order tally now 8 orders: dc=0 on shuf7/99/17/42
(4/8); matched on shuf1234/3/777 (dc=1) + shuf31337 (dc=2).

## Leg (m) — sub-25:1 skews — DONE (1/4 dc=0: M-sk24 24:1 NEW)

24:1 HOLDS dc=0 at shuf7 (m=2200, tc=19, ib=8, litc=2011 of n=2050)
while 21:1/22:1/23:1 fall to dc=1 at the same seed — order dominates
skew, ceiling is order-dependent. The shuf7 ceiling narrows to
between 24:1 (dc=0) and 25:1 (dc=2, Q21). M-sk24 = steepest dc=0
codebook in-wall, FIRST 24:1 dc=0 filing.

M-sk21: n=1840 u=44 alg=E01 COMP out=1004 modes=514 m=2001 tc=11 lc=19
litc=1814 dc=1 bo=40 fo=993 ib=7 idx=7 laneB=953 rt-ok rerun-ident
sha256=dfa1c6d0fac1c08f0b6537b39e241f76685ab2b9bda231d9a589b430642c208d
IN_HEX[1840B]: shuf(SK21,7) 21:1 (full: res_q22_m.json)
OUT[1004B] head64: 01300700002800e103c0c0c0c0e4c0c0c1c1c0c0fc39042818839c18ff85010000a9ff160200002f044640017e0000000e5a74fd18883ee95584d3d9766648ff
OUT tail64: eadc6a26cb64be73bcadab99f208a1c4fbd7bbd1f33d4116c235f53c8be0e672c9622817ae9e3098c9722ac141017b3a7d8eb7e73902020b00130016070100ff (full: res_q22_m.json)
LANE[953B] head48: 044640017e0000000e5a74fd18883ee95584d3d9766648ffdd5f24405b10090483801dd7c7eb5abbe1d86f3f7ecb5c5e
LANE tail48: 64be73bcadab99f208a1c4fbd7bbd1f33d4116c235f53c8be0e672c9622817ae9e3098c9722ac141017b3a7d8eb7e739 (full: res_q22_m.json)
M-sk22: n=1910 u=44 alg=E01 COMP out=1036 modes=530 m=2201 tc=18 lc=25
litc=1871 dc=1 bo=35 fo=1025 ib=8 idx=8 laneB=990 rt-ok rerun-ident
sha256=bf69a0279987cf12da9f8f4469443eeeb0558097546ea68348d658496a3a84ec
IN_HEX[1910B]: shuf(SK22,7) 22:1 (full: res_q22_m.json)
OUT[1036B] head64: 017607000023000104550b11adffff000000210099b5d04e26943c4326ff110100003c044640017e0000000e9a4df897031b8f1685a6d6837cb1cbc5ffe4e981
OUT tail64: 61b03c8f69fd1f02653e82a18171ae6029a0144e34995b4844dbc719e7a59fbc3dbd485bb9ad6115dfc9ee97008b78737c777b75401202120019004f070100ff (full: res_q22_m.json)
LANE[990B] head48: 044640017e0000000e9a4df897031b8f1685a6d6837cb1cbc5ffe4e981f0072a1e44b7774cfd3b3af76b793a878daa43
LANE tail48: fd1f02653e82a18171ae6029a0144e34995b4844dbc719e7a59fbc3dbd485bb9ad6115dfc9ee97008b78737c777b7540 (full: res_q22_m.json)
M-sk23: n=1980 u=44 alg=E01 COMP out=1074 modes=530 m=2201 tc=15 lc=27
litc=1946 dc=1 bo=37 fo=1063 ib=8 idx=8 laneB=1026 rt-ok rerun-ident
sha256=b48a4409e74e1e4b144050a2bcdb1451bd84638dfe683ddc3e1f6a42901ea4ee
IN_HEX[1980B]: shuf(SK23,7) 23:1 (full: res_q22_m.json)
OUT[1074B] head64: 01bc07000025002704ffd10100003affff0000000831e3ff9f0100000c00542804b6234232044620027e000000ae50600c31a874c71f4145f2448854849a67fb
OUT tail64: 3a974fda216a1f20b8f07b9866075d7c8794ba89717fd5366f91aa2c2706e3fbb3a04fd43c74bdaaa45b6dda04897e7e7a8384774012020f001b009a070100ff (full: res_q22_m.json)
LANE[1026B] head48: 044620027e000000ae50600c31a874c71f4145f2448854849a67fb4fc9219dd60e5c7e76fb9c4ad43d74522ade0876b1
LANE tail48: 6a1f20b8f07b9866075d7c8794ba89717fd5366f91aa2c2706e3fbb3a04fd43c74bdaaa45b6dda04897e7e7a83847740 (full: res_q22_m.json)
M-sk24: n=2050 u=44 alg=E01 COMP out=1097 modes=18 m=2200 tc=19 lc=27
litc=2011 dc=0 bo=36 fo=1086 ib=8 idx=8 laneB=1050 rt-ok rerun-ident
sha256=ad4ae0bfdb87455036cacd4a2cb93a1ac965f7e7e00bd8bda9cdfaf707d1e749
IN_HEX[2050B]: shuf(SK24,7) 24:1 (full: res_q22_m.json)
OUT[1097B] head64: 010208000024003e0404833c77224a023812ff4e0200004a360c846aff7b010000361a1c044620027e000000ae5039048bbe7009771bf2941fbfdf67ba538df7
OUT tail64: 150e5468b260a6fc8f453ef4f5a9bcbae13252aeb97a319a092dfd33052be956350b9a331251f66e0b26c20906917f80807f7a8740120013001b00db070000ff (full: res_q22_m.json)
LANE[1050B] head48: 044620027e000000ae5039048bbe7009771bf2941fbfdf67ba538df7733b4ab82a5a72ec72c232ee2aab15577bff5095
LANE tail48: 60a6fc8f453ef4f5a9bcbae13252aeb97a319a092dfd33052be956350b9a331251f66e0b26c20906917f80807f7a8740 (full: res_q22_m.json)
Verdict: (m) DONE. M-sk24 = new dc=0 candidate at 24:1 (steepest
dc=0 in-wall); sk21/22/23 = near-miss bytes (dc=1 x3). Ceiling
non-monotonic in skew at fixed seed — order dominates.

## Coverage vs G1 (honest ledger)

- DEF-2 closer hunt (G1): 3 NEW dc=0 inputs — S-sk1f17 (ib=8),
  S-sk1f42 (ib=7), M-sk24 24:1 (ib=8). All three are m=2200 shape
  (NOT lit-HUF-only m=2100 like M-sk1/S-sk1b) — new codebook shape
  for the parent-side listed-hit hunt. Listed-or-not decodes
  parent-side; this lane claims NO row selection, NO listed-hit proof.
- Skew ceiling (narrowed): 24:1 holds dc=0 on at least one shuf
  order; 25:1/30:1 matched (Q21). shuf7 ceiling now between 24:1
  and 25:1. But 21:1–23:1 fall to dc=1 at shuf7, so the ceiling is
  order-dependent, not a pure skew function.
- 20:1 order tally: 8 orders probed (7/99/17/42 dc=0; 1234/3/777
  dc=1; 31337 dc=2) — dc=0 rate 4/8, seed sweep still productive.

## Gaps (0 encodes left; recorded with reasons)

- DEF-2 row selection (needs parent HUF lane decode of the 3 new
  dc=0 cells; lane-side has no decoder reads).
- Order recipes that hold dc=0 at >=25:1 (seed sweep on SK1D/SK1E
  multisets unprobed; 0 budget).
- G-table true table-bit parse (format + meta codebook; needs
  encoder-side lane or header spec).
- j2-class L5/L9 bytes (unprobed; 0 budget).
- Above-cap n>65536; E00-shape; odd-n parity; F3/F4; tc14; gap-i
  proper; u34-bar-gate/H3/BODY/L106 (defs or budget owed).

## Final verdicts

- 2/2 legs filed, 9/9 vectors rt-ok, 9/9 reruns byte-ident.
- 9/9 vectors COMP (0 RAW, 0 refused, 0 multi-block, 0 verdict-FAIL).
- 9/9 vectors HUF (m=2200 x4, m=2201 x4, m=2001 x1).
- New pins: 3 dc=0 candidates (S-sk1f17 ib=8, S-sk1f42 ib=7,
  M-sk24 24:1 ib=8 — steepest dc=0 in-wall); m=2200 dc=0 shape
  (first non-lit-HUF-only dc=0 sk1-class cells); shuf7 skew
  ceiling 24:1–25:1; ceiling order-dependence (21–23:1 dc=1 at
  shuf7 while 24:1 holds dc=0).
- lane_hex+ib+idx filed on all 9.
- Input+output hex TOGETHER for every vector (full bytes in
  res_q22_{s,m}.json; head/tail in-text for 9/9, full in JSON).

## Budget final

20 encodes / 20 (2 smoke + 9 vecs x2). Headroom 0. No commits per brief.
Logs: run_q22_smoke.log + run_q22_{s,m}.log (this dir).
Runners: run_q22.py (this dir). Request: Q22-REQUEST.md (this dir).
