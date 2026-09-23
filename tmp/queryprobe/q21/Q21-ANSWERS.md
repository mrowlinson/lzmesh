# Q21-ANSWERS — DEF-2 closer hunt (S-sk1b dc=0 NEW) + i1-class L5/L9 (u35-cert)

Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. Wall: sibling ONLY (U34-Q20-APPLY §5 + U34-DEFS
+ Q20-ANSWERS + MAILBOX tail + q20/q11 runner recipes + U34-Q19-APPLY
G2-context + Q11 i1 bytes for identity-compare). No LZMESH/ contact.
No commits. KEY RULE (kept): every leg files INPUT bytes alongside OUTPUT
(full hex in res_q21_{s,t,v}.json; recipe-notation in-text for inputs;
full out_hex in-text for vecs <=750B, head/tail above; full lane_hex
in-text for lanes <=100B, head/tail otherwise, full in JSON;
lane_hex+ib+idx on EVERY HUF vec).
Status: Final — 3 legs (s/t/v), 9 vectors, budget spent 20/20.

## Budget

Used: 20 encodes = 2 rig-smoke (tiny roundtrip E01+E05, both rt-ok) +
9 vecs x2 (initial + rerun-ident each, ALL 9 reruns byte-ident).

## Recipes (exact, in-wall ex run_q20.py/run_q11.py verbatim)

xs32/shuf/runs = run_q20.py verbatim; stride = run_q11.py verbatim.
SK1R = runs([(1,7,200),(8,0x2C,10)]) n=1770 (Q20 sk1 multiset);
SK1D = runs([(1,7,250),(8,0x2C,10)]) n=2120 (25:1);
SK1E = runs([(1,7,300),(8,0x2C,10)]) n=2470 (30:1);
SK2R = runs([(1,3,400),(4,0x2C,10)]) n=1610 (Q20 sk2 multiset);
SK3R = runs([(1,1,800),(2,0x2C,10)]) n=1230 (Q20 sk3 multiset);
I1 = shuf(runs([(1,0x2C,11)]),7) n=484 (run_q11.py VECS['i1'] verbatim).
All u=44 (asserted in-runner; stride/shuf are permutations).

## Leg (s) — sk1 neighborhood — DONE (1/4 dc=0: S-sk1b NEW candidate)

Seed-99 same-multiset reorder stays dc=0 lit-HUF (m=2100, tc=14,
ib=7) — a FRESH (lastL,k) deal over the sk1 codebook for the
parent-side listed-hit hunt. Seed-1234 falls to dc=1; steeper 25:1
and 30:1 fall to dc=2/dc=3 (same skew-ceiling shape as Q20 sk2/sk3:
heavier skew buys matches, not dc=0 codes). Listed-or-not decodes
ride parent-side from filed lanes.

