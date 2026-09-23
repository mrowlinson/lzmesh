# U34-Q29-LOG (probe hunter, DEF-2 band-SELECT gap round 29)

Wall: read Q28-log + VERDICT-R38 + MAILBOX tail only; oq
black-box (docstrings + signatures + trial runs, source never
read); zero port/evidence/main-LZMESH contact; writes this file
only; no commits.

## 0. Verdict up front

- V1 (E01-self roundtrip): HOLDS 200/200 byte-exact (8 chunks
  x 25, fresh f6000-6199, tc span 1..45, 0 RAW).
- V2 (cross-selector decode E00/E05/E09 vs E01): HOLDS
  600/600 ok + byte-identical to raw. NO encode/decode
  asymmetry observed at any tc class (tc<=2, tc3..7, tc>=8).
- Breaking vector: NONE.
- tc7 harvest (framing-level, for Q30 lane-verdict): 7 cells
  — E3 f6052/f6055/f6058/f6074 (7x200+249x3), E5 f6108/f6109/
  f6118 (7x200+249x5). nff/lane status UNKNOWN here (needs
  decoder); reproducible via RNG-verbatim + f + texture.
- Texture finding: tc7 yield concentrates in light-x3/x5
  256-symbol skew (E3 4/25, E5 3/25; all other chunks 0/25).

## 1. Q29 question (from Q28 S7 + R38 S2/S5)

R38 EXACT-GAP for band SELECT promotion: (i) 289 cells <
500-scale bar; (ii) tc7+nff1 matrix cell unfilled (0 lanes
combined Q25-Q28). Q28 S7 gap-1: "Needs a texture biasing tc=7
with small aux; low priority (interpolation covers)".
Q29 primary (PIVOT, in-wall answerable): encode/decode
asymmetry probe — E01-self roundtrip (V1) + cross-selector
decode agreement E00/E01/E05/E09 (V2) over band-edge-rich
textures. tc7+nff1 lane-verdict is OUT (needs decoder+B-TAB+
nff-def, out-of-wall + new-tooling-forbidden); Q29 instead
harvests tc7 cells at framing level for Q30 (no lane claims).
Band-pool growth + saturation census stay owed (lane work).
Oracle-accepts verdict criteria: all encodes roundtrip-ok via
oracle legs; each claimed cell TRUE-parsed single-COMP,
scope-in (distc==0, lit-HUF single-HUF); band verdict =
clean iff every lane conforms to row-(a)-SELECT values
(B-TAB + (10,4/5)->8, (10,6/7)->40, unlisted->0), else smear;
pool-rule check nff<=1->clean / nff>=2->smear; breaking vector
= any tc3..7+nff<=1 smear or tc7+nff1 smear (falsifies
interpolation) or any emit-path row-(a) violation.

## 2. Probe design

Rig: lzmesh_oracle prebuilt binary black-box (emit/decode,
--help surface only; source never read) + oq.parse_comp for
framing (dict keys: ds/bo/fo/len/blklen/end_ok/modes/tc/lc/
litc/dc/m1..m4/hibits/ib/idx_size; err string when not COMP).
No new tooling (no decoder authorship — forbidden by brief +
needs out-of-wall SPEC/Q27), no port contact (lzmesh_cli
untouched), no new files (in-memory driver, /tmp transient
rig I/O, cleaned after).
SCOPE-CUT (honest): lane-level verdicts (nff, per-lane k/P,
clean/smear, saturation ceiling) need the decoder + B-TAB +
nff-def, all out-of-wall. Q29 therefore runs the
encode/decode-asymmetry leg (rig-only answerable) + a
framing-level tc7 harvest for Q30 (no lane claims here).
RNG verbatim (Q28 S1): uniform = random.Random(300000+f),
byte = rng.randrange(u); skew = random.Random(400000+f)
shuffle of stated multiset. Fresh seeds f6000+.
Battery (8 chunks x 25 = 200 fresh E01 emits):

| Chunk | Texture | n | f-range |
|---|---|---|---|
| E1 | spread 20x70+236x2 (Q28-D1) | 1872 | 6000-6024 |
| E2 | spread 14x100+242x2 (Q28-D2) | 1884 | 6025-6049 |
| E3 | 7x200+249x3 (Q28-D3) | 2147 | 6050-6074 |
| E4 | sk256-mid 7x400+249x10 (Q28-A6) | 5290 | 6075-6099 |
| E5 | 7x200+249x5 (Q28-C2) | 2645 | 6100-6124 |
| E6 | sk1 7x200+37x10 (Q28-B1; 1400+370=1770) | 1770 | 6125-6149 |
| E7 | sk1-heavy 7x300+37x10 (Q28-B3) | 2470 | 6150-6174 |
| E8 | U u224 n12000 (Q28-A5) | 12000 | 6175-6199 |

