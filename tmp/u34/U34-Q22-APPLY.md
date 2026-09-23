# U34-Q22-APPLY — Q22 dc=0 multi-HUF decodes vs DEF-2/B-TAB + u35-gate (packer, ENC lane)

Date: 2026-09-17. Packer lane (U34-Q22-APPLY).
Wall: sibling ONLY. Reads: U34-Q21-APPLY (§5 gaps) + U34-DEFS + Q22-ANSWERS
+ U34-VERIFY-R1 + tmp/implenc/lzmesh_enc.c (u35/pack1 regions) + MAILBOX tail
+ res_q22_{s,m}.json (bytes only: in_hex/out_hex/lane_hex/parse) + inline
python (nothing written, no runners) + tmp/u34 harnesses (build/test).
Forbidden: `/Users/mrowlinson/Projects/LZMESH/` — zero contact. No commits.

Verdict first: 0 lifts landed, 3 lifts HELD (same 3 as Q21: B-TAB gate,
lastL source, u35 L5/L9). DEF-2: NO ROW SELECTABLE — OPEN carried (3 more
refutation-shapes, 5th–7th: f17/f42/sk24 join J-j3/M-sk1/V/S-sk1b).
Multi-HUF dc=0 REFUTED as a hunt class (tok-last lastL overwrite, §2).
Zero *.c edits. Suites green.

## 1. Listed-or-not decodes (TRUE table-bit parse, proof-grade)

Method: shared-lane 2-table TRUE parse — ONE S3.3 index over the whole
region; tables sequential LIT-first then TOK (S3.8 11x3b meta + 32b bitmap
each, canon LSB-first replay); deal RESTARTS at lane 0 per table (proven,
see R-DEAL); DEF-1 lastL tracked on EVERY symbol read across all 4 phases
(lit-meta, lit-main, tok-meta, tok-main; later overwrites); DEF-3 (k/pad
read). Inline python only. 3/3 Q22 dc=0 vectors decoded (all m=2200
lit-HUF+tok-HUF, dc=0); the other 6 are dc>=1 — not DEF-2 cells, pinned
only (§1b).

Structural results (new, proof-grade):
- R-SPLIT: m=2200 is SHARED 8 lanes + ONE index. Split-substream
  hypothesis (tok-region + lit-region, own index each) REFUTED: 0 splits
  validate on any of the 3 (strict index+Kraft+continuity both sides).
  Whole-region index inverts exact on all 3 (ib/top5 match, 8 sane lanes).
- R-ORDER: LIT table first, TOK second. Tok-first order FAILS (meta Kraft
  breaks); lit-first decodes on all 3.
- R-DEAL: 2nd-table deal restarts at lane 0. Continued-deal REFUTED by
  exact token/len/run accounting on all 3 (cont-deal toks give len_lo 4-7
  vs observed run-lens 2-5; restart-deal fits byte-exact, see R-TOK).
- R-TOK (token accounting, closes Q21-G5 for rep0-run blocks): spans ==
  tc-1, EVERY span a dist-1 run (span[0]==inp[a-1], interior all equal);
  all tokens (lit=3,sel=rep0); matchlen = len_lo+2 EXACT (tc-1 live +
  terminator len_lo 0); len bytes: first litrun-4, rest litrun-3,
  trail-3, ff+u32 iff >=0xff — byte-EXACT incl. lc (20/26/27).
Cross-checks (all EXACT): parser self-test on gold h1/i1/j1 reproduces
Q21 i1 lanes [52,44,44,44,43,43,43,44] + totbits 2821 + syms==vec;
header/footer/END/ib asserts x3; Kraft main 1024/1024 x6 (2 tables x3) +
meta 32/32 x6; lit syms exact SUBSEQUENCE of input x3 (+ submultiset);
input multisets recipe-exact (f17/f42: 7x200+37x10; sk24: 7x240+37x10;
u=44); lastL independently rechecked from deal schedule EXACT-8/8 x3;
phase kept-bits <8n both tables x3 (L: 7298/7251/8223; T: 89/101/92);
bo=9+lc exact x3 (stored len-RAW prefix).

### S-sk1f17 (tc=16, dc=0, ib=8, m=2200) — L maxlen 8, 0/8 listed
L: nsyms=litc=1738, used=48; lensdist {3:6,4:1,7:11,8:26} IDENTICAL to
M-sk1/S-sk1b (3rd deal over the same oracle 20:1 codebook). T: used=8,
codebook {c0:1,c1:1} (14xC0 + C1@{2,11} matching the two len-3 runs).
lastL all 1 (tok-main overwrite on every lane).
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 129 | 1032 | 0 | 0 | 1 | no | 0 | 0 | 20 |
| 1 | 118 | 943 | 7 | 1 | 1 | no | 0 | 1 | 9a |
| 2 | 113 | 900 | 4 | 4 | 1 | no | 0 | 0 | 05 |
| 3 | 107 | 851 | 3 | 5 | 1 | no | 0 | 6 | 34 |
| 4 | 117 | 934 | 6 | 2 | 1 | no | 0 | 0 | 02 |
| 5 | 110 | 876 | 4 | 4 | 1 | no | 0 | 14 | e0 |
| 6 | 118 | 940 | 4 | 4 | 1 | no | 0 | 6 | 61 |
| 7 | 114 | 911 | 7 | 1 | 1 | no | 0 | 0 | 0d |
4/8 lanes nonzero pads on unlisted cells (F1 shape).

