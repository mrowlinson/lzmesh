# Q18-ANSWERS — corrected-shape probes for 3 held lifts (B-TAB / META / L1-only)

Rig: oq.py dlopen Apple libcompression, black-box; parse_comp + verdict +
rerun-ident per vector. Wall: sibling ONLY (U34-Q17-APPLY + Q17-ANSWERS +
U34-VERIFY-R1 + MAILBOX tail). No LZMESH/ contact. No commits.
KEY RULE (kept): every leg files INPUT bytes alongside OUTPUT (full hex in
res_q18_{a,b,c,d,e}.json; recipe-notation in-text for 256B+ inputs, full
in-text hex for b-leg + ALL out_hex 23-128B).
Status: FINAL — 5 legs (a/b/c/d/e), 13 vectors, budget spent 30/30.

## Budget

Used: 30 encodes / 30 = 4 rig-smoke (oq.py self-test at introspect, one shot
each e00/e01/e05/e09) + 13 vecs x2 (initial + rerun-ident each, ALL 13 reruns
byte-ident). Headroom 0.

## Recipes (exact; Cext reconstructed in-lane with ZERO encodes)

Cext(n): C[0:77]=01..07 x11, C[77:114]=08..2c, C[i>=114]=((i-114)%44)+1
(exact Q17-C for n<=509 — verified vs filed z1 decode: head + b77_113 +
tail 28/29/2a/2b all match; n>509 continues the T44 phase, flagged ext).
VIS(n) = (i%95)+0x20 tiling (dense-visible GUESS, labeled).
TILE128 = Cext(128). b1=0x2a x64, b2=0x00 x128, b3=AB x64.

## Leg (a) — B-TAB small-HUF hunt, E01 — DONE (0222 NOT found; freeze found)

a1..a4 ALL m=0100 w1-class with IDENTICAL 5B lane 0602000008 (ib=1 idx=4).
Shape parse-FROZEN from n=510 up (a2/a3/a4/d1/d2: out=80 bo=64 fo=69;
hashes differ only in ds/trailing token bytes). a1 (n=256, out=76 lc=4)
is the smallest w1-plain vector in-wall. a2 = PLAIN backbone vs Q17 z1/z2
flips (z2 head-flip: bo=65/fo=70/u=45; a2 plain: bo=64/fo=69/u=44).

a1: n=256 u=44 tag=CEXT COMP out=76 modes=0x0008 m=0100 tc=2 lc=4
litc=44 dc=2 bo=60 fo=65 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=2b372ad89d7617bc(full: res_q18_a.json)
IN_HEX[256B]: Cext(256) (full: res_q18_a.json a1.in_hex)
OUT_HEX[76B]: 01000100003c0041000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff0325226d061306020000080800020004002c000200ff
a2: n=510 u=44 tag=CEXT COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=7294a0f509c2156d(full: res_q18_a.json)
IN_HEX[510B]: Cext(510) = EXACT Q17-C[0:509] ++ C[509]=2c (full: res_q18_a.json)
OUT_HEX[80B]: 01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff
a3: n=1024 u=44 tag=CEXT COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=397911b62484458b(full: res_q18_a.json)
IN_HEX[1024B]: Cext(1024) (full: res_q18_a.json a3.in_hex)
OUT_HEX[80B]: 0100040000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6d030000061306020000080800020008002c000200ff
a4: n=2048 u=44 tag=CEXT COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=e520d19c3f465cf4(full: res_q18_a.json)
IN_HEX[2048B]: Cext(2048) (full: res_q18_a.json a4.in_hex)
OUT_HEX[80B]: 0100080000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6d070000061306020000080800020008002c000200ff
Verdict: (a) DONE. No m=0222 at 256..2048 (smooth inputs freeze at 80B
w1-shape). Filing correction DELIVERED: lane_hex + ib + idx_size on all 4
(the bytes Q17 omitted). Listed-lane (L in {7,9,10}) / L00 / lastL decode
rides parent-side from filed lane bytes.

## Leg (b) — META-DEGENERATE nz=1 hunt, E01 — DONE (shapes produced + filed)

b1/b2 = NEW u=1 singleton shape: 23B, modes=73 (0x49), m=1110, tc=1 lc=1
litc=1 dc=0, bo==fo=12 (empty lane). b3 = x-family litc=2 member: 25B,
0x248/0111, tc=1 lc=1 litc=2 dc=1, bo==fo=14. Dummy-pick + two-1-bit-code
reads parent-side from full filed bytes; coverage decision parent-side.

