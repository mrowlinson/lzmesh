# COMPVERIFY-R20 — post-M36 durability round (2026-09-17, M36 / DUT=M36)

DUT: M36 tree (dec-u6x R10-refine + enc-u32 M35-frozen; enc 5735
lines / 206343 B, dec 1879 lines / 68842 B). Method: fresh scripts
(rig.py + 3 probes, this dir). Binaries: port_cli 8fcc95b8
(109720 B, built 13:09) DIFFERS from R19 M35 (859b2255, same size)
— u6x dec-only delta, expected. Frozen in bin-freeze/
(cmp-identical to live). ALL probes vs frozen binary. No source
read (build+run only; wc/ls metadata only). No commits. No `make
clean`. No smoke (oracle wall).

WALL (third oracle-less round): NO oracle_probe rig, NO
lane/evidence contact — port-built binaries + in-allow docs only.
Oracle cross-legs (o_dec_p / p_dec_o / byte-ident) + lane-dec legs
+ R10-47/REV-8 byte-replay WALL-BLOCKED, not attempted. Port-side
first-hand legs: SELF (port-dec-port) + GOLDEN-byte (size/mode/
counts pins) + FRAMING-spec (tag/ds/bo/fo/footer/END/walk) +
PROXY-sweep + TWIN form-equivalence + DETERM + PINSEL + e00-RAW +
B1-trio/edge + freeze/ladder/CLI + unit-gate. Oracle-accepts
evidence = M36-T5 47/47+8/8+6/6+43/43 + M35-T5 178/178 (merge
records, oracle live, SECOND-HAND here). Labels per AUDIT-R26
port-side rule: every claim below is tagged first-hand-port-side
(DUT=M36) or second-hand-via-record.

Corpus: FLIP pin + 216 proxy sweep + veto/term proxies + B2
(9 replicas + 29 twin-pairs + floors + B1 trio/edge) + freeze/
TRAIL/ladder/R12CD/TC1/L0cap batteries + unit 933. 0 crashes,
0 nondet (every re-enc identical).

## 1. Build + unit gate (M36, green first-hand)

`make all` exit 0, zero warnings (build-make.log: tree already
built). `make unit` exit 0 first try: 933 PASS / 0 FAIL, per-binary
EXACTLY R19/M36-T4 baseline (64/84/4/18/18/3/7/47/17/16/9/55/91/
8/27/42/12/18/19/15/18/16/24/21/25/20/21/18/19/8/20/17/5/127,
34/34). m24-u6q-dec 19/0 + m26-shaper12b-veto 24/0 re-pinned values
present; m30-shaper12cd 21/0 + veto 18/0 green (R12CD unit-carry);
m31-b1-len 19/0 + q1-gate 20/0 + q1-skip 17/0 green (B1/Q1 pins
hold on M36). Gate GREEN. No TC1/TC2 pin covers short-live/
r2-live+trail shapes (blind spot same class as M28-n39/M32/R18/
R19 notes; test-lane follow-up continues). Log: unit-make.log.

port_cli contract (black-box): unchanged from R19 (`enc
{e00,e01,e05,e09}` stdin->stdout rc 0/10; `dec <any-sel>` rc
0/10). run22 e05 -> 23B COMP, dec -> 22B. "test" e05 -> 10B RAW
byte-identical to R10 smoke pin (0004 0000 0074 6573 74ff).

## 2. TC2 durability: PROVEN 0-flip on certain pin + 216 valid

[port-side first-hand] FLIP n31 [A14,X2,B14,Y1] x e01/e05/e09:
31B tag01 ds==n bo==fo==20 modes 0x00 tokc3 lenc3 litc5 distc0 —
EXACT vs R19/M35-T5. PINSEL-ident + determ + e00-RAW-SELF.
PASS, 0-flip.

