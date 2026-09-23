# U34-Q20-APPLY — Q20 new cells vs DEF-2/B-TAB + u35-gate (packer, ENC lane)

Date: 2026-09-17. Packer lane (U34-Q20-APPLY).
Wall: sibling ONLY. Reads: U34-HUFTABLE-PARSE + U34-DEFS + Q20-ANSWERS +
U34-VERIFY-R1 + tmp/implenc/lzmesh_enc.c + MAILBOX tail + res_q20_{j,m,v}.json
(bytes only: in_hex/out_hex/lane_hex/parse) + inline python (nothing written,
no runners) + tmp/u34 harnesses (build/test). Forbidden:
`/Users/mrowlinson/Projects/LZMESH/` — zero contact. No commits.

Verdict first: 0 lifts landed, 3 lifts HELD (B-TAB gate, lastL source,
u35 L5/L9). DEF-2: NO ROW SELECTABLE — OPEN carried (3rd refutation-shape:
J-j3/M-sk1/V join H-j2/B-j4). Zero *.c edits. Suites green.

## 1. Listed-or-not decodes (TRUE table-bit parse, proof-grade)

Method: hufdec-pattern TRUE parse (S3.3 index invert + S3.8 11x3b meta + 32b
bitmap + canon LSB-first replay), extended with DEF-1 lastL tracking (L set
on EVERY symbol read per lane; meta then main; main overwrites) + DEF-3
(k/m/pad read). Inline python only. 6/8 Q20 vectors decoded; sk2/sk3 are
dc!=0 multi-HUF (region mixes substreams, lane-side no decode, not DEF-2
cells anyway).

Cross-checks (all EXACT): J-j3 in/out == vec_j3/gold_j3.bin; V-h1e05 in/out
== vec_h1/gold_h1.bin; V-j1e05 in/out == vec_j1/gold_j1.bin. M-sk1 input
7x200+37x10 (recipe-exact, n=1770 u=44). Kraft main 1024/1024 on all 6;
meta codebooks complete (32/32); tc1 syms == input byte-EXACT (5/5);
sk1 lits submultiset of input. lastL independently rechecked (last-main-sym
per lane from deal) EXACT-8/8 on J-j3 + M-sk1. All lanes take main syms
(J-j3 255x8; sk1 219x7+218).

### J-j3 (E01, tc=1, dc=0, ib=8, m=2100) — TRUE maxlen 6, 0/8 listed
freq 7x80+37x40; lensdist {5:20,6:24}; totbits 11297 < 8n 16320.
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 183 | 1464 | 0 | 0 | 5 | no | 0 | 0 | b7 |
| 1 | 175 | 1396 | 4 | 4 | 6 | no | 0 | 0 | 01 |
| 2 | 176 | 1403 | 3 | 5 | 6 | no | 0 | 0 | 02 |
| 3 | 177 | 1410 | 2 | 6 | 5 | no | 0 | 0 | 03 |
| 4 | 176 | 1407 | 7 | 1 | 5 | no | 0 | 0 | 62 |
| 5 | 177 | 1413 | 5 | 3 | 6 | no | 0 | 0 | 09 |
| 6 | 176 | 1404 | 4 | 4 | 5 | no | 0 | 0 | 08 |
| 7 | 175 | 1400 | 0 | 0 | 6 | no | 0 | 0 | fc |

### M-sk1 (E01, tc=10, dc=0, ib=8, m=2000 lit-HUF-only) — TRUE maxlen 8, 0/8 listed
nsyms=litc=1751 (bo=9+10+14 checks tokB=tc); lensdist {3:6,4:1,7:11,8:26};
totbits 7337 < 8n 14008. FIRST in-wall TRUE maxlen-8 pin (filed bound was
>=6; enc-mirror said 6). Lane0 (7,5) is a listed NEAR-MISS (needs k>=6).
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 128 | 1019 | 3 | 5 | 7 | no | 0 | 1 | 0f |
| 1 | 109 | 868 | 4 | 4 | 3 | no | 0 | 6 | 63 |
| 2 | 115 | 919 | 7 | 1 | 3 | no | 0 | 0 | 11 |
| 3 | 111 | 886 | 6 | 2 | 3 | no | 0 | 3 | c1 |
| 4 | 118 | 941 | 5 | 3 | 3 | no | 0 | 0 | 14 |
| 5 | 110 | 878 | 6 | 2 | 8 | no (excl) | 0 | 0 | 0b |
| 6 | 113 | 903 | 7 | 1 | 3 | no | 0 | 0 | 2b |
| 7 | 116 | 923 | 3 | 5 | 3 | no | 0 | 16 | 81 |
FINDING F1 (new theory gap, no DEF-2 impact): 4/8 sk1 lanes carry NONZERO
pads on UNLISTED cells (P=1/6/3/16) despite dc=0 non-L00. All 40 tc1 lanes
(J-j3 + V x4) read P=0. Multi-token (tc=10) lit-lane pad physics is outside
the S5.6 RULE-PADHI study scope — a future multi-token discriminator hit
must compare the EXACT B-TAB value, not just nonzero. u35 unaffected
(tc1-only; zero-fill proven IDENT 8/8).
Side note: 19 input bytes (all heavy syms; litc=1751 < ds=1770) are absent
from the lit substream — token accounting beyond this lane.