### S-sk1f42 (tc=22, dc=0, ib=7, m=2200) — L maxlen 8, 0/8 listed
L: litc=1724, used=48; lensdist {3:6,4:1,7:11,8:26} IDENTICAL again (4th
deal over the same codebook). T: used=8, codebook {c0:1,c1:2,c2:2}
(C1@{12,19} len-3 runs, C2@{14} len-4 run). lastL [1,1,1,2,1,1,2,1].
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 120 | 953 | 1 | 7 | 1 | no | 0 | 1 | 02 |
| 1 | 115 | 916 | 4 | 4 | 1 | no | 0 | 7 | 71 |
| 2 | 120 | 959 | 7 | 1 | 1 | no | 0 | 0 | 0c |
| 3 | 118 | 937 | 1 | 7 | 2 | no | 0 | 5 | 0a |
| 4 | 110 | 879 | 7 | 1 | 1 | no | 0 | 1 | 90 |
| 5 | 116 | 927 | 7 | 1 | 1 | no | 0 | 0 | 03 |
| 6 | 116 | 924 | 4 | 4 | 2 | no | 0 | 2 | 2c |
| 7 | 108 | 857 | 1 | 7 | 1 | no | 0 | 8 | 10 |
6/8 lanes nonzero pads on unlisted cells (F1 shape).

### M-sk24 (tc=19, dc=0, ib=8, m=2200, 24:1) — L maxlen 8, 0/8 listed
L: litc=2011, used=48; lensdist {3:5,4:2,7:27,8:10} — steepest dc=0
codebook in-wall, STILL true maxlen 8. T: used=8, {c0:1,c3:1}
(C3@{12} = the len-5 run). lastL all 1.
| lane | L | C | m | k | lastL | listed | B-TAB | P | fb |
| 0 | 145 | 1159 | 7 | 1 | 1 | no | 0 | 1 | 88 |
| 1 | 127 | 1013 | 5 | 3 | 1 | no | 0 | 1 | 21 |
| 2 | 128 | 1017 | 1 | 7 | 1 | no | 0 | 87 | ae |
| 3 | 128 | 1022 | 6 | 2 | 1 | no | 0 | 0 | 0b |
| 4 | 127 | 1015 | 7 | 1 | 1 | no | 0 | 1 | cd |
| 5 | 122 | 974 | 6 | 2 | 1 | no | 0 | 0 | 06 |
| 6 | 135 | 1077 | 5 | 3 | 1 | no | 0 | 0 | 00 |
| 7 | 130 | 1038 | 6 | 2 | 1 | no | 0 | 0 | 06 |
4/8 lanes nonzero pads on unlisted cells (F1 shape; lane2 P=87 @k=7).
Totals: 24/24 decoded lanes unlisted; 14/24 carry NONZERO pads on
unlisted cells — F1 extends to shared-lane multi-HUF. u35 unaffected
(tc1-only; zero-fill proven IDENT 8/8).

### §1b. dc>=1 pins (S-sk1f3/f777/f31337, M-sk21/22/23) — not decoded
Header/footer/END/ib/lane==region asserts all EXACT; inputs recipe-exact
(f3/f777/f31337: 7x200+37x10; sk21/22/23: 7x210/220/230+37x10; u=44 x6);
bo fits stored-prefix law (9 + tokB + lc + distB: f3/f777/sk22/sk23
9+lc+1 dist-REPEAT; f31337 9+22+2 dist-RAW; sk21 m=2001 tok-RAW
9+11+19+1=40). Not DEF-2 cells (need distc=0). Skew-ceiling bytes only.

## 2. DEF-2 verdict: NO ROW SELECTABLE — OPEN carried

Trigger needs lastL in {7,9,10} + k gate. Observed lastL: all 1 (f17,
sk24) / 1-2 (f42). ZERO listed hits on any Q22 non-L00 dc=0 vector
(24/24 unlisted). Pads==B-TAB vs pads==0 comparison never reached.
Row (a) L00-path / row (b) distc=0: NEITHER selectable. f17/f42/sk24 as
discriminator inputs are REFUTED (shapes 5-7); the discriminator itself
stays OPEN per DEFS.
Structural cause (new): in shared-lane multi-HUF the TOK table is LAST,
so every lane's lastL is a tok-code length (maxlen 1-2 here) — the lit
table's long codes (7,8) are OVERWRITTEN on all 24 lanes. Multi-HUF dc=0
is therefore REFUTED as a hunt class, not just these 3 cells: any
tok-last block needs long TOK codes (never observed; tok alphabets tiny)
to list. Hunt narrows to single-HUF lit-only (m=2100: tok REPEAT/RAW)
dc=0 cells — wider seed sweep on the sk1 20:1 multiset, or sub-25:1
intermediate skews that stay lit-only. Ceiling stays 24:1–25:1 (shuf7,
order-dependent per Q22).