S-sk1b: n=1770 u=44 alg=E01 COMP out=963 modes=10 m=2100 tc=14 lc=18
litc=1744 dc=0 bo=28 fo=952 ib=7 idx=7 laneB=924 rt-ok rerun-ident
sha256=e16df848693be4d664802bfa5c9c76dd4200582e260e95a53faded57055b466c
IN_HEX[1770B]: shuf(SK1R,99) (full: res_q21_s.json)
OUT[963B] head64: 01ea0600001c00b803c0416385d7ff4901000088e5345d9c233b4123044640017e0000000eba9d1d4544b66c0f4c2e20cf37dc0e0673ae914bc2e94e57fa15fb
OUT tail64: c639fdaaaea652064560dd56e2d51e66bf069fdbc431e5c73164bd5a9ab15d7b4611f82fe516ef7e9a13b271e9a07b77dd6db7d7390a000e001200d0060000ff (full: res_q21_s.json)
LANE[924B] head48: 044640017e0000000eba9d1d4544b66c0f4c2e20cf37dc0e0673ae914bc2e94e57fa15fbfb3fbeeb9925a19613012392
LANE tail48: a652064560dd56e2d51e66bf069fdbc431e5c73164bd5a9ab15d7b4611f82fe516ef7e9a13b271e9a07b77dd6db7d739 (full: res_q21_s.json)
S-sk1c: n=1770 u=44 alg=E01 COMP out=972 modes=530 m=2201 tc=19 lc=19
litc=1729 dc=1 bo=29 fo=961 ib=8 idx=8 laneB=932 rt-ok rerun-ident
sha256=418ba2ccb22e55f86a6d21c0912450557a15fe9e886d75ea0db45697fc6d40de
IN_HEX[1770B]: shuf(SK1R,1234) (full: res_q21_s.json)
OUT[972B] head64: 01ea0600001d00c103bd3e7461351e2b0b12851ab14fa74d6f3e776523044640017e0000000ec25f948bfdec300ebe68bc65a02b89b827be8572f8f1417390cc
OUT tail64: 09d98c9b1dc1f375ba7d9ef6a78a3064c6b70ebf527900d629c58e14aeeebf8cbec2e73c02eff7d321aec557008574726b73727140120213001300c1060100ff (full: res_q21_s.json)
LANE[932B] head48: 044640017e0000000ec25f948bfdec300ebe68bc65a02b89b827be8572f8f1417390cc8be9097d7337d357725cfa529d
LANE tail48: c1f375ba7d9ef6a78a3064c6b70ebf527900d629c58e14aeeebf8cbec2e73c02eff7d321aec557008574726b73727140 (full: res_q21_s.json)
S-sk1d: n=2120 u=44 alg=E01 COMP out=1124 modes=18 m=2200 tc=21 lc=24
litc=2069 dc=2 bo=35 fo=1113 ib=8 idx=8 laneB=1078 rt-ok rerun-ident
sha256=5188d488db65909a1b5bfb9ea3c109173ac4ae61a2f3d5df8c8accf01865eb0a
IN_HEX[2120B]: shuf(SK1D,7) 25:1 (full: res_q21_s.json)
OUT[1124B] head64: 014808000023005904448f0e9678144e440b024741180b372fff2b0300002706cc3730044620027e000000ae90540b66c92ea99a5277285936f4a867d98d306f
OUT tail64: 1b1284dfcc92663d62d060dc04d816bcbe29979b7ec9256dd65322b27b765ff986742615aca66c0a0de94033069480848d867f824012001500180015080200ff (full: res_q21_s.json)
LANE[1078B] head48: 044620027e000000ae90540b66c92ea99a5277285936f4a867d98d306faea72b1692b2bcd93beed7835671ca339b77dc
LANE tail48: 92663d62d060dc04d816bcbe29979b7ec9256dd65322b27b765ff986742615aca66c0a0de94033069480848d867f8240 (full: res_q21_s.json)
S-sk1e: n=2470 u=44 alg=E01 COMP out=1275 modes=18 m=2200 tc=24 lc=32
litc=2411 dc=3 bo=44 fo=1264 ib=8 idx=8 laneB=1220 rt-ok rerun-ident
sha256=943bbc8c27aeeae1665374a06580480570e1c0a8be3f0aefc527215804b7b43d
IN_HEX[2470B]: shuf(SK1E,7) 30:1 (full: res_q21_s.json)
OUT[1275B] head64: 01a60900002c00f0043809b6241021933b045a876e05020b8079632598ff85010000436bff570100001e3a1a044620027e000000ae20778706fbbdaadcd70bcb
OUT tail64: 55a3ae0db265b813b7932e57c2143aeeb6dc2e88b0c803bb3169fba6c30f5bd8992a83f4a68871db20c72d1600a8979296979596401200180020006b090300ff (full: res_q21_s.json)
LANE[1220B] head48: 044620027e000000ae20778706fbbdaadcd70bcb2c864b81e7962dee585c17a0ac4f05f65f9ab2261713d555754d5c2e
LANE tail48: 65b813b7932e57c2143aeeb6dc2e88b0c803bb3169fba6c30f5bd8992a83f4a68871db20c72d1600a897929697959640 (full: res_q21_s.json)
Verdict: (s) DONE. S-sk1b = new dc=0 discriminator-input candidate
(ib=7, m=2100); c/d/e = near-miss bytes (dc=1/2/3, skew ceiling).

## Leg (t) — steep-skew dc=0 recipe — DONE (0/3 dc=0; recipe REFUTED)

Stride-spread backfires: deterministic interleave builds PERIODIC
structure the matcher eats (dc=16/18, out collapses to 182/185B —
near-memset shapes, litc=65/89 of n=1610/1230). Seed-99 sk2 reorder
stays matched (dc=26, m=2200 not 2220). Stride is the WRONG recipe
direction for sk2/sk3-class dc=0; the Q20 gap (steeper skew without
matches) stays open. Bytes still maxlen/table-parse material
(rare-symbol codes under single-dominant skew, matched regime).

