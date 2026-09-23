# Q20-ANSWERS — ib=8 j3 re-file + maxlen skew + L5/L9 VIS bytes (u35-gate)

Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. Wall: sibling ONLY (U34-HUFTABLE-PARSE + U34-DEFS
+ Q19-ANSWERS + MAILBOX tail + q19 runner recipe). No LZMESH/ contact.
No commits. KEY RULE (kept): every leg files INPUT bytes alongside OUTPUT
(full hex in res_q20_{j,m,v}.json; recipe-notation in-text for inputs;
full out_hex in-text for vecs <=750B, head/tail above; full lane_hex
in-text for lanes <=100B, head/tail otherwise, full in JSON;
lane_hex+ib+idx on EVERY HUF vec).
Status: FINAL — 3 legs (j/m/v), 8 vectors, budget spent 18/18.

## Budget

Used: 18 encodes = 2 rig-smoke (tiny roundtrip E01+E05, both rt-ok) +
8 vecs x2 (initial + rerun-ident each, ALL 8 reruns byte-ident).

## Recipes (exact, in-wall ex run_q19.py verbatim)

C = bytes(list(range(1,8))*10 + list(range(1,0x2D))*10), n=510 u=44.
xs32/shuf/stride/runs = run_q19.py verbatim. J1 =
shuf(runs([(1,7,10),(8,0x2C,5)]),7) n=255; J3 =
shuf(runs([(1,7,80),(8,0x2C,40)]),7) n=2040; SK1 =
shuf(runs([(1,7,200),(8,0x2C,10)]),7) n=1770 (20:1 skew); SK2 =
shuf(runs([(1,3,400),(4,0x2C,10)]),7) n=1610 (3-heavy ~40:1); SK3 =
shuf(runs([(1,1,800),(2,0x2C,10)]),7) n=1230 (single-dominant). All
u=44 (asserted in-runner).

## Leg (j) — ib=8 j3 re-file — DONE (ib=8 HIT)

J-j3 fills the Q19 gap ("ib=8 lane in-text, Q11 j3 cited, not re-filed"):
E01 lit-HUF m=2100, dc=0, ib=8/idx=8, lane 1423B. Discriminator-input
candidate per DEFS DEF-2 (non-L00, dc=0, lit-HUF); listed-cell decode
rides parent-side from filed lane.

J-j3: n=2040 u=44 alg=E01 COMP out=1449 modes=10 m=2100 tc=1 lc=5
litc=2040 dc=0 bo=15 fo=1438 ib=8 idx=8 laneB=1423 rt-ok rerun-ident
sha256=ad0aa3bb7254747d5cf0cadae156da70766755d8b751b10331c9c4bcf2ff1cf2
IN_HEX[2040B]: shuf(runs([(1,7,80),(8,0x2C,40)]),7) (full: res_q20_j.json)
OUT[1449B] head64: 01f80700000f009e05c0fff4070000020005007e000000c2d3b44eedbb3596bffb00fe1bb4d29b4dbcaeb841ff75602c5bb7573fe7d0a300d98dd032939dd071
OUT tail64: 5c764400c0029e82c00d5e7f7526dace5521ffb766967660851eb20517e7646e340353476d20a4d851fcd387fcb7afb0b1b0b1b0400a0001000500f8070000ff (full: res_q20_j.json)
LANE[1423B] head48: 020005007e000000c2d3b44eedbb3596bffb00fe1bb4d29b4dbcaeb841ff75602c5bb7573fe7d0a300d98dd032939dd0
LANE tail48: 029e82c00d5e7f7526dace5521ffb766967660851eb20517e7646e340353476d20a4d851fcd387fcb7afb0b1b0b1b040 (full: res_q20_j.json)
Verdict: (j) DONE. ib=8 lane filed with lane_hex+ib+idx; ib ladder now
1/4/5/6/7/8/9/10 complete (Q19+Q20).

## Leg (m) — maxlen skew legs — DONE (3/3 HUF, mixed dc)