[port-side first-hand] Proxy sweep 216 (own L1-4 x R1..9 x 2
trail-bytes x 3 sels, TC2-R20.txt): 162 COMP + 54 RAW emissions,
ALL framing-valid + SELF-exact, 0 mixed-tag, 0 failures. L1/L2/L3
all-COMP (litc 5/7/9 fixed per live family), L4 all-RAW —
litc<=10 veto mechanism LIVE (boundary at LIVE level on these
proxies; R19's R-varying matrix is a different live family).
Proxies = mechanism re-proof, NOT R19 byte-replay (GAPLOG-u32 out
of wall; D1-D5 goldens INPUT-GAP, carried via FLIP-exact +
enc-frozen + unit + M35-T5 sizes second-hand).

[port-side first-hand] Veto proxies 5x3: V-multi/V-adj/V-tier2 RAW
n+6 + SELF; V-R10 COMP 32B + SELF; V-blocked COMP 30B + SELF
(directions INFO — proxy inputs, not R19 bytes). All pinsel/
determ/e00 clean.

[port-side first-hand] Term legs re-measured (FLIP-live + Y*R,
all SELF-exact + PINSEL-ident): R1 tok-tail 0x40 (31B), R2 0x80
(32B, litc 6), R3 0x40, R5 0x42, R9 0x46 (31B) — R>=3 tail =
0x40+(R-3) on THIS live family (INFO; R19's 0xC0 note is D-family;
no pin contradicts).

## 3. B2: REFUTED on M36 (B2-OVERLONG-REFUSE) + B1 HOLDS + P0 HOLDS

[port-side first-hand] B2-OVERLONG-REFUSE — c19 decode-through
accept-path DEAD on M36 (B2-R20.txt):
- Replicas 0/9 ACCEPT (FLIP/u19n24/L2R5 x e01/e05/e09, native-u
  0x04/0x02/0x02): all rc=10. Forge framing-validated (35B parses
  clean: tag01 ds31 bo=fo=24 modes0 counts 3/3/5/0 END; format =
  S3.10 spec example FF+u32le + R19 text method; twin == native
  rebuild ACCEPTS byte-exact = framing-control green). The refuse
  is real decoder behavior, not a forge bug.
- Twins FLIP-pos0 u=0..27+254: 25/29 agree (0 accept-pairs + 25
  both-refuse) + 4 DIVERGE (u=2,3,4,18: 1B-twin ACCEPTS, over-long
  REFUSES). R19-M35 record: 13/13 agree (3 accept + 10 refuse).
- M35-side accept is SECOND-HAND here (R19 6/6 + 13/13 record +
  sanitizer-R2 B2-540x-exercised fold via AMENDLOG-R13); first-hand
  M35 replay wall-blocked (R19 bin-freeze forbidden, port edit
  forbidden). No intent to re-gate over-long in M36-T1 (Q1/B1
  hunks only). Oracle-accepts second-hand via M35-T5 (12/12
  byte-exact, both port+oracle) — if it stands, these are NEW ZA
  rows (P0-class: accept->refuse on oracle-accepted bytes).
  S3.10 arbitration (decode-through MUST-accept per AMENDLOG-R8
  Q17-precedent fold) is violated port-side. Lane adjudication +
  R11 over-long battery owed. NAME: B2-OVERLONG-REFUSE (M36).

[port-side first-hand] B1 trio HOLDS 0-flip: single-L0 zeros-100
e00 23B (bo==fo==12, tok@10=0xc0, L@11=96 = M33 pin EXACT); base
L=96 accept-exact 100B; lo-1 (95) + hi+1 (125) refuse; edge map
94..131 accepts ONLY 96 — IDENTICAL to R19/M35 (u6x H2/HUNK-B do
not fire on z100-shape; R10-47 B1-valids are other shapes, bytes
out-of-wall).

[port-side first-hand] P0-non-growth HOLDS except the B2-REFUTE:
trunc/badEND/garbage refuse; run22/u19n24/flip spots SELF-exact;
u>=255 floors refuse (structural); zero accept->refuse anywhere
ELSE; no fail-open (every accept byte-exact).

## 4. Freeze/TRAIL/R12CD/TC1/L0cap durability: HOLDS, 0-flip

[port-side first-hand] Freeze 13/13 sizes EXACT + SELF + determ
(DURABLE-R20.txt): run22 23 x3 / altAB23 24 / u19n24 25 x2 /
u28n39 32 / AABA100 28 / p9n100 38 x2 / o53 53B walk / o79 79B
walk (blk1 ds=16385) / sliver16394 41B walk. o79-guard re-proven
for u6x (79B + SELF-exact). enc0 = `ff` 1B x4 sels (S2.7; DURABLE
probe's enc0 flag is a probe-parse artifact — bare-END unhandled,
bytes correct). enc1 7B RAW x2 + SELF. (dec(ff) rc=10 INFO,
pre-existing edge, lane-owned question.) CLI invalid 5/5 rc10
(e02/e0f/bare-1/bare-0/dec-e02).

[port-side first-hand] TRAIL: T0 [A9,B9,C9,Y1] 28B x3 + PINSEL-ident
+ SELF (R19 leg re-proven). A30+R1..9 ladder 25/26/28/29/30/31/
32/33/34 EXACT (incl R3 26→28 jump). RUN22+R1 RAW29 + N24+R1
RAW31 (TIER directions hold). T1/T3/T5/T9 + T2/T4 lane-exact =
INPUT-GAP (GAPLOG-u29 out of wall), same class as R19.

[port-side first-hand] R12CD proxies: A30G5 28B x3 COMP (= R19
size!); lead3 32B x3 COMP, REM9-r8/r9 27B x3 COMP (sizes differ
from R19's 28B — proxy-input guesses, directions COMP both,
INFO). All SELF-exact + determ. Unit-carry: m30 21/0 + veto 18/0
(same as R19). Lane-exact inputs stay out-of-wall (GAPLOG-u27).

[port-side first-hand] TC1 proxies 30B COMP x6 SELF-exact (u30-path
live). C1-C6 lane-exact = INPUT-GAP (GAPLOG-u30); durability via
(a) enc BYTE-FROZEN (stronger than R19's additive-LAST argument:
port==lane cmp-silent 5735/206343B per M36-T1, mtime-stable),
(b) unit 933/0, (c) freeze+TRAIL+proxy 0-flip. 0 flips observed
encoder-side anywhere.

[port-side first-hand] L0cap-adjacent: zeros-62880/62881/62882/
65535 e00 -> 79B ALL + SELF-exact (M22 79B-at-4-sizes holds; u6x
L0cap ARM did not break L0 multi-block).

## 5. u6x-acceptance legs: byte-replay WALL-BLOCKED, proxies split

- R10-47-byte replay (47 valids thru port dec + lane dec, agree?
  byte-identical?): WALL-BLOCKED both halves (bytes out-of-wall:
  added_r10.log/vectors not in allow; lane-dec contact FORBIDDEN).
  NOT attempted. M36-T5 47/47 ACCEPT ret==raw carried SECOND-HAND.
- REV-8-byte replay: same, WALL-BLOCKED. M36-T5 8/8 carried
  SECOND-HAND. o79-shape 6/6 + MUT-SPOT 43/43 likewise carried.
- Port-dec-vs-lane-dec byte-identity: WALL-BLOCKED (no lane contact).
- Blind Q1-Huffman forging NOT attempted (port enc emits no Huffman;
  Q1 key-model bytes out-of-wall; malformed-forge risk uninformative).
- GAP carried (widened by §3): T5-FROZEN replay (AUDIT-R26 T5) +
  R11 MUST add a B2 over-long battery — over-long was NEVER
  re-proofed on M36 anywhere (M36-T5 has no B2 leg; lane F10b has
  no B2 leg per folds). R20 is the first M36 over-long check, and
  it REFUTES.

## 6. Primes re-check: BLOCKED (no definitions in wall)

Allow-list regex search (r0l|r3c|x8vo) over specfinal/ (v2 body +
appendices E-H) + R19 + AUDIT-R26 + FUZZDEC-R10: 3 hits, ALL
meta-mentions of BLOCKED/ZERO (R19 §5 + appendix-H folds).
DECISIONS M1-M36: ZERO hits. Verbatim full reads (AMENDLOG 1393L,
DECISIONS 1421L, R19, R26, R10, SPECFINAL S1-S4): no prime shape
bytes, no claim-set pointer. R19's absence finding EXTENDS to all
M36-era docs. Port-side proxy (reported, NOT substitute): 236
POST-COMP ALL SELF-exact, 0 crash/nondet. Oracle half
wall-blocked. NEED: prime shape definitions (bytes) or claim-set
pointer.

## 7. Acceptance-proof ledger (this round, port-side first-hand)

236 enc-emission COMP events ALL SELF-exact (FLIP 3 + sweep 162 +
veto-proxy 6 + term 15 + spots 3 + freeze-single 10 + freeze-multi
3 + T0 3 + ladder 9 + R12CD-proxy 12 + TC1-proxy 6 + L0cap 4) +
~73 RAW SELF-exact (sweep 54 + veto 9 + e00 legs 6 + enc1 2 + TIER
2) + 25 twin both-refuse pairs + B1 trio (96 accept-exact, 95/125
refuse) + edge 37 refuses + floors 4 + P0/CLI 8 refuses, ALL exact.
Determinism: every re-enc byte-identical (0 nondet). Ledger
failures: 13 (9 replica-refuses + 4 twin-diverges = B2-REFUTE; §3).
Twin accept-halves (4, 1B-form incl native) all byte-exact. No
fail-open anywhere (every accept byte-exact). Oracle/lane legs:
WALL-BLOCKED (M36-T5 47/47+8/8+6/6+43/43 + M35-T5 178/178 stand
second-hand).

## 8. Residual gaps (lane-owned)

Enc: D1-D5 exact inputs (FLIP-exact carries); TC1 C1-C6 inputs;
TRAIL T1/T3/T5/T9 + T2/T4 lane-exact; R12CD lane-exact; multi-r2/
adjacent-live + term combos; R>=10/HUF trailing; k>10/lit-HUF +
e00-E1 = Huffman lane; U23-TOKREPEAT + u21/u23 rem<9 analogs;
U18-PMAX p33+; G8 split-schedule; p31e01 + lead3/REM9-size deltas.
Dec: B2-OVERLONG-REFUSE root-cause (u6x-vs-c19 interaction or
gate over-fire) + R11 over-long battery (URGENT, NEW); R10-47/
REV-8 byte-replay (T5-FROZEN, AUDIT-R26 T5); F1 B1-interior
replay-widen/clamp (u6v gap, M33; edge still ONLY-96); F2
mc-window precision (twin both-refuse pairs agree bit-for-bit);
FLAG-c19a escape-31 / FLAG-c19b tag-11 explicit legs; ZA-415
remainder; (floor,cap) sweeps = oracle followup; dec(ff) rc10 edge.
Tests: TC1/TC2/trailing-short unit pins (test lane). Battery: E1
re-baseline + TC2/B2-T5-REPLAY + TRAIL/R12CD oracle re-compare on
M36 + R11 (DUT=M36, now MUST include over-long legs) + R7 reruns
(all wall-lift/battery owed). Sanitizer on M36 still URGENT pre-R11
(R2 GO is M35-scoped; u6x-128 + c19-path-on-M36 zero executions).

## R19 -> R20 delta

| metric | R19 (M35) | R20 (M36) |
| TC2 (u32 r2-live+trail) | PROVEN-live port-side | HOLDS-durable 0-flip (FLIP EXACT + 216 valid; D1-D5 input-gap) |
| B2 (over-long-5B) | LIVE (6/6 + 13/13) | REFUTED (0/9 + 4 diverges) — B2-OVERLONG-REFUSE |
| B1 trio/edge | holds (ONLY 96) | HOLDS 0-flip (ONLY 96) |
| TRAIL/R12CD/TC1 | HOLDS | HOLDS 0-flip (T0 + ladder EXACT + proxies + unit) |
| freeze/multi-block | 9/9 + o79-guard | 13/13 + o79-guard + L0cap-4, 0-flip |
| unit gate | 933/0 green | 933/0 EXACT green first-try |
| corpus POST-COMP legs | 201/201 SELF-exact | 236/236 SELF-exact + 13 B2-REFUTE legs |
| refutes | 0 | 1 (B2-OVERLONG-REFUSE, 13 legs) |

VERDICT (audit-R18 labels): M36 TC2/TRAIL/R12CD/TC1-PROVEN-durable
port-side (FLIP byte-exact + 236/236 SELF-exact + ladder/freeze/
edge pins 0-flip + unit 933/0 EXACT; enc byte-frozen, dec-only
change moved NOTHING encoder-side as required) + B1-HOLDS +
B2-REFUTED port-side (over-long-5B decode-through accept-path dead:
9/9 native-u replicas refuse + 4/29 twin-diverges on framing-valid
forges with green twin-controls, against the R19 + sanitizer-R2
M35-accept record and the S3.10 MUST-accept arbitration — NEW
ZA-row class, P0-grade, lane adjudication + R11 over-long battery
owed) + primes-BLOCKED. Open: R10-47/REV-8 byte-replay (wall-
blocked, T5-FROZEN owed), E1 re-baseline, F1/F2 lane gaps,
sanitizer-on-M36. DUT=M36 frozen. NOTE for verdict lane: this
REFUTE postdates verdict-r19 (~96% UP-1) and AUDIT-R26 — G6/G16
carry new DOWN-pressure until the over-long path is restored and
re-proofed on-tree.
