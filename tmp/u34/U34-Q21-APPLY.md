# U34-Q21-APPLY — Q21 new cells vs DEF-2/B-TAB + u35-gate (packer, ENC lane)

Date: 2026-09-17. Packer lane (U34-Q21-APPLY).
Wall: sibling ONLY. Reads: U34-Q20-APPLY (§5 gaps) + U34-DEFS + Q21-ANSWERS
+ U34-VERIFY-R1 + tmp/implenc/lzmesh_enc.c (u35/pack1 regions) + MAILBOX tail
+ res_q21_{s,t,v}.json (bytes only: in_hex/out_hex/lane_hex/parse) + inline
python (nothing written, no runners) + tmp/u34 harnesses (build/test).
Forbidden: `/Users/mrowlinson/Projects/LZMESH/` — zero contact. No commits.

Verdict first: 0 lifts landed, 3 lifts HELD (B-TAB gate, lastL source,
u35 L5/L9). DEF-2: NO ROW SELECTABLE — OPEN carried (4th refutation-shape:
S-sk1b joins J-j3/M-sk1/V). Zero *.c edits. Suites green.

## 1. Listed-or-not decodes (TRUE table-bit parse, proof-grade)

Method: hufdec-pattern TRUE parse (S3.3 index invert + S3.8 11x3b meta + 32b
bitmap + canon LSB-first replay), extended with DEF-1 lastL tracking (L set
on EVERY symbol read per lane; meta then main; main overwrites) + DEF-3
(k/m/pad read). Inline python only. 3/9 Q21 vectors decoded (all dc=0
lit-HUF); the other 6 are dc>=1 (S-sk1c/d/e dc=1/2/3, T-sk2s/sk3s/sk2b
dc=18/16/26) — not DEF-2 cells (need distc=0), parse-pinned only.

Cross-checks (all EXACT): V-i1e05 in/out == vec_i1/gold_i1.bin; V-i1e09
in/out == vec_i1/gold_i1.bin; e05==e09 byte-identical x2. S-sk1b input
7x200+37x10 (recipe-exact, n=1770 u=44). Kraft main 1024/1024 on all 3;
meta codebooks complete (32/32); tc1 syms == input byte-EXACT (2/2);
sk1b lits submultiset of input. lastL independently rechecked
(last-main-sym per lane from deal) EXACT-8/8 on all 3. All lanes take
main syms (sk1b 218x8; i1 61x4+60x4).

### S-sk1b (E01, tc=14, dc=0, ib=7, m=2100 lit-HUF-only) — TRUE maxlen 8, 0/8 listed
nsyms=litc=1744 (bo=9+1+18 checks tokB=1, m2=1 REPEAT); lensdist
{3:6,4:1,7:11,8:26} IDENTICAL to M-sk1 (same oracle codebook over the
same 20:1 multiset, fresh seed-99 deal); totbits 7309 < 8n 13952.
Lane3 (7,2) is a listed near-miss (needs k>=6); weaker than sk1's (7,5).
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 123 | 977 | 1 | 7 | 3 | no | 0 | 1 | 02 |
| 1 | 110 | 874 | 2 | 6 | 3 | no | 0 | 35 | 8c |
| 2 | 117 | 932 | 4 | 4 | 3 | no | 0 | 0 | 0a |
| 3 | 110 | 878 | 6 | 2 | 7 | no | 0 | 2 | ad |
| 4 | 118 | 937 | 1 | 7 | 3 | no | 0 | 12 | 19 |
| 5 | 118 | 943 | 7 | 1 | 3 | no | 0 | 0 | 29 |
| 6 | 117 | 936 | 0 | 0 | 3 | no | 0 | 0 | 06 |
| 7 | 104 | 832 | 0 | 0 | 3 | no | 0 | 0 | a0 |
F1 CONFIRMED 2nd vector: 4/8 sk1b lanes carry NONZERO pads on UNLISTED
cells (P=1/35/2/12) despite dc=0 non-L00 — same 4/8 shape as sk1
(P=1/6/3/16). Multi-token (tc=14) lit-lane pad physics stays outside the
S5.6 RULE-PADHI study scope; a future multi-token discriminator hit must
compare the EXACT B-TAB value, not just nonzero. u35 unaffected
(tc1-only; zero-fill proven IDENT 8/8).
Side note: 26 input bytes absent from the lit substream (litc=1744 vs
ds=1770; sk1 had 19) — token accounting beyond this lane (G5 grows).

### V-i1e05 / V-i1e09 (E05/E09, tc=1, dc=0, ib=6) — maxlen 6, 0/8 listed each
Bytes identical to E01 i1 (re-proof x2; FIRST i1-class L5/L9 filing).
Lanes [52,44,44,44,43,43,43,44]; lastL [6,6,5,6,6,5,6,6];
k [5,1,5,6,7,2,2,7]; all P=0. totbits 2821. lensdist {5:20,6:24}
(same h1/j1-class shape). Third class showing E05==E09==E01.
### S-sk1c/d/e, T-sk2s/sk3s/sk2b — not decoded (dc=1/2/3/18/16/26,
m=2201/2200/2220 multi-HUF). Not DEF-2 cells (need distc=0).
Skew-ceiling bytes only; parent-side G-table material.