T-sk2s: n=1610 u=44 alg=E01 COMP out=182 modes=146 m=2220 tc=59 lc=43
litc=65 dc=18 bo=27 fo=171 ib=6 idx=6 laneB=144 rt-ok rerun-ident
sha256=8cca581d7ade4e49ebbaeb13dbbd525585a9fc09d1700713b22ca576af88182e
IN_HEX[1610B]: stride(SK2R,37) (full: res_q21_t.json)
OUT_HEX[182B]: 014a0600001b00ab00161315121e13151e32151e3f151e131e3c1e033005007e0000009692190e68f20942801a00c407004440e5ba217b8851008017000080c5266a87a6024acf9dfc9f4a199e40f2f830686d0814f4b6ec983380282c6194b415c83176cd009481c3175570c8171111ecb6c5459df6420d6f48dc6005a289cfbf73908c051bb283f17091291cd75adb68408081833403c2fa32b5271169a3cb0f2650d616aad33c4ed33092003b002b0041001200ff
LANE[144B] head48: 033005007e0000009692190e68f20942801a00c407004440e5ba217b8851008017000080c5266a87a6024acf9dfc9f4a
LANE tail48: 6005a289cfbf73908c051bb283f17091291cd75adb68408081833403c2fa32b5271169a3cb0f2650d616aad33c4ed330 (full: res_q21_t.json)
T-sk3s: n=1230 u=44 alg=E01 COMP out=185 modes=146 m=2220 tc=51 lc=39
litc=89 dc=16 bo=25 fo=174 ib=6 idx=6 laneB=149 rt-ok rerun-ident
sha256=92554bfab2a368c4c9e648499bc97ad086e1bfc518fc4a5331b44a1b4eaf8f75
IN_HEX[1230B]: stride(SK3R,37) (full: res_q21_t.json)
OUT_HEX[185B]: 01ce0400001900ae0009050905080508052410241024332438020005007e000000c21762fc9e15f694939c011300203e002012122d418609008007000080c7c308f0402fb53990c37303417d4ce28a02fe41b77781e2abac208001fdc12123f350ba86579221660550c1092b5178f8e773650ecfc486e412eb6ab618f848a9b6d6a37b5a5a2f50880d83e6f6ed8d3dfb6c47506b1d4808bcc808e3ee2eb2099c21491f0c05401345e8f338cff33092003300270059001000ff
LANE[149B] head48: 020005007e000000c21762fc9e15f694939c011300203e002012122d418609008007000080c7c308f0402fb53990c373
LANE tail48: a9b6d6a37b5a5a2f50880d83e6f6ed8d3dfb6c47506b1d4808bcc808e3ee2eb2099c21491f0c05401345e8f338cff330 (full: res_q21_t.json)
T-sk2b: n=1610 u=44 alg=E01 COMP out=805 modes=18 m=2200 tc=71 lc=60
litc=1354 dc=26 bo=95 fo=794 ib=7 idx=7 laneB=699 rt-ok rerun-ident
sha256=4a06ad2d7083ee308eff758eb2de4d93352f6f9bc16959cc424f802a090c9859
IN_HEX[1610B]: shuf(SK2R,99) (full: res_q21_t.json)
OUT[805B] head64: 014a0600005f001a030603012b3c440f1225070222170a1e15140806050b271328211c0c9107191f050600150514042c090b27121a030c0d0303080f06020b10
OUT tail64: ccab7099eb9e22f5efd538871db6ad102f784464a83d481cdddc7470e7e11e727f5da06f233ee23101a096ee9302602a163b8d4e39120047003c004a051a00ff (full: res_q21_t.json)
LANE[699B] head48: c30020027e00000056187faf5734f3d7791a09507f7d6f4d8f73c2d3d64671742a8eace665d1479341688b021b392af8
LANE tail48: 9e22f5efd538871db6ad102f784464a83d481cdddc7470e7e11e727f5da06f233ee23101a096ee9302602a163b8d4e39 (full: res_q21_t.json)
Verdict: (t) DONE. 0/3 dc=0; stride recipe refuted (periodic-match
collapse); sk2/sk3-class dc=0 still open.

## Leg (v) — i1-class L5/L9 — DONE (FIRST i1-class L5/L9 bytes)

i1-class at E05/E09: BYTE-IDENTICAL to Q11 i1@E01 (full sha match
x2) — FIRST i1-class L5/L9 bytes in-wall, DEFS G2 i1 half DONE (j1
half was Q20). Third class showing E05==E09==E01 (h1, j1, i1).
VIS/predicate cert + h1 P=328 pin ride parent-side (no new h1
vector: h1@L5/L9 already x4-identical, pin needs VIS model).