Per cell: oracle emit E01 -> blob; oq.parse_comp (TRUE-parsed
= dict + end_ok + blklen==fo+10); oracle decode E01 (self
roundtrip, byte-cmp vs raw); oracle decode E00/E05/E09
(cross-selector verdicts + byte-cmp). Verdict criteria
(oracle-accepts): V1 E01-self-roundtrip 100% (any fail =
breaking vector); V2 cross-selector agreement tabulated by
tc class (any byte-mismatch between accepting selectors =
breaking vector); secondary tc-histogram/texture + tc7-cell
harvest list (framing-level, for Q30 lane-verdict).

## 3. Sweep census

- 200/200 emits rc=0; 200/200 TRUE-parsed (parse_comp dict +
  end_ok + blklen==fo+10); 0 RAW (E8 u224 all COMP — cf Q28
  A3/A4 u256 40/40 RAW: u224 stays under the TIER-2 veto).
- V1 self: 200/200 ok + byte-cmp EQ. V2 cross: 600/600 ok +
  EQ (E00/E05/E09 x 200). 0 refuses, 0 DIFFs anywhere.
- tc-hist: E1 {1:18,2:5,3:1,4:1}; E2 {1:7,2:8,3:4,4:5,6:1};
  E3 {2:2,4:1,5:2,6:2,7:4,8:3,9:1,10:4,11:1,13:2,16:1,18:2};
  E4 {1:2,2:2,3:2,4:1,5:4,6:1,8:3,9:1,10:3,11:1,12:1,13:1,
  15:1,16:1,17:1}; E5 {1:2,2:2,3:4,4:3,5:3,7:3,8:3,9:2,
  10:2,14:1}; E6 {2:1,8:1,9:3,10:1,11:1,12:1,13:1,14:2,
  15:1,16:2,17:3,19:3,20:2,21:1,22:1,23:1}; E7 {19:1,20:1,
  22:2,23:1,24:1,25:1,26:3,27:1,28:3,32:2,33:2,35:2,36:1,
  37:1,40:2,45:1}; E8 {1:24,2:1}.
- Framing-level classes: tc<=2: 74; tc3..7: 42; tc>=8: 84.
  (Lane/scope status unknown — framing only, no pool claim.)

## 4. V1/V2 asymmetry verdict

V1 HOLDS: every E01 emit decodes under E01 to byte-identical
raw (200/200, tc 1..45, incl 42 band-edge + 84 row-(b)-range
cells). V2 HOLDS: E00/E05/E09 each decode all 200 blobs to
byte-identical raw (600/600) — decode is selector-indifferent
on this battery; no refuse-splits, no byte-splits. NO
encode/decode asymmetry observed. Breaking vector NONE.

## 5. tc7 harvest (framing-level handoff to Q30)

7 tc7 cells, reproducible (RNG-verbatim Q28 S1 + texture S2):
E3(7x200+249x3): f6052, f6055, f6058, f6074; E5(7x200+249x5):
f6108, f6109, f6118. Q30 (decoder lane) owes: nff per cell,
clean/smear lane-verdict vs pool rule, tc7+nff1-fill verdict.
Texture guidance: light-x3/x5 over 256 symbols biases tc=7
(7/50 combined E3+E5); spread-heavy (E1/E2), mid-skew x10
(E4), 44-symbol skew (E6/E7), uniform u224 (E8) yielded 0/25
each. E7 sk1-heavy is a high-tc source (all tc>=19).

## 6. Falsification record

- Asymmetry hunt: 200 self + 600 cross-selector trials, 0
  splits. Textures: spread-heavy (E1/E2), light-x3/x5/x10
  256-skew (E3/E5/E4), 44-symbol skew (E6/E7), uniform u224
  (E8). Verdict: HOLDS (symmetric).
- No lane claims attempted (out-of-wall by design); nothing
  here confirms or refutes row-(a)/(b) or the pool rule.

## 7. Calibration

- Rig sanity: trial cell (D3-like f6000) emit rc=0 ratio
  0.748, parse_comp dict tc=13 end_ok blklen==fo+10 — matches
  Q28 S1 framing shape (tag+ds+bo+fo, blklen fo+10).
- Texture check: E1 reproduces Q28-D1 signature (nearly all
  tc<=2: 23/25 here).
- Scope note: dist/multi status not classified (dc recorded
  by parse_comp but scope-multi needs the decoder); V1/V2
  need no scoping (all blobs tested).
- oq.encode dead in this env (None for alg 0..31) — encodes
  routed via lzmesh_oracle emit (the sibling-repo rig); oq
  used for parse_comp only, as documented Q28 S1.

## 8. Files + gaps

- This log only (in-memory driver, /tmp/q29 transient rig
  I/O removed after sweep). No commits.
- Gaps / next-hunt input: (1) tc7+nff1 lane-verdict OWED
  (Q30 decoder lane; 7 framing-level candidates filed S5);
  (2) band pool toward 500-scale OWED (lane work, R38 bar);
  (3) saturation ceiling census OWED (needs lanes); (4) V1/V2
  cover E01-emits only — E05/E09-emit asymmetry unprobed.