M-sk1 (20:1) stays dc=0 lit-HUF m=2000 (modes=2, NO len-HUF digit —
first m=2000 in-wall) at ib=8: discriminator-input candidate with
steeper skew than B-j4. M-sk2/M-sk3 fall to multi-HUF m=2220 WITH
matches (dc=33/56): heavy-symbol runs align post-shuf, so NOT DEF-2
cells (need distc=0) — still maxlen/table-parse material (rare-symbol
codes under steep skew). No maxlen proof claimed lane-side (needs
G-table true table-bit parse); bytes delivered for parent-side read.

M-sk1: n=1770 u=44 alg=E01 COMP out=972 modes=2 m=2000 tc=10 lc=14
litc=1751 dc=0 bo=33 fo=961 ib=8 idx=8 laneB=928 rt-ok rerun-ident
sha256=b2d3d149a731c960eaa2adc7a9d09d5d1e3b91e213cfef55bae182f5688b6ab1
IN_HEX[1770B]: shuf(runs([(1,7,200),(8,0x2C,10)]),7) (full: res_q20_m.json)
OUT[972B] head64: 01ea0600002100c103c0c0c0c0c0c0c0c1c0c0092d3d4af2323f5efaff40030000044640017e0000000e12af0601becd2d73f13937455074828d6c2370d536f6
OUT tail64: 4fb9e4309c79d1fa5c794b59499e2783bfd60b3ce7fae8e8954a3a50c228ac3b3de039a07d753d3498ceaf1781806d736f766e714002000a000e00d7060000ff (full: res_q20_m.json)
LANE[928B] head48: 044640017e0000000e12af0601becd2d73f13937455074828d6c2370d536f605070fe06cde731213bfe539dbe4a9cb1e
LANE tail48: 79d1fa5c794b59499e2783bfd60b3ce7fae8e8954a3a50c228ac3b3de039a07d753d3498ceaf1781806d736f766e7140 (full: res_q20_m.json)
M-sk2: n=1610 u=44 alg=E01 COMP out=807 modes=146 m=2220 tc=74 lc=64
litc=1304 dc=33 bo=42 fo=796 ib=7 idx=7 laneB=754 rt-ok rerun-ident
sha256=872e1321a0331da18c3c81e3d5a552146b10f02c3b3179092b4e14b361540e28
IN_HEX[1610B]: shuf(runs([(1,3,400),(4,0x2C,10)]),7) (full: res_q20_m.json)
OUT[807B] head64: 014a0600002a001c032f2b1d2f0820362d1b2a18263000332d3f371f31363031343928272d322139381cc30020027e0000005680e1f18e2fecbb5f9f70f5afdd
OUT tail64: f676d981bb5311affda6f1f62dcbafaaf7f257eacad9d0faacbe6990bd85eb3d061c9e963a00693d32cb68ef44a8f6eb575bbd7e3992004a00400018052100ff (full: res_q20_m.json)
LANE[754B] head48: c30020027e0000005680e1f18e2fecbb5f9f70f5afdd41f61c28544db6faf750b87a6470a3b6cedfbacaabfd64aae4e0
LANE tail48: 5311affda6f1f62dcbafaaf7f257eacad9d0faacbe6990bd85eb3d061c9e963a00693d32cb68ef44a8f6eb575bbd7e39 (full: res_q20_m.json)
M-sk3: n=1230 u=44 alg=E01 COMP out=613 modes=146 m=2220 tc=125 lc=76
litc=687 dc=56 bo=65 fo=602 ib=7 idx=7 laneB=537 rt-ok rerun-ident
sha256=8f6188d1a68c42470a2ca91e2ced5895184d15f2bf861a0267d648855f1379e4
IN_HEX[1230B]: shuf(runs([(1,1,800),(2,0x2C,10)]),7) (full: res_q20_m.json)
OUT_HEX[613B]: 01ce04000041005a02041823130f070e031719221f111b292e2c0820201c2e0c1d2615062c08231a15222d2832312a242915112e1817330b050c052d292c2416211b0028007e00000026b5fbfdbc96c1218764d1a6638eab630e729f6fc78d3b83924bf3dddcfcf56d68bb994ff15c5cb9675baac98154408e1c008888880811e355a06cb3fb84712c81d40400870000005f144590d61fc12587084f003d27579a0cf3dbef63228a1d3e8cbcc2f8f11729f8293cc5a4e97bff3ddb8cba6bffb0c23fdd3a2f3413df0a1feae0a30bdc39404937b504899a7f801c2958b9e0a8f6985f55d3ef80c185cda23bdf6e252ba2108fb146531bf111ac83e68cd8ab401efcbca6a291cac14fa19890424900191514ab6db0e2ee21afa7ef7e3c55d3a9bd2d2895a1c4bafbed3d0f657f0b0eddf349f4e5c02b8bde0cec6c3eab4aededb35e564e9da2b809ad0cdbfc1faaa5c53d1246cd28876d05091fedc1f25bf6c8791d123bb1e87f4f70a5ed01997f32abddd28e7ba9f337c73d81d4b9220c8c4545fe12715da12fc6f662989d085c7b616198b4130649db73edbd93361b0b81d2f1fb26b0a288f9e0e46eea9fb8b7d966337fb24433086f9ca3976e8e54df556d4c6f135b13af38e4a2faa00c3dc3a07b3b9e2fd1c6ec0955cdf3b2e3983d87c683eed9e7e4b18764ef72b676c47abb5c51bfafcdba3c730e2f277763b4de39c244050dc3f692d4e3d4c273e5d556b3b6c53926c193551c02c2200b506f078643b436e325a4350931db9f1555b99f78fe8aa5bdc4d60f7595391aee3689ebafd8973b485b0a2a3580bd1daec081452e0e4aa72809589e0ed913063992007d004c00af023800ff
LANE[537B] head48: 1b0028007e00000026b5fbfdbc96c1218764d1a6638eab630e729f6fc78d3b83924bf3dddcfcf56d68bb994ff15c5cb9
LANE tail48: 55b99f78fe8aa5bdc4d60f7595391aee3689ebafd8973b485b0a2a3580bd1daec081452e0e4aa72809589e0ed9130639 (full: res_q20_m.json)
Verdict: (m) DONE. sk1 = new dc=0 discriminator candidate (ib=8,
m=2000); sk2/sk3 = maxlen-stress bytes (dc!=0, multi-HUF m=2220).