Totals: 24/24 decoded lanes unlisted (16 tc1 P=0; 8 sk1b with F1 noted).

## 2. DEF-2 verdict: NO ROW SELECTABLE — OPEN carried

Trigger needs lastL in {7,9,10} + k gate. Observed lastL: sk1b {3,7}
with (7,2) unlisted; V-i1 {5,6}. ZERO listed hits on any Q21 non-L00
dc=0 vector. Pads==B-TAB vs pads==0 comparison never reached. Row (a)
L00-path / row (b) distc=0: NEITHER selectable. S-sk1b and V-i1@L5/L9
as discriminator inputs are REFUTED (same shape as J-j3/M-sk1/V per
Q20); the discriminator itself stays OPEN per DEFS.
Hunt narrative tightens: two deals over the steepest dc=0 codebook
(sk1 shuf7, sk1b shuf99 — identical codebook, both TRUE-8) yield zero
listed hits; Q21 pins the dc=0 skew ceiling between 20:1 and 25:1 and
REFUTES stride-spread. Next hunt: wider seed sweep on the sk1 20:1
multiset (fresh deals) or sub-25:1 intermediate skews (Q21 gap).

## 3. Lift attempts (3 evaluated, 3 REFUSED — zero *.c edits)

L1 B-TAB gate (decline->emit if row (b); decline->zero if row (a)):
condition is a DEF-2 row selection. No listed hit (§2) -> no selection ->
REFUSE. Values already landed + selftested (all 8 cells + 4 exclusions +
L00 gating, fails=0); only the gate is held.
L2 lastL source (u35_layout L-proxy -> true lastL): the correct predicate
form depends on the gate (row (b) -> emit; row (a) -> delete decline).
Without a selected row any predicate change is speculation moving bytes on
inputs where (L,k)/(lastL,k) listedness differ -> REFUSE. Current code is
IDENT 8/8 incl. i1 (want=1: proxy decline unfired).
L3 u35-gate L5/L9 (`level != 1` -> accept 5/9): needs L5/L9 no-take cert
(DEFS G2 VIS/predicate). V-leg COMPLETES G2's byte debt (i1 DONE here,
j1 done Q20 — all three classes E05==E09==E01) but bytes are not a cert;
a general gate lift flips want 0->1 on ALL L5/L9 inputs (movement provable
by inspection: i1@L5 currently 0, post-lift 1) with suites blind to it (all
harnesses drive level 1; e5probe covers u33 not u35) -> UNSOUND +
non-target movement -> REFUSE. The CERT still rides parent-side.
Cert-mirror (python, u35 L1 legs) for context: S-sk1b FAIL@cert (quad dup
@97/219 + 2 early runs — B-TAB leg unreached, oracle tc=14 outside u35
tc1 scope); V-i1e05 PASS (no quad, 0 early runs). Cap audit carried from
Q20: solver caps 10/5 generic, no maxlen-6 assumption in .c — TRUE-8
needs no lift.

## 4. Suites (fresh build, current source, post-decode)

cc -std=c11 -Wall -Wextra: clean, 0 warnings; enc.o 131000B (== Q20 +
VERIFY-R1). selftest fails=0. reenc IDENT 8/8 (h1 h2 i1 i2 j1 j3 k3 l1).
ncapcheck 8/8 IDENT + fuzz 400 (accepted=18) mismatches=0 TOTAL=0.
bigcheck 12/12 agree (8 vecs + big20000/45000/6024/63000) ALL-OK; gold
hashes unmoved vs pre-run snapshot (20/20 OK, rewrite byte-identical).
Temp build artifacts (q21_*) removed post-run; tree net-clean. No red at
any point; no reverts needed (no edits made).

## 5. Gaps owed (beyond this lane)

- G1 DEF-2 closer: listed-hit dc=0 input (wider seed sweep on sk1 20:1
  multiset, or sub-25:1 intermediate skews; stride REFUTED, ceiling
  20:1–25:1). Rows (a)/(b) still open.
- G2 u35-gate cert: byte debt FULLY filed (j1 Q20 + i1 Q21); L5/L9
  VIS/predicate CERT + h1 P=328 pin still ride parent-side.
- G3 F1: multi-token lit-lane pad rule (sk1 + sk1b 4/8 nonzero unlisted
  pads) — theory-side; no u35 impact (tc1-only).
- G4 multi-HUF maxlen read (sk1c/d/e, T-*): needs region split
  (tok/lit/len substream layout) + G-table parent parse.
- G5 token accounting: sk1b litc=1744 vs ds=1770 (26 outside lit
  substream; sk1 had 19) — parse-side curiosity, no DEF-2/u35 impact.

## Repro

Inline python only (heredocs, nothing written). Inputs: res_q21_{s,t,v}.json
+ vec/gold_i1.bin (cross-checks). Checks: header/footer/END/ib/lane_hex
asserts per vector; Kraft 1024/1024 x3; meta 32/32; tc1 EXACT x2;
lit-submultiset x1; lastL-recheck 8/8 x3; cert-mirror x2. Build: cc
-I. -c ../implenc/lzmesh_enc.c + fresh links bigcheck/ncapcheck/selftest/
reenc (temp q21_* names, removed after); arg lists in §4. Zero oracle
contact; zero LZMESH/ contact.