## 3. Lift attempts (3 evaluated, 3 REFUSED — zero *.c edits)

L1 B-TAB gate (decline->emit if row (b); decline->zero if row (a)):
condition is a DEF-2 row selection. No listed hit (§2) -> no selection ->
REFUSE (strengthened: tok-last overwrite bars multi-HUF from selecting
a row by construction). Values landed + selftested; only the gate held.
L2 lastL source (u35_layout L-proxy -> true lastL): correct predicate
form depends on the gate (row (b) -> emit; row (a) -> delete decline).
Without a selected row any predicate change is speculation moving bytes
on inputs where (L,k)/(lastL,k) listedness differ -> REFUSE. Current
code IDENT 8/8 (proxy decline unfired on all suite vecs).
L3 u35-gate L5/L9 (`level != 1` -> accept 5/9): needs L5/L9 no-take cert
(DEFS G2 VIS/predicate). Bytes alone are not a cert; a general gate lift
flips want 0->1 on ALL L5/L9 inputs (movement provable by inspection)
with suites blind to it (all harnesses drive level 1; e5probe covers u33
not u35) -> UNSOUND + non-target movement -> REFUSE. CERT still rides
parent-side.
Cert-mirror (python, u35 L1 legs) for context: f17/f42/sk24 FAIL@cert
(quad dup @161/168/119 + 2/5/3 early P<=257 runs — B-TAB leg unreached,
oracle multi-token outside u35 tc1 scope). Cap audit carried from Q21:
solver caps 10/5 generic, no maxlen-8 assumption in .c — TRUE-8 needs
no lift.

## 4. Suites (fresh build, current source, post-decode)

cc -std=c11 -Wall -Wextra: clean, 0 warnings; enc.o 131000B (== Q20 +
Q21 + VERIFY-R1). selftest fails=0. reenc IDENT 8/8 (h1 h2 i1 i2 j1 j3
k3 l1). ncapcheck 8/8 IDENT + fuzz 400 (accepted=18) mismatches=0
TOTAL=0. bigcheck 12/12 agree (8 vecs + big20000/45000/6024/63000)
ALL-OK; gold hashes unmoved vs pre-run snapshot (20/20 OK, rewrite
byte-identical). Temp build artifacts (q22_*) removed post-run; tree
net-clean. No red at any point; no reverts needed (no edits made).

## 5. Gaps owed (beyond this lane)

- G1 DEF-2 closer: NARROWED to single-HUF lit-only (m=2100, tok
  REPEAT/RAW) dc=0 listed-hit input (multi-HUF REFUTED as a class via
  tok-last overwrite). Wider seed sweep on sk1 20:1 multiset, or
  sub-25:1 skews that stay lit-only. Rows (a)/(b) still open.
- G2 u35-gate cert: byte debt fully filed (j1 Q20 + i1 Q21); L5/L9
  VIS/predicate CERT + h1 P=328 pin still ride parent-side.
- G3 F1: multi-token lit-lane pad rule grows (shared-lane multi-HUF:
  14/24 nonzero unlisted pads) — theory-side; no u35 impact (tc1-only).
- G4 multi-HUF: 2-table lit+tok CLOSED here (shared lanes, lit-first,
  deal-restart). Open: 3+-table order (len/dist-HUF position) +
  fresh-dist len encoding (new-dist sel 4-7 + len bytes).
- G5 token accounting: CLOSED for rep0-run blocks (R-TOK: matchlen =
  len_lo+2, litrun-3/4, ff+u32 law); fresh-dist accounting open.
- G6 (new): dc=1 2-table decodes feasible (dist REPEAT stored, one
  non-run span) — needs G4 fresh-dist len semantics first.

## Repro

Inline python only (heredocs, nothing written). Inputs: res_q22_{s,m}.json
+ vec/gold_{h1,i1,j1}.bin (parser self-test). Checks: header/footer/END/
ib/lane_hex asserts x9; split-scan 0 hits x3 (R-SPLIT); order/deal
variants (R-ORDER/R-DEAL); Kraft 1024 x6 + meta 32 x6; lit-SUBSEQ x3;
spans==tc-1 + all-dist-1-runs x3; tokfit + lenfit x3; lenbytes-EXACT x3;
lastL-recheck 8/8 x3; phase kept-bits x6; cert-mirror x3. Build: cc -I.
-c ../implenc/lzmesh_enc.c + fresh links bigcheck/ncapcheck/selftest/
reenc (temp q22_* names, removed after); arg lists in §4. Zero oracle
contact; zero LZMESH/ contact.