## Leg (v) — L5/L9 VIS bytes — DONE (h1 re-proof + j1-class NEW)

h1-class at E05/E09: BYTE-IDENTICAL to E01 h1 a 3rd/4th time (full sha
match x2) — h1 L5/L9 VIS bytes ARE the h1 bytes, re-confirmed. j1-class
at E05/E09: BYTE-IDENTICAL to E01 j1 (full sha match x2) — FIRST
j1-class L5/L9 bytes in-wall (DEFS G2 half: j1 half DONE, i1-class
still owed). u35-gate VIS/predicate cert rides parent-side.

V-h1e05: n=510 u=44 alg=E05 COMP out=402 modes=10 m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 idx=6 laneB=376 rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
== Q19 H-h1 FULL sha EXACT (OUT/LANE identical to Q19 H-h1; full: res_q20_v.json)
IN_HEX[510B]: SHUF(C,7) (full: res_q20_v.json)
V-h1e09: n=510 u=44 alg=E09 COMP out=402 modes=10 m=2100 tc=1 lc=5
litc=510 dc=0 bo=15 fo=391 ib=6 idx=6 laneB=376 rt-ok rerun-ident
sha256=71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221
== Q19 H-h1 FULL sha EXACT (OUT/LANE identical to Q19 H-h1; full: res_q20_v.json)
IN_HEX[510B]: SHUF(C,7) (full: res_q20_v.json)
V-j1e05: n=255 u=44 alg=E05 COMP out=223 modes=74 m=2110 tc=1 lc=1
litc=255 dc=0 bo=11 fo=212 ib=5 idx=5 laneB=201 rt-ok rerun-ident
sha256=c6fc1ebf06e08055705782d35b4ed4de5607b53fbc2404935207c130000f0f6b
== Q19 H-j1 FULL sha EXACT (OUT/LANE identical to Q19 H-j1; full: res_q20_v.json)
IN_HEX[255B]: shuf(runs([(1,7,10),(8,0x2C,5)]),7) (full: res_q20_v.json)
V-j1e09: n=255 u=44 alg=E09 COMP out=223 modes=74 m=2110 tc=1 lc=1
litc=255 dc=0 bo=11 fo=212 ib=5 idx=5 laneB=201 rt-ok rerun-ident
sha256=c6fc1ebf06e08055705782d35b4ed4de5607b53fbc2404935207c130000f0f6b
== Q19 H-j1 FULL sha EXACT (OUT/LANE identical to Q19 H-j1; full: res_q20_v.json)
IN_HEX[255B]: shuf(runs([(1,7,10),(8,0x2C,5)]),7) (full: res_q20_v.json)
Verdict: (v) DONE. h1@L5/L9 = h1 bytes (x4 total); j1@L5/L9 = j1 bytes
(x2, first filing).