### V-h1e05 / V-h1e09 (E05/E09, tc=1, dc=0, ib=6) — maxlen 6, 0/8 listed each
Bytes identical to E01 H-h1 (re-proof x2). Lanes [54,45,46,45,45,45,45,45];
lastL [6,6,5,5,5,6,5,6]; k [6,2,6,3,3,4,4,5]; all P=0. totbits 2927.
### V-j1e05 / V-j1e09 (E05/E09, tc=1, dc=0, ib=5) — maxlen 6, 0/8 listed each
Bytes identical to E01 H-j1 (first j1-class L5/L9 filing, x2). Lanes
[31,24,23,24,24,23,24,23]; lastL [6,6,5,5,5,5,5,5]; k [0,4,5,5,6,4,7,5];
all P=0. totbits 1532.
### M-sk2 / M-sk3 — not decoded (dc=33/56, m=2220 multi-HUF). Not DEF-2
cells (need distc=0). Maxlen-stress bytes only; parent-side G-table material.

Totals: 48/48 decoded lanes unlisted (40 tc1 P=0; 8 sk1 with F1 noted).

## 2. DEF-2 verdict: NO ROW SELECTABLE — OPEN carried

Trigger needs lastL in {7,9,10} + k gate. Observed lastL: J-j3 {5,6}; sk1
{3,7,8} with (7,5)/(8,2) both unlisted; V {5,6}. ZERO listed hits on any
Q20 non-L00 dc=0 vector. Pads==B-TAB vs pads==0 comparison never reached.
Row (a) L00-path / row (b) distc=0: NEITHER selectable. J-j3, M-sk1, and
V-h1/j1@L5/L9 as discriminator inputs are REFUTED (same shape as H-j2/B-j4
per HUFTABLE-PARSE); the discriminator itself stays OPEN per DEFS. Closer
needs a listed-hit input: sk1's (7,5) near-miss + TRUE-8 make a steeper-skew
dc=0 variant (sk2/sk3-class without matches, Q20 gap) the Q21 hunt target.

## 3. Lift attempts (3 evaluated, 3 REFUSED — zero *.c edits)

L1 B-TAB gate (decline->emit if row (b); decline->zero if row (a)):
condition is a DEF-2 row selection. No listed hit (§2) -> no selection ->
REFUSE. Values already landed + selftested (all 8 cells + 4 exclusions +
L00 gating, fails=0); only the gate is held.
L2 lastL source (u35_layout L-proxy -> true lastL): the correct predicate
form depends on the gate (row (b) -> emit; row (a) -> delete decline).
Without a selected row any predicate change is speculation moving bytes on
inputs where (L,k)/(lastL,k) listedness differ -> REFUSE. Current code is
IDENT 8/8 incl. J-j3 (want=1: proxy decline unfired).
L3 u35-gate L5/L9 (`level != 1` -> accept 5/9): needs L5/L9 no-take cert
(DEFS G2 VIS/predicate). V-leg pins 2 input classes, not a cert; a general
gate lift flips want 0->1 on ALL L5/L9 inputs (movement provable by
inspection: h1@L5 currently 0, post-lift 1) with suites blind to it (all
harnesses drive level 1; e5probe covers u33 not u35) -> UNSOUND + non-target
movement -> REFUSE. V-leg halves G2's byte debt (j1 DONE, i1 owed); the
CERT still rides parent-side.
Cert-mirror (python, u35 L1 legs) for context: J-j3 PASS (no quad, 0 early
3-runs); M-sk1 FAIL@cert (quad dup + 4 early runs — B-TAB leg unreached,
oracle tc=10 outside u35 tc1 scope); V-h1/j1 PASS. Cap audit: solver caps
10/5 generic, no maxlen-6 assumption in .c — TRUE-8 needs no lift.

## 4. Suites (fresh build, current source, post-decode)

cc -std=c11 -Wall -Wextra: clean, 0 warnings; enc.o 131000B (== VERIFY-R1).
selftest fails=0. reenc IDENT 8/8 (h1 h2 i1 i2 j1 j3 k3 l1). ncapcheck 8/8
IDENT + fuzz 400 (accepted=18) mismatches=0 TOTAL=0. bigcheck 12/12 agree
(8 IDENT + big20000/45000/6024/63000) ALL-OK; gold hashes unmoved vs
pre-run snapshot (rewrite byte-identical). No red at any point; no reverts
needed (no edits made).

## 5. Gaps owed (beyond this lane)

- G1 DEF-2 closer: listed-hit dc=0 input (steep-skew dc=0 hunt; sk1 (7,5)
  near-miss is the lead). Rows (a)/(b) still open.
- G2 u35-gate cert: L5/L9 VIS/predicate cert + i1-class L5/L9 bytes (j1
  half done via Q20 V-leg); h1 P=328 pin rides parent-side.
- G3 F1: multi-token lit-lane pad rule (sk1 nonzero unlisted pads) —
  theory-side; no u35 impact (tc1-only).
- G4 sk2/sk3 maxlen read: needs multi-HUF region split (tok/lit/len
  substream layout) + G-table parent parse.
- G5 token accounting: sk1 litc=1751 vs ds=1770 (19 heavy bytes outside
  lit substream) — parse-side curiosity, no DEF-2/u35 impact.

## Repro

Inline python only (heredocs, nothing written). Inputs: res_q20_{j,m,v}.json
+ vec/gold bins (cross-checks). Checks: header/footer/END/ib/lane_hex
asserts per vector; Kraft 1024/1024 x6; meta 32/32; tc1 EXACT x5;
lastL-recheck 8/8 x2; cert-mirror x4; C cap audit via grep. Build: cc
-I. -c tmp/implenc/lzmesh_enc.c + fresh links bigcheck/ncapcheck/selftest/
reenc; arg lists in §4. Zero oracle contact; zero LZMESH/ contact.
