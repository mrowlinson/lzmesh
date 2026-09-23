# COMPVERIFY-R19 — post-M35 round (2026-09-17, M35 / DUT=M35)

DUT: M35 tree (enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept merged;
enc 5735 lines / 206343 B, dec 1767 lines). Method: fresh scripts
(rig.py + 4 probes, this dir). Binaries: port_cli 859b2255
(109720 B, built 12:13) DIFFERS from R18 frozen (cee3bfa3, 93048
B) — u32+c19 landed, expected. Frozen in bin-freeze/
(cmp-identical to live). ALL probes vs frozen binary. No source
read (build+run only). No commits. No `make clean`. No smoke
(oracle wall).

WALL (second oracle-less round): NO oracle_probe rig, NO
lane/evidence contact — port-built binaries + in-allow docs
only. Oracle cross-legs (o_dec_p / p_dec_o / byte-ident)
WALL-BLOCKED, not attempted. Port-side first-hand legs: SELF
(port-dec-port) + GOLDEN-byte (size/mode/counts pins) +
FRAMING-spec (tag/ds/bo/fo/footer/END/walk) + TWIN
form-equivalence + DETERM + PINSEL + e00-RAW + B1-trio +
freeze/edge + unit-gate. Oracle-accepts evidence = M35-T5
178/178 (merge record, oracle live, SECOND-HAND here). R19 adds
first-hand port-side size/leg/framing/form-equivalence proof
over ~200 COMP emissions + 13 twin-pairs + full unit re-green.

Corpus: 255 TC2 (18 golden incl FLIP + 216 sweep + 21 veto) +
B2 (6 replicas + 13 twin-pairs + trio + floors + spots) + 97
durability checks (freeze/TRAIL/ladder/proxy/CLI) + unit 933.
0 crashes, 0 nondet (every re-enc identical).

## 1. Build + unit gate (M35, re-green observed live)

`make all` exit 0, zero warnings (build-make.log). `make unit`
TIMELINE (test lane active mid-round): M35-T4 record 925/8
(m24 14/5 + m26-veto 21/3, intended flips) -> R19 first `make
unit` stopped at m26-veto 21/3 (set -e; m24 already 19/0) ->
test lane re-pinned m26-shaper12b-veto.c 12:20:03 + rebuilt
12:20:13 (their make, observed via mtimes) -> R19 direct full
loop 34/34: 933/0 -> `make unit` re-run exit 0: 933 PASS / 0
FAIL, per-binary EXACTLY M33/M34 baseline (64/84/4/18/18/3/7/
47/17/16/9/55/91/8/27/42/12/18/19/15/18/16/24/21/25/20/21/18/
19/8/20/17/5/127). Gate GREEN. This CONFIRMS first-hand the
AMENDLOG-R8 brief-reported "testlane re-pin green 933/0"
(which was second-hand there). m24/m26 pin-flips: RE-PINNED
(not OWED); value-match vs M35 record confirmed black-box in
§2/§3 (FLIP 31B tag01 x3 reproduced; over-long small-u accepts
reproduced; test .c unreadable per wall). No TC1/TC2 pin yet
covers short-live/r2-live+trail shapes (blind spot same class
as M28-n39/M32/R18 notes; test-lane follow-up continues).
Logs: unit-make.log, unit-direct.log, unit-remake.log.

port_cli contract (black-box): unchanged from R18 (`enc
{e00,e01,e05,e09}` stdin->stdout rc 0/10; `dec <any-sel>` rc
0/10). run22 e05 -> 23B COMP, dec -> 22B.

## 2. TC2 census: PROVEN live (18/18 pins + 126 flips, 0 refutes)