b1: n=64 u=1 tag=RUN COMP out=23 modes=0x0049 m=1110 tc=1 lc=1
litc=1 dc=0 bo=12 fo=12 (empty lane) rt-ok rerun-ident
sha256=9455a72fdbb4c97e(full: res_q18_b.json)
IN_HEX[64B]: 2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a2a
OUT_HEX[23B]: 01400000000c000c002a073649000100010001000000ff
b2: n=128 u=1 tag=RUN COMP out=23 modes=0x0049 m=1110 tc=1 lc=1
litc=1 dc=0 bo=12 fo=12 (empty lane) rt-ok rerun-ident
sha256=3499fa4663d964cb(full: res_q18_b.json)
IN_HEX[128B]: 00 x128 (full: res_q18_b.json b2.in_hex)
OUT_HEX[23B]: 01800000000c000c0000077649000100010001000000ff
b3: n=128 u=2 tag=RUN COMP out=25 modes=0x0248 m=0111 tc=1 lc=1
litc=2 dc=1 bo=14 fo=14 (empty lane) rt-ok rerun-ident
sha256=841a0c16aaa338db(full: res_q18_b.json)
IN_HEX[128B]: 4142 x64 (ABAB...AB; full: res_q18_b.json b3.in_hex)
OUT_HEX[25B]: 01800000000e000e0041427f5d0148020100010002000100ff
Verdict: (b) DONE. u=1 (x2: 0x2a + zero-run) + u=2 control filed full.

## Leg (c) — L5/L9 alg sweep — DONE (E05/E09 BYTE-IDENTICAL to E01)

c1 (E05) + c2 (E09) on Cext(1024) are BYTE-IDENTICAL to a3 (E01): same sha
397911b62484458b, same 80B, same lane 0602000008. e05->L5 / e09->L9 NAME
HYPOTHESIS FALSIFIED for dense-C inputs. c3 (VIS-guess E05): 128B m=0101
tc=1 lc=6 litc=95, lane 0c01000008 (5B, head differs 0c01 vs 0602 — lane
index tracks table size; parent decodes). Zero L5/L9-distinct bytes.

c1: n=1024 u=44 alg=E05 COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=397911b62484458b == a3 EXACT (full: res_q18_c.json)
IN_HEX[1024B]: Cext(1024) (full: res_q18_c.json c1.in_hex)
OUT_HEX[80B]: (identical to a3 OUT above)
c2: n=1024 u=44 alg=E09 COMP out=80 (identical to a3/c1 incl. sha) rt-ok
rerun-ident (full: res_q18_c.json c2)
c3: n=1024 u=95 tag=VIS-guess alg=E05 COMP out=128 modes=0x0208 m=0101
tc=1 lc=6 litc=95 dc=1 bo=112 fo=117 ib=1 idx=4 lane=0c01000008 rt-ok
rerun-ident sha256=211d992133053bd9(full: res_q18_c.json)
IN_HEX[1024B]: VIS(1024) (full: res_q18_c.json c3.in_hex)
OUT_HEX[128B]: 010004000070007500202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7eff5bff800300001e0c010000080802010006005f000100ff
Verdict: (c) DONE. No L5/L9 bytes; alg irrelevant on these inputs.

## Leg (d) — follow-up: freeze-extension + y-scale alg test — DONE

d1 (Cext3072 E01): frozen w1-shape (80B/0100/lane 0602000008) — 0222
threshold NOT below 3072 for smooth inputs. d2 (Cext4096 E05): SAME frozen
80B shape vs Q17 y4096 (CT4096 E01: 162B/0222/tc=32) — same n/u, different
pattern -> different shape. PROVES shape is PATTERN-driven, not n-driven
or alg-driven, at y-scale.

d1: n=3072 u=44 alg=E01 COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=f1eedc6b16984972(full: res_q18_d.json)
IN_HEX[3072B]: Cext(3072) (full: res_q18_d.json d1.in_hex)
OUT_HEX[80B]: 01000c0000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6d0b0000061306020000080800020008002c000200ff
d2: n=4096 u=44 alg=E05 COMP out=80 modes=0x0008 m=0100 tc=2 lc=8
litc=44 dc=2 bo=64 fo=69 ib=1 idx=4 lane=0602000008 rt-ok rerun-ident
sha256=fb9977e497f1ce0e(full: res_q18_d.json)
IN_HEX[4096B]: Cext(4096) (full: res_q18_d.json d2.in_hex)
OUT_HEX[80B]: 0100100000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6d0f0000061306020000080800020008002c000200ff
Verdict: (d) DONE. Freeze holds to 4096 smooth; pattern-dependence proven.

## Leg (e) — CT-recipe recovery test — DONE (tile128 theory KILLED)