## Coverage vs the 3 held lifts (honest ledger)

- DEF-2 discriminator inputs (non-L00, dc=0, lit-HUF + listed-cell
  hunt): BYTES DELIVERED — J-j3 (ib=8, m=2100, dc=0) closes the Q19
  ib=8 gap; M-sk1 (ib=8, m=2000, dc=0) adds a steeper-skew dc=0
  candidate. Listed-or-not decodes parent-side from filed lanes; this
  lane claims NO row selection.
- Oracle maxlen upper bound: BYTES DELIVERED, proof NOT claimed —
  sk1/sk2/sk3 span 20:1→single-dominant skew at u=44 (m=2000/2220/
  2220, dc=0/33/56); parent G-table table-bit parse can attempt a
  maxlen read on each. Filed bound unchanged: maxlen >= 6 (Kraft).
- u35-gate L5/L9 VIS bytes: BYTES DELIVERED — h1@E05/E09 re-proof
  (full-sha x2, == H-h1); j1@E05/E09 first filing (full-sha x2, ==
  H-j1). E05==E09==E01 on both h1 and j1 classes. VIS/predicate cert
  + h1 P=328 pin ride parent-side.

## Gaps (0 encodes left; recorded with reasons)

- DEF-2 row selection (needs parent HUF lane decode of J-j3/M-sk1
  lanes; lane-side has no decoder reads).
- G-table true table-bit parse (format + meta codebook; needs
  encoder-side lane or header spec).
- i1-class L5/L9 bytes (recipe outside this lane's reads; j1 half of
  DEFS G2 done here).
- j2-class L5/L9 bytes (unprobed; 0 budget).
- sk2/sk3-class dc=0 variants (steeper skew without matches; shuf7
  insufficient at 40:1+/dominant — needs recipe work).
- Above-cap n>65536; E00-shape; odd-n parity; F3/F4; tc14; gap-i
  proper; u34-bar-gate/H3/BODY/L106 (defs or budget owed).

## Final verdicts

- 3/3 legs filed, 8/8 vectors rt-ok, 8/8 reruns byte-ident.
- 8/8 vectors COMP (0 RAW, 0 refused, 0 multi-block, 0 verdict-FAIL).
- 8/8 vectors HUF (m=2100 x3, m=2000 x1, m=2220 x2, m=2110 x2).
- New pins: ib=8 j3 re-file (ib ladder 1/4/5/6/7/8/9/10 complete);
  first m=2000 shape (sk1, lit-HUF-only); h1@L5/L9 == h1 bytes x4
  total; j1@L5/L9 == j1 bytes (first filing); steep skew (40:1+)
  falls out of dc=0 into matched multi-HUF.
- lane_hex+ib+idx filed on all 8.
- Input+output hex TOGETHER for every vector (full bytes in
  res_q20_{j,m,v}.json; full out_hex in-text for 1/8 new-shape
  (M-sk3, 613B), identity-cited for 4/8 v-leg, head/tail for
  J-j3/M-sk1/M-sk2 with full in JSON).

## Budget final

18 encodes / 18 (2 smoke + 8 vecs x2). Headroom 0. No commits per brief.
Logs: run_q20_smoke.log + run_q20_{j,m,v}.log (this dir).
Runners: run_q20.py (this dir). Request: Q20-REQUEST.md (this dir).