Goldens D1-D5 (GAPLOG-u32 run-structures) + FLIP n31 (M35-T5
[A14,X2,B14,Y1]) x e01/e05/e09: sizes EXACT (31/32/36/37/33/
31), tag 01, ds==n, bo==fo, distc 0, tokc 3 (==nLongLive+1),
modes pins EXACT (D1 0x00), D4 litc 10, term tok 0x40/0x80/0xC0
by R + lentail R-3 (modes-00 full lane-split check),
SELF-exact 18/18 + PINSEL-ident 6/6 + determ 6/6 + e00 RAW n+6
+ SELF 6/6. D1 lanes x3 identical (lit 4158584259 tok 07c740
len 140002, lenc 3 litc 5 bo 20 — measured; esc3 contributes 2
lit bytes here, lane-internal accounting, INFO only). Term legs
RE-MEASURED on u32 shapes (R16 flag honored port-side: R1/R2
ZERO-len + R>=3 [R-3] all SELF-exact).

Vetoes 7x3: V-multi/V-adj/V-R10/V-blocked/V-tier2 RAW n+6 +
SELF 15/15; V-exact COMP 29B + SELF (u23-owned fires, no pin);
V-u30shape COMP 29B + SELF (u30 path intact, disjointness live).
21/21 legs clean.

Sweep 216 (L1-4 x R1..9 x 2 patterns x 3 sels): 126 flips / 90
RAW — EXACTLY GAPLOG-u32's 126/126 + 90 veto count, reproduced
by independent census. Flip matrix (both patterns identical):
L1/L2 R1-6 COMP / R7-9 RAW; L3 R1-5 / R6-9; L4 R1-4 / R5-9
(litc<=10 trivial-HUF veto boundary, live_lits 4/4/5/6).
EVERY flip: framing + counts + SELF-exact. Every veto: RAW
n+6 + SELF. PINSEL mixed-tag 0. Log: TC2-CENSUS.txt.

## 3. B2 census: LIVE (6/6 replicas + 13/13 twins) + P0 HOLDS

B2 property (P1-B2 + S3.10 decode-through + GAPLOG-c19b): 5B
over-long (FF + u32le u, u<=254) MUST decode identically to the
1B short form. First-hand port-side (B2-CENSUS.txt, 42/42):
- 6/6 native-u replicas accept byte-exact (first len extra ->
  over-long with u==native: D1-D5 + FLIP, u =
  0x14/0x14/0x0a/0x14/0x14/0x04, all in old u6q refuse range).
  The c19 flip direction (pre: gate refused ALL u<=254
  over-long) is record-carried (M35-T4 m24 14/5 + FLUSH4
  white-box 255x3 FAIL->OK); post-accept is first-hand here.
- 13/13 twin pairs identical (over-long(u) vs 1B-twin(u),
  u=0..27+254 on D1-pos0): 3 accept-pairs (u=18/19/20, 45B
  outputs, u=20 == D1 exact) + 10 both-refuse pairs
  (structural checks fire identically through 5B form = no
  fail-open). Form-equivalence PERFECT incl u=254 boundary.
- u>=255 floors refuse (mc-overrun structural, no twin
  possible) — INFO, correct direction on D1 (no room).
- B1 trio re-proven: L=96 accept-exact, L=95 refuse, L=125
  refuse (M35-T5 trio holds port-side; reject leg intact).
- Escape coverage note: black-box legs pin the rep-7 escape
  site (G_OVL mc=7+20=27) + first-extra breadth over 6 shapes
  (escapes unidentified per shape); full escape{3,7,31}xu
  matrix = FLUSH4 white-box carried (6757/4461). FLAG-c19a
  (escape-31 merge-side point unlisted, per AMENDLOG-R8
  audit-R19 line) stays carried here. FLAG-c19b (tag-11
  explicit legs implicit-only) likewise carried.

P0-non-growth HOLDS port-side (zero accept->refuse anywhere):
all unit refuse-pins green (B1-len 19/0, Q1-gate 20/0, Q1-skip
17/0, match-wrap 12/0, wrap-split 8/0, C21 17/0, roundtrip
L0cap in 84/0/8); trunc/badEND/garbage refuse; prior COMP
spots (run22/u19n24/u28n39/AABA100) accept+self; twin
both-refuse pairs prove no fail-open; c19 accept-only by
construction (1-line guard on FAIL site) + twin 1B path is
M33-identical behavior with 5B now mirroring it.