e1 = TILE128 x32 (4096B) E01 predicted y4096-BYTE-IDENT (162B/0222/tc=32/
sha 673f193f...) under the tc~=n/128 tiling theory. OBSERVED: 93B m=0000
tc=6 lc=9 litc=44 dc=6 bo=74 fo=82 ib=1 idx=4 lane=06020b1036000008 (8B).
KILLS the 128B-unit tiling theory cleanly (31 seams stay matchable: pure
periodicity never forces 0222). Q17-CT must carry match-breaking
NON-periodicity every ~128B (counter/rotation/insertion — parent-side
inference; next probe tests with fresh budget). Bonus: largest m=0000 lane
in-wall (8B vs z1's 5B).

e1: n=4096 u=44 tag=TILE128x32 COMP out=93 modes=0x0000 m=0000 tc=6 lc=9
litc=44 dc=6 bo=74 fo=82 ib=1 idx=4 lane=06020b1036000008 rt-ok rerun-ident
sha256=e43294e9ee0c900f(full: res_q18_e.json)
IN_HEX[4096B]: Cext(128) x32 (full: res_q18_e.json e1.in_hex)
OUT_HEX[93B]: 01001000004a0052000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cffec253f253f03252225ff0b0f000006130d061b2706020b10360000080000060009002c000600ff
Verdict: (e) DONE. Theory killed as designed (falsifiable leg).

## Coverage vs the 3 held lifts (honest ledger)

- B-TAB (small-HUF + listed lane L in {7,9,10} + L00 + lastL): SHAPE-HUNT
  MISSED — no 0222-class at 256..3072 smooth (all m=0100 frozen) or 4096
  tiled (m=0000). FILING-CORRECTION DELIVERED — lane_hex + ib + idx_size on
  10/13 vectors (Q17 filed 0): 5B lanes x9 (0602000008 x8, 0c01000008 x1),
  8B lane x1. Parent checks filed lanes for listed-lane candidacy; "small"
  0222 needs fresh-budget hunt with non-periodic dense inputs (y-tc~=n/128
  inference) + tile-count scaling once CT-pattern re-derived.
- META-DEGENERATE (nz=1 + dummy pick + two-1-bit-code): SHAPES PRODUCED —
  u=1 singleton (23B/modes=73/m=1110/litc=1/dc=0/bo==fo, x2 incl. zero-run)
  + u=2 x-family member (25B/0111/litc=2) with FULL in+out hex. Coverage
  decision parent-side from bytes.
- L1-only / L5-L9 (h1+e5-class at L5/L9, dense-VIS): NOT PRODUCED —
  E05/E09 byte-identical to E01 at 1024 (sha 3979...) and 4096-shape;
  name-hypothesis falsified. Gap REFINED: alg irrelevant on dense-smooth
  inputs; L5/L9 need other inputs (candidates: y-CT-pattern x E05/E09 once
  CT re-derived; E00 unexplored; all need fresh budget).

## Gaps (0 encodes left; recorded with reasons)

- Small-0222 still unproduced (smooth 256..4096 + tiled128 all miss).
- Listed-lane L in {7,9,10} bytes: no vector claims them; parent rules on
  filed 5-8B lanes. L00-path discriminator + lastL: bytes filed, defs owed.
- L5/L9-distinct bytes: zero across E01/E05/E09 on tested inputs.
- VIS-triple floor pin 3-vs-4: unprobed (needs token-level ml decode def).
- Above-cap n>65536; E00-shape; CT-pattern recovery; odd-n parity; F3/F4;
  tc14; gap-i proper; u34-bar-gate/H3/BODY/L106 (defs or budget owed).

## Final verdicts

- 5/5 legs filed, 13/13 vectors rt-ok, 13/13 reruns byte-ident.
- 13/13 vectors COMP (0 RAW, 0 refused, 0 multi-block, 0 verdict-FAIL).
- New pins: C-pattern exact reconstruction (zero encodes); w1-plain backbone
  a2 (vs z1/z2 flips); 80B-freeze 510..4096 smooth; u=1 23B modes=73/m=1110
  shape; x-family litc=2 member (25B); m=0101+lane at litc=95 (c3, 128B);
  m=0000/8B-lane (e1); E01=E05=E09 byte-ident (1024 dense-C + 4096 smooth);
  pattern-dependence proof (d2 vs y4096); tile128 kill + y-tc~=n/128
  inference (CT carries ~128B match-breaking non-periodicity).
- ib/idx_size filed wherever lane region nonempty (10/13: ib=1, idx=4 all;
  lane 5B x9 / 8B x1); bo==fo on b-leg x3 (empty lane, shapes filed full).
- Input+output hex TOGETHER for every vector (full bytes in
  res_q18_{a,b,c,d,e}.json; full out_hex + b-leg in_hex in-text above).

## Budget final

30 encodes / 30 (4 smoke + 13 vecs x2). Headroom 0. No commits per brief.
Logs: run_q18_{a,b,c,d,e}.log (this dir). Runners: run_q18.py + run_q18d.py
+ run_q18e.py (this dir). Request: Q18-REQUEST.md (this dir).