V-i1e05: n=484 u=44 alg=E05 COMP out=389 modes=10 m=2100 tc=1 lc=5
litc=484 dc=0 bo=15 fo=378 ib=6 idx=6 laneB=363 rt-ok rerun-ident
sha256=f98391053736f60bbfeb80a91abe5c3a9979badbe11b4f73174f2575af22dd39
== Q11 i1@E01 FULL sha EXACT (OUT/LANE identical to res_q11_ijk i1; full: res_q21_v.json)
IN_HEX[484B]: shuf(runs([(1,0x2C,11)]),7) (full: res_q21_v.json)
V-i1e09: n=484 u=44 alg=E09 COMP out=389 modes=10 m=2100 tc=1 lc=5
litc=484 dc=0 bo=15 fo=378 ib=6 idx=6 laneB=363 rt-ok rerun-ident
sha256=f98391053736f60bbfeb80a91abe5c3a9979badbe11b4f73174f2575af22dd39
== Q11 i1@E01 FULL sha EXACT (OUT/LANE identical to res_q11_ijk i1; full: res_q21_v.json)
IN_HEX[484B]: shuf(runs([(1,0x2C,11)]),7) (full: res_q21_v.json)
Verdict: (v) DONE. i1@L5/L9 = i1 bytes (x2, first filing); G2 byte
debt fully filed (j1 Q20 + i1 Q21).

## Coverage vs G1/G2 (honest ledger)

- DEF-2 closer hunt (G1): 1 NEW dc=0 input — S-sk1b (same sk1
  codebook, fresh (lastL,k) deal, ib=7 m=2100) joins M-sk1 as a
  discriminator-input candidate. Listed-or-not decodes parent-side;
  this lane claims NO row selection, NO listed-hit proof.
- Skew ceiling (new pin): 20:1 holds dc=0 only on some orders
  (shuf7 YES, shuf99 YES, shuf1234 NO dc=1); 25:1/30:1/40:1+ all
  matched (dc=2/3/26-33). dc=0 skew ceiling at u=44 sits between
  20:1 and 25:1 for shuf-order inputs.
- sk2/sk3-class dc=0 (G1 recipe): stride REFUTED (periodic
  collapse to 182/185B, dc=16/18). Gap still open; next recipe
  must break runs WITHOUT periodicity (e.g. wider seed sweep on
  the sk1 20:1 multiset, or sub-25:1 intermediate skews).
- u35-cert bytes (G2): i1 half DONE (x2 sha-exact vs E01); G2 byte
  debt fully filed. h1 P=328 pin untouched lane-side (parent VIS
  model owed, not bytes).

## Gaps (0 encodes left; recorded with reasons)

- DEF-2 row selection (needs parent HUF lane decode of S-sk1b;
  lane-side has no decoder reads).
- sk2/sk3-class dc=0 variants (stride refuted; needs non-periodic
  recipe work).
- G-table true table-bit parse (format + meta codebook; needs
  encoder-side lane or header spec).
- h1 P=328 dense-VIS pin + VIS/predicate cert (parent-side model,
  not probe bytes).
- j2-class L5/L9 bytes (unprobed; 0 budget).
- Above-cap n>65536; E00-shape; odd-n parity; F3/F4; tc14; gap-i
  proper; u34-bar-gate/H3/BODY/L106 (defs or budget owed).

## Final verdicts

- 3/3 legs filed, 9/9 vectors rt-ok, 9/9 reruns byte-ident.
- 9/9 vectors COMP (0 RAW, 0 refused, 0 multi-block, 0 verdict-FAIL).
- 9/9 vectors HUF (m=2100 x3, m=2201 x1, m=2200 x3, m=2220 x2).
- New pins: S-sk1b dc=0 (fresh-deal discriminator candidate);
  i1@L5/L9 == i1 bytes (first filing, G2 bytes complete);
  E05==E09==E01 on 3rd class; dc=0 skew ceiling 20:1–25:1;
  stride-spread refuted for dc=0 (periodic-match collapse).
- lane_hex+ib+idx filed on all 9.
- Input+output hex TOGETHER for every vector (full bytes in
  res_q21_{s,t,v}.json; full out_hex in-text for 2/9 new-shape
  (T-sk2s 182B, T-sk3s 185B), identity-cited for 2/9 v-leg,
  head/tail for S-x4/T-sk2b with full in JSON).

## Budget final

20 encodes / 20 (2 smoke + 9 vecs x2). Headroom 0. No commits per brief.
Logs: run_q21_smoke.log + run_q21_{s,t,v}.log (this dir).
Runners: run_q21.py (this dir). Request: Q21-REQUEST.md (this dir).