Findings (lane-owned, NOT c19, NOT refutes):
- F1 B1-interior: L=97..124 REFUSE port-side (P1 rule says
  oracle accepts [96,124] via clamp; full edge map 94..131:
  ONLY 96 accepts). = KNOWN u6v replay-widen/clamp GAP (0/415
  in-wall per GAPLOG-c19b FLUSH1), M33-inherited;
  c19-unreachable (1B path, no FF site visit — structural).
  Oracle adjudication owed at wall-lift (confirm oracle clamps
  L=97..124 on z100-shape) or lane review.
- F2 mc-window: D1-pos0 take accepts mc 25/26/27 (u=18/19/20,
  outputs differ, all 45B) on BOTH forms. M33-inherited 1B-path
  leniency (twin agrees bit-for-bit); oracle-precision UNKNOWN
  (wall-blocked). Lane-owned precision question.

## 4. TC1/TRAIL/R12CD durability: HOLDS, 0-flip (qualified)

Freeze battery 9/9 sizes EXACT + SELF (DURABLE.txt, 97/97):
run22 23 / altAB23 24 / u19n24 25 / u28n39 32 / AABA100 28 /
o53 53B / o79 79B / sliver16394 41B / p9n100 38B COMP-recorded
(o79-guard re-proven port-side for c19: 79B + SELF-exact;
multi-block = single trailing END, leg = size + first-header
sanity + SELF-walk: ds1=16385 fo1=16 modes 0x9 all three).
enc0/enc1 1-byte -> 7B RAW + SELF x2 sels. CLI invalid
(e02/e0f/bare-1/bare-0/dec-e02) rc10 5/5.

TRAIL: T0 [A9,B9,C9,Y1] leg 28B x3 + PINSEL + SELF (certain
input, R18 structure). T2/T4 reconstructions match (28/27 x3
+ SELF; live-structure + R-behavior re-proven, trail VALUES
INFO — sizes depend on R-count not values). T1/T3/T5/T9
solve-attempts mismatch sizes (28/31/27/RAW45 vs 25/28/29/34)
= INPUT-GAP (GAPLOG-u29 out of wall), all SELF-exact, not
flips (flip unprovable without certain input). A30+R1..9 COMP
ladder 25/26/28/29/30/31/32/33/34 + SELF (R18 25..34 range
holds); RUN22+R1/N24+R1 RAW + SELF (TIER directions hold).

R12CD-family: wide-gap exact-end forges (A30G5/lead3) COMP 28B
+ framing + SELF x3; REM9-r8/r9 shapes COMP 28B + SELF x3
(u23-owned fires on interior-r2 exact-end — direction INFO,
R18's VETO-RAW was u27-context shapes, different inputs, no
contradiction). Lane-exact inputs stay out-of-wall
(GAPLOG-u27); unit-carried 39 pins green (m30-shaper12cd 21/0
+ veto 18/0).

TC1 C1-C6: inputs out-of-wall (GAPLOG-u30, same gap class as
R18-R12CD); durability via (a) structural no-steal (M35 enc
diff = u32 additive-LAST; u32 fires only n2==1 + trailing R;
u30 shapes n2==0 by V-interior2 veto -> u32_want==0 by
construction), (b) unit suite 933/0 (all prior pins green),
(c) freeze + TRAIL + proxy batteries 0-flip, (d) V-u30shape
COMP 29B live (§2). 0 flips observed anywhere.

Acceptance-proof ledger (this round): 201 enc-emission COMP
events ALL SELF-exact (TC2 150 = 18 pin + 126 sweep + 6
veto-COMP; B2 6 replicas; durability 45 = 9 freeze + 21 TRAIL
attempts + 9 ladder + 6 proxy... T9-RAW excluded) + 13
twin-pairs identical (6 accept + 20 refuse halves) + B1 trio
+ 90 TC2-veto RAW + edge/CLI legs, ALL exact. Determinism:
every re-enc byte-identical (0 nondet). Oracle/lane legs:
WALL-BLOCKED (M35-T5 178/178 stands second-hand). Ledger
failures: 0. No leg failing -> no REFUTE; nothing to name.

## 5. Primes re-check: BLOCKED (no definitions in wall)

r0l/r3c/x8vo have ZERO hits in every in-allow read this round
(AMENDLOG 808L incl R8-backlog, DECISIONS M1-M35, R18,
GAPLOG-u32, GAPLOG-c19b, AUDIT-R18, P1, Q3, Q4, Q5;
SPECFINAL-v2 body unre-read — R18's 1222L absence finding
stands, spec frozen). Absence can be neither confirmed nor
denied for unidentified shapes. Port-side proxy (reported, NOT
substitute): 201 POST-COMP ALL SELF-exact, 0 crash/nondet, all
veto/refuse/edge directions hold, 0 refutes. Oracle half
wall-blocked. NEED: prime shape definitions (bytes) or
claim-set pointer.

## 6. Residual gaps (lane-owned)

Enc: TC1 C1-C6 inputs (durable structurally, pins owed);
TRAIL T1/T3/T5/T9 inputs; R12CD lane-exact inputs; multi-r2/
adjacent-live + term combos; blocked-live (rem<9) + trailing;
R>=10/HUF trailing; k>10/lit-HUF + e00-E1 = Huffman lane;
seq/text general COMP; U23-TOKREPEAT + u21/u23 rem<9 analogs;
U18-PMAX p33+; G8 split-schedule; p31e01 oracle-side delta.
Dec: F1 B1-interior replay-widen/clamp (u6v gap, M33);
F2 mc-window precision; FLAG-c19a escape-31 black-box point;
FLAG-c19b tag-11 explicit legs; ZA-415 remainder; (floor,cap)
sweeps = oracle followup. Tests: TC1/TC2/trailing-short unit
pins (test lane; unit blind same class as M28/M32/R18).
Battery: E1 re-baseline (126 TC2 + 132 TC1 sweep idents
pending oracle-confirm) + TC2/B2-T5-REPLAY + TRAIL/R12CD
oracle re-compare on M35 + R6/R7 reruns (all wall-lift owed).

## R18 -> R19 delta

| metric | R18 (M34) | R19 (M35) |
| TC1 (u30 short-live+trail) | PROVEN-live port-side | HOLDS-durable (0-flip; inputs out-of-wall, structural) |
| TC2 (u32 r2-live+trail) | OPEN (lane-final) | PROVEN-live port-side: 18/18 pins + 126 flips, 0 refutes |
| B2 (c19 over-long-5B) | HELD-no-verdict | LIVE port-side: 6/6 replicas + 13/13 twins, P0 holds |
| TRAIL R1/R2 | PROVEN 96 flips (R17) / holds | HOLDS: T0 leg + T2/T4 match + ladder, 0-flip |
| R12CD | HOLDS-family | HOLDS-family (proxy + 39 unit pins, 0-flip) |
| m24/m26 pins | n/a | RE-PINNED green (was OWED at M35-T4) |
| unit gate | 933/0 green | 933/0 green (via 925/8 + live re-pin), per-binary identical |
| corpus POST-COMP legs | 336/336 SELF-exact | 201/201 SELF-exact + 13/13 twins (oracle legs wall-blocked) |
| refutes | 0 | 0 |

VERDICT (audit-R18 labels): M35 TC2-PROVEN port-side
(goldens+FLIP oracle-recorded via M35-T5, sweep oracle-owed) +
B2-LIVE port-side + TRAIL/R12CD/TC1-REPROVEN-durable — u32 emits
valid COMP on 18/18 golden
cells at exact pinned sizes/modes/counts with SELF-exact +
PINSEL-uniform legs and zero refutes across an independent
216-cell sweep reproducing the lane's exact 126/90 split at
the litc<=10 boundary; c19 decodes over-long-5B through
identically to the short form (6/6 replicas byte-exact, 13/13
twin-pairs identical, B1 trio intact) with zero accept->refuse
growth; freeze/TRAIL/ladder/proxy batteries show 0 flips with
T0 + T2/T4 + o79-guard re-proven; unit re-greened live to
933/0 per-binary identical; primes still blocked on
definitions. Open: oracle cross-legs (wall-blocked),
E1 re-baseline (258 sweep idents), F1/F2 lane gaps. DUT=M35
frozen.
