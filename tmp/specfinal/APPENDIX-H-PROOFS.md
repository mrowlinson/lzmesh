# APPENDIX-H-PROOFS — proof-record appendix (SPECAPPEND-R5)

Status: RECORD, not normative. Folds the 08:48+ backlog (M23..M32, P1,
Q3, R14/R17, R8/R9, audit-R15) into citable proof tables. Normative
deltas: NONE. Grades: PROVEN (oracle-measured + independent re-proof) /
ORACLE-GRADE (oracle-measured, single lane) / LANE-FINAL (real-decoder
black-box, no oracle) / CODE-ONLY (never executed) / REFUTED / OPEN.
Proof-pointer format: file + line/section + DUT. SECOND-HAND = artifact
cited via another artifact (unopened or outside wall); FIRST-HAND = read
this session. Consistency ledger: §H9. v2.md body unedited (append-only).

## H1. Q1 exactly-N rule + L0 gates (P1; s01-context; Q3-corrected)

Family: COMP, modes 0x4A (m1=2 lit-HUFFMAN, m2=1, m3=1, m4=0), tc=1
lc=1 litc=ds dc=0, ib=4. 51B shape: bo=11 fo=40, L0=[11,21) 10B,
L1..L7 2B each, index 5B. (59B: L0=11, lanes 3B; 75B: L0=13, lanes 5B.)
ORACLE-GRADE (P1-ANSWERS Q1 L35-122; ~15k decodes; 0 nondet).

- A1 lane-head active-tag exactly-N (THE 4th gate): each lane-head byte
  Hk (first byte of Lk, k=1..7) carries 2-bit tag (Hk & 3). Apple
  ACCEPTS iff no head has tag 11 AND exactly N heads have tag in
  {01,10} (rest 00). N=1 for 51B (proven), N=2 for observed 59B + 75B.
  Tag is HEAD-ONLY (tails pure data; L5[1]/L4[1] joint sweeps:
  accept set INVARIANT). Evidence: (L4,L5) low2 16-cell map (OK iff
  exactly one of pair in {1,2}, other 0); no-active/second-active
  refused; swap/move-active ok (tag position is DATA, DIFF out);
  L0[4]-popcount rescue refused (count INHERENT, not count-matched);
  per-base b27 context sweeps (single-byte transplant flips verdict);
  59B s07p actives {L1,L6} N=2; 75B s11 actives {L4,L7} N=2; ~40
  head-sweeps, tag-11 NEVER accepted (hist[3]=0). (P1 L35-60.)
- A2 L0[4] (offset 15, 51B) bit2-triggered one-hot collapse: T = any
  INACTIVE lane-head byte has bit 0x04 (active exempt, heads only).
  T=1: L0[4] one-hot bits 1..7 exactly ({02,04,08,10,20,40,80}, n=7).
  T=0: any even nonzero (n=127). Odd or 0x00 ALWAYS refused.
  (P1 L61-72: Matrix2 24 cells + L5 replication + 0x44/0x40 bit2
  discriminator + L1-carrier any-head + tail-bit2 head-only + s02
  natural-base confirm.)
- A3 L0[8] (offset 19, 51B) same T, lo-nibble sets; hi nibble FREE.
  T=1 strict {1,2,4,a,c} (n=80); T=0 loose {2,3,4,5,9,a,c} (n=112);
  {0,6,7,8,b,d,e,f} refused BOTH; 0x00 always refused. (P1 L74-84:
  s01/s02 full sweeps + transplant discriminators + L1-carrier.)
- A4/A5/A6 remaining 51B L0 bytes (s01-context ONLY): A4 L0[0]@11 in
  {0x09,0x91} output-IDENTICAL pair (n=2); A5 L0[6]@17 one-hot-8
  (bit0 ALLOWED here, unlike A2); A6 L0[1,2,3,5,7] EXACT 0x00,
  L0[9]@20 FREE (n=256). (P1 L85-91.)
- Per-REV-row disposition 8/8 (P1 L93-104): s01/s04/s09/s15/s07-sp ->
  A1 (0 actives); s02 -> A3 (lo-nib 0); s07p 59B -> A1 N=2 (2->1);
  s11 75B -> A1 N=2 (2->1). Closes-count: (ii) N-check closes 7/8,
  (iii) A2+A3 closes s02; 8/8 with (ii)+(iii). (i) tag-11 closes 0
  alone (no mutant has 11-tag). (P1 L120-122.)

P1-UNSAFE CORRECTIONS (Q3 QA, FIRST-HAND Q3-ANSWERS L38-45 — SUPERSEDE
P1 SAFE guidance outside s01-exact L0):
- (i) "tag-11 refuse TRUE MUST" REFUTED: runs100 11-tags ok, p16
  REQUIRES 11, abc/mix 11 native. Port rule: do NOT apply outside
  s01-exact L0. (Audit-R15 §Task-5 tag-11 PROBATION now DECIDED by
  this refutation; its Pass-0/Pass-1 experiment is SUPERSEDED.)
- (ii) "shape-gated N=1" REFUTED: runs100/ab100 match (L0len10, 2B,
  dc0) gate but are bit0/N=2 — port would refuse VALID Apple blobs.
- A2/A3/A4-A6 are s01-context-only (runs100 carries L0[4]=00,
  L0[5]=02, L0[6]=00 — all P1-refused). Same single-context caveat
  hits P1's 59B/75B N=2.
- Impl note (Q3 L44): idx parse MUST use 8B for ib>=5 (35 bits; 4B
  corrupts L6/L7 — caught + fixed mid-Q3).

## H2. N-rule content-keyed table (Q3 QA; ORACLE-GRADE)

The N-rule is NOT fixed-N-per-shape. Per-shape (form, N,
active-class, bit1-rule) measured, e00 modes 0x4a tc=1 lc=1 dc=0
(Q3-ANSWERS L13-48; 4851 QA decodes):

| shape | L0-led | lanes | form | N | class/bit1 |
|---|---|---|---|---|---|
| R8R1/s01 | 09 | 10+2B | low2 | 1 | {01,10} (P1) |
| runs100/ab100 | 09 | 10+2B | bit0 | 2 | bit1 FREE (11 ok) |
| sparse128 | 09 | 11+3B | bit0 | 1 | free (L5->11 ok) |
| period4-100 | 41 | 12+4B | bit0 | 4 | — |
| abc100 | 91 | 11+3B | bit0 | 3 | bit1 PINNED L1-3 (0,1,1); L4-7 free |
| mix128 | 91 | 12+4B | bit0 | 3 | pinned L1-3 (1,1,0); L4-7 free |
| p100/p128/p150/p200 | 01 | 14-18+5-10B | low2 | 7 | {01,10} |
| period16-128 | 01 | 17+9B | low2 | 7 | {11} ALL heads |
| period12-120 | 02 | 16+8B | STRUCTURED non-count | — | L1-4 pin-10; L5-7 {01,10} + joints |

Key bytes (51B-09, transplant-proven BOTH directions): regime
selected JOINTLY by L0[8] (dominant) + L0[4,5,6] context.
runs100-context L0[8]-low3 COMPLETE: N=2 iff low3 in {0,1,4}
(00,01,04,0c,10,20 ok-pattern); N=1 iff low3 in {2,3,5,6}
(02,03,05,0a,06-HIT); DEAD iff low3==7 (07,ff). R8R1-context:
L0[8]=02 -> low2/N=1/{01,10}; L0[8]=00 -> bit0/N=1 +
odd-follows-base bit1-pin. Same L0[8]=00 => N=2 (runs100-ctx) vs
N=1 (R8R1-ctx): NO clean factorization; 2x2 joint measured, full
key OPEN. (Q3 L30-36.)
N is NOT ds-gated (p100 ds=100 -> 7) NOR lane-len-gated (5B lanes
-> 2 AND 7). p100 L0 regime differs (01-led, L0[4] EXACT 00).
Fail-closed: do NOT apply P1 (i)/(ii) outside s01-exact L0.
Still OPEN: full L0-key function (4D+); mechanism; abc
pin-positional vs deeper; p12 structured rule; non-51B
multi-context. (Q3 L47-48; P1 L106-119.)

## H3. Q2 B1/B2/B3 + B1-first-block-only narrowing

- B1 UNIFIED LENGTH (bo==fo REPEAT; ORACLE-GRADE, P1 L133-148): L =
  u8 @11 when != 0xFF else LE-u16 @12..13 (marker @11==0xFF EXACT in
  extended form). Apple ACCEPTS iff ds-4 <= L <= ALIGN32(ds)-4;
  output = first ds bytes (overshoot CLAMPED, SAME-output). No
  undershoot ever. Evidence: 6/6 ds predictions HIT incl n=1 edge
  (ds=64: [60,60]) + R8R2 (L=30 in [29,60]); extended closer 8/8
  incl L=540 ok / 541 ref; n=258 last 1-byte form; n=259 shape
  change (0xFF structural marker); n=520 discriminator. Token
  byte10: (b10&0xE0)==0xC0 AND (b10&7)!=7 (28 vals; low bits else
  IGNORED same-output; gate INDEPENDENT of L-range). Run-byte
  independent. ds-vs-litc CONFOUNDED (litc 33->34 refused outright;
  recommend ds). Port direction: WIDEN to this range (closes R8R2 +
  overshoot kin). Accept leg (replay widen/clamp) = oracle-GAP.
- B2 rep-pre/payload DATA are ranges, not points (ORACLE-GRADE, P1
  L150-166): 16 invertible single-site rows: 14 DIFF / 2 SAME —
  bulk DECODES THROUGH (port over-validates values Apple treats as
  data). Samples: e09 rep-pre pos15 [03..09] contig (base AT floor);
  e01 rep-pre pos23 [00..27] contig (base INSIDE); e05 rep-pre
  pos15 {23,24,25,65} sparse-4; e01 bo==fo byte23 [05..1D] contig
  ALL same-output (ignored); e00 payload pos23 n=256 ALL-accept;
  n=513 ext-run @9 ALL / @10 28-set / @11 {FF} / @12 {FD,FE,FF}
  SAME-out / @13/14/15 EXACT (B1 mechanics). Port direction: DROP
  data-value exactness, keep STRUCTURAL checks (tags/counts/sums).
  Per-field (floor,cap) mapping = impl-lane followup (recipe in
  probe_za_sets.py; SECOND-HAND — probe files unopened).
- B3 index validated, NOT skipped (ORACLE-GRADE, P1 L168-184):
  ib=1 rows: idx byte0 = 7 field bits + bit7 PAD (02 SAME / 7F REF
  sum>payload / 80 SAME); over-allocated mid-bytes 00/01/FF ALL
  SAME (pad); ib byte 0/FF ref, low3 ignored (SAME). Fields
  validated by sum <= payload, pads ignored, ib-range enforced.
  s01 garbage index -> REFUSED. 8 index-site ZA rows: 6 DIFF
  (layout applied) + 2 SAME (ib=1 USED-region degenerate
  layout-independence). S3.3.d as BULK mechanism FALSIFIED. Narrow
  skip-iff-(dist==0 AND no-Huffman): UNTESTED — zero natural blobs
  (18 inputs x 4 algs) + forge needs Huffman->RAW conversion;
  LOW VALUE. Recipe left for impl (SECOND-HAND — probe unopened).
- B1 M31 REFUTATION (PROVEN-refuted-as-landed, DECISIONS M31 T5
  L1074-1086, DUT=M31-merged): B1 arm (bo==fo + no-Huf + dc0 +
  tok-pattern) matches oracle-accepted u17 later-block multi-block
  L0 layouts whose L-field/range model B1 does not cover (Q1
  skips, no-Huffman). Transient proof: merged zeros-62880 e00 ->
  port 79B rc=0; port-dec-port79 rc=10 REFUSED 0B; SAME 79B via
  oracle rc=0 62880B BYTE-EXACT. Controls pass (single-L0 1000,
  run22 e05). Reverted by exact 6-hunk reverse (1515 lines = M30
  size, 0 u6v refs); re-gate 869/0. Proof is DECISIONS-text-only
  per M17/M28 precedent (probe rm after, zero files kept).
  Lesson: single-block-evidence -> gate with wider exposure
  misfires; o79-leg guard (multi-block L0 legs both sides)
  MANDATORY for every dec merge (M31 T5 pin = regression gate).
- B1-first-block-only NARROWING (u6w; LANE-FINAL, GAPLOG-u6w
  FLUSH1-4 L8-95): mechanism — comp_block already takes
  is_first_block (pos==0); replay D-B5 first-byte pre-emit differs
  later-block (no-pre-emit layout), so B1's fixed-offset L read
  (tok@10, L@11) parses wrong fields there; P1 B1 evidence is
  single-block-only. Narrow: B1 arms on FIRST block only
  (is_first_block param, SKIP=OK when 0; 2-hunk diff, B1 region
  only; first-block path logic-identical; Q1/fetch/replay
  untouched). Verify (real lane-decoder black-box, hand-forged
  SPEC vectors, scratch rm after): 8/8 black-box POST (V1 o79-shape
  2-block -> 200 zeros EXACT, M31 regression FIXED; V3 ZA-out
  refuse FIRES; V4 ZA-in refused via replay C18) + PRE repro (V1
  rc=0 misfire reproduced, L=95 < ds-4=96) + 12/12 gate-level.
  No-regress delta ONLY V1 0->200 exact. Gaps: B1 accept leg still
  oracle-GAP; multi-block-first-block B1 unprobed; true o79 bytes
  never run (small-analog mechanism proof only). Merge status:
  M33 dec-u6w T1-T2 done, T3-T6 PENDING (SECOND-HAND docket note —
  DECISIONS M33 L1167-1200 read but out of SPECAPPEND-R5 docket).

## H4. Decoder oracle pins: s313 knife-edge + modes 0x40/0x80 (Q3)

- s313-maxlen knife-edge (ORACLE-GRADE, Q3 QC L53-61): exact s313
  refused all 4 algs (R5 CONFIRMED). Boundary (e05): REFUSE iff u32
  > 0xFFFFFFF6 (knife-edge F6-ok/F7-ref; 17 u32 points; gate =
  u32+9 wraps). Below edge (even 2G u32): ACCEPT + full-ds
  clamp-render (16777216B). extra!=FF / tok!=07 / small-u32:
  refused (short-output). ds=64 wrap: refused (gate ds-independent).
  Accepted-giant bytes = same shape as port's over-accept =>
  over-accept is exactly the top slice (0xFFFFFFF6, 0xFFFFFFFF].
  REFINES S3.10 (FD/FB refuse without +2 wrap). QD (L63-67):
  u6p-suspect + M23 confirm-or-close CONFIRMED oracle-side (refuse
  top-slice, clamp below; u6p direction correct; M23 must implement
  u32 > 0xFFFFFFF6 refuse for this shape at outpos=1; outpos-shift
  followup flagged). Port-side CLOSE owed to battery R6.
- Modes 0x40/0x80 terminator legs (ORACLE-GRADE, Q3 QE L69-78):
  R1 (modes 0x0040): oracle ACCEPTS SAME-output on F5, LR (native),
  R=1, R=2 trailing-short emits. R2 (modes 0x0080): oracle REFUSES
  everywhere (also 0x00c0). LR->00 refused (40-native strict).
  0x40 = LENIENT (skips off20 len-hi check: F5 off20 {00,01,03,04,
  05} all SAME-ok under 40 vs {04,05} under 00). Trailing-len:
  F5 off18 / LR off17 structural (any change ref); F5 off19 only
  15-ok (modes00, DIFF ret=39); LR off15 cf-ok; LR off18 {00,04}-ok.
  Oracle EMITS modes-00 (never 40/80) for (32,3,R) R=1..4 (tok 07
  c0 16 0R, full hex per R in res_qe.txt — SECOND-HAND, res file
  unopened). M32 guidance: emit 0x40 freely (oracle-identical);
  NEVER 0x80; port decoding 0x40-input must skip len-hi check.
  NOTE: modes-field 0x40/0x80 (this section) vs terminator-TOKEN
  0x40/0x80 (H5) are DIFFERENT fields — no contradiction (u29 R2
  shapes carry modes 0x40 + term token 0x80, both oracle-identical
  per M32 T5).

## H5. TRAIL terminator table R1/R2/R>=3 (PROVEN)

Shape SHAPE-R-TRAIL (u29): all-long live prefix (nl>=1 runs r>=3,
every live take rem>=9) + trailing short suffix (1+ runs r<=2,
total R in [1,9]) + small-R terminator, levels 1/5/9, L0 out.
(GAPLOG-u29 Tasks 1-2c L12-133, FIRST-HAND; VERDICT tail beyond
L199 SECOND-HAND via M32 T1.)

| trailing R | term token | term len bytes | match overhang | status |
|---|---|---|---|---|
| R==1 | 0x40 (lit1 direct) | ZERO | 1 (trunc S4.4) | merge-ACCEPTED + compverify-PROVEN |
| R==2 | 0x80 (lit2 direct) | ZERO | 2 (trunc S4.4) | merge-ACCEPTED + compverify-PROVEN |
| R>=3 | 0xC0 + ONE len extra R-3 (u28-verbatim, ZERO overhang) | 1 | 2 (trunc S4.4) | oracle-PROVEN since M28/M29 (u28) |

Identities: live covers P exact; term lits cover R (P+R=n);
consumed = 1+(nl-1)+R = nl+R = litc (C18 exact). Counts: tokc =
nl+1; litc = nl+R; lenC = live extras + (R>=3); distc 0; bo==fo.
mc0->ml2 legal (Q16). Gates: kk>=2; nl>=1 all-long live; R in
[1,9] (R==0 sibling-owned; R>=10 fail-safe RAW via HUF veto);
last live take rem>=9; L1/5/9. j==0 + R>=10 need NO shape
(TIER/HUF veto = correct RAW). (GAPLOG-u29 L66-106.)
Labels CLOSED: U29-R1ABS (R==1 separate 0x40 vs live-absorb) +
U29-CLASS (S5.3.a formula-wins over "lit+40" class wording) both
merge-ACCEPTED as oracle-identical (M32 T5). R==2 was safest new
token (formula+class AGREE); R==1 was double-labeled, decided by
oracle legs.
Merge proof (M32 T5, DECISIONS L1137-1147, DUT=M32 tree): 7/7
goldens x e01/e05/e09 lane-EXACT sizes (T1 n31 25B R1 / T2 n42
28B R2 / T3 n33 28B R3 / T4 n41 27B R1 / T5 n301 29B 5B-len-esc /
T0 n28 28B lenC0 / T9 n39 34B R9, tag 01) + SELF 21/21 +
oracle-dec-port 21/21 + oracle-enc byte-IDENT 21/21 +
port-dec-oracle 21/21 + e00 RAW x7 + V-TIER1 veto + freeze spots.
202/202 ALL-PASS (transient probe, rm after). T4 888/0, smoke PASS.
Lane proof (GAPLOG-u29 Tasks 3-4 L142-195): 7/7 golden pins
(full-golden memcmp x3) + 219/219 sweep flips (408 cells: 219
flip / 51 TIER-veto / 138 shape-veto) lane-decoded exact
black-box; 5439/0 checks; priors frozen (u19/u21/u23/u27/u28/
run22/periodic/o53/o79/sliver/enc0/enc1/bare); u29==0 every prior
cell; disjointness structural both directions. (Lane VERDICT:
UPHELD as lane-final per audit-R15 Task 2; oracle half was
deferred — since CLOSED by M32-T5 + R17.)
Compverify proof (R17 §3, COMPVERIFY-R17 L42-60, DUT=M32 frozen):
discovery 288 (u29 fires ONLY R in {1,2} gapless all-long, 24/24;
gap/lead/xyz silent); proof 172: LIVE 126 -> 96 flips RAW->COMP
96/96 oracle-identical, fliplegs 96/96, alllegs 126/126, REFUTES
0; NONFLIP 30 oracle-agrees-RAW 30/30 (size gate); FREEZE 6/6;
BOUND R3 6/6 (u28 pre-COMP land); VETO short-prefix 18/18
oracle-agrees-RAW; SPOT gap/lead+R1/R2 12 fail-safe (port RAW vs
oracle COMP, legs exact, lane follow-up); E00 4/4 RAW (L0 out
holds). Ledger: 514 POST-COMP cells ALL dual-decode byte-exact, 0
failures. First grid 192: 42 FAILSAFE (B35+R1..9 wide-prefix =
wider R3-R9 trail gap on wide prefixes, gap record not proof).

## H6. R12CD statement (PROVEN + HOLDS)

Shape SHAPE-R12CD (u27): k-run rep-chain, last long, >=1 wide gap
(U23-R12C interior G>=3 + U23-R12D lead L>=3, one mechanism: lit
esc3 + 255-chain rest), exact end (trailing short -> 0), levels
1/5/9, L0 out. (GAPLOG-u27 Tasks 1-2c L12-119, FIRST-HAND; Tasks
3-5 + VERDICT beyond L120 SECOND-HAND via M30 T1/T5 + REFRESH14
L116-118: 7946/0 lane checks, 5/5 goldens + 185/185 sweep
black-box.) U27-REM9 rlast>=10 native (last-only exact, inside
u27_layout). After u27 the exact-end rep-chain is closed except
trailing-shorts (u29, now PROVEN per H5) + k>10/lit-HUF + e00-E1
+ seq/text.
Merge proof (M30 T5, DECISIONS L1027-1041, DUT=M30 tree): 6 flip
cells pre-RAW n+6 -> post COMP lane-EXACT (A1 n33 27B / B n35 30B
/ C n36 31B / LR n33 30B / E n315 34B / VETO n31 30B, tag 01, x3
sels); SELF 18/18 + oracle-dec-port 18/18 + port-dec-oracle 18/18
+ byte-ident 18/18 (incl veto cell); e00 RAW; freeze + determinism.
163/163 ALL-PASS (transient probe, rm after).
Compverify proof (R14 §2, COMP-VERIFY-R14 L48-88, DUT=M30 frozen):
PINS 15 (5 goldens x3): flips 15/15, pinok/frameok/legs/ident
15/15, PHEX full-hex, PINSEL 5/5 selector-independent (modes A1
0x08 tok-REPEAT-incl-tc1 / B 0x00 / LR 0x40 len-REPEAT as
claimed). VETOES 18: flips 0, RAW+legs 18/18; oracle agrees RAW
12/18 (TIER/REM9a/REM9b/TRAIL1 incl 9/10 knife-edge: RAW at 8/9,
COMP at 10) + oracle COMP on LITHUF/TRAIL2 x3 each (legs exact,
fail-safe). E00 5/5 RAW+legs (E-e00 oracle COMP87 Huffman gap,
legs exact). SWEEP e05 1172: flips EXACTLY 185 (claimed-count
match), ALL RAW->COMP, wide&&rlast>=10 185/185, BADFLIP 0, legs
185/185 (oracle-accepts 100%), ident 129/185 (56 both-valid style
deltas legs-exact: 19 port-tighter oracle-RAW + 37 split COMP
11/6/20); NONFLIP 987 PREBYTES 987/987 byte-frozen; FAILSAFE
48/987 legs-exact (known-gate vetoes). Full corpus 29/29
row-identical, 0 drift, 0 crash/nondet. (R14 L90-119.)
Durability re-proof (R17 §2, COMPVERIFY-R17 L32-40, DUT=M32
frozen): 1210 rows 0 flips M30->M32 (pins 15/15 ident +
bytes-equal-R14-PHEX; vetoes 18/18 incl TRAIL1/TRAIL2 still
port-RAW; e00 5/5; sweep taglen frozen 1172/1172, ident 995/1172
= R14 count). R12CD: NOT REFUTED, byte-frozen. (Audit-R15 Task 4
PROVEN->ARGUMENT caveat: CLOSED by M32-T4 888/0 + this re-census
— re-grade PROVEN-HOLDS. SECOND-HAND note via MAILBOX#16 L536,
FIRST-HAND independently from R17 §2 + M32 T4.)

## H7. E2b/E2c closed-set statement (PROVEN-holds)

Closed set (SECOND-HAND counts via audit-R15 Task 1 L12-19 +
MAILBOX#15 L486; DIVERGENCE-R5 unopened, outside wall): R5 ground
(M22 DUT, 18768 = 18189+0+459+120, decode-0): E2b (459) ENC_DIFF
both-COMP packing delta (port tighter headers, take-point delta,
firstdiff@5 bo; both sides decode exact); E2c (120) ENC_DIFF
port-COMP-where-Apple-RAW (superset below TIER gates,
firstdiff@0; both sides decode exact). E2b RESOLVED via u28 (M29
145/145 + R13 3-leg + R14 row-ident hold); E2c veto live +
veto-removal flips ident (R14 E2C: 173/173 flip-ident, VETOEXACT
173/173, keptident 143/143).
u29-disjointness (UPHELD, audit-R15 Task 1 L21-33, FIRST-HAND):
E2b cells already port-COMP via prior SHAPE-R arms; u29 want-arm
is LAST (u12..u27->u29) + seam else-route — only all-prior-0
inputs reach u29_emit, E2b cells unreachable by construction.
Terminator region (u25/u28 SHAPE-R-TERM) untouched, zero edits;
u29 disjointness probed both directions (priors==0 all 408 sweep
cells; u29_want==0 EVERY prior golden incl u28n39/u27A1/B).
E2c: prior arms fire first (unreachable); u29 enforces comp_keep
TIER-1+2+Q18 + trivial HUF->0, cannot mint new below-gate COMP.
Residual: E1->new-E2c reclassification IF comp_keep mismatches
Apple gates on trailing-short shapes — shared u19-call-shape
gate, already trusted elsewhere; measurable at R6 (owed, not a
hole in the claim).
R14 hold (FIRST-HAND, COMP-VERIFY-R14 L98-107): E2c witnesses +
sweep ROW-IDENTICAL (F5-e2bmove COMP32 pins hold, sweep 2132
untouched VETOEXACT 173/173); bandext 116 ROW-IDENTICAL (flips
42, kept ident 64/64); keptlegs 64/64. E2b-R13 36 rerun
ROW-IDENTICAL — E2b-TERM stays CLOSED on M30 (u27 disjoint from
term shapes: trailing shorts -> u27 feat 0).
R17 carry (FIRST-HAND, COMPVERIFY-R17 L57-60 + MAILBOX#16 L534):
514 POST-COMP ledger 0 failures; R14 veto shapes hold port-RAW
(no new accept-path anomalies in view).

## H8. Open-question register

- O-H1 N-rule edge (OPEN): full L0-key function (4D+, L0[8]+
  L0[4,5,6] joint, no clean factorization); p100 N=7 regime (01-led,
  L0[4] EXACT 00) vs 09-led family mechanism split; p12 STRUCTURED
  non-count rule (L1-4 pin-10; L5-7 {01,10}+joints; no linear count
  fits); abc/mix bit1-pin positional-vs-deeper basis; 59B/75B
  multi-context (single-context caveat); non-51B multi-context.
  (Q3 L47-48; P1 L106-119. ORACLE-GRADE table, OPEN key.)
- O-H2 skip-iff-UNTESTED (OPEN, capped, LOW-VALUE): narrow
  skip-iff-(dist==0 AND no-Huffman) — R8R1 m1 2->0 forge refused;
  no natural shape (P1 18x4 scan) + forge dead. Closed as
  untestable-in-budget, not answered. (Q3 QB L50-52; P1 L179-184.)
- O-H3 U10-CNT (OPEN): n>65535 RAW frozen (2 E2a cells, R14
  L111-116); n<=65535 pin (SECOND-HAND via M11/R14); #39
  CONTRA[open] (SECOND-HAND via audit-R15 gaps L262-268 +
  MAILBOX#16 L529). E2a otherwise CLOSED (o53/o79/sliver frozen
  R11-R14, R17 holds).
- O-H4 Huffman frontier (OPEN, fail-safe direction): U25-HUF
  litc>10 terms (LITHUF veto x3 + RSWEEP-R9 + bandext ODDFLIP x3,
  all fail-safe RAW legs-exact, R14 L62-67/L121-140); E-e00 oracle
  COMP87 gap (R14 L69-70); k>10 + e00-E1 bit packer; seq/text
  general COMP (scheduler + Huffman lane/bit packer + R-100 +
  R-002); U18-PMAX p33+; p31/e01 L1 take-point; U15-G4LONG 1B.
  (R14 §5 L121-140; R17 §5 L72-78.)
- O-H5 u32-gate outpos-shift (OPEN followup): s313 knife-edge
  proven at outpos=1 (H4); other outpos values unprobed. M23 must
  implement u32 > 0xFFFFFFF6 refuse (this shape); port-side CLOSE
  owed to battery R6. (Q3 QD L63-67.)
- O-H6 Q1 family-gating aftermath (OPEN impl work): Q1 gate (A1 +
  tag-11 + A2-A6) NEVER EXECUTED on binary (M31 T6; u6v 0 bytes in
  tree per R9 L149-153); Q3 refutation forces s01-exact gating or
  equivalent before any merge (u6w keeps-Q1-as-is carries the
  challenge forward per audit-R15 Task 3 L117-136). Q1 binary run
  + tag-11 aftermath owed post-M33. (Audit-R15 Task 3 L117-146;
  R9 L115-126.)
- O-H7 B1 accept leg (OPEN oracle-GAP): in-range overshoot replay
  widen/clamp (R8R2 L=30 still refused; V4-analog) needs oracle;
  multi-block-first-block B1 coverage unprobed. (GAPLOG-u6w FLUSH4
  L89-93; GAPLOG-u6v FLUSH4 L31.)
- O-H8 primes BLOCKED (no definitions in wall): r0l/r3c/x8vo +
  "R12EF + R13 legs per c19" zero hits in READ-ALLOW (R17 §4
  L62-70); proxy clean (0 oracle-refused POST-COMP, 0
  port-undecodable oracle-COMP, 0 crash/nondet, vetoes hold).
  Coordinator must supply shape definitions/claim sets.
- O-H9 #53/#58 row-level tension STANDS (recorded, not resolved):
  no compverify wrap-probe rerun through R17 (R17 SCOPE NOTE L18-22
  + MAILBOX#16 L542 SECOND-HAND confirm); credit ONLY M23 T6 7/7
  merge-proof (FIRST-HAND DECISIONS L602-610). Oracle cross-legs +
  79B-offset rerun still owed. C-NEW1 docket (SPEC C-NEW1 wrap
  carve-out; SECOND-HAND via AMENDLOG EDGE L326-331) + D-G1..D-G4
  coordinator application still owed.
- O-H10 c19 B2-accept leg (OPEN, non-final): exhaustive dec.c audit
  claim (EXACTLY ONE data-value refusal = u6q 5B over-long) + 2-hunk
  accept-only predicate; Task-3 + VERDICT owed; excluded M33.
  (SECOND-HAND via MAILBOX#16 L527; GAPLOG-c19b outside wall.)
- O-H11 u30 SHAPE-R-TC1 (LANE-FINAL, merge-pending): short-bearing
  live + trailing-R combos; 4025/0 lane checks per VERDICT.
  (SECOND-HAND: GAPLOG-u30 tail beyond L60 unopened; via MAILBOX#16
  L525. Expects R>=3 ident / R1/R2 inherit at merge compverify.)

## H9. Consistency ledger (claim -> proof artifact + line + hand)

FIRST-HAND (read this session, lines verified):
- H1 A1-A6 + 8/8 rows + closes-count: P1-ANSWERS L35-122.
- H1 P1-UNSAFE (i)/(ii) refutations + s01-only + 8B-idx: Q3 L38-45.
- H2 regime table + key bytes + OPEN list: Q3 L13-48; N-gating P1 L106-119.
- H3 B1: P1 L133-148. B2: P1 L150-166. B3: P1 L168-184.
- H3 B1-refutation + o79-guard + 869/0: DECISIONS M31 L1051-1096; R9 L91-104.
- H3 u6w mechanism + 2-hunk + 8/8 + 12/12 + V1-only + gaps: GAPLOG-u6w L8-95.
- H4 s313 + u6p/M23: Q3 L53-67. H4 modes 0x40/0x80: Q3 L69-78.
- H5 design + identities + gates + labels: GAPLOG-u29 L12-133.
- H5 merge proof 202/202 + R1/R2 accepted: DECISIONS M32 L1108-1166.
- H5 lane proof 7/7 + 219/219 + 5439/0 + freeze: GAPLOG-u29 L142-195.
- H5 compverify 96/96 + ledger + failsafe: COMPVERIFY-R17 L42-60.
- H6 design + gates: GAPLOG-u27 L12-119.
- H6 merge 163/163: DECISIONS M30 L999-1050.
- H6 R14 PROVEN: COMP-VERIFY-R14 L48-119. H6 R17 HOLDS: COMPVERIFY-R17 L32-40.
- H7 disjointness + residual: audit-R15 L21-33. H7 R14 hold: R14 L98-107.
- H7 R17 carry: R17 L57-60.
- H8 O-H1..O-H9: Q3 L47-52; R14 L62-70/L111-140; R17 L62-78; audit-R15 L117-146/L262-268; R9 L115-153; GAPLOG-u6w L89-93; DECISIONS M23 L602-610.
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.4/S2.6/S3.3/S3.9/S3.10/S4.x/S5.x) + Q-numbers:
  via AMENDLOG + GAPLOG citations (SPECFINAL-v2.md body unopened).
- APPENDIX-E/F/G content: via AMENDLOG L211-388 (appendices unopened).
- R5 closed-set counts (18768=18189+0+459+120, M22 DUT): via audit-R15
  L12-19 + MAILBOX#15 L486 (DIVERGENCE-R5 outside wall).
- GAPLOG-u27 Tasks 3-5 + VERDICT (7946/0): via M30 T1/T5 + REFRESH14 L116-118.
- GAPLOG-u29 VERDICT tail (beyond L199): via M32 T1 L1113-1116.
- GAPLOG-u30 tail (beyond L60; 4025/0 VERDICT): via MAILBOX#16 L525.
- probe_za_sets.py recipe + res_qe.txt full hex: probe/res files unopened.
- M33 T1-T2 in-flight note: DECISIONS M33 L1167-1200 read but out of docket.
- O-H3 #39: via audit-R15 L262-268 + MAILBOX#16 L529. O-H9 C-NEW1/D-G1..D-G4
  + R17-no-wrap-rerun confirm: via AMENDLOG L326-331/L347-388 + MAILBOX#16 L542.
- O-H10 c19: via MAILBOX#16 L527 (GAPLOG-c19b outside wall).
- OPEN-FIXES beyond refresh14 (L1-158): unread lines uncited.
Wall: SPECAPPEND-R5 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R6 — proof-record addendum (M33/M34 + Q4 + R10 + R16 + census + R6 + iOS-R2 + refresh16)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only).

## H10. Q4a minimal-HUF table + single-symbol-never + k=11-refuted (ORACLE-GRADE)

e00 L0 (litc==n), uniform-cycle texture (tex1 spot-identical class).
RAW->HUF onset SHARP 1-step per u; R-081 lit edge BISECTED
(Q4-ANSWERS L15-41; 235/235 ACCEPT+RT-OK, 0 crash/nondet).

| u | last RAW n | first HUF n | first-HUF bytes (bo/fo/len) |
|---|---|---|---|
| 1 | 21 (27B) | 22 REPEAT (23B fixed, m1=1) | 12/12/23 |
| 2 | 41 (47B) | 42 (m1=2, litc=42) | 11/32/43 MINIMAL HUF |
| 3 | 49 | 50 | 11/40/51 |
| 4 | 49 | 50 | 11/40/51 |
| 5 | 57 | 58 | 11/48/59 |
| 6 | 57 | 58 | 11/48/59 |
| 7 | 58 | 59 | 11/49/60 |
| 8 | 65 | 66 | 11/56/67 |
| 10 | 72 | 73 | 11/63/74 |
| 11 | 73 | 74 | 11/64/75 |
| 14 | 81 | 82 | 11/72/83 |
| 26 | 106 | 107 | 11/97/108 |

- Single-symbol-never (emission side): all-eq NEVER HUF (n=8..51:
  RAW<=21, REPEAT>=22). u31 Cand-A confirmed dead BY MEASUREMENT
  (was spec-illegal only). Decode side: S3.8 degenerate rule is
  spec-PROVEN, no probe owed.
- k=11-refuted: NO lit-HUF at k~11 small-n anywhere; smallest
  winning lit-HUF is u=2/litc=42 (43B). u31 Cand-B k=11 REFUTED as
  minimal; true minima are (u=2,n=42) e00 / (litc=14) e05 (D2, H11).
- Still OPEN: higher-u onset formula (u>26); C2-vs-C4 HUF texture
  mechanism (S5.5 bits>=8n per-substream accounting).

## H11. Q4b veto boundary + Q4c/d/e (ORACLE-GRADE)

- Q4b e05 core29(k distinct)+trail-R: oracle RAW->COMP(non-HUF)
  flips SHARP at R=k+1 (n=30+k): k11 R11->R12 (40B RAW/42B COMP
  litc=12 m=0001 bo=26 fo=31); k12 R12->R13 (litc=13); k13 R13->R14
  (litc=14); k14 R14->R15 (litc=15). C1-k11-R0 n=29 -> RAW35:
  oracle AGREES RAW in the u28-veto neighborhood. k=3 core29: ALL
  COMP non-HUF (litc<=10). Small-core B1 (n<=26, k=3/11..14):
  65/65 RAW — veto-consistent.
- Q4b D2 (u8 n60 + trail R): R5/litc13 m1=0 (bo==fo) -> R6/litc14
  m1=2 HUF (bo=15 fo=36, 47B) SHARP. Lit-HUF onset at litc=14 in
  this family (mirrors S5.5 tok (13,14] numerically; litc-gating
  is texture-dependent: C4-lead reaches litc=18 with m1=0).
- Q4b C3 low-u periodic + trail (u2/u4, n60/100): ALL COMP NON-HUF
  (match parse eats; litc<=12). C4/D3 lead12+body30+R: COMP non-HUF;
  litc grows 12..18 (R3..9) then match-absorbs back to litc=10
  fixed-37B (R12..20); no HUF thru R20; k14-R20 flips len mode
  (m=0001->0011). B3 run22+R: R0 REPEAT-COMP (litc=1); R1..R9 ALL
  RAW (R17 both-RAW confirmed oracle-side). B4-gap+R1/R2: RAW.
  B2/B4-lead+R1/R2: oracle COMP m=0001 non-HUF (winning, never HUF).
- Q4c emission: trailing-R length drives lit-substream mode via
  litc (D2 R5->R6 flips m1 0->2; D3 long-R match-absorbs, litc
  falls). Decode maps: H1 minimal-HUF (litc=42, dc=0): payload
  [11,27) 16/16 REFUSE; index [27,31) 4 ACCEPT-DIFF + ib-byte
  ACCEPT-SAME (low3-ignored); footer [32,42) 11/11 REFUSE; litc
  sweep 14/14 REFUSE incl 41/43 (EXACT-gate, off-by-one refuses);
  tc 0/2 REFUSE. H2 HUF+match (litc=14, dc=1, R6-trailing): [15,35)
  20/20 REFUSE (ZERO tolerant bytes vs H1's 5); ib-byte ACCEPT-SAME;
  footer 10/10 REFUSE. Rule: HUF+trailing/match context (dc=1) is
  STRICTER than pure-HUF (index DIFF-window closes); HUF payload
  bit-strict in both. Confound noted: H1 dc=0 vs H2 dc=1 differ
  beyond trailing (split owed).
- Q4d N-rule edge p12 (17 decodes): minted Q3-p12 class (02-led,
  m1=2, dc=0, bo=11 fo=88; all 7 heads native low2=10). L1/L2/L3:
  pin-10 CONFIRMED (00/01/11 REFUSE). L4: 00 ref / 01 ACCEPT-DIFF /
  11 ref — Q3 "L1-4 pin-10" REFUTED for L4 (accepts {10,01}).
  L5: {01,10} CONFIRMED (00/11 ref). Still OPEN: full L0-key, p12
  L4-vs-context basis, abc-pin, 59B/75B multi-context, u32
  outpos-shift.
- Q4e seq/text: text240: e00 lit-HUF (m=2110, litc=240, 190B);
  e01 HUF lit+tok (m=2101, litc=86, 103B); e05/e09 IDENTICAL
  class+len (m=2000, litc=69, 112B; L5==L9). seq256 ascending:
  RAW all 4 levels (262B).

## H12. R10 P0 statement + over-fire attribution + u6x-remedy pointer (PROVEN-regression)

- P0 STATEMENT (FAIL-REGRESSION, FUZZDEC-R10, DUT = round10 frozen
  pair: port 6f40761e (M33 dec + M34 enc, dec-only campaign) /
  oracle 5bd4fef5 R2-R10-identical; 107,520 mutants + 2,240 valid =
  109,760 pairs, ~222k execs, 0 crash/nondet/DIFF): REV-8 8/8 ->
  both-refused CLOSED (Q1 exactly-N/L0 gate earns its FIRST binary
  proof) BUT 469 NEW divergence rows (422 MUT + 47 VALID, removed 0
  elsewhere); both-ok-equal 27,787->27,318 (-469); both-refused
  81,550->81,558 (+8 REV closes). 47 valid-row findings = FIRST in
  R2-R10 history (2,193/2,240 valid agree) = P0. The 0-new-rows
  gate FAILS. NOT safe to promote on the decoder-differential axis.
- OVER-FIRE ATTRIBUTION (shape-keyed): 26/26 e00 valids are
  51B(13)/59B(8)/75B(5) = EXACTLY the Q1 shape gate (u6v:
  Huffman + dc0 + 51/59/75) — Q1 refuses VALID Apple blobs outside
  s01 context (Q3 QA P1-UNSAFE realized behaviorally; runs100-class
  bit0/N=2 shapes match the gate but are valid). 21 e05/e09/e01
  valids are 26-55B non-Q1 shapes => B1 reject-leg over-fire (gate:
  bo==fo + noHuf + dc0 + tok pattern + out-of-range L; P1 B1
  evidence single-block-only; ds-vs-litc confound; field-offset
  coverage). 47/51 touched families include their valid base:
  family-header-driven, not mutant-corner-driven. Header-preserving
  ops (append/dup = 282/422) dominate MUT adds. R9R1 vector now
  o=ref/p=ref (CLOSED, good); R9R2 still o=ok/p=ref (carried ZA —
  accept leg unlanded, c19-lane). B1 reject leg can only ADD
  refuses; ZA accept leg (replay widen/clamp) stays unlanded.
- u6x-REMEDY POINTER (lane-owned P0 rework, non-normative):
  Q1-regime-narrow per Q3 QA (shape gate must key the regime table
  L0[8]+L0[4,5,6] joint context, not bare 51/59/75 lengths; tag-11
  refuse REFUTED as MUST) + B1 re-gate (re-derive L-field/ds
  coverage on the 21 valid + e05/e09 families; decode-verify with
  REAL decoders both sides); then re-fuzz exact sweep (same pools
  + decfuzz_r10.py, new HEAD frozen same way, oracle pinned;
  stable seeds => reproducible mutant bytes). Merge lane:
  refuse/revert-or-narrow decision (M17/M28/M31 precedent; unit
  933/0 BLIND to these shapes — fuzzdec is the gate that caught
  it). Rework must re-close REV-8 8/8 after narrowing (REV class
  EMPTY first time). (FUZZDEC-R10 L3-10, L66-132, L138-198.)

## H13. E2b style-delta statement (UPHELD, audit-R16 Task 1)

R6 459->640 (+181) = style-delta packing (S5.7/S5.8 arbitration,
e01-L1-row specific), NOT defect. Evidence (all three probes
confirm packing/take-point, zero replay impact): firstdiff loci
613/640 @5 (bo field — take-point delta, port bo/fo 15/15+16/16 =
543/640 vs oracle spread 17..27+) + 27/640 @14 with p==o (25B
both, same-size packing delta footer/modes — R5 had ZERO p==o
cells; pure packing proof); both-legs-decode ALL 640 exact both
sides (inside 744/744 p<=o legs proof); bidirectional 4 cells p>o
(port LONGER, e.g. n=257 e05 34B vs 37B — arbitration difference,
not systematic under-emit); composition e01 155->450 (+295),
e05/e09 152->95 each (-57/-57), sizes n=30..9504 -> n=26..257.
Suspect merges (R5-M22 -> R6-M28c window): PRIMARY u23/M26
(SHAPE-R12B zeros-COMP packing; e01 skew implicates S5.7c L1
rep/single-hash-probe row); SECONDARY u21/M25 (SHAPE-R12 lead-short
conversions); EXCLUDED u24 (TOKREPEAT shrinker), u26 (E2c veto
shrinker), u22 (e00-only), u6r/u6q (dec-side). Growth DESPITE two
shrinkers strengthens u23-as-source. Mechanism = COMP-expansion
exhaust (expected): E1 -1206 conversions land ~15% as E2b (+181)
when take-point/packing differs; net ENC -1037, COMP byte-match
38.7%->42.1%. Growth does NOT threaten byte-identity MUSTs beyond
the already-open gap (P-E3/P-E4 unmet + S5.2 byte-compare fails =
KNOWN open state, not regression; S5.9 permits non-identical
encoders; Class D zero + adv cleared = no decode/corruption
signal). Lane ticket owed (e01 take-point), not a defect.
(Audit-R16 Task 1 L14-49 + R6 E2b L76-101.)

## H14. Census 78.5/3658 split (footer-only, R6 disk cache)

E1-HUF 13325/16983 = 78.5% (e00 4389/4515 97.2%; e01 3074/4196
73.3%; e05 2925/4128 70.9%; e09 2937/4144 70.8%). Non-HUF
remainder 3658 (e00 126, e01 1122, e05 1203, e09 1207); oracle
modes there: 0x000 all-RAW 2200 blocks, 0x200 dist-REPEAT 601,
0x009 lit+tok REPEAT 542, 0x040 len-REPEAT 379, rest small.
Combos: lit-only 5177 / t+l+d 3165 / all-four 2916 (+10 minors:
lit+tok+dist 1065; tok+dist 193; len+tok 183; lit+tok 182;
tok-only 181; len-only 119; lit+len+tok 81; dist-only 31;
len+dist 25; lit+len 7). R-081 edge: lit-HUF wins at litc=12
(s01-n59-random-v1, s05-n56-random e05/e09); tok-HUF min tokc=11
(s74-n2047-random e01) TENSION vs S5.5 (13,14] = spec question,
not refutation. Top-3 shapes: lit-only 5177 (smallest n=43 e00,
attackable e01/e05/e09 406/181/201 n>=52); t+l+d 3165 (n>=1000
only); all-four 2916 (smallest text-511). Attack order:
u32-packer -> u33-lit-only n=52..64 (NOT e00-n43 lane-out) ->
u34-text511 -> big-n t+l+d. Veto cross-check: NO collisions
(shape-gate not count-gate; R14 LITHUF x3 pins meeting point as
fail-safe). Durability (audit-R16 Task 3): counts DURABLE as UPPER
BOUNDS — zero Huffman emissions merged thru M32 (u31 honest
negative), M29-M32 arms additive-last + routing-preserving
(DRAINS ONLY, no fill mechanism), M33 dec-only moves zero; HUF
share of remaining E1 RISES toward 100% as non-HUF drains first.
Exact HEAD membership needs R6 rerun post-M32 (owed, not a hole).
(CENSUS-R1 §1-5 + audit-R16 Task 3 L91-110.)

## H15. TC1 statement + M33/M34 close record (PROVEN-merge)

- SHAPE-R-TC1 (u30): u21-live (run0 short r in {1,2} + interior
  singletons r==1 non-adjacent, >=1 live short) + trailing short
  suffix R in [1,9] + u29-verbatim small-R terminator
  (R==1 tok 0x40 / R==2 tok 0x80 ZERO-len / R>=3 tok 0xC0 + ONE
  len R-3), L1/5/9, rem>=9 every live take, litc<=10 (TIER/HUF
  vetoes else 0). Identities: live lits + R = litc (C18); tokc =
  nLongLive+1; lenC = liveExtras + (R>=3); distc 0; bo==fo.
  Disjointness structural both directions (u21/u23/u27 trailing
  vetoes; u19/u28 mn>=3; u29 all-long live; want-order LAST + seam
  else-route). New labels: none (U29-R1ABS/U29-CLASS inherit).
  (GAPLOG-u30 Tasks 1-2c L11-94.)
- Lane proof (GAPLOG-u30 Tasks 3-4 L103-156): 4025/0 checks
  (round-1 9 fails = probe-side L0-level bug, zero code touched);
  6/6 golden pins full-memcmp x3 (C1 n32 26B R1 / C2 n43 29B R2 /
  C3 n35 30B R3 / C4 n42 28B R1 / C5 n302 30B 5B-len-esc / C6 n39
  34B R8-keep litc10, modes/tokc/litc EXACT) + 123/123 sweep
  flips (180 cells: 123 flip / 39 TIER-veto / 18 shape-veto
  litc11-HUF exact-count) + 8 veto pins; ALL 141 COMP lane-decoded
  exact black-box (sibling dec object, zero source reads); Freeze:
  u29/u27/u21/u23/u19/u28 goldens + run22/altAB/AABA/p9 +
  o53/o79/sliver e00 + enc0/enc1/bare+e02, u30_want==0 every
  prior cell. Byte-identity NOT claimed (S5.9.a). Audit-R16
  Task-2(8): UPHELD as lane-final (honestly bounded); transfer
  assumption FLAGGED — RESOLVED at M34 T5 (below).
- Merge proof (M34 T5, DECISIONS L1273-1283, DUT=M34 tree):
  279/279 ALL-PASS (transient probe, rm after): 6/6 goldens x3
  lane-EXACT + SELF 18/18 + oracle-dec-port 18/18 + oracle-enc
  IDENT 18/18 + port-dec-oracle 18/18 + e00 RAW x6 + determinism
  x6 + freeze (run22/u19n24/u28n39/o79+self) + vetoes (V-tier2 +
  V-R10 x3 + self). R1/R2 legs ALL byte-ident: U29-R1ABS +
  U29-CLASS inherit merge-ACCEPTED as oracle-identical (M32 legs
  hold for the combo) — RE-MEASURED on u30 shapes, not inherited
  by citation. T4 933/0 = M33 baseline EXACT (TC1 unit-blind);
  T6 smoke PASS 1232/0. c19 HELD-no-verdict (no ## VERDICT line;
  M31 merge-only-if-final precedent). U30-TC1 CLOSED-out.
- M33 close record (DECISIONS L1167-1236, DUT=M33 tree): dec-u6w
  B1-narrow DEC-ONLY, first dec merge in 7 rounds (M26-M33).
  T4 933/0 over 34 = EXACT pre-merge baseline; L0cap PASS
  (M31-refutation shape FIXED). T5 20/20 o79-ident (port==oracle
  79B BYTE-IDENT; leg1 ACCEPTS 62880B exact was rc10; ZA-B1
  single-L0 base-accept + lo-1/hi+1 both-refuse both sides; Q1
  s01-context forges both-refuse). T6 smoke PASS. c19-racer +16
  swept + surgically reverted (1767->1751, 0 c19 refs). T5 did
  NOT Q1-family-gate (diff = u6v-6 + u6w-2 only) — QA verdict-rule
  FIRES post-merge (Q1-gating stays TOP; audit-R16 Q1-misfire
  experiment decides cheapest). Audit-R16 Task-2(7) SPLIT:
  B1-narrow UPHELD (M33-measured); Q1-carry DOWNGRADED UNPROVEN
  (T5 s01-only; tag-11-accept-shape legs never run port-side).
- R6 ground (DUT=M28c, PREDATES u27/u28/u29/u30/u6w — enc
  ceilings only, NEVER HEAD state): 17731 = 16983+0+640+108;
  E1 -1206 (u21/u23/u24; floors UNCHANGED s01-n43 e00 + s14-n24;
  zeros-43 now IDENT COMP 23B); E2a 0 HOLDS CLOSED; E2b/E2c per
  H13 + AMENDLOG-R6; decode ZERO holds R4->R5->R6 (DEC_A 59752
  agree); Adv 4->0 CLEARED (s313-maxlen port-refuses via M23 u6r
  arm — port-close PROVEN on battery, spot re-probe CANCELLED).
  Re-baseline owed R7 post-M34 (= Q1/B1 safety re-gate).
  (DIVERGENCE-R6 L1-192.)
- iOS-R2 (DUT=M34 close): 558/558 sim + 558/558 host ZERO drift;
  floors GO; imports set-identical, libSystem-only; +6 globals =
  u29/u30 sections, u6w adds zero (same harmless-in-a-`.a`
  class). Gaps: no physical-device run; u29/u30/u6w need absolute
  sim pins (no-drift only, M32/M34-class blind spot); M33 B1
  legs agree-cells only. (IOS-R2 §0-5.)

## H16. Open-register updates + consistency ledger (SPECAPPEND-R6)

- O-H12 Q1-over-fire (OPEN P0, R10-measured): Q1 shape-gate refuses
  26 valid e00 51/59/75B (P1-UNSAFE realized); narrow to L0-keyed
  s01-exact regime per Q3 QA or drop; tag-11 refuse REFUTED as
  MUST. Remedy lane u6x; re-close REV-8 8/8 after narrowing.
  (R10 L108-123/L140-143.)
- O-H13 B1-over-fire (OPEN P0, R10-measured): B1 reject leg refuses
  21 valid e05/e09/e01 (P1 single-block evidence; ds-vs-litc
  confound; field-offset coverage); re-gate L-field/ds on these
  families; re-fuzz same pools. u6w later-block SKIP holds o79
  class per M33 T5 (not in fuzzdec pools — unprobed here).
  (R10 L117-122/L144-150.)
- O-H14 Q1-misfire probe (OPEN, cheapest dec-risk close):
  audit-R16 experiment (<50 decodes, QA frozen tag-11 blobs
  runs100/p16/abc/mix + s01 control; ANY port-refuse =
  Q1-MISFIRE PROVEN -> family-gate-or-drop). Runs BEFORE Q1
  rework. (Audit-R16 Task 5 L132-152.)
- O-H15 u32-TC2 pending (IN-PROGRESS): TC1 + exactly-one
  interior-r2 + trailing R[1,9], Tasks 1/2a-c/5 flushed
  (compile green); Tasks 3/4 + VERDICT owed (MANDATORY
  real-decoder proof; re-measure term legs on u32 shapes per
  R16 flag); packer-core re-owed after. (SECOND-HAND via
  REFRESH16 L140-160 — GAPLOG-u32 unopened.)
- O-H16 S5.7c L1-ticket (OPEN lane ticket): e01 take-point
  arbitration (audit-R16 PRIMARY u23/M26); NOT a defect.
  (Audit-R16 Task 1 L44-49; REFRESH16 S5.7c row.)
- O-H17 Q4b+ followups (OPEN): higher-u onset formula (u>26) +
  C2-vs-C4 texture mechanism (S5.5 bits>=8n/substream) + L4
  context basis + H1/H2 confound split + carryovers (full
  L0-key, abc-pin, 59B/75B multi-context, u32 outpos-shift).
  (Q4 L102-104; REFRESH16 Q4b+ row.)
- O-H18 c19 VERDICT-pending (DONE-but-UNVERDICTED): B2-leg
  ALL-OK (white-box 6757/4461, 255x3 flips, black-box 4/4,
  no-new-refuse holds); VERDICT line owed -> M35 (o79-guard +
  tag-11 legs MANDATORY). (GAPLOG-c19b FLUSH4-5 L89-133.)
- O-H19 s313 CLOSED-on-battery: Adv-0 via M23 u6r arm (R6);
  spot re-probe CANCELLED; QC boundary + QD confirm stand
  oracle-side. ZERO action. (R6 L132-139; REFRESH16 s313 row.)
- O-H20 R6-rerun post-M34 (R7 OWED): E1 drop (u27+u29+u30) +
  E2b/E2c HEAD counts + TRAIL 96 + g2b + s313-hold + E2a hold;
  decode-0 MUST hold = Q1/B1 safety re-gate. (REFRESH16 rerun 1.)
- Status flips vs R5 register: O-H7 B1-accept leg still OPEN
  (R10: R9R2 carried ZA — accept leg unlanded); O-H6 Q1 aftermath
  ESCALATED to O-H12/O-H14 (merged + measured over-fire); O-H10
  c19 narrowed to O-H18 (B2-leg DONE, VERDICT only); O-H11 TC1
  CLOSED (H15); O-H3/O-H4/O-H5/O-H8/O-H9 unchanged (STANDS).
- QE wording fix APPLIED (audit-R16 Task 4): "emit-0x40-freely"
  ALWAYS carries ACCEPTED-not-byte qualifier (oracle emits
  modes-00; SAME-output, not byte-identical). (Audit-R16 L123-130;
  REFRESH16 counts.)

CONSISTENCY LEDGER R6 (claim -> proof artifact + line + hand):
FIRST-HAND (read this session, lines verified):
- M33 T1-T6 + o79/ZA/Q1 legs: DECISIONS M33 L1167-1236.
- M34 T1-T6 + TC1 279/279 + c19-HELD: DECISIONS M34 L1237-1299.
- u30 design + 4025/0 + VERDICT: GAPLOG-u30 L11-179.
- u31 clean-negative + sequence: GAPLOG-u31 L11-151.
- u6w narrow + 8/8 + 12/12 + gaps: GAPLOG-u6w L8-95.
- c19b audit + 2-hunk + Task-3/4/5: GAPLOG-c19b L9-133.
- Q4a table + single-symbol + k=11: Q4-ANSWERS L15-41.
- Q4b boundary + classes: Q4-ANSWERS L43-62.
- Q4c/d/e + verdict: Q4-ANSWERS L64-106.
- R10 P0 + delta + attribution + legs + repros: FUZZDEC-R10
  L3-10, L66-132, L138-198.
- audit-R16 Tasks 1-5 + verdict + gaps: CLAIMS-AUDIT-R16 L9-171.
- census counts + bands + R-081 + shapes + attack: HUF-CENSUS-R1
  L8-158.
- R6 campaign + E1/E2a/E2b/E2c/D/A + delta: DIVERGENCE-R6 L1-192.
- iOS-R2 DUT + build + smoke + floor + size: IOS-R2 L6-122.
- refresh16 deltas + counts + rank + reruns + traps:
  REFRESH16-NOTES L21-475.
- MAILBOX #16-#18 supersede chain: MAILBOX L520-649.
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via
  AMENDLOG + Q4/GAPLOG/audit citations (SPECFINAL-v2.md body
  unopened; APPENDIX-G-EDGE.md unopened, cited via AMENDLOG only).
- Q3 QA regime table + P1-UNSAFE + s313/QD/QE: via H1-H4 + audit
  Task 4 + REFRESH16 (Q3-ANSWERS.md unopened this round).
- P1 Q1/Q2 + B1/B2/B3: via H1-H3 (P1-ANSWERS.md unopened).
- R14/R17/R8/R9 + M23-M32: via H3/H5-H7 + AMENDLOG-R5
  (artifacts unopened this round).
- u32 TC2 Tasks 1/2a-c/5: via REFRESH16 L140-160 (GAPLOG-u32
  unopened).
- u6v Q1/B1 code + R9R1/R9R2 vectors: via R10 + GAPLOG-u6w/c19b
  cites (GAPLOG-u6v + vector files unopened).
- res_q4*/probe_q4*.py + added_r10.txt/log + repro .bins: probe
  and vector files unopened (counts/keys via report text).
- OPEN-FIXES beyond refresh16 + REFRESH14/15: unread lines uncited
  (cited only via refresh16/audit restatements).
Wall: SPECAPPEND-R6 read-allow only. No lane .c, no port src, no
evidence dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R7 — proof-record addendum (audit-R17/R18 + R18 + u32-TC2/c19-B2 Finals + perf-R4 + refresh17 + verdict-r15)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). REFRESH18-NOTES.md ABSENT
(ENOENT); refresh17 used per brief fallback.

## H17. P0 split-downgrade statement (audit-R17; CONFIRMED-totals)

- P0 CONFIRMED (CLAIMS-AUDIT-R17 Tasks 1-5): 47 oracle-accepted valids
  newly refused on M33 DUT = FIRST in R2-R10. Comparability strong
  (pools/seeds SAME, harness md5 628aef4e R2-R10, oracle 5bd4fef5
  bit-identical R2-R10, carried 415/415 byte-frozen moved 0, books
  27318+81558+884=109760 exact). Repros live o=ok/p=refused
  (R10R1/R10R2/R10R3). Leg-split uncertainty cannot move the total:
  both candidate gates are M33. REV-8 8/8 closure UPHELD (triple-agree:
  closure redrive + preview + campaign 0 REV; R9R1 o=ref/p=ref on wire;
  +8 both-refused book). 469-new / 422-mut counts CONFIRMED
  (e00 233/93/88/8 splits exact; ops append+dup 282/422 header-driven;
  e00 55.2% mut vs 55.3% valid cross-check = common header mechanism).
- SPLIT DOWNGRADE (the load-bearing correction): "26 Q1 / 21 B1" ->
  "<=26 Q1 / >=21 B1, shape-consistent, mechanism-unprobed". Grounds:
  (i) Q1-vs-B1 split is by SELECTOR, but neither gate keys on
  selector (Q1 = huf+dc0+len-shape; B1 = bo==fo+noHuf+dc0+tok+L-range,
  fires ANY selector incl e00) — no-Huffman e00 rows refused by B1
  and counted as Q1 are unexcluded, so "26 Q1" is an UPPER bound;
  (ii) no per-row arm evidence either side (no bo==fo/tok/L-parse
  confirmation) — B1-by-elimination only (only-two-deltas premise:
  Q1/B1 new refuse paths, B2/B3 comments-only), so "21 B1" is a
  LOWER bound. Q1-exclusion by length for the 21 is solid (none in
  {51,59,75}; Q1 shape-gate length-keyed) + e05/e09 same-stream
  pairing supports byte-keyed gate.
- Q3-MATCH DOWNGRADE: "26 e00 EXACTLY Q3-predicted-unsafe" ->
  LOOSE-but-compatible. Length-match EXACT (26/26 in 51/59/75);
  but Q3 measured 51B runs100/ab100 only + flagged 59/75 as
  open-caveat; R10's 26 span ~15 families Q3 never probed.
  Class-prediction (right direction), NOT instance-match.
- M33-T5 CONSISTENT but its B1-safety pin (ONE shape, zeros-100
  L0, lo-1/hi+1 both-refuse both sides) is FALSIFIED in
  generalization across 51 families (no contradiction: different
  shapes). R10 claims NO o79 coverage (UNPROBED, defers to T5).
- BAKE WARNING (normative-adjacent, lane-owned): baking Q1-as-is
  or B1-as-is bakes 47 valid-refusals. Rework must re-close REV-8
  AFTER narrowing (else 8/8 proof voids).
- Refutation experiment (weakest = selector-split): Pass0 parse-audit
  259 e00 rows no-build (Huffman? dc0? len? bo==fo? tok? L-range?
  — any B1-arm match refutes all-Q1) + Pass1 B1-SKIP-only redrive
  259+21 (any e00 flip-to-accept reassigns to B1). Cost 1 build +
  280x2 redrives.
- Blemishes carried (LOW, verdict-neutral): R10 enc-mtime 11:05:37
  predates u30 code (M34-claim inconsistent enc-side; dec-only
  campaign + R9 null-delta enc-immateriality); no R10 rebuild-repro
  statement; aggregate TypeError = pre-existing trailing-DIFF
  artifact (verdict sections print before, triple-corroborated);
  233-e00-mut shape-membership UNVERIFIED (added_r10.txt outside
  read-allow, NOT refuted).

## H18. TC1 port-side-label rule (audit-R18 T1/T4; R18 re-graded)

RULE: never cite R18 "TC1-CONFIRMED" unqualified. Mandatory label:
"TC1-PROVEN port-side (goldens oracle-recorded via M34-T5, sweep
oracle-owed)". "0 refutes" ALWAYS carries port-side-only qualifier.
R18 may NEVER be cited as S5.2 conformance.

- What R18 measured FIRST-HAND (DUT=M34 frozen, port_cli cee3bfa3,
  oracle-less): TC1 goldens C1-C6 x3 = 18/18 pins (sizes 26/29/30/
  28/30/34 EXACT, tag 01, ds==n, bo==fo, distc 0, modes EXACT
  C1/C2/C4 0x40 len-REPEAT / C3/C5/C6 0x00, tokc==nLong+1,
  litc==sum(pend+1)+R 3/5/6/4/3/10, term tok 0x40/0x80/0xC0 by R)
  + SELF-exact + envcap + determ 18/18 + PINSEL 6/6 + e00 6/6 RAW
  n+6 (L0 out holds); vetoes 8x3 24/24 legs clean; sweep 216 =
  132 flips / 84 RAW (42 HUF-veto litc>10 exact-boundary + 42
  TIER-veto LC4-R1..7, as predicted; EVERY flip framing + counts
  + SELF-exact; PINSEL 44/44 unanimous-COMP, zero mixed-tag).
  Harness off-by-one on LC2-family caught pre-verdict, fixed,
  rerun green (honest catch, no verdict impact).
- Why the CONFIRMED label fails: (a) M34-T5 oracle legs are
  SINGLE-SOURCE record-only (transient probe "rm after, zero
  files kept"; no bytes/script/hex to re-check; corroboration
  count = 1; R18 cannot re-verify, wall-blocked) — weaker than
  M32-T5 practice only in that R18 LEANS the label on it;
  (b) sweep 132 flips port-side ONLY (oracle-accepts/ident
  unmeasured, E1 re-baseline owed). Transfer chain for the 6
  golden shapes is INTACT (R18 re-measures every port-side pin
  first-hand, matches exactly, no drift; R1/R2-inherit stays
  CLEARED for goldens) — narrow label FLAG, NOT an
  audit-R15-class transfer-flag.
- TRAIL/R12CD on M34: TRAIL HOLDS 0-flip (T 7/7 x3 sizes EXACT +
  fire-matrix A30/B35RUN R1-9 COMP ladder 25..34 / R10-12 RAW /
  RUN22/N24 all-RAW TIER-gate, matches R17; PINSEL 18/18; every
  COMP framing-clean + SELF-exact). R12CD HOLDS-family ONLY
  (lane-exact BLOCKED: golden INPUT bytes out-of-wall, ~2500-enc
  solve stopped per budget, scripts kept as gap record; family
  proxy 6 recon + 51 wgrid + 6 lead + 6 REM9 all legs-clean;
  stability = u30-only additive-LAST reasoning from DECISIONS
  diffs, NOT byte-compare). "REPROVEN (port-side)" label honest
  as qualified; unqualified citation BANNED.
- S5.2 scoreboard on M34 DUT (per-cell byte-compare vs Apple):
  TC1 goldens 18/18 byte-compared RECORD-ONLY (holds unless
  refuted, not proven); TC1 sweep 0/132; TRAIL 0 cells
  re-compared (R17 514/514 was M32 DUT); R12CD lane-exact 0
  (75 family-proxy legs clean but proxy != lane cells).
  R18 legs (SELF/GOLDEN/FRAMING/DETERM/PINSEL/e00-RAW) satisfy
  STRUCTURAL clauses (S2 framing, S5.3 gates, S5.4-shape) —
  ZERO are Apple byte-compare. GAP CONFIRMED. Owed at wall-lift:
  full oracle cross-leg battery (T5-replay 18x4 ~72 execs +
  12-cell sweep sample + TRAIL/R12CD re-compare; E1 re-baseline
  132 new idents + R6 rerun). S5.2 generator-coupling warning
  respected (sizes as pins/INFO, no universal hardcode).
- L1-ticket DENIED for M34 (audit-R16 Task 1 folded): TC1
  PINSEL-uniform (44/44 + 6/6), grid 18/18, zero mixed-tag in
  700+ cells; e01-sensitive priors frozen (p31n100 e01 60B
  bo44/fo49 EXACT, g2b/u23/u21 pins, T-goldens e01, e01-freeze
  23/25/32). Port lanes emit selector-independent bytes; e01
  skew is oracle-side arbitration (needs Apple-parse cells).
  Ticket stays lane-owned; u30 (additive-last, short-live+trail
  only) cannot move it.
- Unit 933/0 per-binary identical (34 binaries EXACT M34
  baseline); no TC1 pin covers short-live+trail shapes (blind
  spot same class as M28-n39/M32; test-lane follow-up). Ledger:
  336 POST-COMP + 287 RAW/edge ALL SELF-exact, 0 failures, 0
  crash/nondet, every re-enc byte-identical. Port_cli contract
  re-probed black-box (enc 4 sels rc 0/10; dec selector-blind,
  cap via DECODE_SIZE else walk; run22 A22 e05 -> 23B).
- Refutation experiment (weakest = record-only M34-T5
  oracle-ident 18/18): T5-REPLAY at wall-lift (reconstruct 6
  golden inputs from GAPLOG-u30 run-structures; port-enc +
  oracle-enc + o-dec-p + p-dec-o; prediction 18/18 ident at
  pinned sizes/modes/counts; ANY nonident/refuse VOIDS
  TC1-CONFIRMED to port-side-only). Cost trivial. Extension:
  12-cell sweep-flip oracle-accepts sample.

## H19. SHAPE-R-TC2 statement (u32 VERDICT Final; LANE-FINAL)

Shape SHAPE-R-TC2 (u32): u30-TC1-live + EXACTLY ONE interior r==2
(u23-G2 esc3 lit pair: non-first lit3 + len extra 0x00 FIRST in its
token slot, S3.10/S4.3) + trailing R in [1,9] + u29-verbatim small-R
terminator, levels 1/5/9, rem>=9 every live take, litc<=10
(trivial-HUF vetoes). (GAPLOG-u32 Tasks 1-2c L11-125, FIRST-HAND.)

- Parse: maximal short-run tail (u30 scan) -> live runs[0..nl) +
  trailing R; live takes at long-run 2nd bytes (shorts = pending
  lits, no takes); NO takes in trailing suffix; terminator covers R.
- Live legality: run0 r in {1,2} (direct lit, u21 rule); interior
  r==1 (lit2, U21-LIT2); interior r==2 EXACTLY ONE (n2==1);
  adjacent shorts -> 0; n2==0 u30-owned -> 0; multi r2 -> 0.
- Len lane per-token [lit-extra?]+[len-extra?] (S4.3, u23 esc3 0x00
  precedes that token's mc extras); term [R-3] iff R>=3 last (u28
  pin). Term class by R: 0x40 / 0x80 ZERO-len / 0xC0 + ONE R-3.
- Identities: live lits = sum long runs (pend+1, pend==2 -> 3 on
  esc3 token); term lits = R; consumed = litc (C18); tokc =
  nLongLive+1; lenC = liveExtras + esc3 + (R>=3); distc 0; bo==fo.
- Gates: kk>=2; nl>=1 with >=1 LONG live run + n2==1; R in [1,9];
  last live take rem>=9 (takes monotonic, single check); L1/5/9;
  rep floor on shortest LONG live take (u21 rule).
- Disjointness structural both directions: u30 V-interior2 veto
  (<-> n2!=1); u23/u21/u27 trailing vetoes (<-> needs trailing R);
  u19/u28 mn>=3 (<-> mn<3); u29 all-long-live (<-> live has
  shorts); want-order LAST + seam else-route. New labels: none
  (U29-R1ABS/U29-CLASS inherit for R1/R2 — but RE-MEASURED on u32
  shapes at probe per R16 FLAG, not inherited by citation).
- Hunks: fwd decls + want_comp !is_run arm (... -> u29 -> u30 ->
  u32) + encode seam (u29 ? u29_emit : u30 ? u30_emit : u32_emit)
  + appended ~440-line u32 section (tc2_layout + want + emit;
  term region untouched, E2b CLOSED). Reuse: u3 floors, u4
  modes/gates/pack/footer, u7 token_rep/escape_write/keep/header,
  u19_runs/RMIN. C11 -Wall -Wextra clean.
- Lane proof (Task 3, throwaway probe tmp/u32probe/ DELETED after;
  enc lane + sibling dec-lane object BLACK-BOX, compile-only
  contact, ZERO source reads; 1721 checks 0 fails round-2; round-1
  6 fails = probe-side golden bug len esc r30 0x17->0x14, zero
  code touched): 5/5 flip pins full-golden memcmp x e01/e05/e09
  (D1 [A30,X2,B12,Y1] n45 31B R1 modes 0x00 / D2 n46 32B R2 /
  D3 n47 36B R5 / D4 n68 37B R5 litc10-boundary run0-r1 / D5
  n65 33B R1 run0-r2 direct 0x87): layout EXACT, want==1, emit==
  golden, seam==emit, tag01 + END, framing/ds/bo==fo/footer/walk
  pins, lane-decode exact, determinism, cap(need-1)->0 +
  cap(need)->need; e00 RAW n+6 + want==0; NULL==explicit;
  bare5/e02 reject 0. Term legs RE-MEASURED (R1 D1/D5 0x40, R2
  D2 0x80, R3+ D3/D4 R5 0xC0+[R-3], sweep R3-R6 — every leg
  lane-decoded exact). Veto pins 8 (V-multi n2=2 / V-adj /
  V-R10 / V-blocked rem<9 -> seam RAW n+6 + round-trip;
  V-exact u23-owned -> seam COMP tag01; V-tier2 TIER relation
  pin; V-u30zero n2=0 -> layout 0). Sweep 216 (4 live x R1..9
  x 2 patterns x 3 levels): 126 flips / 90 vetoes EXACT-count
  (flip iff R<=6/5/4/6, litc<=10); EVERY flip TIER-keep +
  tag01 + seam==emit + walk==n + lane-decode exact + determ;
  every veto want==TIER(layout) relation + seam RAW n+6 +
  round-trip. Oracle-accepts DERIVED (canonical COMP + S1.4
  shared decoder + Class D zero); merge battery decides ident.
- Freeze (Task 4, same 1721/0 run): u30 C1-C6 + u29 T0-T9 sizes
  EXACT x3 + legs; u19n24/u21-class/u23-g2b/u27A1+B/u28n39/
  run22/altAB/AABA/p9/o53/o79/sliver-e00/enc0/enc1/bare+e02;
  u32_want==0 EVERY prior cell. Only u32 decls + want arm +
  seam route + 2 doc re-pins + appended section touched
  (additive + routing-last); u9-u31 funcs verbatim.
- Gaps (lane-owned): multi-r2/adjacent-live + term combos;
  blocked-live (rem<9) + trailing; R>=10/HUF trailing + k>10/
  lit-HUF + e00-E1 (Huffman lane, Q4a minima respected);
  seq/text general (scheduler + HUF); U23-TOKREPEAT + rem<9
  analogs (sibling-owned); U19-REP1/U19-L9S/U12-L1VIS/R-002
  inherited; p33+ (U18-PMAX). Byte-identity NOT claimed (S5.9.a).
  Expects M36 merge compverify: R>=3 byte-ident (proven term)
  or ident/style-delta (R1/R2 legs).

## H20. B2-accept-leg statement (c19b VERDICT Final; LANE-FINAL)

- Claim (B2-accept leg, Q2 rep-pre/payload ranges): the lane dec.c
  (1751 lines, exhaustive audit) contains EXACTLY ONE data-value
  refusal: u6q 5B over-long `u<=254 -> FAIL` in lz_u3_decode_len
  (fetch RAW/REPEAT/slack/lanes_parse/Huffman + replay D-B5/token/
  C16/C14/C13/C18/match_take/C17-C21 all structural tags/counts/
  sums; Q1/B1 value gates u6v/u6w-frozen, not c19). Spec
  arbitration (SPECFINAL-v2 S3.10): rule is decode-through
  ("extra==255 -> u32le, return escape+extra"), NO over-long
  refusal clause; S3.9/Q17 precedent flips fail-closed gates to
  MUST-accept on grammar-legal forms (5B small-u IS grammar-legal
  -> MUST accept). P1 B2 grounding: DROP data-value exactness,
  keep STRUCTURAL checks (len extra/u32 bytes are payload DATA;
  after the leg full u32 range decodes through escape+u).
- Edit (2 hunks, c19-marked, accept-only by construction):
  (1) NEW c19 region before lz_u3_decode_len
  (lz_c19_len_overlong_accept fail-open predicate + rationale);
  (2) ONE-line wire guarding the u6q check (`&& accept==0`, u6q
  lines lexically intact). FAIL->OK exactly on over-long-5B
  shapes. u6v Q1 @495-641 + call @1132, B1 @654-710 + call @1562,
  B2/B3 pins @1110/@477 all INTACT (c19 AFTER fetch, zero bytes
  touched, line numbers unshifted). Merger may collapse guard to
  deletion (identical behavior).
- Proof FLUSH4 (REAL lane-decoder, harness tmp/c19b-verify/c19_t.c
  #include dec_under_test.c + minimal lzmesh.h from lane
  signatures only; vectors hand-forged from SPEC-v2 S2.3/S2.5/
  S3.1/S3.10/D-B5; PRE = scripted exact reverse 1/1/1, 0 lz_c19
  refs, 1751 lines; scratch rm after): white-box POST 6757
  checks 0 fails / PRE 4461 0 fails (per escape {3,7,31} u=0..254
  FAIL->OK 255 flips x3 out=escape+u exact; u>=255 + edges + 1B
  sweep IDENTICAL both halves — accept-only direction PROVEN);
  black-box V-c19 over-long-5B (B1-in-range L=27) PRE rc=0 ->
  POST rc=30 byte-exact; V-normal 30 exact BOTH; V-o79 2-block
  rc=50 byte-exact BOTH (later-block decodes through); V-zaout
  B1-out rc=0 BOTH (reject leg intact). No-new-refuse gate:
  every non-over-long vector byte-identical PRE/POST (no
  M31-class defect in-wall).
- Re-proof FLUSH6 (u32-driver secondary, black-box, current lane
  dec object, compile-only contact, ZERO source reads): G_OVL
  overlong vector (S3.10 decode-through: D1-shape n45 len
  [14 00 02] -> [FF 14 00 00 00 00 02], lenC 3->7, bo/fo 20->24,
  35B; escape+U = 7+20 = 27 = mc) walk==45 + decode 45B
  memcmp-EXACT (B2 flip leg LIVE; under u6q u=20<=254 refuses);
  D1-normal control exact; no-regress corpus = full u32 1721/0
  probe run through same dec object (141 COMP + all-prior freeze
  incl o79 zeros-62880 exact + o53 + sliver + vetoes, 0 fails).
  NOT re-run (wall): white-box PRE-vs-POST sweep (needs dec.c
  #include, forbidden to this driver) + V-zaout B1-out pin
  (u6w-owned) — carried from FLUSH4. No dec code edits
  (append-only). Gaps carried: (floor,cap) sweeps oracle-followup;
  ZA-415 remainder oracle-GAP; true-o79-bytes never run (o79 here
  = lane-shape zeros-62880, not oracle bytes).
- Merge status: HELD at M34 (no ## VERDICT line, M31 precedent);
  VERDICT B2-LEG LIVE now present -> folds into M35 (T1 read,
  T2 checkpoint DONE per DECISIONS L1300-1326 SECOND-HAND-free:
  read this session). Merge T5 must still run o79-guard +
  tag-11 legs (OPEN-FIXES r16) + PRE-side is FLUSH4-carried, not
  re-measured here.

## H21. PERFMUST-R4 verdicts (DUT=M33; u30-owed)

- MUST table (App B PM-D1..PM-D13 + ENCPERF2/DECPERF; AMENDLOG
  carries no PERF section, requirements from App B + R3 MUST
  table): determinism PASS (96/96 enc-twice identical, 0 bad);
  self-roundtrip port PASS (96/96 + 288 dec rows rc=0 + forges);
  (a) port-enc==apple-enc UNVERIFIED (wall, no oracle contact;
  ctx R6 E1 16983); (b) port-dec(apple)==apple-dec UNVERIFIED
  (wall; ctx R6 zero DEC rows M28 build); A1-ENC-NOINV
  (MUST-NOT) PASS (40-cell census, E09>E05 0/40 — port emits
  level-identical bytes on all 40, uniform SHAPE handling, no
  level-specific packing yet); A2-DEC-LEVELBLIND PASS (skew
  1.16-1.32, 3 blob sets, noise-banded); enc-2x may-grow PASS
  (worst systematic 1.65x; zeros flat); dec-no-growth PASS
  (0.85-1.17 pooled); ceiling-no-cliff PASS (T62913 fast-refuse;
  4000blk flat); Huffman-bearing dec rate GAP (unmeasured, no
  emitter pre-E-B2); A5-RATIO WARN carried INFO (vacuous
  pre-parity, not re-gated).
- Enc growth r9->r4 (per-pair ratio r4/r9, seed-pooled median,
  184 rows, outputs byte-identical 184/184 FNV — pure time):
  e00 FLAT everywhere (L0 path untouched); zeros e01+ FLAT at
  1M/4M/16M (R3 zeros-2x did NOT compound — run-gate
  short-circuits before expensive analysis); NO >=2x blowup:
  worst = runs-family reject-path 1.5-1.65x (rep-chain
  u19/u21/u23/u27 + trail u29 scan full input then emit RAW
  n+6); typical non-run e01+ ~1.15-1.25x. Lane-owned follow-up;
  bytes unchanged. u30 growth UNMEASURED (held out of DUT —
  re-run §2 post-u30 merge; runs/periodic cells most likely).
  Absolute min-of-15 16M: runs-e09 389ms/43MB/s (worst enc),
  edge/mixed 233-276ms/61-72MB/s.
- Dec throughput (paired, 288 rows 64K-4M x 6fam x 3seed x 4lvl):
  pooled medians 0.9-1.1 every size/fam/level (extremes 0.75-1.32
  = jitter). NO dec growth: u6w Q1/B1 gates + u6q/u6r/u6k/u6l
  add zero measurable decode cost. Corpus: RAW blobs (memcpy) +
  run-COMP 27B (bytewise fill) + L0 53B/79B multi-block (2-3
  blocks, roundtrip OK). Cleanest fill = W1 min2 16M: r4
  67.95ms = 247MB/s bytewise d=1 (G3-class, no memset; PM-D9
  allows either; R3 ~315MB/s class).
- Worst-case hunt (min-of-15 paired; forges RAW/REPEAT-only):
  W1 min2 27B->16M (S3.13) DECODES, sha pin e6c907c2 HIT (lit
  0x41), prat 1.10, linear fill no cliff; W2 T62912 ACCEPT
  5.96ms vs W3 T62913 REFUSE 4.58ms both sides (S4.2 ceiling
  holds; refuse fast pre-replay gate; no inverted cliff); W4
  4000xRAW250 prat 0.96 ~2.4us/block (no block-setup blowup,
  G6 1-3us class); W5 enc-16M runs-e09 prat 1.43, edge/mixed
  1.20-1.30 (consistent §2, no new cliff).
- Method notes: CLI-built binaries only (wall) => process-level
  timing (python perf_counter around port_cli stdio), NOT R3
  in-process. CLI floor ~4-6ms min (med 11-20ms + tails) buries
  sub-ms deltas; growth = INTERLEAVED paired A/B (bench_pair.py
  r9/r4 back-to-back per rep, order flipped, 15 reps, per-pair
  ratio). Sequential-batch A/B INVALIDATED (fam-order-correlated
  rig drift; kept as logs/enc_ab.tsv superseded). Corpus gens =
  line-faithful R3 port + 1M/4M/16M. Median-of-reps unusable;
  min-of-11/15 + paired ratios used. 256K enc still noisy
  (single seed); verdicts rest on 1M/4M/16M. Quiet-rig rerun
  would tighten 256K + A2.
- Gaps + follow-ups: (1) Huffman-bearing dec rate UNMEASURED
  (wall bars oracle bytes; port emits no Huffman pre-E-B2;
  forge needs S3.5 lane bit-packer — propose battery-lane
  Huffman corpus post-E-B2 or decoder-lane emit-harness);
  (2) u30 TC1 enc growth unmeasured (DUT currency note);
  (3) oracle MUSTs (a)(b) need oracle contact (R6 context, not
  DUT verdict); (4) PM-D1/PM-D10 not resolvable under CLI floor
  (need in-process counters R-123 class or quiet rig).

## H22. Open-register updates (SPECAPPEND-R7)

- O-H21 Q5-owed (OPEN, NO ROUND): Q5-ANSWERS.md ENOENT (SECOND-HAND
  via MAILBOX#20 L731). Q4b+ followups owed in queryprobe lane:
  higher-u onset (u>26) + C2-vs-C4 texture mechanism (S5.5
  bits>=8n/substream) + L4 context basis + H1/H2 confound split
  (dc=0 vs dc=1) + outpos-shift + abc-pin + 59B/75B multi-context.
- O-H22 u6x-owed (OPEN P0, IN-PROGRESS turn-1): Q1 narrow per Q3-QA
  regime table (ACCEPT 26 e00 valids, refuse REV-8) + B1 re-gate
  off 21 valids + lane-decoder proof 47/47 ACCEPT + 8/8 re-close
  + o79/L0cap/422-spot + freeze c19/u6w-priors + compile +
  VERDICT-or-partial. c19 FROZEN. Zero evidence yet (SECOND-HAND
  via refresh17 + verdict-r15 + MAILBOX#20 — GAPLOG-u6x unopened).
  CRITICAL PATH: u6x -> M35 -> R11 re-fuzz. Pass0 parse-audit
  runs BEFORE rework bakes split assumptions.
- O-H23 M35-owed (IN-PROGRESS, T2 checkpoint): enc-u32 + dec-c19
  wholesale cp done; M23 re-apply + gates (T3-T6) next. Merge T5
  MUST run o79-guard (true-o79 self+cross) + tag-11-shape legs
  (OPEN-FIXES r16; QA verdict-rule) + REV-8 re-close legs (r17
  row 13/16). c19 PRE-side FLUSH4-carried, not re-measured at
  merge. (FIRST-HAND DECISIONS M35 L1300-1326.)
- O-H24 R11-owed (CRITICAL PATH, post-M35): same pools/seeds/
  pinned oracle; 47/47 re-accepted + REV-8 8/8 re-closed +
  422-mut triaged + 0 NEW rows + R10R1/R10R3 + R9R1/R9R2 lineage.
  Decides the P0. (FIRST-HAND via refresh17 rerun-1 + verdict-r15
  G16 criteria; campaign not yet run.)
- O-H25 R7-owed (WAITS clean dec): fullbattery post-M35
  re-baselined (E1 drop u27+u29+u30 + E2b/E2c HEAD counts + TRAIL
  96 + g2b + s313-hold + E2a hold; decode-0 MUST hold = Q1/B1
  safety re-gate; R6 DUT=M28c 6x-stale enc + pre-u6w dec).
  (FIRST-HAND via refresh17 rerun-2 + verdict-r15 G5.)
- O-H26 T5-replay + sweep oracle-confirm (QUEUED at wall-lift):
  T5-replay 18x4 ~72 execs + freeze spots (decides whether
  TC1-PROVEN-port-side upgrades); extension 12-cell sweep-flip
  oracle-accepts sample (decides 132-flip census generalization);
  TRAIL/R12CD oracle re-compare on M34; R12CD lane-exact inputs
  (GAPLOG-u27 out-of-wall); E1 re-baseline (132 new idents) + R6
  rerun. (FIRST-HAND audit-R18 T5 + R18 §6.)
- O-H27 G4 corpus re-baseline (STALE qualifier owed): smoke PASS
  1232/0 on M10-identical corpus, now PROVEN blind to TC1 +
  Q1/B1 shapes (R10) — should read GO-STALE like G2. R7 doubles
  as the re-baseline vehicle. (FIRST-HAND audit-R18 T2 FLAG.)
- Status flips vs R6 register: O-H10 c19 narrowed -> VERDICTED
  (H20; folds into M35, no longer "VERDICT-pending"); O-H15 u32
  TC2 Tasks-3/4 + VERDICT now DONE (H19; M36 candidate, was
  SECOND-HAND now FIRST-HAND); O-H14 Q1-misfire probe SUPERSEDED
  by R10-realization + Pass0/1 per refresh17 — BUT audit-R18
  RE-OPENS it as COMPLEMENTARY (different targets: R16 = misfire
  on QA frozen tag-11 blobs; Pass0 = split attribution on 259 e00
  rows; run both); O-H12/O-H13 over-fire now split-downgraded
  (H17); O-H18 c19-pending CLOSED (superseded by H20); O-H20
  R6-rerun renamed O-H25 R7 (waits clean dec post-P0); O-H3/O-H4/
  O-H5/O-H8/O-H9 unchanged (STANDS: U10-CNT / Huffman frontier /
  u32-outpos-shift / primes-BLOCKED / #53/#58 merge-proof-only —
  R10 AND R18 run no wrap probes either); O-H19 s313 CLOSED
  stands (ZERO action).

## H23. Verdict-r15 + refresh17 record + consistency ledger (SPECAPPEND-R7)

- Verdict-r15 re-grade (owns #19's deferred grade): 9/21 HOLDS
  (NO state flips); G6 DOWN-within-red (valid-differential RED:
  2193/2240 valid-agree, 47 refused, split <=26/>=21, T5 pin
  falsified in generalization; HOLDS: REV-8 8/8 triple-agree,
  R6 decode-0 pre-u6w, Adv-s313, R17 514/514, #53/#58 STANDS);
  G16 DOWN-within-red (423->884, 0-new-rows gate FAILS, 0
  crash/nondet + DIFF 0 hold; NO upgrade until u6x+R11 binary
  proof); G8 UP-within-partial (M34-CLOSED + Q4-minima + u32
  wired + census + u31 + R6); G2/G4 blindness PROVEN (was
  suspected); G7 landing-only HOLD; percent ~95% (dec 98->96,
  enc 91->92, verif/publ hold; proven defect costs more than
  expected merge gains). Blockers ranked: u6x > R11 > c19->M35
  > R18 > R7 > wrap > u32->M36 > pins > two-build/batch.
  Cheapest closes: pins > s313-zero-action > Q1-probe > c19 >
  u6x > R11 > R18 > R7 > wrap > Q4b+. §2/§3/§4 3-rounds-stale.
  (REFRESH15-NOTES Flush 1-4.)
- Refresh17 fold: 9 closes + #18/#19 SUPERSEDED + R16-bundle ->
  R17-bundle; P0 row TOP; Pass0/1 row (Pass0 BEFORE rework);
  Q1-gating P1 -> P0 absorbed; REV/ZA SPLIT (ZA-415 P1); M35
  u6x-first; u32 1R; G2 green-but-proven-blind + R10-shape pins
  NEW; open 20 (1 P0 + 1 P1 + enc 4 + 0 pins-red + M35 + R17
  bundle + models + batch-7). 16 reruns owed (R11 critical /
  R7 waits-clean / R18 running / COMP-R10 fold / Pass0-1 /
  Q4b+ / wrap / M12 / R-R15+R-116 / finals-batch / TOKREPEAT
  watch / C-NEW1+D-G1+Q1-gating+L1-ticket / o79-guard / pins /
  primes-defs / M35+M36). Traps carried (R10-DUT / split-label /
  REV-unsafe / bake / G2-blind / R6-stale / E2b-style /
  both-valid / 35B-ban / F5-identities / COMP-R10-ban / u6v-B1 /
  Q1-s01-scope / s313-closed / R17-census / QB-capped / QE-wording
  / primes-blocked / #53/#58-stands / IOS-second-hand).
  (REFRESH17-NOTES, full file.)
- Audit-R18 verdicts on refresh17/verdict-r15 (applied above):
  7/9 closes UPHELD; IOS-R2 -> intake-only (GO-grade close on
  hearsay is softest in batch; DOWNGRADE close -> PENDING-direct);
  R16-probe RE-OPENED complementary (unrun experiment cannot
  supersede filed cheap gate; different targets); P0-row UPHELD
  (correct rank, honest split, bake warning, M35-blocked, re-close
  debt); verdict-r15 HOLD UPHELD (no gate SHOULD flip color;
  P0 rides G6/G16 with explicit re-green; G2/G4 green = build/
  corpus gates, flipping red double-counts; G7 = landing gate);
  G4 GO-STALE qualifier FLAG; percent ~95% JUSTIFIED-lean-lenient
  (HOLD as watch item, not a downgrade).

CONSISTENCY LEDGER R7 (claim -> proof artifact + line + hand):
FIRST-HAND (read this session, lines verified):
- H17 P0 + split + Q3-loose + T5 + bake + Pass0/1 + blemishes:
  CLAIMS-AUDIT-R17 Tasks 1-5 L12-158.
- H18 TC1-label rule + T1/T4 downgrades + traps + T5-replay:
  CLAIMS-AUDIT-R18 Tasks 1-5 L13-163 + traps L165-170.
- H18 R18 pins/flips/TRAIL/R12CD/L1/primes/gaps/ledger:
  COMPVERIFY-R18 §1-6 + R17->R18 delta + VERDICT L24-161.
- H19 TC2 design + hunks + 1721/0 + freeze + VERDICT + gaps:
  GAPLOG-u32 Tasks 1-5 + 1R + VERDICT L11-235.
- H20 B2 audit + 2-hunk + FLUSH4 + FLUSH6 re-proof + VERDICT:
  GAPLOG-c19b FLUSH1-6 + VERDICT L9-170.
- H21 MUSTs + growth + dec + worst-case + method + gaps:
  PERFMUST-R4 §1-6 L30-114.
- H22 O-H23 M35-checkpoint: DECISIONS M35 T1-T2 L1300-1326.
- H23 verdict-r15 gates + percent + blockers + closes:
  REFRESH15-NOTES Flush 1-4 L8-52.
- H23 refresh17 closes + counts + rank + reruns + traps:
  REFRESH17-NOTES L18-324.
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via
  AMENDLOG + GAPLOG/audit citations (SPECFINAL-v2.md body unopened).
- Q3 QA regime table + P1-UNSAFE + s313/QD/QE + P1 Q1/Q2/B1/B2/B3:
  via H1-H4 + audit Tasks (Q3/P1-ANSWERS unopened this round).
- R10 campaign detail + added_r10.log/txt + repro .bins: via
  audit-R17 (FUZZDEC-R10 + vectors unopened this round).
- R14/R17/R8/R9 + M23-M32 + Q4 + R6 + census + iOS-R2: via H3/H5-H7/
  H10-H16 + AMENDLOG-R5/R6 (artifacts unopened this round).
- O-H22 u6x plan/status: via refresh17 + verdict-r15 + MAILBOX#20
  (GAPLOG-u6x unopened).
- O-H21 Q5-absent: via MAILBOX#20 L731 (queryprobe dir unlisted).
- M33/M34 merge detail beyond R6 record: via AMENDLOG-R6
  (DECISIONS M33/M34 windows unopened this round).
- IOS-R2 GO: via MAILBOX#19 (file unopened; intake-only per
  audit-R18 downgrade).
- OPEN-FIXES r16/r17 rows + Q4-ANSWERS + HUF-CENSUS detail: unread
  lines uncited (cited only via refresh17/audit restatements).
Wall: SPECAPPEND-R7 read-allow only. No lane .c, no port src, no
evidence dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R8 — proof-record addendum (M35-close + Q5 + audit-R19 + refresh19 + sanitizer-R1 + R7-stage)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). REFRESH16-NOTES.md ABSENT
(ENOENT); fallback verdict-r15 already folded R7 — no new verdict content.

## H24. Q5 P0-mechanism tables (ORACLE-GRADE; u6x-unblocking)

ORACLE-ONLY batch (fresh o5.py harness, NOT oq.py; oracle-native
equivalents minted via oracle ENC, every base RT-verified; 3652/6000
decodes, 0 crash/timeout/ORACLE_BAD). NO R10 vectors, NO port/evidence
contact. (Q5-ANSWERS L1-118.)

- Q1 SUB-LEG x10 shapes (a): all three legs fire on every 51/59/75B
  valid; sets ctx-keyed. A1 dual-class (counts C01 low2==01 / C11
  low2==11 per regime): S1 51B-09 (L0[6]=00): {01,10}x1, 11x0 (= P1 A1
  EXACT); S2 51B-91: C01=1 AND C11=1 (F6 proven); S3 51B-41 = S9 75B-41
  IDENTICAL 28-cell maps (odd x3, bit1 free; length-independent given
  L0-prefix); S4/S6 59B-42: C01=3 AND C11=2 (swap DIFF-ok => count);
  S5 59B-82: C01=2 AND C11=2; S7 75B-0214: POSITIONAL (H1{00,11}
  H2{00,01} H3-7{00,11}; 10 refused everywhere; 11-count free 4/5/6;
  all-00 ok); S8 75B-0222: non-00 x6 AND C11=4; s01ctx-n100 51B-09
  (L0[6]=10): {01,10}x1, 11x0 (P1 A1 reproduced). Tag-11 refused ONLY
  in 09/low2/N=1 ctx; native/required elsewhere. A2 L0[4]@15 key =
  (led, L0[6], T; T = any INACTIVE head has bit2): (09,one-hot,T=0)
  even-nonzero n=127 FULL (P1 CONFIRMED); (09,one-hot,T=1) one-hot-7
  FULL-subset (P1 CONFIRMED n102); (09,00,T=1) popcount==2-even n=21
  FULL (S1 — P1 REFUTED here); (91/41/42/82,00,T=1) one-hot-7
  (S2-S6,S9); (0214/0222,00,T=*) popcount==2-even subset (S7,S8).
  A3 L0[8]@19 hi-nibble FREE x lo-set (3 FULL n=64/32/64): s01ctx
  lo{2,3,4,5,9,a,c} n=112 (P1 loose CONFIRMED); S1 lo{2,4,a,c} n=64;
  S2 lo{6,e} n=32; S3/S9 lo{2,6,a,e}; S4/S5/S6 lo{0,4,8,c} n=64
  (lo=0 ACCEPTS — P1 "lo-0 refused both" REFUTED outside s01); S7
  {00,08,0e,10,18,1a} subset; S8 {x0,x8} subset. A4/A6 hold
  (L0[0]=09 pair-ctx; L0[1]=00 EXACT 4/4 REF; L0[9] FREE 4/4 ok);
  A5 REFUTED: L0[6] FULL n=255 = NONZERO, not one-hot-8, in
  s01ctx-n100 (active@H1 ctx); tails DATA (DIFF-ok).
- B1-RANGE edges + MISFIRE MECHANISM (b): 07-run single-token
  (len-extra @11): n=33 L in [23,0xFE] SAME-clamp, floor knife-edge
  (22 REF), NO cap in u8 (0xFE ok), 0xFF REF (u32-chain overruns 1B
  lens stream); n=65: [55,0xFE], floor 54 REF, same cap. Rule:
  floor=exact-native (undershoot never), overshoot clamped to ds.
  C0-multitok (sp3A-n512-35B, bo==fo/dc0/noHuf, b10=c4): native @11=65
  ACCEPTS with P1-range=[508,540] (parse-proof a fixed-offset L-read
  MUST refuse it); @11 8/8 values ok DIFF (pure DATA, not L-field).
  MISFIRE MECHANISM: B1's fixed-offset L-read parses a data byte as L
  on multi-token RAW shapes => bogus out-of-range => refuse. Predicts
  R10's 21 are multi-token (tc>1). u6x rule: arm B1 ONLY on tc==1 +
  tok-pattern + L-form.
- B2/B3 EXCLUSION NO/NO (c): B2-refuse routed? NO (measured): rep@9
  5/5 DIFF-ok x2 shapes; multitok @12 5/5 DIFF-ok; S1 tail DIFF-ok;
  S1 L0[9] FREE; S1 L0[1] EXACT-refuse (structural, correctly
  strict). B3-refuse routed? NO on B1-side (bo==fo => zero index
  bytes exist — parse-proof, nothing to validate); live-but-passing
  on Q1-side (S1 idx flips 5/5 REF, idx-zero REF, ib-low3 SAME — P1
  B3 re-confirmed).
- N-REGIME confirm + correct (d): CONFIRM 09/low2/N=1 s01-cell (S1 +
  s01ctx-n100) + 0214-structured class (S7 positional). CORRECT (led
  never keys N alone — add rows): 41-led bit0/N=3 (S3+S9, vs Q3
  N=4); 91-led dual C01=1/C11=1 (S2, vs Q3 N=3); 02-led count-type
  (S8 non-00x6/C11=4, vs Q3 structured-only); 09-led L0-split by
  L0[6] inside one N-regime. R10's 26 span MANY cells incl (led,N)
  combos absent from Q3 (41/3, 91/2, 0222/count) => OUTSIDE Q3-QA
  cells; same-cell ones sit outside P1's L0 sets. Port s01-gate
  over-fires both.
- REV-8-vs-valids DISCRIMINANT keyed-YES universal-NO (e):
  REV-analogs on s01ctx-n100: N-kill->00 REF (covers P1 rows
  s01/s04/s09/s15/s07sp-class); L0[8]->00 REF (s02-class). P1's 8/8
  dispositions re-explained in-ctx (59B s07p + 75B s11 = N 2->1 in
  OWN ctx per P1). No SINGLE byte separates: s02 passes N/fails
  L0[8]; N-kills pass L0/fail N; same-led pairs share bytes across
  regimes (impossibility proof). MINIMAL = keyed conjunction (THE
  u6x gate predicate): REFUSE iff [L0[0..9] matches a KNOWN-regime
  key] AND [that regime's (count/positional + L0[4]-set + L0[8]-set)
  rule FAILS]. s01-ctx bytes (~13): 7 heads + L0[4]+L0[8] +
  L0[6]nonzero + L0[1,2,3,5,7]=00 + L0[0]=09 (L0[9] EXCLUDED:
  FREE). Other ctxs per (a) tables. Unknown ctx => SKIP
  (fail-closed accept). 59B/75B N-checks MUST be ctx-keyed too
  (S4/S5/S6 dual-class breaks under low2/N=2).
- Still-OPEN 1-6 (owed, not findings): T=0 outside (09,one-hot);
  S7 L0[8] FULL (sweep iff u6x gates 0214-ctx); 09-led 59B cell;
  01-led N=7 cells; true-R10-bytes parse-audit (Pass0 lane, tc>1 +
  26-ctx census); L0[6] one-hot-vs-nonzero ctx boundary.
- Grade: ORACLE-GRADE (single lane, oracle-native equivalents, true
  R10 bytes outside wall). u6x UNBLOCKED: narrow Q1 by (a)+(d),
  re-gate B1 by (b) tc==1 + tok-pattern, serve (e) as predicate.

## H25. P0-Q1/B1 mechanism-closed statements (refresh19; PROBED-grade)

Split <=26/>=21 UPGRADED mechanism-unprobed -> mechanism-PROBED
(Q5 tables + u6x-FLUSH6 heads). Code narrow + R11 proof still owed.

- P0-Q1 (26 e00 over-fire): MECHANISM CLOSED by Q5(a)+(d). Per-ctx
  sub-leg tables x10 (A1 counts/positional, A2 (led,L0[6],T) sets,
  A3 lo-sets, A4/A6 hold, A5 REFUTED nonzero) + N-regime corrections
  (41/3, 91/2, 0222/count outside Q3-QA; same-cell outside P1 L0
  sets) explain ALL 26 as port-s01-gate over-fire. FLUSH6 head
  R10R3 e00-51B (L0[0]=09, L0[4]=00 vs even-nonzero, L0[5]=0x80 vs
  00) CONFIRMS Q1 over-fire on a runs100-class head. REMAINS:
  u6x-code ctx-keyed narrow per tables (59/75 HOLD-as-is plan now
  FILLABLE from (a)) + R11 26/26 re-accept proof.
- P0-B1 (21 e05/e09/e01): MECHANISM CLOSED by Q5(b) + FLUSH6.
  Fixed-offset L-read misfire on multi-token RAW (bisected edges,
  floor knife-edge, no u8 cap) predicts 21 = multitok tc>1; R10R1
  e05-26B head (ds=31 bo=fo=15, tok=0xca ARM, L=blk[11]=0 vs
  [27,28]) CONFIRMS B1 FAIL vs oracle-ok from head bytes. REMAINS:
  u6x re-gate (arm ONLY tc==1 + tok-pattern + L-form) + Pass0
  confirmatory (tc>1 census) + R11 21/21.
- P0-exclusion: CLOSED by Q5(c). B2 NO + B3 NO on B1-side
  (parse-proof); Q1-side B3 live-but-passing. No u6x work
  (documented, not gated).
- P0-REV8 (8/8 re-close): PREDICATE ANSWERED by Q5(e). Keyed
  conjunction (known-regime key AND regime-rule-fails); universal
  separator IMPOSSIBLE; unknown ctx SKIP. REMAINS: u6x implement +
  R11 8/8 re-close (binary proof still owed). REV-8 closure stays
  binary-proven-but-UNSAFE until re-closed post-narrow.
- Pass0 DOWNGRADED to confirmatory (tc>1 prediction + 26-ctx census
  on true R10 bytes; still BEFORE first hunk). R16-probe NARROWED
  but OWED (misfire-existence proven on R10 heads + oracle-native
  equivalents; R16 still decides QA-frozen-blob legs on M33 port
  decoder + round-2 multi-block/Huffman). Bake warning STANDS
  (merge un-narrowed gates = bake 47 refuses; A5-refutation adds:
  never bake L0[6] one-hot). Q5 does NOT close Q4b+ followups.
  (REFRESH19 P0 re-scope + Q5-ANSWERS; FLUSH6 heads via refresh19.)

## H26. M35 adjudication record (SOUND; 8-pin)

MERGE-M35 Round-23 CLOSED (DECISIONS L1300-1375, DUT=M35 tree: enc
5735 lines / 206343B; dec 1767 lines + M23 comment line): enc-u32
SHAPE-R-TC2 + dec-c19 B2 over-long-5B decode-through. T1 VERDICTs
read verbatim (audit-R19 §2a: sizes/counts match lane logs, no
misread); T2 wholesale cp both sides (enc cmp-identical; dec +
M23 re-apply); T3 zero-warning; T4 925/8; T5 178/178; T6 smoke
PASS; lanes stable at close; u6x zero bytes (separable).

- T4 925 PASS / 8 FAIL = m24-u6q-dec 14/5 + m26-shaper12b-veto 21/3;
  other 32 binaries green incl L0cap, B1-len 19/0, Q1-gate 20/0,
  Q1-skip 17/0, match-wrap 12/0, roundtrip 127/0/4. Direction:
  refuse->accept (5 over-long-5B, c19 target) + RAW->COMP (3
  trailing-short veto, u32 D1-family). Zero reverse. Corroboration
  in-lane: u32 sweep 126/90 exact-count; c19 FLUSH4 white-box
  6757/4461 accept-only + no-new-refuse gate; FLUSH6 1721/0
  no-regress. VERDICT: INTENDED both families (sizes lane-exact,
  legs green both directions, veto/freeze guards hold).
- T5 178/178 (transient probe, rm after, zero files kept): u32 5/5
  goldens x3 (D1 n45 31B R1 / D2 n46 32B R2 / D3 n47 36B R5 / D4
  n68 37B R5 litc10 / D5 n65 33B R1) sizes EXACT + SELF 15/15 +
  oracle-dec-port 15/15 + oracle-enc byte-IDENT 15/15 (R1/R2 ident
  too, stronger than lane's ident-or-style-delta expectation) +
  port-dec-oracle 15/15 + e00 RAW x5; flip cell [A14,X2,B14,Y1]
  n31 x3 port 31B tag01 + 3 legs + oracle IDENT; c19 5 over-long
  forges (match u8/u254/u254-short, lit u16/u254) + 5 1B twins +
  2 u255 floors: port ACCEPTS 12/12 + ORACLE ACCEPTS 12/12
  byte-exact; guards o79 79B IDENT + 3 legs, freeze run22/u28n39,
  vetoes RAW n+6 x3 + rt, V-exact COMP + rt. Legs adequate per
  M17/M28/M31 method (3-leg + byte-ident + frozen controls + o79
  guard + freeze + veto set); c19 twins+u255 floors bound the
  accept region, not just the flip point. Minor gap: escape=31
  over-long + u=254/255 boundary at escape 31 covered lane-side
  (FLUSH4 escapes {3,7,31} sweep), not merge-side — acceptable
  split, note for T5-replay extension (FLAG-c19a).
- 8-pin adjudication: c19 5 pins M23-class CORRECT (mirror of M23:
  pins said refuse, oracle accepts — precedent core "pin asserts
  oracle-refuted behavior -> pin stale, code wins" holds); u32 3
  pins M30-class CORRECT (same fact pattern: veto cell,
  oracle-identical COMP on exact cell). No reverse flip hidden
  (FAIL set matches lane-claimed targets; every refuse-pin suite
  green). Testlane pin flips to accept/COMP-exact OWED (M35
  Remaining); 933/0 green after re-pin = 925+8 arithmetic +
  brief-reported, SECOND-HAND here (no direct re-pin record).
- P0-non-growth: PROVEN in-wall to the pin-suite extent (925 PASS,
  zero accept->refuse; every refuse-pin suite green; c19
  accept-only by construction: single guard `&& accept==0` on one
  FAIL arm, 16-line region + 1-line wire, u6q lines intact; u32
  LAST-arm routing fires only where u30==0). Boundary: pins prove
  only pinned shapes; unpinned rests on construction (sound);
  corpus-wide close owed at battery rerun (R10-47-valid, R4/R5/R7/
  R8 closure) — declared, not hidden. c19 cannot add refuses, so
  R10 47-valid count cannot grow via c19; Q1/B1 gates still refuse
  them post-c19 (all refuse-pin suites green). M35-without-u6x
  substantively safe (c19 touches neither Q1 nor B1, verified
  intact; order more precisely "Q1/B1-affecting dec merges need
  u6x first" — triage re-word recommended, no flag on merge).
- Grade: M35 SOUND (audit-R19 Task 1). Merge stands.

## H27. TC2/B2 merged statements (PROVEN-grade / LIVE)

- SHAPE-R-TC2 LIVE: UPHELD PROVEN-grade (audit-R19 §2b-d). 141/141
  COMP emissions lane-decoded exact black-box (15 pin + 126 sweep,
  sibling dec object, zero source reads; round-1 6 fails were a
  probe-side golden bug len escape 0x17 vs 0x14, fixed probe-side,
  zero code touched, rerun 1721/0). Term legs RE-MEASURED on u32
  shapes (R1/R2 ZERO-len + R3+ 0xC0+[R-3] + sweep R3-R6; R16 flag
  CLEARS for u32), not inherited. M35-T5 measured stronger than
  lane expectation (15/15 oracle-ident incl R1/R2). Priors sound:
  u23-esc3 oracle-verified at M26; u30-live + u29-term
  merge-accepted; disjointness structural both directions +
  u32_want==0 every prior + byte-freeze EXACT x3; D4 litc10
  boundary pin + sweep exact-count 126/90 bounds litc<=10 veto.
  Q4b collision: NO (TC2 litc<=10 stays non-HUF side; Q4b B3
  run22+R1..9 not TC2-shaped n2==0 -> want==0; C1-k11-R0 + small-
  core 65/65 RAW respected as veto neighborhoods; Q5 dec-side,
  no enc-shape impact).
- c19 B2-LEG LIVE: UPHELD with 2 minor flags (audit-R19 §2e-g).
  Direction proven (FLUSH4 white-box POST 6757 / PRE 4461, 255x3
  FAIL->OK out-exact over escapes {3,7,31} + 1B-extra sweep +
  saturation; 4 black-box vectors correct; no-new-refuse holds;
  FLUSH6 G_OVL flip + control + 1721/0 no-regress incl o79-62880).
  Declared carry (honest): PRE-side white-box + V-zaout carried
  from FLUSH4, not re-measured at FLUSH6 — never cite FLUSH6 as
  full PRE/POST re-proof; M35-T5 closes the wall-gap merge-side
  (12/12 both-accept + o79-guard on TRUE 79B — true-o79 CLOSED at
  merge). Priors frozen (u6v/u6w intact by read; B1 reject +
  later-block accept re-proven; Q1-code-UNPROVEN caveat carried).
  FLAG-c19a: escape-31 over-long + u=254/255 boundary merge-side
  point unlisted (coverage split lane/merge; T5-replay extension).
  FLAG-c19b: tag-11 explicit legs implicit-only (construction +
  green Q1 pins mitigate; explicit forges owed, queue with
  T5-replay). Gaps: (floor,cap) sweeps oracle-followup; ZA-415
  remainder oracle-GAP.
- TC2/B2 S5.2 contribution: M35-T5 ran LIVE-oracle legs (178/178)
  = S5.2-grade byte-compares on M35 DUT — gap NARROWS (TC2 15/15 +
  flip 3/3 IDENT + B2 12/12 both-accept + o79 IDENT, all
  record-only). Caveat systemic (transient probe, zero files kept,
  corroboration count 1, holds-unless-refuted). T5-replay queue
  EXTENDS: TC1-replay (audit-R18) + TC2/B2-replay (audit-R19 §4b:
  rebuild 5 goldens + flip cell + 5 forges, ~24 cells x4 legs +
  freeze/o79 spots <150 execs; predict 18/18 ident + 12/12
  both-accept; ANY nonident/refuse REFUTES the load-bearing leg;
  extensions: escape-31 point, tag-11 forges, 12-cell TC2-sweep
  sample). Sweep flips oracle-owed both families (TC1 132 + TC2
  126); TRAIL/R12CD re-compare on M35 DUT owed. Nothing
  sweep-level citable as S5.2.

## H28. Sanitizer-GO + R7-pin (M34 DUT / stage record)

- SANITIZER-R1 GO (DUT=M34: enc f3b2fbd1 5158 lines, dec f1997067
  1751 lines; portrepo copied to round1/build/, repo untouched).
  macOS Apple-clang ASan+UBSan: build exit 0 zero warnings; unit
  933/0 over 34 binaries, per-binary counts identical to M34
  baseline, zero sanitizer hits; strict re-run (strict_string_
  checks + stack-use-after-return + invalid-pointer-pairs, UBSan
  halt_on_error) 34/34 clean. Corpus run (R10-class + R6-E1 +
  valids + edges shapes from allowed descriptions only; 320 raw +
  320 streams + 768 mutants + 80 no-env walk-path): 2082 cells, 0
  crashes, 0 ASan/UBSan hits, 0 roundtrip mismatches (enc 320 ok;
  dec 860 ok / 902 refuse fail-closed exit-10, no output
  corruption). Linux (docker bookworm, gcc 12.2): build exit 0,
  unit 933 PASS, spec pins hold (enc0=ff, enc1('A')=
  00 01 00 00 00 41 ff); ASan+UBSan+LSan 33/34 clean
  (test_roundtrip LSan-only, see F2). Link: libSystem-only, pure-
  libc undef syms, zero Darwin-only; -std=c11 -pedantic zero
  warnings; Makefile GNU-isms fine Linux+macOS (BSD-make
  incompatible noted, not a blocker). F1 enc-lane low: 2 gcc-only
  -Wmaybe-uninitialized (lenb[1..2] @2132-33), clang silent, no
  runtime evidence — lane-side triage owed. F2 test-lane nit:
  LSan 20 leaks / 55,372B all from tests/unit/test_roundtrip.c
  (shape_fib/skew/uniform + main), zero port-lib frames — harness
  artifact, result unaffected (127/0/4 with detect_leaks=0). Gaps:
  no MSVC/BSD/32-bit; gcc-12 only; no source-level Darwinism scan
  (wall; symbol/link/pedantic evidence substituted, all clean).
- STAGE-R7 STAGED NOT-READY (DUT=provisional M35-CHECKPOINT
  snapshot, dry-run-only, NOT campaign DUT): rig cloned 7/7
  cmp-SAME from R6 (probe.py PORT path must be re-pointed);
  pools/seeds SAME as R6 (77x776=59752 + adv 180); oracle pin
  FIRST-RECORDED 60080c8a (R6 recorded no sha; new by absence,
  not drift; differs from fuzzdec 5bd4fef5 = different artifact,
  compare-only); cache method unchanged (slice-1 112/112 audit +
  full supplemental live re-encode + per-cell sha validation).
  Provisional DUT: make -B port_cli rc=0 zero warnings, 109720B
  sha d02535f3, frozen cmp-verified, smoke enc-e05-"test" 10B
  oracle==port IDENTICAL; merge-state M35-T1 sizes exactly
  (enc-u32 + dec-c19), u6x ZERO bytes; currency gap (M33 u6w
  P0 over-refusal still in tree — campaign DUT MUST be
  post-M35-close + post-u6x; re-stage owed). Dry-run ONE shard
  (seeds 0-6): rc=1 expected verdict-FAIL, 5432/5432 + adv
  180/180, ENC_DIFF 1586 (R6-slice 1664 — enc SHRINK via
  u27/u29/u30/u32), DEC_ZERO_ASYM 153 (expected pre-u6x staging
  signal, confirms campaign block, NOT triaged), wall 300.8s
  (R6-slice 454.5s — do NOT re-budget on one slice), cache-audit
  112/112 live==cache, harness smoke PASS. Run-book + re-stage
  checklist + expected wall ~75-90min (R6 ~68min sliced sum;
  slice-by-slice with --resume; storm rule: flush per slice)
  recorded in STAGE-R7 for the R7 runner. Post-campaign: full-tier
  summary recompute + cache audit + triage_pre/deep/census/plo/
  shapes + DIVERGENCE-R7 with SPECFINAL-v2 clause refs + delta vs
  R6 (expect E1 SHRINK + E2b SHRINK; DEC rows MUST be 0 on clean
  dec — any DEC row is P0-grade).

## H29. Open-register updates (SPECAPPEND-R8)

- O-H28 u6x-code (OPEN P0, pre-code): ingest Q5 (a)+(d) narrow Q1,
  (b) re-gate B1 (tc==1 + tok-pattern + L-form), (e) keyed-
  conjunction predicate; reconcile FLUSH6 plan BEFORE HUNK1 (Q5
  SUPERSEDES 59/75-HOLD-as-is + modes-first B1; s01-signature-only
  -> keyed-conjunction); then footer/modes layout -> HUNK1 ->
  47/47 + 8/8 re-close + o79/L0cap/422-spot + freeze + compile +
  VERDICT -> M36 dec merge. (Q5 verdict + refresh19 FLUSH6 row +
  MAILBOX#22 reconcile warning SECOND-HAND.)
- O-H29 M36 dec-u6x merge-pending (RE-SCOPED, was enc-u32): Q1
  ctx-narrow + B1 tc==1 re-gate; o79-guard + tag-11 + REV-8
  re-close MANDATORY at T5 (M31 lesson); q1-gate pin review.
  (Refresh19 counts.)
- O-H30 R11 post-M36(u6x) (CRITICAL PATH): 0-new-rows gate +
  R10R1/R10R3 regression + REV-8 8/8 re-close; same pools/seeds/
  pinned oracle; R10 DUT=M33; M35 (u32+c19) lands FIRST. Never
  cite R11 as post-M35. Doubles as P0-close proof. (Refresh19
  reruns; R7-stage preconditions.)
- O-H31 R7-run STAGED post-clean-dec (M36): E1 drop incl
  u27+u29+u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD counts +
  TRAIL 96 + g2b growth + E2a hold; decode-0 MUST hold = Q1/B1
  safety re-gate; s313 already closed Adv-0; R6 DUT=M28c stale.
  R7-on-M35 = enc-census-only (dec still P0) — flag. (H28 +
  refresh19; preconditions: M35 CLOSED + u6x merged + re-stage.)
- O-H32 R19 TC2 census post-M35 (RE-SCOPED, was post-M36):
  TC1-style flips? R-class legs? 0 other rows move vs R18
  DUT=M34 baseline? R18 132-flip + TRAIL/R12CD pins frozen
  compare. (Refresh19 reruns.)
- O-H33 Q6/next-queryprobe (OPEN): Q5-followups (T=0-outside,
  S7-L0[8]-FULL iff 0214-gated, 09-led-59B, 01-led-N7, L0[6]-
  boundary) + Q4b+ still owed (higher-u/texture/L4/H1-H2/outpos/
  abc-pin/59B-75B; Q5 answers P0-mech, NOT these) + tag-11
  round-2 + R-081 bisection. True-R10-bytes Pass0 lane-owned.
  (Q5 OPEN-6 + refresh19 reruns.)
- O-H34 testlane pins (GREEN-but-blind watch): 933/0 + 1232/0
  PROVEN-BLIND to R10 shapes (469/469 unpinned); TC1/trailing/
  TC2/R10-shape pins + q1-gate s01-review + idx-8B check owed,
  not red; m24/m26 flips (this round) + G4 GO-STALE qualifier.
  Never cite unit/smoke-green as over-fire evidence.
  (M35 Remaining + refresh19 + audit-R19.)
- Status flips vs R7 register: O-H21 Q5-owed CLOSED (Q5 FILED,
  H24; refresh18 Q5-absent VACATED per audit-R19); O-H22 u6x
  narrowed -> O-H28 (reads DONE FLUSH2-6, Q5 consumed, HUNK1
  next); O-H23 M35 CLOSED (H26; u6x-first VACATED); O-H24 R11
  re-scoped post-M36 (O-H30); O-H25 R7 re-scoped post-M36
  (O-H31, staged per H28); O-H26 T5-replay EXTENDED (TC1-replay
  + TC2/B2-replay per audit-R19 §4b); O-H27 G4-stale still owed
  (carried); O-H12/O-H13 over-fire mechanism-PROBED (H25; code
  + R11 remain); O-H14 R16-probe RE-OPENED complementary, then
  NARROWED-but-owed (refresh19; run with Pass0); O-H10/O-H15/
  O-H18 closed-out (TC2/B2 merged, H27); O-H3/O-H4/O-H5/O-H8/
  O-H9 unchanged (STANDS); O-H19 s313 CLOSED stands; refresh18
  SPECAPPEND-R6 close DOWNGRADED to intake-only (direct fold
  owed when file lands — audit-R19 §3).

## H30. Consistency ledger (SPECAPPEND-R8)

FIRST-HAND (read this session, lines verified):
- H24 Q5 (a)-(e) + verdict + OPEN-6: Q5-ANSWERS L13-118.
- H25 P0 re-scope + mechanism-closed + FLUSH6 heads + counts:
  REFRESH19 L18-206 (P0 re-scope L112-151; counts L153-206).
- H26 M35 T1-T6 + 8-pin adjudication + P0-non-growth:
  DECISIONS M35 L1300-1375. H26 SOUND + precedents + legs:
  audit-R19 §1 L8-73.
- H27 TC2 PROVEN-grade + B2 LIVE + flags + T1-match + Q4b:
  audit-R19 §2 L75-167. H27 S5.2-narrowed + TC2/B2-replay:
  audit-R19 §4 L196-250.
- H27/H30 refresh18 challenges: audit-R19 §3 L169-194.
- H28 sanitizer GO + corpus + linux + F1/F2: SANITIZER-R1 L1-99.
- H28 R7 stage + pin + dry-run + run-book: STAGE-R7 L1-176.
- H29 M36/R19/R11/R7 re-scopes + open-24 + traps: REFRESH19
  L153-247 + L373-474.
- Verdict fallback: REFRESH16-NOTES ENOENT; REFRESH15-NOTES
  Flush 1-4 L8-52 (content = R7 record, no new claims).
- MAILBOX cross-check: #22 L822-869 (+ #21 L750-821 context).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via
  AMENDLOG + Q5/audit citations (SPECFINAL-v2.md body unopened).
- GAPLOG-u6x FLUSH2-6 content + o5.py/probe/res files + repro
  head-hex: via refresh19 + MAILBOX#22 + Q5 text (lane/probe
  files unopened).
- M35 T5 probe bytes/scripts: transient "rm after, zero files
  kept" (record-only, corroboration count 1 — same systemic
  caveat as M32/M34-T5; T5-replay queued).
- 933/0 post-re-pin green: 925+8 arithmetic + brief report (no
  direct re-pin record in wall).
- Refresh18 9-closes/open-24 + SPECAPPEND-R6 content: via
  refresh19 + audit-R19 + MAILBOX#22 (files unopened; R6 close
  intake-only per audit-R19 downgrade).
- R10 campaign detail + added_r10 + repro .bins: via Q5/H25
  cites (FUZZDEC-R10 unopened this round).
- R14/R17/R18/R6 + M23-M34 + Q4 + census + iOS-R2 + perf-R4:
  via H1-H23 + AMENDLOG-R5/R6/R7 (artifacts unopened).
- u32/c19 lane logs + 1721/0 + FLUSH4/FLUSH6 detail: via H19/
  H20 + audit-R19 (GAPLOGs unopened this round).
- OPEN-FIXES rows + Q4-ANSWERS + HUF-CENSUS detail: unread
  lines uncited (via refresh19/audit restatements only).
CONSISTENCY CHECK (existing artifacts only): M35 T4 counts
(925/8 = 14/5 + 21/3, 32 green) agree DECISIONS-vs-audit-R19;
M35 T5 sizes/legs agree DECISIONS-vs-audit (§1a vs T5 text);
Q5 (b) tc>1 prediction consistent with H12 21-valid non-Q1
shape class (no contradiction; instance proof owed Pass0);
Q5 (d) N-corrections SUPERSEDE H2 Q3 rows (41/4->41/3,
91/3-dual, 02-structured->count-type, 09-L0-split — recorded
as corrections, not conflicts); A5 REFUTED (H1 A5 one-hot-8
now s01-sub-context at best, bake-trap recorded); P0-Q1/B1
CLOSED = mechanism-grade (code + R11 still gate the P0);
c19 accept-only vs R10-47 consistent (no growth path);
sanitizer DUT=M34 coherent with unit-933/0 baseline (M35
T4 925/8 = same 933 cells, 8 intended flips); R7 dry-run
DEC_ZERO_ASYM 153 coherent with pre-u6x P0 (staging signal,
not campaign signal); oracle pins 60080c8a vs 5bd4fef5 are
different artifacts (compare-only, no drift claim). Zero
normative deltas; zero live conflicts.
Wall: SPECAPPEND-R8 read-allow only. No lane .c, no port src,
no evidence dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R9 — proof-record addendum (u33-NEGATIVE + u6x-FLUSH7 + audit-R20 + refresh20 + verdict-r16)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). REFRESH21-NOTES.md ABSENT
(ENOENT); REFRESH20 carried as latest triage. Q6-ANSWERS ABSENT (3rd miss).

## H31. Q4a-L0-lane-out rule + non-transfer statement (u33 Task-1; RECORD)

- RULE (lane/triage standing, NOT a new MUST): e00 = L0 lane-OUT. L0 never
  takes COMP. Grounds (FIRST-HAND u33 text): S5.7c no finder; every
  want-arm 0 at e00; M35-T5 e00 RAW n+6 x5 pins; zero e00 COMP path exists
  — cutting one = new level path, not a u33 region. Triple countermand of
  the brief example (u=2/litc=42): (a) architecture, (b) census "Do NOT
  lead with e00 n=43 (lane-out)", (c) triage-R20 "NOT e00-n43 lane-out".
  Applies to ALL 13 Q4a onset rows (e00 uniform-cycle litc==n: u1 21->22
  REPEAT … u2 41->42 MINIMAL-HUF 43B bo11 fo32 … u26 106->107) — none
  usable in-lane. (GAPLOG-u33 L24-35.)
- NON-TRANSFER proof (e00 edge => lane levels): L0 has no matches (S5.7c)
  so L0 litc==n always; at L1/5/9 match parse eats low-u periodic textures
  (Q4b-C3: ALL COMP NON-HUF litc<=12, "low-u never reaches HUF under L5"
  per u33). Q4a uniform-cycle family is low-u => same fate in-lane. The
  e00 RAW/HUF edge is a no-match-parse artifact and does not transfer.
  Cross-level byte reuse (emit e00-shape bytes at L1/5/9) = unmeasured
  cell, wall-forbidden (Q4c litc EXACT-gate off-by-one refuses; H2
  stricter than H1; texture-dependent). (GAPLOG-u33 L36-43.)
- In-lane measured-HUF candidates, ALL unconstructible in-wall (exact
  blocker B1): (i) Q4b-D2 R6/litc14 m1=2 HUF 47B SHARP — level + exact
  input bytes NOT stated in Q4-ANSWERS (probe scripts outside read-allow);
  forged "u8 n60 + trail" != measured cell (EXACT-gate forbids
  extrapolation). (ii) Q4e text240 e01 HUF lit+tok 103B / e00 190B —
  inputs undescribed => unconstructible. (iii) Census footer cells
  (s68-n52 e01 / s05-n56 e05/e09 modes 0x042 litc12) — input bytes in R6
  pools (evidence, forbidden) + footer-only (k-shape underivable) + DUT
  M28c stale (upper bounds only). (iv) Census e00 n=43 mass — lane-out
  (same reject). PICK VERDICT: NO CELL (zero cells simultaneously in-lane
  + measured + constructible). (GAPLOG-u33 L44-58.)
- Grade: RECORD of lane-negative (blocker B1 dominates). Q4/census detail
  SECOND-HAND via u33 cites (Q4-ANSWERS + HUF-CENSUS-R1 + probes unopened
  this round).

## H32. Huffman sequence + first-shape gate (u33 VERDICT; RECORD)

- Emission scope collapses (Task-2 BLOCKED, zero edits deliberate): B1
  no-cell (Task-1) + B2 no-packer (SIX subsystems: S3.7 package-merge +
  quantum + canonical-bitreverse maxlen 10/5 + S3.8 two-level header 11x3b
  meta + 32b bitmap + Kraft1024 x2 + S3.5 batch-40 lane split + S3.3 index
  build + S5.6 byte-exact pads PAD1/PADHI/B-TAB + S5.5 mode tests /
  speculative-HUF + rollback iff bits>=8n + residue; one storm-round blind
  build with ZERO byte-compare vectors = S5.2-forbidden formula-alone
  draft + M31-class defect factory; u31 declined with reasons, precedent
  ZERO enc.c edits) + B3 proof (validity-proof machinery EXISTS for the
  future round — lane HUF decode merge-established R14 E-e00 legs exact,
  u30/u32 black-box link precedent compile-only zero-source-reads;
  byte-IDENTITY unprovable in-wall, S5.5-exact/S5.6-pads leave no legal
  style delta, blind bytes risk M31-class defect the merge battery rejects
  after shipment) + B4 sequencing + owed gating data (triage-R20 queues
  u33 AFTER R19 with packer-core OWN round first per census attack order;
  Q6-owed items gate any emission rule: higher-u onset u>26, C2-vs-C4
  texture = S5.5 bits>=8n per-substream, H1/H2 confound split, R-081
  bisection 11..50 partial). Declined with reasons: bespoke fixed-table
  single-shape emission (M31-class factory + unmeasured input) + L0-COMP
  path (architecture violation + triple-countermanded) +
  packer-without-emission (dead code, unprovable bytes, zero value nonzero
  risk). (GAPLOG-u33 L60-101.)
- No flips/legs/probe claimed (Task-3 NONE; u31 precedent, no probe
  built). Future-round bar re-affirmed unchanged: every flip needs
  lane-decode exact (ret==n + memcmp) + framing/C1-C12/Kraft/TIER/footer/
  bo-identity/walk pins + determinism + cap ladder AND merge-battery oracle
  cross-legs (self + oracle-dec-port + port-dec-oracle + byte-ident; R1/R2-
  ident precedent extends to HUF legs). (GAPLOG-u33 L103-114.)
- Freeze + compile (Tasks-4/5): zero enc.c edits (no decls/arms/routes/
  sections/re-pins); 5735 lines / 206343B = M35-close verbatim
  (SECOND-HAND size via M35 record — DECISIONS unopened this round); grep
  u33 = 0 hits; priors frozen by construction (u19/u21/u23/u27/u28/u29/u30/
  u32 + run22/altAB/AABA/p9/o53/o79/sliver/enc0/enc1/bare+e02; u32 Task-4
  golden list stands); no re-proof run (nothing changed; u32 1721/0
  PROVEN-grade + u30 4025/0 + u29 5439/0 + u28 78/78 + u27 7946/0 stand).
  `cc -std=c11 -Wall -Wextra -fsyntax-only + -c` PASS zero warnings,
  observed. (GAPLOG-u33 L115-133.)
- SEQUENCE (re-confirmed, RECORD): (1) R19 TC2 census post-M35, runnable
  NOW, precedes all Huffman work; (2) packer-core round (S3.7+S3.8-header+
  S3.5+S3.3+S5.6+S5.5-tests/rollback/residue, VERDICT vs R-081 vectors at
  merge battery); (3) Q6 round (higher-u onset, C2-vs-C4 texture mechanism,
  H1/H2 split, R-081 bisection completion, tag-11 round-2 — the emission
  gating data); (4) THEN first shape: smallest winning in-lane lit-only
  with constructible input (census nominates e01/e05/e09 n52..64 class once
  input bytes wall-legible); (5) unchanged: e00-E1 (L0-COMP ticket, H33),
  seq/text general (scheduler + HUF), U23-TOKREPEAT + rem<9 analogs
  (sibling), p33+ U18-PMAX, R-002/R-100/R-011/R-116. (GAPLOG-u33 L153-164 +
  REFRESH20 L284-286 + MAILBOX-#26 L1031.)
- VERDICT: u33-HUF-A CLEAN NEGATIVE. "A clean negative beats a M31-class
  defect." (GAPLOG-u33 L134-166.)

## H33. L0-COMP ticket pointer (decision OWED, not made; RECORD)

- Question (coordinator-owned, OPEN): does L0 ever take COMP (new level
  path), or does e00-E1 stay permanently lane-out? Blocks: e00-E1 mass +
  all 13 Q4a edges (unusable in-lane until decided). u33 declines to cut
  the path (architecture violation, not a u33 region). (MAILBOX-#26
  L1033-1036 + GAPLOG-u33 L162.)
- Evidence in-wall (both directions, no ruling): FOR lane-out: S5.7c
  no-finder + every want-arm 0 at e00 + M35-T5 e00-RAW pins x5 (SECOND-HAND
  sizes via M35 record). FOR eventual COMP path: census e00-n43 HUF mass +
  Q4a MINIMAL-HUF (u=2,n=42) 43B (SECOND-HAND via u33/census cites).
  (MAILBOX-#26 L1035.)
- Options (NO default assumed): (A) L0 stays RAW-only -> e00-E1 closed-
  wontfix, cite ticket; (B) authorize L0-COMP path as OWN round (design +
  gates + proof, NOT inside HUF-A). Ticket OPEN. This appendix records the
  ticket; it does NOT decide it. (MAILBOX-#26 L1036.)

## H34. u6x-FLUSH7 H1/H2 record + reconcile flags (LANE-CODE, proof owed a6)

- HUNK1 Q1-51B pre-gate (lz_u6v_q1_gate, after shape-absent early-ret
  ~L538): arm iff L0[4] even-nonzero + L0[5]==00 + L0[6] pow2 else SKIP
  (fail-open). 59/75 untouched. c19 untouched. u6w-priors untouched.
  (GAPLOG-u6x FLUSH7 L34.)
- HUNK2 B1 modes-narrow (lz_u6v_b1_gate, after cnt3==0 ~L703): arm iff all
  4 mode lanes ==0 (P1 all-RAW run evidence) else SKIP. Subsumes no-mode2
  check (kept, harmless). R10R1 modes~0x40 lane-nonzero -> SKIP.
  (GAPLOG-u6x FLUSH7 L35.)
- Compile + smoke (code-only attempt-5): `cc -std=c11 -Wall -Wextra
  -fsyntax-only -I../portrepo/include lzmesh_dec.c` CLEAN zero warnings
  (build -I only, never read — no port .c/evidence contact). Smoke
  (flush7_smoke.c, minted gate-level, no evidence): V1 R10R1-analog B1
  (ds31 bo=fo15 modes0x40 tokCA L0) -> ACCEPT ret1; V2 REV8-Nkill-analog Q1
  (s01 L0 b4=02/b5=00/b6=10/b8=02, N=0 vs 1) -> REFUSE ret0. SMOKE PASS,
  build -Wall -Wextra clean. Old-path by inspection: V1 pre-hunk tok-arms
  + L0-outside-[27,28] -> FAIL, hunk flips ACCEPT; V2 pre-gate arms (sig
  intact), A1 exactly-N refuses. (GAPLOG-u6x FLUSH7 L36-38.)
- Gaps owed attempt-6 (in-file): full 47/47 lane proof + REV-8 8/8 +
  o79-shape + L0cap-class + 422-mut spot + 59/75 L0-ctx OPEN (HUNK1
  51B-only) + B1 all-RAW strictness vs true-P1-modes (fail-open safe,
  mut-sample must confirm no B1-cover loss) + footer/modes layout unread
  (wall) so P1-modes==all-RAW is ASSUMPTION, flagged. (GAPLOG-u6x FLUSH7
  L39-40.)
- FLUSH8 partial (attempt-6 wall-proof, in-file 3 lines): WALL =
  GAPLOG(F7) + added_r10.log + FUZZDEC-R10.md only; no search/repros/
  vectors/port-.c/H-reads/dec.c-reads (build-only); real-byte batches
  BLOCKED => minted gate-level analogs from allowed-file data only;
  proof-only, zero code edits. B0 freeze+compile: -fsyntax-only CLEAN zero
  warnings + full -c OBJ_OK; gates static (nm t lz_u6v_q1_gate/b1_gate) =>
  unity-include harness; pub lzmesh_decode/scratch_size/decoded_size; a6
  zero dec.c edits => c19/u6w-priors untouched-by-a6; a5 containment per F7
  (not re-verified, wall). (GAPLOG-u6x FLUSH8 L41-43, file ends mid-B0 —
  remainder owed.)
- 4 RECONCILE FLAGS (Q5 vs FLUSH7, SECOND-HAND Q5 via audit-R20/H24 +
  MAILBOX-#26 — Q5-ANSWERS unopened this round; resolve before/at a6):
  (i) HUNK2 modes-first vs Q5(b) tc==1+tok-pattern+L-form (R20: Q5
  SUPERSEDES modes-first); footer/modes UNREAD -> all-RAW ASSUMPTION.
  (ii) HUNK1 51B-only s01-signature vs Q5(a) ctx tables (59/75 Q5-FILLABLE
  per R20, GAP-1 caveat: 09-led-59B unprobed -> SKIP-unknown there).
  (iii) GAP-2: B1 tok-pattern/L-form unpinned pre-hunk -> pin from P1+(b)
  edges BEFORE further hunks. (iv) audit-R20 L0[6]-boundary probe (~30
  cells <60 decodes o5.py) owed pre-hunk — HUNK1 bakes L0[6]-pow2 for all
  09-led ctx, exactly the flagged extrapolation (Q5 A5 REFUTED one-hot-8
  with NONZERO-FULL at s01ctx-n100 only; open-1/open-3/open-6 cluster on
  09-led non-s01). (MAILBOX-#26 L1042 + audit-R20 L46-49/L193-211.)
- Pre-gates Pass0 (259 e00, no build) + R16-probe (<50 QA blobs) STILL
  UNRUN — urgency CRITICAL (code cut without them). a6 owed: 47/47 ACCEPT
  + REV-8 8/8 refused + o79-shape + L0cap-class + 422-mut spot (must confirm
  no B1-cover loss) + freeze + compile -> VERDICT-or-partial. (MAILBOX-#26
  L1043.)
- Grade: LANE-CODE (2 hunks cut, compile clean, 2-vector smoke green; full
  proof owed). Not merge-grade, not battery-grade.

## H35. audit-R20 wording rule + r20-cut + verdict-r16/refresh20 record (RECORD)

- WORDING RULE (label hygiene, RECORD — use in all spec citations): (a)
  P0-Q1/B1 "CLOSED" -> "tables/mechanism closed, attribution PREDICTED
  (Pass0/R11 close owed)". Mechanism-PROBED UPHELD (fold faithful to Q5);
  attribution rests on log-derived census (vectors NOT read) + oracle-
  native equivalents (every base RT-verified, NOT true R10 bytes);
  true-bytes census = Q5-open-5 = Pass0 lane; schedule honest, LABEL was
  not. Tables PROVEN-grade (oracle-direct n=750+1046+512 subleg decodes).
  (b) P0-B1 same correction (mechanism closed, prediction OPEN; single
  multitok family detailed sp3A-n512-35B, breadth on probe counts 324
  minted). (c) P0-exclusion CLOSED stands (B2-NO small-n empirical; B3-NO
  B1-side STRUCTURAL parse-proof; Q1-side live-but-passing). (d)
  REV8-predicate ANSWERED (not closed) — keyed conjunction + impossibility
  proof match Q5(e); 59/75 N-checks ctx-keying rides (a) tables; re-close
  at R11 is proof. (Audit-R20 L12-76.)
- r20-cut 7->5+2 (RECORD): refresh20 5/7 UPHELD (M35-closed counts match
  L1286-1375; AUDIT-R19-fold; SANITIZER-fold-as-fold; STAGE-R7-fold
  consistent-second-hand 60080c8a/5432/1586/153/112/300.8s + "SHRINK
  visible" never-cite-as-result; MAILBOX-#22+#23 match tail; TESTLANE-GREEN
  non-fold independently verified — M35 record ends flips-owed, zero re-pin
  entry in L1300-1375). 2 DOWNGRADED -> time-bounded notes: Q6-absent +
  REFRESH16-absent (absence-of-file != close, audit-R19 T3b precedent;
  content true at fold). No content falsified. (Audit-R20 L77-122.)
- Sanitizer standing (RECORD): GO-M34 UPHELD on DUT (enc f3b2fbd1 5158 +
  dec f1997067 1751); transfer to M35 REFUSED -> GO-M34-STALE. Unsanitized
  delta ~566-line u32 + 16-line c19 on accept path (attacker-influenced
  length bytes incl escape-31 full-u32) with ZERO sanitizer executions;
  "accept-only" = direction proof, NOT memory-safety proof. Re-run owed
  PRE-M36 (SHARPENED vs triage post-M35/M36 window; cheap; de-risks c19
  before u6x stacks beside it). F1 re-triage at re-run (M34-DUT,
  persistence unknown — don't carry "low" blindly). Corpus 2082 adequate
  for crash-finding, not correctness — no overclaim UPHELD. Never cite
  sanitizer-GO for M35. (Audit-R20 L123-156.)
- SPECAPPEND-R8 second-hand audit (RECORD): marks HONEST (2 marked both
  genuinely second-hand; 6 direct verified/consistent). testlane-green line
  HONEST, claim UNPROVEN -> RED-ON-PINS STANDS (missing DECISIONS record;
  coordinator-inline note raises corroboration count but does NOT repair
  record; never cite green). Triage non-fold of testlane-green UPHELD
  (absence verified). (Audit-R20 L157-190.)
- Refresh20 record (triage, FIRST-HAND): 7 closes filed + R19->R20 bundle;
  P0 UPDATED (FLUSH6-file vs brief-a4 gap flagged; Q5-consumption
  owed-if-not-done; u6x-first RE-WORDED; R11 critical path; R19 UNBLOCKED
  runnable); M35 CLOSED / M36 sole-pending (T5 mandatories + c19a/c19b
  extensions) / testlane-8pin NEW cheapest-close RED-ON-PINS / R19 runnable
  / R11 post-M36 / R7 staged+re-stage / Q6-owed NEW (Q5-open-1-6 + Q4b+) /
  u33-queued (packer-core first, then lit-only n52..64, after R19); open 26
  (1 P0 + 1 P1 ZA-415 + 2 split-deciders + 1 intake + 2 audit-owed + 5
  enc-docket + 1 test-pins + 1 M36 + R20-bundle + models + batch-7). Full
  reruns 1-24 + traps carried (see REFRESH20 L189-388). Audit-R20 downgrade
  applied above (r20-cut 5+2). (REFRESH20 L16-388.)
- Verdict-r16 record (FIRST-HAND): 8/21 hard-GREEN (G1/G3/G4-STALE/G7/G9/
  G10/G13/G15 + wall/iOS); ONE flip G2 GO->RED-ON-PINS (M35-T4 925/8
  intended-flips oracle-CONFIRMED code, test-owned, cheapest close, zero
  code risk; R10-blindness carries); G4 GO-STALE APPLIED (audit-R18 T2;
  corpus PROVEN-blind TC1/TC2+Q1/B1, re-baseline owed R7); G6/G8 UP in
  red/partial; G12/G17/G19 UP in red; G16 HOLDS narrow red (c19-sub closed;
  u6x pre-code at grade — now FLUSH7, re-grade owed); G21 DOWN in red
  (4-rounds-stale); ~95% HOLD (dec96 HOLD / enc93 UP-1 / ver94 HOLD / pub55
  UP-1); blockers ranked u6x > M36 > R11 > pins > T5-replay > R19 > R7 >
  wrap > packer-core > pins-batch; cheapest closes pins > s313-zero >
  Q5-ingest > Pass0/R16 > G4-tag (DONE) > u6x > R11 > replay > R19 > R7 >
  wrap > Q6. (REFRESH16 L20-56.)

## H36. Open-register updates (SPECAPPEND-R9)

- O-H35 M36 dec-u6x merge-pending (post-u6x-VERDICT; sole pending): Q1
  ctx-narrow per Q5(a)+(d) + B1 re-gate per Q5(b) + predicate per Q5(e);
  o79-guard TRUE-79B self+cross + tag-11-shape legs + REV-8 re-close
  MANDATORY at T5 (M31 lesson); q1-gate pin review; c19a/c19b extension
  legs cheap-queue (escape-31 point + explicit tag-11 forges). Sanitizer
  re-run PRE-M36 per audit-R20 (not post). (Refresh20 + audit-R20 +
  MAILBOX-#26.)
- O-H36 R11 post-M36(u6x) CRITICAL PATH (unrun): 0-new-rows gate + R10R1/
  R10R3 regression + REV-8 8/8 re-close + 422-mut triage + R9R1/R9R2
  lineage; same pools/seeds/pinned oracle; R10 DUT=M33; M35 lands first.
  Decides P0-close. Never cite as post-M35. (Refresh20 + MAILBOX-#26.)
- O-H37 R7-run STAGED post-clean-dec (M36): re-stage MANDATORY (rebuild +
  re-freeze + re-pin + re-smoke + rm dry-run shards + re-point probe.py
  PORT); then 11-slice campaign (E1 drop u27+u29+u30+u32 + TC1/TC2 flips +
  E2b-640/E2c-108 HEAD + TRAIL 96 + g2b growth + E2a hold; decode-0 MUST
  hold = Q1/B1 safety re-gate; s313 Adv-0 holds). R7-on-M35 = enc-census-
  only FLAG, not campaign. (Refresh20 + H28 + MAILBOX-#26.)
- O-H38 Q6 round owed (3rd consecutive miss; Q6-ANSWERS ENOENT): Q5-open-
  1-6 (T=0-outside, S7-L0[8]-FULL iff 0214-gated, 09-led-59B, 01-led-N7,
  true-R10-bytes via Pass0-lane, L0[6]-boundary) + Q4b+ (higher-u onset
  u>26, C2-vs-C4 S5.5 texture, L4 basis, H1/H2 split, outpos-shift, abc-pin,
  59B/75B multi-ctx, R-081 bisection 11..50, tag-11 round-2). Gates HUF
  emission (u33-B4) + HUNK1-ctx choices. (MAILBOX-#26 + u33 + refresh20.)
- O-H39 packer-core round queued post-R19 (census attack order): six
  subsystems (S3.7+S3.8-header+S3.5+S3.3+S5.6+S5.5-tests/rollback/residue),
  VERDICT vs R-081 vectors at merge battery; then first shape e01/e05/e09
  n52..64 once wall-legible (NOT e00-n43 lane-out). (u33 VERDICT +
  refresh20 + MAILBOX-#26.)
- O-H40 L0-COMP ticket OPEN coordinator-owned (decision OWED, not made):
  (A) L0 stays RAW-only -> e00-E1 wontfix, or (B) authorize L0-COMP path as
  own round. Blocks e00-E1 mass + 13 Q4a edges. See H33. (MAILBOX-#26 +
  u33.)
- O-H41 R19 TC2 census post-M35 (runnable NOW, unrun; COMPVERIFY-R19
  ENOENT): TC1-style flips? R-class legs? 0-other-rows vs R18 M34-frozen
  (132-flip + TRAIL/R12CD pins)? Precedes all Huffman work. (Refresh20 +
  u33 + MAILBOX-#26.)
- O-H42 testlane 8-pin flips owed (RED-ON-PINS; cheapest close): m24-u6q-dec
  5 ->accept-exact + m26-shaper12b-veto 3 ->COMP-exact -> G2 re-green
  925/8->green; 2nd absence verification (audit-R20 Task-2/Task-4);
  coordinator-inline note repairs nothing. Never cite 933/0-green
  (M34-baseline stale). (Refresh20 + audit-R20 + MAILBOX-#26.)
- Status flips vs R8 register: O-H28 u6x-code -> FLUSH7 CUT (HUNK1/HUNK2
  landed lane-side, compile+smoke green; proof owed a6 + 4 reconcile flags
  + Pass0/R16 CRITICAL); O-H29 M36 carries -> O-H35 (adds sanitizer-pre-M36
  sharpen); O-H30 R11 carries -> O-H36; O-H31 R7 carries -> O-H37; O-H32 R19
  carries -> O-H41 (still runnable, still unrun); O-H33 Q6 carries -> O-H38
  (3rd miss); O-H34 testlane carries -> O-H42 (RED-ON-PINS re-confirmed);
  O-H12/O-H13 over-fire wording-DOWNGRADED (mechanism closed, attribution
  predicted — H35 rule); O-H14 R16-probe still owed COMPLEMENTARY
  (CRITICAL pre-hunk); O-H26 T5-replay carries EXTENDED (TC1 + TC2/B2 +
  escape-31/tag-11/sweep extensions); O-H27 G4-stale CLOSED (APPLIED
  verdict-r16); O-H21 Q5-owed stays CLOSED (Q5 FILED); O-H22/O-H23
  closed-out (u6x-reads done, M35 closed); O-H3/O-H4/O-H5/O-H8/O-H9
  unchanged (STANDS: U10-CNT / Huffman frontier / u32-outpos-shift /
  primes-BLOCKED / #53/#58 merge-proof-only — R16 + R20 run no wrap probes
  either); O-H19 s313 CLOSED stands (ZERO action).

## H37. Consistency ledger (SPECAPPEND-R9)

FIRST-HAND (read this session, lines verified):
- H31 L0-lane-out + non-transfer + B1 unconstructible: GAPLOG-u33 Task-1
  L12-58.
- H32 B2/B3/B4 + no-flips bar + freeze/compile + sequence + VERDICT:
  GAPLOG-u33 Tasks 2-5 + VERDICT L60-166.
- H33 L0-COMP ticket question/evidence/options: MAILBOX-#26 L1033-1036 +
  GAPLOG-u33 L162.
- H34 HUNK1/HUNK2 + compile/smoke + gaps + FLUSH8-B0: GAPLOG-u6x FLUSH7-8
  L33-43.
- H34 reconcile flags (i)-(iv) + Pass0/R16-critical + a6-owed: MAILBOX-#26
  L1042-1043 + audit-R20 L46-49/L193-211.
- H35 wording rule + GAP-1/GAP-2: audit-R20 Task-1 L10-76.
- H35 r20-cut + sanitizer + R8-audit + L0[6]-probe: audit-R20 Tasks 2-5
  L77-234.
- H35 refresh20 closes/counts/rank/reruns/traps: REFRESH20 L16-388.
- H35 verdict-r16 gates/percent/blockers/closes: REFRESH16 Flush 1-4 L6-56.
- H36 M36/R11/R7/Q6/packer/L0-COMP/R19/testlane: refresh20 + audit-R20 +
  MAILBOX-#26 (lines above).
- AMENDLOG-R8 base + APPENDIX-H H24-H30 base: AMENDLOG L716-808 +
  APPENDIX-H L1236-1641 (read as base, not re-folded).
- MAILBOX context: #25 L968-1019 + #26 L1020-1081.
- REFRESH21 ENOENT; Q6-ANSWERS ENOENT (failed read + u33 L21 +
  MAILBOX-#26 L1059).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via AMENDLOG +
  GAPLOG/audit cites (SPECFINAL-v2.md body unopened).
- Q5-ANSWERS (a)-(e) detail + subleg counts + OPEN-6: via audit-R20 +
  H24/H25 + refresh20/MAILBOX (Q5 file unopened this round).
- Q4-ANSWERS Q4a/Q4b/Q4c/Q4d/Q4e + H1/H2 + R-081 edges + tag-11 +
  EXACT-gate: via u33 Task-1/VERDICT cites (Q4 file + probes unopened).
- HUF-CENSUS-R1 counts/bands/shapes/attack order + R6 pools + s68/s05
  cells: via u33 + refresh20 cites (census + pools unopened; pools =
  evidence, forbidden).
- P1-ANSWERS Q1/Q2/B1/B2/B3 + B1-range + tok-pattern: via u33/u6x/audit
  cites (P1 file unopened).
- FUZZDEC-R10 campaign + added_r10.log/txt + R10R1/R10R3 true bytes +
  259-e00/21-valid rows: via u6x-FLUSH6/FLUSH8 + audit-R20 cites (fuzzdec +
  vectors unopened).
- DECISIONS M35 (T1-T6, sizes, 925/8, 178/178, 5735/206343B, 1767): via
  refresh20 + audit-R20 + MAILBOX (DECISIONS unopened this round).
- R18/R19/COMPVERIFY + 132-flip/TRAIL/R12CD pins: via refresh20/MAILBOX
  (compverify unopened).
- SANITIZER-R1 + STAGE-R7 detail (933/0, 2082, 60080c8a, 5432/1586/153):
  via refresh20 + audit-R20 (files unopened this round).
- M33/M34 merge detail + u30/u32 lane logs + 1721/0 + FLUSH4/FLUSH6: via
  H15/H19/H20 + audit-R20 (GAPLOGs/DECISIONS unopened).
- IOS-R2/R3 + PERFMUST-R4/R5 detail: via refresh20/MAILBOX (files unopened;
  R5 + IOS-R3 ENOENT/no-artifact).
- OPEN-FIXES rows + REFRESH19 detail: via refresh20/audit restatements
  (unopened this round).
CONSISTENCY CHECK (existing artifacts only): u33 zero-edit freeze
(5735/206343B, grep 0) agrees M35-close sizes via refresh20/audit-R20/
MAILBOX (SECOND-HAND M35 — no contradiction; direct DECISIONS check owed
to merger, not spec); u33 L0-lane-out (S5.7c no-finder + want-0 + e00-RAW
pins) coherent with census/triage NOT-e00 attack order (three sources
agree; no live conflict); u33 non-transfer (L0 litc==n vs Q4b-C3
match-eats) internally coherent; Q4 detail SECOND-HAND — no contradiction
assertable beyond u33 text; u33 sequence R19->packer-core->Q6->n52..64
agrees refresh20 u33-queue + MAILBOX-#26 plan (three sources agree);
L0-COMP ticket OPEN coherent with sequence (e00-E1 blocked, no default
assumed; no decision made here); u6x FLUSH7 HUNK1 L0[6]-pow2 vs Q5 A5
NONZERO (s01ctx-n100) = FLAGGED TENSION (audit-R20 L0[6]-boundary probe
owed pre-hunk; not a conflict — probe decides ctx boundary before bake);
HUNK2 modes-first vs Q5(b) tc==1 = SUPERSEDED per R20/MAILBOX (flag, not
conflict; reconcile at a6); HUNK1 51B-only vs Q5(a) 59/75-FILLABLE + GAP-1
partial-fill = FLAG (SKIP-unknown in 09-led-59B; safe direction); GAP-2
tok-pattern/L-form unpinned = owed pin, not contradiction; Pass0/R16 unrun
vs HUNK1-cut = process FLAG (CRITICAL, code exists without pre-gates; a6
must run before further hunks if editable); FLUSH8-B0 compile-clean
coherent with FLUSH7 compile-clean (no drift; file ends mid-B0 — remainder
owed, not a gap in claim); audit-R20 r20-cut 5+2 vs refresh20 7 closes =
applied downgrade (no content falsified; counts agree 7->5+2); GO-M34-STALE
vs refresh20 post-M35/M36 window = sharpened (sooner, not contradictory);
testlane RED-ON-PINS vs R8 second-hand = re-confirmed (2nd absence
verification agrees; no contradiction); verdict-r16 8/21 vs MAILBOX-#26
carry = agree (G2 flip + G4-stale + ~95% HOLD restated zero-delta); Q6-
absent 3rd miss vs u33 Q6-owed = agree (q6/ FLUSH1-2 + probes only, outside
read-allow); REFRESH21 ENOENT vs brief L0-COMP-ticket pointer = ticket
sourced from MAILBOX-#26 + u33 instead (no gap). Zero normative deltas;
zero live conflicts (flags are owed probes/reconciles, not contradictions).
Wall: SPECAPPEND-R9 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R10 — proof-record addendum (Q6 + R19 + audit-R21 + refresh21 + perf-R5 + packer-R1)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). REFRESH22-NOTES.md ABSENT
(ENOENT); REFRESH21 carried as latest triage. MAILBOX-#27 PARTIAL-STALE
on 3 points (audit-R21 FULL Tasks 1-6 not Task-1-only; pack1 Task-1 FILED
not ENOENT; perf-R5 FILED not owed — all landed HERE).

## H38. Q6 R-081 edges + text minima (ORACLE-GRADE; labels audit-downgraded)

ORACLE-ONLY batch (fresh o6.py harness, zero prior-rig reads claimed;
2374/6000 decodes: smoke 13 + q6a 1049 + q6b 300 + q6c 389 + q6c2 279 +
q6d 75 + q6e 264 + q6e2 5; enc uncounted per Q3 precedent; 0 crash/
timeout/partial/nondet incl D1-island re-run identical). e00 parity
repro CONFIRMS harness (u8 n65 RAW71 / n66 HUF67 = Q4a exact).
(Q6-ANSWERS L1-17.)

- (a) R-081 per-u edges at e01/e05/e09 (ANSWERED, NOT the e00 table):
  uniform-cycle-u texture (Q4a-identical). e01 == e05 == e09
  BYTE-IDENTICAL on all 24 cells (edges + shapes + trails; L1==L5==L9
  on periodic per S5.7.b). Single-match parse (tc=1 dc=1 litc=u),
  lit-RAW (m1=0). RAW->COMP SHARP, bisected 1-step:

| u | last RAW n/B | first COMP n/B | first-COMP shape (all 3 sels) |
| 1 | 21/27 | 22/23 | m0049 tc1 lc1 lic1 dc0 bo12 fo12 (REPEAT) |
| 2 | 22/28 | 23/24 | m0208 tc1 lc0 lic2 dc1 bo13 fo13 |
| 4 | 25/31 | 26/27 | m0248 tc1 lc1 lic4 dc1 bo16 fo16 |
| 6 | 27/33 | 28/29 | m0248 lic6 bo18 fo18 |
| 8 | 29/35 | 30/31 | m0248 lic8 bo20 fo20 |
| 11 | 37/43 | 38/39 | m0248 lic11 bo23 fo28 |
| 14 | 40/46 | 41/42 | m0248 lic14 bo26 fo31 |
| 26 | 52/58 | 53/54 | m0248 lic26 bo38 fo43 |

  first-HUF: NONE <=4000 in ANY cell (coarse 8..608 + 800/1200/2000/4000
  extension, all COMP non-HUF). Audit DOWNGRADE (Task-1): coarse grid can
  step over narrow islands (same batch finds u14 75..78 + lane holes
  @64/@68/@70) — cite as "no HUF on sampled grid <=4000", never "Periodic
  never HUFs"; dense-sweep proof owed (H41 experiment). Extends Q4b-C3
  (n60/100) to n<=4000, u<=26, 3 sels. R-081 DATUM (STANDS, positive
  attestation): lit-RAW holds at litc=14 AND litc=26 here (q6a-u14/u26
  m1=0) while litc=14 is HUF in D2/D3 — counts alone never gate lit-HUF.
  Rule: at L1/L5/L9 the periodic per-u table is RAW->COMP(non-HUF) only;
  HUF edges there live on match-defeating textures. (Q6 L18-42; audit
  Task-1 L17-31.)
- (b) text-shape classes (ANSWERED; min 76B; L1 beats L5 on lorem):
  minted in-q6 deterministic (T1 letters-u27, T3 bytes-u256 seeds 7/99,
  T2 word-cycle, T4 lorem). All flips RAW->HUF DIRECT (D5 gap windows
  105..113 / 73..74 / 73..83 / 105..109 pure RAW, no COMP):

| tex | e01 firstHUF | e05 firstHUF | e09 |
| T1 | 114/115B m004a tc1 lc1 lic114 dc0 bo11 fo104 | SAME | SAME |
| T3 | none<=264 (ALL RAW, both seeds) | none | none |
| T2 | 75/76B m024a tc1 lc1 lic45 dc1 bo12 fo65 | 75/76B m0002 tc2 lc2 lic41 dc2 bo15 fo65 | =e05 |
| T4 | 84/85B m004a tc1 lc1 lic84 dc0 (L1 zero-match) | 110/109B m0002 tc8 lc6 lic87 dc7 bo30 fo98 | =e05 |

  e05==e09 byte-identical everywhere again; e01==e05==09 on random, differs
  on structured text (parse). e01 HUFs EARLIER than e05 on lorem (84 vs
  110): L1 match-miss leaves pure-lit run (lic==n, dc0) so HUF amortizes
  sooner; L5's 8 matches shrink the lit leg and DELAY lit-HUF.
  "Match-finding delays lit-HUF onset" = INFERENCE (PROBED-not-PROVEN,
  count-supported, honestly presented). Minimal text-bearing ACCEPTED HUF:
  T2 word-cycle n=75, 76B, all sels (min-over-4-textures, fine as stated).
  T3 max-entropy u256: RAW at ALL probed n<=1200 (264 + 400/600/800/1200,
  all sels/seeds; D4 12/12 RAW) — audit DOWNGRADE: "permanently RAW" ->
  "RAW at all probed n <=1200 (both seeds); permanence inferred" (entropy
  argument = theory, not measurement). Census "random HUF" = LOW-u random
  (consistent with litc-12 winners n56..62). (Q6 L44-66; audit L33-44.)

## H39. Q6 litc/k-gate + HUF x rep-chain + smallest-HUF goldens

- (c) litc-threshold sweep at fixed u (ANSWERED; curve + k-gate): C1 e00
  fine sweep (litc==n): u2 HUF@42 / u5 HUF@58 / u8 HUF@66, sharp 1-step,
  monotonic, match Q4a exactly. u14 NON-MONOTONIC — HUF@75..78, RAW@79..81
  (HOLE), HUF@82+; D1 re-run CONFIRMS deterministic. True first-HUF u14 =
  75/76B (m004a lic75), NOT Q4a's 82 (bisect caught upper edge only;
  TIER-rollback oscillation at amortization boundary). Q4a CORRECTION: u14
  row only (75, island 75..78, hole 79..81, upper 82); D2 all other Q4a u's
  CLEAN single edges at Q4a values exactly (u3/u4 @50, u6 @58, u7 @59, u10
  @73, u11 @74, u26 @107) — u14 lone bistable u in 1..26; lesson: single-
  edge bisect ASSUMES monotonicity. C2 novel-trail (ucycle(8,60)+R novel,
  e05): ALL COMP non-HUF R0..R16, m1=0, litc 8..24 — D2-flip NOT reproduced
  with novel trail. C2b/D3 cycling-trail (i%8): R0..R6 COMP (litc..14),
  R7/litc15 -> HUF m0202 47B, R8/litc16 HUF 47B, R9+ match-ABSORBED (m0000
  tc2 lc2 lic8 dc2 39B fixed; litc 16->8, HUF OFF). MECHANISM: lit-leg
  DISTINCT count k (not litc) gates lit-HUF — high-k trail RAW to litc>=24,
  low-k trail HUF at litc15; Q4b-D2 R6/litc14 flip (47B, same TIER point) =
  low-k-trail instance (R6 vs R7 = trail-skew detail). S2.9 live: trail>=9
  matches back, HUF window closes. MECHANISM-PROBED-not-PROVEN (k =
  correlational proxy for unpinned S5.5 bits>=8n accounting; Still-OPEN #3
  admits). Rule for u33/u34: gate lit-HUF on (parse-family, lit-leg k),
  never litc alone. Attested: litc=14 HUF (D2/D3) AND RAW (C2, q6a-u14);
  litc=24 RAW (C2); litc=26 RAW (q6a). litc-threshold gating DEAD.
  (Q6 L68-90; audit L46-59.)
- (d) HUF x rep-chain (ANSWERED; disjoint zones on TESTED families):
  D-leg1 e05 run-cores + novel trail R1..20: 60/60 COMP non-HUF, m1=0
  (A30: R1-2 m0040 tc2 lc1, R3+ m0000 tc2 lc2 lic..21; A30B30: m0040 tc3
  lc2 R1-2, m0000 tc3 lc3 R3+ lic..22; A30X2B12: m0000 tc3 lc3/4 lic..24).
  Rep-chain + novel trail = permanent non-HUF zone on tested shapes
  (high-k lit leg). D-leg2 (T2-HUF m0002 + C2bR5 m0200 bases): m1-strip
  2->0 REFUSE; litc 41->40/42 REFUSE x2; m1-add 0->2 REFUSE — 4/4 refuse
  both directions. D-leg3 (same HUF+match base, dc=2): tc/lc/lic/dc +-1
  8/8 REFUSE — EXACT-gate holds on match-bearing HUF (extends Q4c-H1 dc0).
  ib-low3 (|0x07) -> SAME (tolerance holds on L5-shape). Rule (DOWNGRADED
  breadth): on tested families/bases, Huffman changes nothing about
  TRAIL/TC1/TC2 acceptance — rep parses never emit HUF under trail growth;
  decode-side HUF<->non-HUF mutually exclusive on tested bases. Audit:
  "NOTHING / no cross-verdict exists / mutually exclusive" from 2 forge
  bases + 1 rep family -> "disjoint zones attested, exhaustiveness not";
  Still-OPEN list does NOT carry this caveat — ADD it. (Q6 L92-107;
  audit L61-68.)
- (e) smallest ACCEPTED Huffman emission (ANSWERED; 43B / 63B): overall
  min 43B e00 n=42 — uniform-u2 (Q4a m004a tc1 lc1 lic42 dc0 bo11 fo32)
  AND skewed-u2 k=1..4 AND skewed-u3 k=2..4 (all 43B same shape; skew moves
  u3 onset 50->42 but floor is 42). F2: n41 skewed k1/k2 -> RAW 47B.
  Floor HOLDS over probed families (uniform + skewed u2/u3); audit:
  "global" -> "min over probed families". Single-outlier (41xA+1xB) HUFs
  at n=42. Grid min 63B e01/e05/e09 — LCG-u8 n62, onset EXACT n=62 in all
  6 cells (e01/e05/e09 x s7/s99; RAW@61 F3, HUF@62): m000a tc2 lc2 lic60
  dc0 bo12 fo52 (lit-only HUF, dc0). u12: HUF@74 (75B s99) / @76 e01s7
  (74B) / @80 e05s7 (80B). No non-HUF COMP in E2 grid (direct flips).
  Audit: "lane min 63B" -> "grid min (LCG-u8/u12)" vs census n52/n56
  footer-attested HUFs (benign for u34: golden need only be A winner, not
  THE min; never cite 63B as the lane floor). Oscillation GENERAL:
  post-onset RAW holes e01u8s99@64, e05u8s7@68,70, e05u8s99@64-70 (e01s7
  clean on SAME bytes as e05s7-holed: parse shifts TIER crossings) — 4th
  family after e00-u14 (island/hole/upper + lane holes). u33/u34: gate
  shapes with margin, never at edge. (Q6 L109-124; audit L70-82.)
- GOLDENS (SELF-CONTAINED, wall-legible vectors u33-B1 needed; highest
  value in batch; full bytes FIRST-HAND in Q6 text): u33 GOLDEN TARGET
  e05 LCG-u8 seed7 n62 -> 63B lit-only HUF, RT-OK, reproducible
  (o6.lcg(62,8,7) + enc e05). win63-e05.bin: m=000a tc=2 lc=2 lic=60 dc=0
  bo=12 fo=52 len=63:
  013e0000000c003400c0290c8022000002000000ae34bf0a10671e3abedd009
  c2a0b421d04e6700779bfb3016353053c343304200a00020002003c000000ff
  src62 (62B):
  0406040203050206010105030602050201060604040307020500070102060506
  020204030300000407060405060606000201010705030106020304060506
  e00 floor vector win43-e00.bin (skewed-u2 n42 k1, 41xA+1xB): m=004a
  tc=1 lc=1 lic=42 dc=0 bo=11 fo=32 len=43:
  012a0000000b002000c026090000000002000000010100000800001911110120
  4a00010001002a000000ff
  (Q6 L125-135; audit L79-82.)
- Still-OPEN 6 (owed, not findings): higher-u e00 onset formula (u>26);
  R-081 tok/len/dist edges at e01/e05/e09 (Q6 lit-only; census tokc-11
  tension untouched); exact (k, litc, counts) lit-HUF decision surface
  (Test4 lower edge 11..50 sampled not bisected; multi-distinct threshold
  unpinned); exhaustive sub-43B proof (floor sampled uniform + skewed
  u2/u3); island/oscillation micro-mechanism (which table-cost step crosses
  8n; 4 families attested, step unidentified); u33/u34 packer-side work
  (S3.7+Q4+S3.5+S3.3+S5.6+S5.5 VERDICT vs R-081 incl 63B/43B goldens; merge-
  battery oracle cross-legs). ADD per audit: (d)-exhaustiveness caveat.
  (Q6 L137-150; audit L66-68.) Verdict: u33 UNBLOCKED — lead e05 63B
  lit-only (LCG-u8 s7 n62, dc0 tc2); gate on (family, k) with margin;
  expect oracle oscillation at edges. (Q6 L151-163.)

## H40. TC2/B2 merged statements (R19: PROVEN-port-side / LIVE)

DUT=M35 tree (enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept; enc 5735 lines /
206343B, dec 1767 lines). Fresh scripts (rig.py + 4 probes, round19 dir).
port_cli 859b2255 (109720B, built 12:13) DIFFERS from R18 frozen cee3bfa3
(93048B) — u32+c19 landed, expected. Frozen in bin-freeze/ (cmp-identical
to live). ALL probes vs frozen binary. No source read (build+run only).
No commits. WALL = second oracle-less round: NO oracle_probe rig, NO
lane/evidence contact — port binaries + in-allow docs only. Oracle
cross-legs (o_dec_p / p_dec_o / byte-ident) WALL-BLOCKED, not attempted.
Port-side first-hand legs: SELF + GOLDEN-byte + FRAMING-spec + TWIN +
DETERM + PINSEL + e00-RAW + B1-trio + freeze/edge + unit-gate.
Oracle-accepts evidence = M35-T5 178/178 (merge record, oracle live,
SECOND-HAND here). Corpus: 255 TC2 + B2 + 97 durability + unit 933.
0 crashes, 0 nondet (every re-enc identical). (R19 L1-27.)

- Build + unit gate (M35, re-green observed live): `make all` exit 0 zero
  warnings. TIMELINE (test lane active mid-round): M35-T4 record 925/8
  (m24 14/5 + m26-veto 21/3 intended flips) -> R19 first `make unit` stopped
  at m26-veto 21/3 (set -e; m24 already 19/0) -> test lane re-pinned
  m26-shaper12b-veto.c 12:20:03 + rebuilt 12:20:13 (their make, observed via
  mtimes) -> R19 direct full loop 34/34: 933/0 -> `make unit` re-run exit 0:
  933 PASS / 0 FAIL, per-binary EXACTLY M33/M34 baseline. Gate GREEN.
  CONFIRMS first-hand the AMENDLOG-R8 brief-reported "testlane re-pin green
  933/0" (second-hand there). m24/m26 pin-flips RE-PINNED (not OWED);
  value-match vs M35 record confirmed black-box in §2/§3 (FLIP 31B tag01 x3
  reproduced; over-long small-u accepts reproduced; test .c unreadable per
  wall). Blind spot carries: no TC1/TC2 pin yet covers short-live/
  r2-live+trail shapes (same class as M28-n39/M32/R18 notes; test-lane
  follow-up). port_cli contract black-box unchanged from R18. (R19 L29-52.)
- TC2 census: PROVEN live port-side (18/18 pins + 126 flips, 0 refutes):
  goldens D1-D5 (GAPLOG-u32 run-structures) + FLIP n31 (M35-T5 [A14,X2,B14,
  Y1]) x e01/e05/e09: sizes EXACT (31/32/36/37/33/31), tag 01, ds==n,
  bo==fo, distc 0, tokc 3 (==nLongLive+1), modes pins EXACT (D1 0x00), D4
  litc 10, term tok 0x40/0x80/0xC0 by R + lentail R-3 (modes-00 full
  lane-split check), SELF-exact 18/18 + PINSEL-ident 6/6 + determ 6/6 + e00
  RAW n+6 + SELF 6/6. D1 lanes x3 identical (lit/tok/len hex measured; esc3
  2-lit INFO-only). Term legs RE-MEASURED on u32 shapes (R16 flag honored
  port-side: R1/R2 ZERO-len + R>=3 [R-3] all SELF-exact). Vetoes 7x3: 15/15
  RAW n+6 + SELF; V-exact COMP 29B (u23-owned, no pin); V-u30shape COMP 29B
  (u30 path intact, disjointness live). 21/21 legs clean. Sweep 216 (L1-4 x
  R1..9 x 2 patterns x 3 sels): 126 flips / 90 RAW — EXACTLY GAPLOG-u32's
  126/126 + 90 veto count, reproduced by independent census. Flip matrix
  (both patterns identical): L1/L2 R1-6 COMP / R7-9 RAW; L3 R1-5 / R6-9; L4
  R1-4 / R5-9 (litc<=10 trivial-HUF veto boundary, live_lits 4/4/5/6).
  EVERY flip framing + counts + SELF-exact; every veto RAW n+6 + SELF;
  PINSEL mixed-tag 0. (R19 L54-79.) Label per audit-R18 rule (H18): goldens
  oracle-recorded via M35-T5 single-source, sweep oracle-owed — never cite
  unqualified, never as S5.2.
- B2 census: LIVE (6/6 replicas + 13/13 twins) + P0 HOLDS: property (P1-B2 +
  S3.10 decode-through + GAPLOG-c19b): 5B over-long (FF + u32le u, u<=254)
  MUST decode identically to the 1B short form. First-hand port-side
  (42/42): 6/6 native-u replicas accept byte-exact (first len extra ->
  over-long with u==native: D1-D5 + FLIP, u=0x14/0x14/0x0a/0x14/0x14/0x04,
  all in old u6q refuse range; pre-flip direction record-carried M35-T4 m24
  14/5 + FLUSH4 white-box 255x3 FAIL->OK); 13/13 twin pairs identical
  (over-long(u) vs 1B-twin(u), u=0..27+254 on D1-pos0: 3 accept-pairs u=18/
  19/20 45B outputs, u=20 == D1 exact + 10 both-refuse pairs = structural
  checks fire identically through 5B form, no fail-open; u=254 boundary
  incl); u>=255 floors refuse INFO (mc-overrun structural); B1 trio
  re-proven (L=96 accept-exact, L=95/125 refuse). Escape coverage: black-box
  pins rep-7 escape site (G_OVL mc=7+20=27) + first-extra breadth over 6
  shapes; full escape{3,7,31}xu matrix = FLUSH4 white-box carried
  (6757/4461). FLAG-c19a (escape-31 merge-side point unlisted) + FLAG-c19b
  (tag-11 explicit legs implicit-only) CARRIED. P0-non-growth HOLDS
  port-side (zero accept->refuse anywhere: all unit refuse-pins green,
  trunc/badEND/garbage refuse, prior COMP spots accept+self, twin both-
  refuse pairs prove no fail-open, c19 accept-only by construction + twin
  1B path M33-identical). Findings lane-owned, NOT c19, NOT refutes: F1
  B1-interior (L=97..124 REFUSE port-side vs P1-rule oracle-clamp [96,124];
  full edge map 94..131 ONLY 96 accepts; KNOWN u6v replay-widen/clamp GAP,
  M33-inherited, c19-unreachable 1B path; oracle adjudication owed at
  wall-lift) + F2 mc-window (D1-pos0 accepts mc 25/26/27 on BOTH forms,
  M33-inherited 1B-path leniency, twin agrees bit-for-bit; oracle-precision
  UNKNOWN wall-blocked). (R19 L81-129.)
- Durability: TC1/TRAIL/R12CD HOLDS, 0-flip (qualified): freeze battery 9/9
  sizes EXACT + SELF (run22 23 / altAB23 24 / u19n24 25 / u28n39 32 / AABA100
  28 / o53 53B / o79 79B / sliver16394 41B / p9n100 38B; o79-guard re-proven
  port-side for c19: 79B + SELF-exact, ds1=16385 fo1=16 modes 0x9 all three);
  enc0/enc1 7B RAW + SELF x2; CLI invalid rc10 5/5. TRAIL: T0 [A9,B9,C9,Y1]
  28B x3 + PINSEL + SELF (certain input); T2/T4 reconstructions match
  (28/27 x3 + SELF); T1/T3/T5/T9 mismatches = INPUT-GAP (GAPLOG-u29 out of
  wall), all SELF-exact, not flips; A30+R1..9 COMP ladder 25..34 + SELF
  (R18 range holds); RUN22+R1/N24+R1 RAW + SELF (TIER holds). R12CD-family:
  wide-gap exact-end COMP 28B + framing + SELF x3; REM9-r8/r9 COMP 28B + SELF
  x3 (u23-owned fires on interior-r2 exact-end — direction INFO, no
  contradiction vs R18 u27-context vetoes); lane-exact inputs out-of-wall;
  unit-carried 39 pins green. TC1 C1-C6: inputs out-of-wall; durability via
  (a) structural no-steal (M35 enc diff = u32 additive-LAST; u30 shapes
  n2==0 -> u32_want==0 by construction), (b) unit 933/0, (c) freeze + TRAIL
  + proxy 0-flip, (d) V-u30shape COMP 29B live. Ledger: 201 enc-emission COMP
  events ALL SELF-exact (TC2 150 + B2 6 + durability 45) + 13 twin-pairs
  identical + B1 trio + 90 TC2-veto RAW + edge/CLI legs, ALL exact;
  determinism every re-enc identical; 0 failures -> no REFUTE. Primes
  BLOCKED (r0l/r3c/x8vo ZERO hits in every in-allow read this round;
  port-side proxy reported, NOT substitute; NEED shape bytes or claim-set
  pointer). Residual gaps lane-owned (enc: TC1/TRAIL/R12CD inputs, multi-r2,
  blocked-live, R>=10/HUF, Huffman lane, seq/text, TOKREPEAT/rem<9, PMAX, G8,
  p31e01; dec: F1/F2, c19a/c19b, ZA-415, (floor,cap); tests: TC1/TC2 pins;
  battery: E1 re-baseline 258 sweep idents, T5-replay, TRAIL/R12CD re-compare,
  R6/R7 reruns). R18->R19 delta: TC1 PROVEN-live -> HOLDS-durable; TC2 OPEN
  -> PROVEN-live port-side; B2 HELD-no-verdict -> LIVE port-side; TRAIL
  HOLDS; R12CD HOLDS-family; m24/m26 RE-PINNED; unit 933/0 green; corpus
  201/201 SELF-exact + 13/13 twins; refutes 0. (R19 L131-236.)

## H41. audit-R21 UPHELD record (Q6/u33 cross-verification; Tasks 1-6)

Scope: (1) Q6 rigor per-answer; (2) Q6<->u33 consistency; (3) Q6<->census
reconciliation; (4) u34-attack validity; (5) ONE refutation experiment.
Method: read_file ONLY (Q6-ANSWERS, GAPLOG-u33, Q4-ANSWERS, HUF-CENSUS-R1,
REFRESH20-NOTES, CLAIMS-AUDIT-R20, MAILBOX tail). REFRESH21 ABSENT at audit
time (ENOENT — FILED HERE, H43/AMENDLOG-R10). No .c, no base search, no
commits. (Audit-R21 L1-8.)

- Task-1 Q6 rigor: budget HONEST (2374 = 13+1049+300+389+279+75+264+5
  arithmetic VERIFIED term-by-term; <=6000 MET 60% headroom; enc uncounted
  per Q3 precedent carried honestly; 0 crash/nondet incl D1-island re-run).
  Measured cores UPHELD across (a)-(e); 5 DOWNGRADED labels (a-never ->
  grid-relative; b-permanent -> inferred; d-universals -> tested-families;
  e-global -> probed-families; e-lane-min -> grid-min — see H38/H39); 2
  inferences PROBED-not-PROVEN (b-delay-mechanism, c-k-gate). Still-OPEN
  list honest but incomplete (missing d-exhaustiveness caveat — ADD).
  Minting/wall-clean (fresh-harness/zero-prior-reads/every-base-RT-verified
  CLAIMED in-header; probe scripts outside audit read-allow, same wall u33
  hit): UPHELD-AS-CLAIMED, not independently verified. Mitigating: the two
  golden vectors need no trust (full input+output bytes in-file, reproducible
  at merge battery); no laundering signal visible in-file (deterministic mint
  recipes named: ucycle/LCG/T1-T4). No fabrication signal; overclaims are
  label-breadth, not data. (Audit L10-97.)
- Task-2 Q6<->u33 CONSISTENCY: non-transfer CORROBORATED (u33 Task-1 argued
  e00 RAW/HUF edge = no-match-parse artifact not transferring to lanes,
  citing Q4b-C3; Q6(a) measures exactly this at e01/e05/e09: periodic per-u
  RAW->COMP(non-HUF) only, zero HUF on grid <=4000, single-match parse pins
  litc==u, u<=26, 3 sels). u33 proof basis UPGRADES Q4b-C3 (2u x 2n, L5 only)
  -> Q6(a) (8u x dense+extended n, 3 sels). Triple-countermanded e00
  rejection + L0-COMP ticket (#26) stand STRENGTHENED. Q6(a)-vs-Q4a "NOT e00
  table" CONSISTENT (different lane/parse/table; e00 parity repro
  cross-validates harnesses). litc/HUF-onset APPARENT tension RESOLVED in
  u33's favor: "litc=14 e05" shorthand (from Q4a inventory + Q4b-D2)
  CONTRADICTED by Q6(c) (litc=14 HUF in D2/D3 but RAW in C2/q6a-u14;
  litc=24/26 RAW) — naive litc>=14 gating would MISFIRE. VINDICATES u33's
  operative reasoning (never built on litc=14: B1 no-pick, EXACT-gate
  anti-extrapolation, B4 gating-data-owed). Q6 proves B4 was NECESSARY.
  Action: RETIRE "litc=14 e05" shorthand everywhere (incl AMENDLOG-R6 u31
  line + REFRESH21 L0-COMP DATA-mass line); replace with Q6 rule (family,
  lit-leg k) + margin. u33-B1 (no constructible in-lane cell): RESOLVED for
  next round, not refuted for its round (true on its read-allow; Q6 now
  publishes e05 n62/63B lit-only HUF with full bytes in read-allow — u34
  inherits no B1). u33-B2/B3 STAND (Q6 builds no packer; vectors still need
  merge-battery legs). u33-B4 PARTIALLY SATISFIED (higher-u onset partial
  u<=26 periodic + text, u>26 formula owed; texture mechanism k-gate PROBED,
  S5.5 per-substream accounting unpinned; H1/H2 extended to match-bearing HUF
  via D-leg3 dc=2, dc=0-vs-dc=1 confound basis still open; R-081 bisection
  11..50 sampled not bisected; tag-11 round-2 UNTOUCHED by Q6).
  Packer-core-first sequencing STANDS. Zero contradictions on measured data.
  (Audit L99-152.)
- Task-3 Q6<->census RECONCILIATION: no contradiction (different textures/
  bands). Census lane HUF mass lives where Q6 did not probe non-existence:
  bands e01 36-100 164/782 (21%), 101-1000 292/491 (59%), 1K-16K 1158/1286
  (90%), 16K+ ~95% — mass is BIG-n (1K+, multi-block/scheduler; census
  shapes 2/3 n>=1000/n>=511-only). Q6(a) periodic <=4000 vs census
  periodic/rep-like kinds AGREE (runs 0/337, edge-v1 ~0/215, mixed-v1 0,
  24-35 band 0/305 lane). Q6 no-HUF zone = census 0-HUF kinds. Kinds: census
  text ALL-HUF matches Q6(b) direction (minima 76-115B); census "random ~all
  HUF" vs Q6 T3-u256 all-RAW reconciled by Q6's own note (census random-HUF
  = LOW-u random, litc-12 winners n56..62; T3 = max-entropy u256 8.0/sym;
  k-shape check via payload decode still owed per census gaps). ONE real
  tension: census attests e01 n=52 (s68 random-v1) + e05/e09 n=56 (s05
  random, 0x042 litc12) HUF-bearing — SMALLER than Q6(e) "lane min 63B".
  Caveats do NOT rescue the label (census DUT M28c-stale moves membership
  upper bounds, not oracle HUF-ness: bytes are ORACLE bytes, footer-parse of
  oracle emissions; footer-only hides k-shape, not HUF-ness: modes m1=2 from
  oracle footers, 0/16983 walk errors). DOWNGRADE stands (-> grid min); for
  u34 benign (golden need only be A winner); census n52/n56 unconstructible
  (R6-pool bytes forbidden) — bound the label without supplying a smaller
  target. Untouched: tokc-11 vs S5.5-(13,14] tension STANDS (Q6 lit-only per
  Still-OPEN #2); census shapes 2/3 unprobed by Q6 (no conflict either way);
  veto cross-check (no collisions, shape-gate-not-count-gate) INDEPENDENTLY
  ENDORSED by Q6(c) k-gate rule — two lanes converge on family-keyed gating.
  (Audit L154-197.)
- Task-4 u34-attack validity: LICENSED as target, REDIRECTED as design. Q6
  delivers what census order nominated and u33 found missing: smallest
  winning in-lane lit-only with wall-legible bytes — e05 LCG-u8 s7 n62 ->
  63B, m000a tc2 lc2 lic60 dc0, RT-OK, full src+blob hex in-file. n62 inside
  nominated n52..64 class; dc0 suffix-free; single-block lit-only (most
  provable per census §3). u33-B1 does not recur. Three BINDING constraints
  u34 inherits WITH the license: (i) TARGET not shortcut — packer-core-first
  sequencing (census order, u33-B2/B4) STANDS; bespoke fixed-table emission
  of the golden = u31/u33-declined M31-class factory with a measured input
  (better input, same defect class); u34 = packer-core round first
  (S3.7+S3.8+S3.5+S3.3+S5.6+S5.5, VERDICT vs R-081 incl 63B/43B goldens at
  merge battery), THEN first shape. (ii) EDGE-cell irony — golden sits
  exactly ON the onset edge (RAW@61/HUF@62) Q6(e) says to gate with margin,
  never at. Exact-shape emission on n62 FINE (measured ACCEPT); any
  threshold generalization (n>=62 -> HUF) FORBIDDEN by Q6's oscillation data
  (holes @64/@68/@70, parse-shifted TIER crossings, e01s7-clean-vs-e05s7-
  holed on identical bytes). Emission must be exact-shape-routed, not
  edge-gated. (u34 brief must carry this line verbatim.) (iii) GATE REDIRECT
  — litc-threshold gating DEAD (litc=14/24/26 RAW attested); u34 gates on
  (parse-family, lit-leg k) with margin per Q6(c) + veto-lane convergence as
  second witness. LCG-random-class detection (k estimation / S5.5 tests)
  u34-owned design work, still open. e00 43B vector stays LANE-OUT until
  L0-COMP ticket rules. (Audit L199-230.)
- Task-5 ONE refutation experiment (weakest claim): Q6(a) "first-HUF: NONE
  <=4000 on periodic at e01/e05/e09" — universal non-existence from a coarse
  grid, in the same batch that discovered narrow islands/holes. DENSE-ISLAND
  probe (oracle lane, q6 harness): step-1 sweep of ONE Q6(a) cell (e05 u8,
  n 60..130 — island-prone band where e00-u14 + lane holes live) + e05 u14
  n 60..130 (known-bistable u), all-else-fixed Q4a-identical texture (~140
  decodes, inside Q6 precedent scale). Log tc/lc/lic/dc + m1 per n.
  Prediction if (a) holds universally: all COMP non-HUF, tc=1 dc=1 litc==u
  throughout (match-parse pin re-verified densely). ANY HUF ACCEPT refutes
  "never HUFs" -> onset-table-with-islands (e00-u14 class); clean dense sweep
  upgrades grid-relative non-existence to dense non-existence over the
  highest-risk band. Either outcome decides whether u34's (family,k) gate
  needs an island-margin on periodic specifically. Secondary (cheap, same
  round): T3-u256 at n=2000/4000 x both seeds (4 decodes) — ANY HUF kills
  "permanently RAW"; clean holds downgraded "RAW <=1200" without extending.
  (Lane-min 63B already bounded by census n52/56 — no experiment needed;
  T3-"permanent" load-free.) (Audit L232-258.)
- Task-6 verdicts: Q6 rigor HONEST/UPHELD + 5 downgrades + 2 probed + minting
  as-claimed; Q6<->u33 CORROBORATED (retire litc=14; B4 half-satisfied;
  packer-core-first STANDS); Q6<->census RECONCILED (lane-min casualty only;
  family-gating converged; tokc-11 STANDS); u34 LICENSED-target + 3 binding
  constraints; gaps owed (dense-island probe + T3-4pt; S5.5 accounting; R-081
  bisection 11..50; tag-11 round-2; tok/len/dist R-081 edges; u>26 formula;
  island micro-mechanism; packer-core round; L0-COMP ruling; merge-battery
  legs for both goldens per u33 Task-3 bar). (Audit L260-284.)

## H42. perf-R5 verdicts (DUT=M35; u30+u32 measured)

Rig: M1 Max macOS 27 (shared, other lanes active + storm — heavy tails worse
than R4; min-of-11/15 throughout). DUT = tmp/portrepo at MERGE-M35 close
(enc-u32 TC2 5735 lines / 206343B + dec-c19 B2-accept 1767 lines; unit 933/0
34 bins, M35 8 stale pins flipped green m24 19/0 + m26 24/0; smoke PASS per
DECISIONS). `make clean && make all` exit 0 zero warnings. Zero port edits,
zero source reads. Frozen round5/bin/port_cli.r5 md5 859b2255... (109720B —
matches R19 frozen 859b2255). Baseline PERFMUST-R4 (M33 DUT; R4 abs: 16M
runs-e09 389ms/43MB/s, edge/mix 233-276ms/61-72MB/s, W1 67.95ms/247MB/s,
T62912 5.96ms / T62913 4.58ms, floor min 4-6ms). No round4/bin contact (wall);
growth via R4 pinned absolutes + internal overhead pattern. R4-owed u30 + NEW
u32 both in DUT; c19 dec leg in DUT. MUST source SPECFINAL-v2 App B
(PM-D1..D13 + ENCPERF2/DECPERF). Method: CLI-built binaries only => process-
level timing (python perf_counter around port_cli stdio), same as R4; no
paired A/B (R4 binary out-of-wall); absolute min-of-11/15 + internal
e01+/e00 ratios + R4-absolute overlap compare. Corpus gens best-effort
R4-faithful + 256K/1M/4M/16M. CLI contract black-box re-probed (enc
<e00|e01|e05|e09>, dec <any-sel> level-ignored arg-required, rc 0/10, walk
default). (R5 L1-27.)

- MUST verdicts: determinism PASS (96/96 enc-twice identical, 0 bad);
  self-roundtrip port PASS (96/96 + 288 dec rows all ok = 384); (a) port-enc
  == apple-enc UNVERIFIED (wall; ctx R6 E1 16983); (b) port-dec(apple) ==
  apple-dec UNVERIFIED (wall; ctx R6 zero DEC rows M28 build); A1-ENC-NOINV
  (MUST-NOT) PASS (0/40 inv, 40/40 bytes identical); A2-DEC-LEVELBLIND PASS
  (skew 1.23-1.77, outputs identical, noise-banded); enc-2x may-grow (u30+
  u32) PASS (worst 1.70x; zeros flat; runs 0.76x vs R4 abs); dec-no-growth
  (c19) PASS (no cliff; W4 2.6us/blk vs R4 2.4; L0mb 4-6ms); ceiling-no-cliff
  PASS (L0cap 5ms; W4 flat; over-long refuse 3-4ms); Huffman-bearing dec rate
  GAP (carried; no emitter pre-E-B2; packer out of scope); over-long-5B
  accept rate GAP (new; refuse fast; valid accept needs packer + ds rework);
  A5-RATIO WARN 0.5x carried INFO (vacuous pre-parity; not re-gated).
  (R5 L29-44.)
- Enc growth u30+u32 vs R4 (192 rows 256K/1M/4M/16M, 6fam x 4lvl): bytes zeros
  e01+ 27B COMP all lvls; all other fams RAW n+6 all lvls (level-identical,
  A1 holds; L0 path untouched). Overhead e01+/e00: 256K noisy 0.73-1.53;
  1M 0.85-1.69; 4M 0.90-1.70; 16M 0.90-1.64 (mix high, edge e00 drift).
  e00 FLAT baseline (L0 untouched by u30/u32). zeros e01+ FLAT 0.73-1.01x
  (COMP fast path, run-gate short-circuits). NO >=2x blowup: worst systematic
  = runs reject-path 1.69-1.70x (4M) + mixed 1.64x (16M drift-confounded);
  typical non-run e01+ ~1.2x. Pattern matches R4 growth (runs 1.57-1.65x,
  text-etc 1.09-1.41x) — u30+u32 add zero new overhead class. R4-absolute
  compare (16M min): runs-e09 R5 295.5ms/57MB/s vs R4 389ms/43MB/s = 0.76x
  FASTER (no generational growth on pinned worst cell); edge/mix R5 334-396ms
  vs R4 233-276ms = 1.2-1.7x (gen + drift confounded, still <2x; approximate
  without paired A/B, worst case <2x). Absolute min-of-11 16M: runs-e09
  295ms/57MB/s, text-e09 238ms/70MB/s, rand-e09 335ms/50MB/s, mixed-e01
  396ms/42MB/s (noisiest), edge-e01 377ms/44MB/s. u30-owed + u32-new both
  measured (in DUT); runs/periodic cells (R4 predicted movers) show zero
  growth vs R4 abs on runs. (R5 L46-71.)
- Dec throughput (288 rows 64K/256K/1M/4M x 6fam x 3seed x 4lvl, dec e05,
  min-of-11, paired-own-bytes): ALL decok=True (roundtrip holds). Avg min
  over seeds/lvls: 64K 4-6ms (floor); 256K zeros 6.0ms / others 8-10ms; 1M
  zeros 11.8ms / RAW 24-29ms (input-pipe delta 27B vs 1M in, not codec); 4M
  zeros 33.9ms / RAW 60-80ms. NO dec cliff: c19 5B-len + u6w Q1/B1 gates add
  zero measurable cost (same as R4 u6w finding). Corpus: RAW blobs (memcpy)
  + zeros-COMP 27B (bytewise fill) + L0 79B multi-block (dec 4-6ms, RT ok).
  L0mb: zeros-62880 e00 79B dec 4.2ms ok; 62881 e00 79B 5.8ms ok (both COMP
  not 53B — split schedule stable); 100K/1M e00 RAW (TIER gates); e05 27B
  COMP 4-9ms ok. No L0 cliff. Over-long-5B (c19): base 27B 5B-len (ff+u32)
  accept 3.7ms; u8/u16/u254/u0 same-length u32 mutations refuse fast 3-4ms
  (fail-closed C17/C18/C21, no cliff, no crash). Valid over-long ACCEPT
  (small value in 5B with consistent ds/footer) unforgeable black-box (needs
  lane packer + ds/footer recompute; ds sweep 10-1000 all refuse) — GAP, same
  class as R4 Huffman GAP. c19 accept-only holds (zero new refuses on valid
  shapes; all 288 + L0mb ok). W4 4000xRAW250 1MB: dec 15.3ms min, 2.6us/blk
  above 5ms floor (R4: 2.4us); rerun noisy 27.1ms/5.5us (med 105ms storm) —
  still no setup blowup (G6 1-3us class, noise-banded). (R5 L73-94.)
- Worst-case re-hunt (min-of-11/15): W1-equiv zeros-16M 27B->16M DECODES
  54.5ms/308MB/s PASS (R4 W1 67.95ms/247MB/s, 0.80x faster; zeros vs 0x41
  same fill path; linear, no cliff; exact S3.13 sha-forge needs R4 w/f1.bin
  out-of-wall, equiv used). L0cap 62880/62881 e00 79B 5.0/5.2ms PASS (fast,
  no cliff; T62912/62913 exact needs packer — GAP, L0cap is ceiling proxy).
  W4 see above (2.6-5.5us/blk PASS). MAXLEN (5B len chain, zeros-16M): enc
  min 163ms (matrix) vs 551ms noisy single-shot; dec 54.5ms; no maxlen cliff
  (port max len = 16M run, 5B form; Huffman maxlen-10 needs emitter — GAP).
  ALL-L0 (3x79B concat 235B): refuse fast 5.3ms rc=10 (fail-closed walk, no
  crash/hang; naive concat not a valid multi-L0 container — sum(ds)/later-
  block headers; proper forge needs walk-exact construction — INFO, no
  cliff). DEEP-NEST rep-chain 44K: enc min 7.3ms vs controls runs 9.3 / text
  8.4 / rand 8.5ms PASS (41ms single-shot was storm noise, max 177ms tails);
  no rep-chain cliff; u30/u32 short-live scan flat. A1 detail: 40/40
  level-identical bytes (uniform SHAPE, no level packing yet). Noise/method:
  floor mins 3-5ms (small COMP), meds 10-100ms+ (storm tails worse than R4);
  min-of-11/15 throughout, single-shots INFO only; no paired A/B (R4 binary
  out-of-wall); 256K enc noisy (codec ~7ms vs floor ~5ms; verdicts rest on
  1M/4M/16M per R4); 16M edge e00 drift-slow 355ms (sequential-batch drift,
  R4-invalidated-batch class; min still <2x); gens best-effort R4-faithful
  (comparison approximate); A2 skew higher than R4 (storm; functional
  levelblind holds, timing skew noise). (R5 L96-130.)
- Gaps + follow-ups: (1) Huffman-bearing dec rate UNMEASURED (carried R4 GAP;
  wall bars oracle bytes; port emits no Huffman pre-E-B2; forge needs S3.5
  lane bit-packer, perf-lane out of scope; propose battery-lane Huffman
  corpus post-E-B2 or decoder-lane emit-harness; blocks PM-D1 <=1ns/sym).
  (2) Valid over-long-5B ACCEPT rate UNMEASURED (new GAP; refuse fast 3-4ms;
  accept needs packer + ds/footer recompute; propose decoder-lane emit-
  harness for over-long twins, M35 12/12 shapes). (3) T62912/62913 exact +
  Huffman-maxlen-10 + all-L0 walk-exact UNFORGED (need packer; L0cap +
  W1-equiv + W4 proxies all PASS, no cliff). (4) Oracle MUSTs (a)(b)
  UNVERIFIED (wall; R6 battery zero DEC rows + E1 16983 context, not DUT
  verdict). (5) PM-D1 (<=1ns/sym) / PM-D10 (token loop <=6ns) not resolvable
  under CLI floor (need in-process counters R-123 class or quiet rig). (6)
  u30/u32 periodic-shape byte-identity not gated here (S5.9.a non-parity; A1
  uniform bytes, no inversion; byte-compare vs Apple = battery lane R7+
  rerun closure). (R5 L132-150.)

## H43. L0-COMP ticket pointer + packer-R1 record

- L0-COMP architecture ticket (CENTRAL FOLD, data + options + costs, NO
  decision; coordinator-owned; triage takes NO position): DATA-mass: e00-E1
  = 4515 cells (R6 per-sel e00 4515, +-0 frozen); 4389/4515 = 97.2% HUF per
  census (E1-HUF overall 13325/16983 = 78.5%). Smallest e00 HUF cell n43
  (x6+). Q4a: ALL 13 onset rows e00 (u1 21->22 REPEAT ... u2 41->42 MINIMAL
  HUF 43B ... u26 106->107); single-symbol NEVER HUF n=8..51; k=11-as-
  minimal REFUTED (true minima u2/n42 e00, litc14 e05-fam — NOTE: "litc14
  e05" shorthand RETIRED per audit-R21, see H41; true minima now (u=2,n=42)
  e00 / (family,k)-gated in-lane). DATA-exclusion (standing): S5.7c no
  finder; every want-arm 0 at e00; M35 T5 pins e00 RAW n+6 x5; zero e00 COMP
  path exists (cutting one = new level path, not a region). Triple-counter-
  mand vs e00-first: census "Do NOT lead with e00 n=43"; triage-R20 "NOT
  e00-n43 lane-out"; u32 triage "e00-E1 = Huffman lane (out)". DATA-non-
  transfer (u33 Task-1 proof, now MEASURED by Q6(a) per audit-R21 — basis
  UPGRADED Q4b-C3 -> Q6(a)): L0 no matches (S5.7c) so litc==n always; at
  L1/5/9 match parse eats low-u periodic textures (Q4b-C3 ALL COMP NON-HUF
  litc<=12; Q6(a) 8u x 3sel zero HUF on grid <=4000); Q4a uniform-cycle
  low-u => same fate in-lane; e00 RAW/HUF edge = no-match-parse artifact.
  Cross-level byte reuse = unmeasured cell, wall-forbidden (Q4c litc
  EXACT-gate, H2 stricter than H1, texture-dependent). DATA-sequence (u33
  VERDICT re-confirmed): (1) R19 TC2 census post-M35 (runnable NOW — DONE
  port-side HERE, H40); (2) packer-core round (S3.7 package-merge + quantum
  + canonical-bitreverse maxlen 10/5 + S3.8 two-level header + S3.5 batch-40
  + S3.3 index + S5.6 pads + S5.5 tests/rollback/residue; VERDICT vs R-081
  vectors at merge battery); (3) Q6 (higher-u onset u>26, C2-vs-C4 texture =
  S5.5 bits>=8n per-substream, H1/H2 split, R-081 bisection completion,
  tag-11 round-2 — FILED HERE, H38/H39; B4 half-satisfied per audit-R21);
  (4) THEN first shape: smallest winning in-lane lit-only with constructible
  input (census nominates e01/e05/e09 n52..64 class: attackable 406/181/201
  n>=52, once input bytes wall-legible — LICENSED HERE: e05 n62/63B golden,
  H41 Task-4 + 3 binding constraints). u33 built ZERO bytes (B2 no-packer six
  subsystems + B3 identity unprovable in-wall + B4 sequencing; blind build =
  S5.2-forbidden + M31-class factory). OPTION-A hold exclusion: e00 stays
  RAW n+6. COSTS: ~4.5k E1 cells permanently out of reach; E1 ceiling keeps
  e00 mass; S5.7c stands; zero arch risk; first-shape path unaffected.
  OPTION-B build L0-COMP path: new level path + finder design + S5.7c
  amendment. COSTS: architecture change (not a region); full battery + fuzz
  re-gate (decode-0 + R11-class proof); M31-class defect risk on an accept
  path; needs Q6 gating data first anyway (now PARTIALLY in hand — B4 half-
  satisfied). UNLOCKS: up to ~4.4k HUF cells IF oracle-identical. OPTION-C
  decide later: after R19 + packer-core + first-shape land, with measured
  first-shape ident rate + packer cost actuals. COSTS: decision latency; E1
  stays open meanwhile. BENEFIT: real numbers not census upper bounds.
  Ticket stays OPEN coordinator-side until decided. Never cite e00-E1 as
  closable without this decision; never lead any emission round with e00.
  (REFRESH21 L17-63 + L186-196/L227-252; pack1 L84-86 no-e00-emission;
  audit-R21 L101-152/H41 basis-upgrade; MAILBOX-#27 L1120/L1125.)
- packer-R1 Task-1 FLUSHED (reads + packer-core plan; zero enc.c edits by
  construction: NEW packer region ONLY when cut, NO want_comp arm, NO encode
  seam route, NO emission): scope lzmesh_enc.c appended pack1 section + log;
  priors frozen u19/u21/u23/u27/u28/u29/u30/u32/u33(zero-byte) verbatim,
  terminator untouched (E2b CLOSED compverify-grade); no search outside lane;
  no port src (header + DECISIONS only); no evidence; no oracle (merge decides
  ident; lane-decode black-box, zero source reads); C11 -Wall -Wextra clean;
  MANDATORY real-decoder proof per claim (M31 lesson); ## VERDICT or HELD
  (M34 lesson); clean negative beats defect (u31/u33 lesson). Base M35 TC2
  Final (enc 5735 lines / 206343B, cmp-verbatim). Reads done (allow-list
  only): SPECFINAL-v2 S2.5/S2.6/S3.1-S3.8/S4.1-Q18/S5.3/S5.5/S5.6 + App-A/C/
  D/E/R-081 + App-G (App-H = Q4/Q6 tables, read as Q4/Q6-ANSWERS) + AMENDLOG
  Q1-Q37 (Q3/Q4/Q5/Q6/Q7/Q18 PROVEN packer chain) + lzmesh.h API-only + DECISIONS
  M28-M35 (M31 real-decoder proof; M34 VERDICT-or-HELD; M35 close) + GAPLOG-u31
  (triple-block B1/B2/B3 + tag-11 B4; six-subsystem list) + GAPLOG-u32 head
  (TC2 plan/shape; tail skim owed Task 4) + GAPLOG-u33 FULL (B1 no-cell
  dominates; B2/B3/B4 STAND; sequence R19->packer-core->Q6->first-shape) +
  Q6-ANSWERS FULL (R-081 byte-identical; per-u edges; text minima; k-gate;
  43B/63B goldens) + Q4-ANSWERS (Q4a onset; Q4b D2; Q4c EXACT-gate) +
  HUF-CENSUS-R1 FULL (E1-HUF 13325; packer-core first, NOT e00-n43) +
  REFRESH21 (L0-COMP A/B/C, triage NO position) + OPEN-FIXES r21 (packer-core-
  queue; R19->packer->Q6->n52..64) + COMPVERIFY-R19 FULL (step-1 DONE: TC2
  18/18+126 PROVEN port-side, B2 LIVE, 0 refutes, unit 933/0). Q6-owed
  CLEARED + R19-owed CLEARED (both present, read). Goldens = calibration
  data: packer self-tests MUST reproduce their shapes (modes/counts/bo/fo/
  lens) at merge battery; byte-ident decided at merge (oracle). Spec pins
  (build order): S3.7 package-merge + quantum w23=min(34-clz(nSym),maxlen),
  overflow doubles + rebuild, canonical ascending bit-reversed LSB-first,
  Kraft==0x10000, maxlen 10/5, 2^maxlen table-index; S3.8 refill->11x3b
  meta->refill->32b bitmap LSB-first nonzero->meta table Kraft1024->
  used=8*popcount via S3.5 round-robin all-8-lanes->ascending scatter->256
  table Kraft1024->count symbols; degenerate single-value -> two 1-bit
  codes; h_skew250 lane0 `09 00 00 00 00 02 00 00 0c` (meta0=1 meta1=1,
  bitmap 0x100); S3.5 batch-40 i%8 round-robin (suffix batch-16); S3.3 no
  lane header, payloads+index-at-END, ib=last>>3 1..23, index_size=
  max(4,(7*ib+12)>>3), 7 LSB-first fields lane0..6 + lane7 remainder, u32le
  read idiom; c_code200k ib5 index `39 ca 18 5f 2c` -> 25,17,18,17,17,15,17
  lane7=18; S5.5 mode tests MUST-exact (0->RAW; all-eq->REPEAT; n<=10->RAW;
  speculative HUF + rollback iff bits>=8n; tok-RAW 10-13 HUF@14; Test4 11-13
  RAW + multi-distinct rollback; residue in pads; const73); S5.6 RULE-PAD1
  (pad bit0 = suffix-assigned) + RULE-PADHI B-TAB, final byte = data|(P<<m),
  k in 0..7; S4.1-Q18 first-block lit0 reject iff literal_count==0; S2.6
  count0->RAW; S2.5 footer order modes/tokc/lenc/litc/distc, m1=lit m2=tok
  m3=len m4=dist. Build plan (THIS round, no emission): P1 tables (S3.7
  lengths + codes + Kraft verify) + header writer (S3.8 + S3.5 batch-40
  split); P2 S3.3 index build + S5.6 pads; P3 S5.5 mode tests + speculative/
  rollback + residue; P4 self-tests: pack->lane-decode round-trip on
  CONSTRUCTIBLE vectors incl R-081 shapes (Q6 goldens' shapes, Q4a e00-u2-n42
  shape as LANE-INTERNAL vector only — never an e00 emission claim, L0-COMP
  coordinator-owned); VERDICT vs byte-vectors at merge battery (merge decides
  ident per S5.2). Proof bar (M31/M32-T5): every claimed packer property
  needs lane-decode exact (ret==n + memcmp) + framing/C1-C12/Kraft/TIER/
  footer/bo-identity/walk pins + determinism + cap ladder AND merge-battery
  oracle cross-legs (self + oracle-dec-port + port-dec-oracle + byte-ident).
  Packer-core round claims VALIDITY (lane-decodes exact), never byte-identity
  (S5.2 oracle-compare at merge). (GAPLOG-pack1 L1-86.)

## H44. Open-register updates + consistency ledger (SPECAPPEND-R10)

- O-H43 u6x-proof (OPEN P0, a6-PARTIAL filed, a7 real-proof pending;
  SECOND-HAND via MAILBOX-#27 L1088-1099 — GAPLOG-u6x unopened this round):
  FLUSH8 HONEST PARTIAL (wall F7+R10-logs only; no evidence/port/.c reads;
  zero a6 dec.c edits): B0 compile C11 -Wall -Wextra CLEAN + full -c OBJ_OK;
  B1 valids-26 e00: REAL 0/26 BLOCKED, minted 51B-class 13 MECHANISM-PROVEN
  (Q1-sig N1 OK; Q3 R10R3-class + Q4 b4-odd + Q5 b6-nonpow2 + Q6
  runs100-class SKIP=>OK), 59/75-class 13: Q10/Q12 N=2 OK, Q9/Q11 N!=2=>FAIL
  PREDICTED STILL-REFUSED (no pre-gate) DEFECT-WATCH + extend-sketch (pre-gate
  w/ Q3 N-regime ctx or hold+doc); B2 valids-21 B1: REAL 0/21 BLOCKED, minted
  non-RAW MECHANISM-PROVEN (R10R1-analog + B1b/B3/B7/B8a-b legs; B2 modes0=>
  FAIL P1-cover kept); RESIDUE all-RAW + out-of-range-L valids still FAIL +
  ds-vs-litc-narrow sketch (redrive-gated); B3 REV-8: REAL 0/8 BLOCKED, minted
  armed=>refuse PROVEN (Q2/Q7/Q8 FAIL); REOPEN-RISK any REV-8 key breaking
  L0[4..6]=>SKIP fail-open -> per-row redrive MANDATORY + tighten-sketch; B4
  o79+L0cap REAL BLOCKED (no 62880B vector), minted o79-guard PROVEN
  gate-level (B4 is_first0+armed=>SKIP first-block-only intact; B9 double-
  SKIP); L0cap intact-when-armed + 59/75-untouched => no cover change by
  construction, green conditional on redrive; B5 mut-spot REAL 0/40 BLOCKED,
  minted-mut direction-correct; MONOTONIC (pure SKIP-insertions => only widen
  ACCEPT, zero new-refusal by construction). VERDICT HONEST PARTIAL: LIVE
  needs non-walled redrive (47/47 ACCEPT + REV-8 8/8 refused + o79 62880B +
  L0cap + 422-mut toward-agree; compile DONE). a7 docket: 4 reconcile flags
  (B1 tc==1-pin GAP-2; 59/75 ctx-keyed Q5(a) + GAP-1 09-led SKIP-unknown;
  L0[6]-boundary probe vs HUNK1-pow2-bake; Q5-consumption Q5(a)(b)(e)) +
  FLUSH8 sketches (59/75-extend, B1-ds/litc-narrow, REV-reopen-tighten) ->
  5-item live redrive -> VERDICT-or-partial. Pass0 + R16-probe + L0[6]-
  boundary still UNRUN, now CRITICAL (code cut + partial filed without them;
  run BEFORE a7 concludes/M36). Coordinator wall ruling + a7 authorized
  real-proof in flight per parent brief (BRIEF-CARRIED ONLY, zero in-file
  record — fold on flush).
- O-H44 M36 dec-u6x merge-pending (post-u6x-VERDICT; sole pending): Q1
  ctx-narrow per Q5(a)+(d) + B1 re-gate per Q5(b) + predicate per Q5(e);
  o79-guard TRUE-79B self+cross + tag-11-shape legs + REV-8 re-close
  MANDATORY at T5 (M31 lesson); q1-gate pin review; c19a/c19b extension legs
  cheap-queue (escape-31 point + explicit tag-11 forges). Sanitizer re-run
  on M35 tree PRE-M36 (GO-M34-STALE until then; F1 re-triage, F2 rides).
  (Refresh21 L150-176/L254-380 + MAILBOX-#27 L1137-1138.)
- O-H45 R11 post-M36(u6x) CRITICAL PATH (unrun): 0-new-rows gate + R10R1/
  R10R3 regression + REV-8 8/8 re-close + 422-mut triage + R9R1/R9R2 lineage;
  same pools/seeds/pinned oracle; R10 DUT=M33; M35 lands first. Decides
  P0-close + attribution close (Pass0/R11 per audit). Never cite as post-M35.
  (Refresh21 L167-170/L254-380 + MAILBOX-#27 L1139.)
- O-H46 R7-run STAGED post-clean-dec (M36): re-stage MANDATORY (rebuild +
  re-freeze + re-pin + re-smoke + rm dry-run shards + re-point probe.py PORT);
  then 11-slice campaign (E1 drop u27+u29+u30+u32 + TC1/TC2 flips + E2b-640/
  E2c-108 HEAD + TRAIL 96 + g2b growth + E2a hold; decode-0 MUST hold = Q1/B1
  safety re-gate; s313 Adv-0 holds; R6 DUT=M28c stale). R7-on-M35 =
  enc-census-only FLAG, not campaign. (Refresh21 L300-309/L254-380 +
  MAILBOX-#27 L1140.)
- O-H47 u34-shape (LICENSED-target, packer-core-first): lead e05 n62/63B
  lit-only golden (LCG-u8 s7, m000a tc2 lc2 lic60 dc0 bo12 fo52, RT-OK, full
  bytes H39); 3 binding constraints: (i) packer-core round FIRST (S3.7+S3.8+
  S3.5+S3.3+S5.6+S5.5 VERDICT vs R-081 incl 63B/43B at merge battery), bespoke
  fixed-table emission = M31-class factory DECLINED; (ii) exact-shape-routed,
  never edge-gated (n>=62 -> HUF FORBIDDEN; oscillation holes @64/@68/@70);
  (iii) gate on (parse-family, lit-leg k) with margin, litc-threshold DEAD;
  LCG-class detection u34-owned design. e00 43B LANE-OUT until L0-COMP rules.
  Merge-battery legs per u33 Task-3 bar (self + oracle-dec-port +
  port-dec-oracle + byte-ident). (Audit-R21 Task-4 + Q6 verdict + pack1 P4.)
- Status flips vs R9 register: O-H38 Q6-owed CLOSED (Q6 FILED H38/H39;
  refresh21 Q6-absent note + MAILBOX-#27 Q6-row SUPERSEDED); O-H41 R19
  CLOSED-port-side (R19 FILED H40; refresh21 R19-absent note + R19-runnable
  row SUPERSEDED; oracle cross-legs + E1-re-baseline-258 still owed);
  O-H42 testlane RED-ON-PINS -> CLOSE-READY (R19 933/0 FIRST-HAND live re-pin
  per-binary identical CONFIRMS R8 second-hand; G2 re-green needs verdict/
  testlane-record fold; TC1/TC2-shape pins still owed vs green-blindness);
  O-H39 packer-core QUEUED -> UNBLOCKED Task-1 (pack1 Task-1 FLUSHED H43;
  P1-P4 build + VERDICT owed); O-H40 L0-COMP ticket still OPEN (H43; R19-done
  advances OPTION-C evidence one step; no default assumed); O-H35 M36 carries
  -> O-H44; O-H36 R11 carries -> O-H45; O-H37 R7 carries -> O-H46; O-H43 u6x
  NEW-shape (FLUSH7-cut -> FLUSH8-partial + a7-docket, SECOND-HAND); O-H47
  u34-shape NEW (LICENSED-target + 3 constraints); O-H12/O-H13 over-fire
  wording carries (mechanism closed, attribution predicted — H35 rule);
  O-H14 R16-probe + Pass0 + L0[6]-boundary still owed COMPLEMENTARY (CRITICAL
  pre-a7/M36); O-H26 T5-replay carries EXTENDED (TC1 + TC2/B2 + escape-31/
  tag-11/sweep extensions); O-H3/O-H4/O-H5/O-H8/O-H9 unchanged (STANDS:
  U10-CNT / Huffman frontier / u32-outpos-shift / primes-BLOCKED — R19
  re-check BLOCKED again, zero hits / #53/#58 merge-proof-only — R19 runs no
  wrap probes either); O-H19 s313 CLOSED stands (ZERO action); Q4a-u14 row
  CORRECTED (75/island/hole/82, H39); "litc=14 e05" shorthand RETIRED (H41);
  "59/75 partial-fill; 09-led-59B SKIP-unknown" (GAP-1) carries; B1
  tok-pattern/L-form pin (GAP-2) carries into a7.
- Q4a-u14 CORRECTION RECORD (H10 vs H39): H10 u14 row (last RAW 81 / first
  HUF 82) SUPERSEDED by Q6(c) D1-confirmed (true first-HUF 75/76B, island
  75..78, hole 79..81, upper 82). All other H10 rows RE-CONFIRMED (D2 clean
  single edges at Q4a values). No other H-table correction this round.

CONSISTENCY LEDGER R10 (claim -> proof artifact + line + hand):
FIRST-HAND (read this session, lines verified):
- H38 (a) per-u table + parity + no-HUF-grid + R-081 datum: Q6 L13-42.
- H38 (b) text table + minima + T3 + delay inference: Q6 L44-66.
- H39 (c) u14 island/correction + C2/C2b + k-gate + absorb + rule: Q6 L68-90.
- H39 (d) 60/60 + forges + EXACT-gate + ib-SAME + rule: Q6 L92-107.
- H39 (e) 43B floor + 63B grid + oscillation + goldens hex + src62: Q6 L109-135.
- H39 Still-OPEN-6 + u33 verdict: Q6 L137-163.
- H40 DUT/method/wall/corpus + unit timeline + 933/0: R19 L1-52.
- H40 TC2 pins/sweep/vetoes/matrix/label: R19 L54-79.
- H40 B2 replicas/twins/trio/P0/F1/F2/flags: R19 L81-129.
- H40 durability/freeze/TRAIL/R12CD/TC1/ledger/primes/gaps/delta: R19 L131-236.
- H41 rigor/budget/downgrades/inferences/minting: audit-R21 Task-1 L10-97.
- H41 u33-consistency/retire/B4/packer-first: audit-R21 Task-2 L99-152.
- H41 census-reconcile/casualty/convergence/tokc-11: audit-R21 Task-3 L154-197.
- H41 u34-license/3-constraints: audit-R21 Task-4 L199-230.
- H41 dense-island experiment + secondary: audit-R21 Task-5 L232-258.
- H41 Task-6 verdicts + gaps: audit-R21 Task-6 L260-284.
- H42 rig/DUT/method + MUSTs + enc/dec/worst/noise/gaps: R5 L1-159.
- H43 L0-COMP data/options/costs/no-position: refresh21 L17-63 + L186-252.
- H43 packer-R1 Task-1 reads/pins/plan/bar/base: pack1 L1-86.
- H43/H44 refresh21 closes/counts/P0/M36/reruns/traps: refresh21 L65-419.
- H44 M36/R11/R7 rows: refresh21 L150-176/L254-380.
- MAILBOX context + cross-check: #27 L1082-1145 (tail; file ends L1145).
- AMENDLOG-R9 + APPENDIX-H H31-H37 base: AMENDLOG L810-903 + APPENDIX-H
  L1643-2014 (read as base, not re-folded).
- REFRESH22 ENOENT; Q4a-u14 base row: H10 L442-456 (this file).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via AMENDLOG +
  Q6/R19/audit/pack1 cites (SPECFINAL-v2.md body unopened).
- Q4-ANSWERS Q4a/Q4b/Q4c/Q4d/Q4e detail + H1/H2 + tag-11 + subleg counts:
  via Q6 + audit-R21 + pack1 cites (Q4 file + probes unopened this round).
- HUF-CENSUS-R1 bands/kinds/shapes/attack order + s68/s05 cells + R6 pools:
  via audit-R21 Task-3 + refresh21 + pack1 cites (census + pools unopened;
  pools = evidence, forbidden).
- P1-ANSWERS Q1/Q2/B1/B2/B3 + B1-range + tok-pattern: via Q6/R19/audit cites
  (P1 file unopened).
- Q5-ANSWERS (a)-(e) + OPEN-6 + FLUSH6 heads: via refresh21 + MAILBOX-#27 +
  H24/H25 (Q5 file unopened this round).
- FUZZDEC-R10 campaign + added_r10 + R10R1/R10R3 true bytes + 259-e00 rows:
  via MAILBOX-#27 FLUSH8 cites (fuzzdec + vectors unopened).
- GAPLOG-u6x FLUSH7-8 content + a7 bytes + wall ruling: via MAILBOX-#27
  L1088-1099 + refresh21 (GAPLOG-u6x unopened; O-H43 marked SECOND-HAND).
- GAPLOG-u33 FULL + u32/c19 lane logs + 1721/0 + FLUSH4/FLUSH6: via H31/H32/
  H19/H20 + audit-R21 + R19 cites (GAPLOGs unopened this round).
- DECISIONS M35 (T1-T6, 925/8, 178/178, 5735/206343B, 1767): via R19 + R5 +
  refresh21 cites (DECISIONS unopened this round).
- R18 132-flip/TRAIL/R12CD pins + R14/R17/R8/R9 + M23-M34: via H3/H5-H7/
  H10-H23 + AMENDLOG-R5/R6/R7/R8 + R19 delta (artifacts unopened).
- SANITIZER-R1 + STAGE-R7 + IOS-R2/R3 detail: via refresh21/MAILBOX cites
  (files unopened; R3 no-artifact).
- M35-T5 oracle legs 178/178: via R19 record (transient probe, zero files
  kept — corroboration count 1; T5-replay queued).
- o6.py/probe_q6*/res_q6* + win63/win43 .bins + R19 rig/probes + R5 bench
  scripts/logs + frozen binaries: probe/vector/binary files unopened
  (counts/keys/hex via report text; golden hex via Q6 text not .bin).
- OPEN-FIXES rows + REFRESH19/20 detail: via refresh21/audit restatements
  (unopened this round).
CONSISTENCY CHECK (existing artifacts only): Q6(a) 8u table internally
exact (last-RAW+1 = first-COMP every row; shapes tc1/dc1/litc=u/m1=0
uniform); Q6(a) e00-parity values (u8 n65 RAW71/n66 HUF67) agree H10 Q4a
u8 row (65->66) — harness cross-check, no contradiction; Q6(c) u14
correction vs H10 u14 row = RECORDED correction (75/island/hole/82
supersedes 81/82; all other H10 rows re-confirmed, no silent conflict);
Q6(c) k-gate (family,keyed) vs census veto cross-check (shape-gate-not-
count-gate) = INDEPENDENT CONVERGENCE per audit Task-3 (two lanes agree,
no contradiction); Q6 R-081 datum (litc14/26 RAW) vs Q4b-D2 (litc14 HUF)
= ATTESTED BOTH (counts-never-gate rule reconciles; naive litc-gating
would misfire — shorthand retired, not a conflict); Q6(d) disjoint-zones
vs TC1/TC2/TRAIL acceptance = consistent on tested families (rep parses
never emit HUF under trail growth; no cross-verdict attested); Q6(e) 43B
floor vs H10 MINIMAL-HUF u2/litc42/43B = AGREE (skew extends onset, floor
holds over probed families); Q6(e) 63B grid-min vs census n52/n56 =
  RECORDED label casualty (-> grid min; benign for u34 license); R19 TC2
sweep 126/90 vs lane 126/90 = EXACT independent reproduction (no drift);
R19 933/0 per-binary identical vs M33/M34 baseline = CONFIRMS R8
second-hand green first-hand (refresh21 RED-ON-PINS row now STALE, recorded
not hidden); R19 md5 859b2255/109720B vs R5 frozen port_cli.r5 859b2255/
109720B = SAME M35 DUT (no divergence); R19 m24/m26 re-pinned vs R5 unit
note (m24 19/0 + m26 24/0) = AGREE (re-pin landed, counts consistent);
R19 B1-trio (96 accept / 95,125 refuse) vs H27 merged statement = AGREE
(reject leg intact); R19 F1 (ONLY 96 of [96,124]) vs P1-rule clamp =
RECORDED GAP (u6v replay-widen, M33-inherited, c19-unreachable — lane-owned,
not a refutation); R19 F2 mc-window leniency vs twin-agreement = RECORDED
precision question (both forms agree bit-for-bit; oracle-precision owed);
R19 primes-BLOCKED vs H8-O-H8 STANDS = AGREE (zero hits again); R19 no-wrap-
probes vs #53/#58 STANDS = AGREE (credit stays M23 T6 7/7); audit-R21 budget
arithmetic 2374 = term-sum verified, agrees Q6 header (no discrepancy);
audit-R21 "REFRESH21 ABSENT" vs HERE = STALE (filed; audit scope note, not a
finding); MAILBOX-#27 "audit-R21 PARTIAL" vs HERE = STALE (full Tasks 1-6
filed); MAILBOX-#27 "pack1 ENOENT" vs HERE = STALE (Task-1 filed);
MAILBOX-#27 "perf-R5 ENOENT" vs HERE = STALE (R5 filed); refresh21 Q6/R19-
absent notes vs HERE = STALE (both filed); refresh21 "litc14 e05-fam" minima
line vs audit-R21 RETIRE = SUPERSEDED (recorded correction); refresh21 P0/
M36/R11/R7 rows vs MAILBOX-#27 next-list = AGREE (a7-proof + pre-M36
sanitizer + R11-critical + R7-staged restated zero-delta); pack1 base
5735/206343B vs M35-close sizes via R19/R5/refresh21 = AGREE (SECOND-HAND
M35 — no contradiction; direct DECISIONS check owed to merger, not spec);
pack1 sequence R19->packer->Q6->n52..64 vs refresh21 packer-queue + audit
packer-first = AGREE (three sources; R19-done + Q6-filed advance two steps);
pack1 no-e00-emission vs L0-COMP OPEN = AGREE (ticket gates e00 only; in-lane
path proceeds regardless); perf-R5 enc-2x 1.70x vs R4 1.65x = SAME overhead
class (u30+u32 add zero new class; worst <2x holds); R5 W4 2.6us/blk vs R4
2.4 = AGREE within noise (no dec cliff); R5 over-long-accept GAP vs R19 B2-
LIVE = NO conflict (different axes: B2 = correctness LIVE port-side, R5 GAP
= throughput rate unmeasured); R5 288/288 dec-ok + L0mb-ok vs c19 accept-only
= AGREE (zero new refuses). Zero normative deltas; zero live conflicts
(flags are owed probes/reconciles/experiments, not contradictions).
Wall: SPECAPPEND-R10 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R11 — proof-record addendum (u6x-LIVE + audit-R23/R24 + refresh23/24 + verdict-r18 + ios-R3 + packer-Task2 + M36-checkpoint)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). P0-CLOSED lane-side (u6x
VERDICT U6X-REFINE LIVE); tree + battery proof ride M36 + R11.

## H45. u6x discriminants record (F10a census; HUNK-A/B shaped)

Attempt-8 REAL census (probe_a8.py, own-rig only) + fix decision; dec.c
still unedited at F10a. (GAPLOG-u6x FLUSH10a L78-82, FIRST-HAND.)

- B1-side 17/17 refused = modes=0 all-RAW + tokc in {2,4,5,9} (ALL tc>1)
  + b11=0 uniformly + P1-range far above (ds31 [27,28], ds513 [509,540]).
  br layout PROVES L-misread (fetch order lit,tok,len: blk[10]=br[1] and
  blk[11]=br[2] are LIT-data bytes; s01-n31 br=00.d9.00.07.87.08.02
  litc=3 -> tok/br[1]=d9 is lit). Q5(b) multitok prediction CONFIRMED
  EXACTLY on real bytes. FIX: arm B1 ONLY on tc==1 (cnt[0]==1 + tok-
  pattern + L-form); pure SKIP-insertion, tc==1 leg byte-untouched
  (P1 intent kept). Hi-leg (L>hi) vs Q5(b) no-cap tension NOTED, out of
  scope (zero R10 tc==1 large-L vectors; no redrive proof) -> gap
  carried, leg untouched.
- 51B 13 valids: led=09 all; N = 6xN=1 (C10) + 4xN=2 (C01+C10) + 1xN=0
  s14-n65 (C00x7, T=1, triple (02,00,00), L0[8]=06) + 2x tag11 (N=0+C11,
  triples (00,00,00)/(00,00,04)). 3 reopened = N-kills 1->0, L0 ==
  base-valid L0 exactly (head-only muts: s07 02->d8, s09 02->00,
  s15 02->00): s07-m39 (02,00,00)/T0/08=02, s09-m31 (02,04,00)/T1/08=02,
  s15-m38 (02,08,00)/T0/08=02.
- FREEZING DISCRIMINANT (zero-loss): key = 51B-non-sig AND led=09 AND
  L0[4]==02 AND L0[6]==00 AND L0[8]==02 AND L0[5] in {00,04,08} (exact
  observed set, Q5(e) unknown-ctx-SKIP); rule = refuse iff tag11 OR
  N!=1 (S1-consistent: Q5(a) S1 (09,L0[6]=00) = {01,10}x1, 11x0).
  In-key: 5 valids (s03-n64, s07, s08-n65, s09, s15 bases, all N=1)
  PASS + 3 reopened (N=0) REFUSE. Splits: s14-n65 N=0 valid by L0[8]=06
  (out-of-key SKIP->ACCEPT); tag11 valids by L0[4]=00; N=2 valids by
  L0[4] in {04,00}/L0[6]=80. T NOT keyed (rule holds T=0/1 both sides).
  13/13 valids + 3/3 re-close by construction; redrive proves (H46).
- FIX SHAPE (shaped-uncut at F10a): (HUNK-A) inside is51 pre-gate: sig
  rows fall through UNCHANGED; non-sig + in-key -> N-only check (tag11/
  N!=1 FAIL else OK-final, fail-open on missing heads); non-sig +
  out-of-key -> SKIP as today; monotonic close-direction vs today (all
  non-sig SKIP). (HUNK-B) B1: cnt[0]!=1 -> SKIP after modes-narrow;
  pure-gated, tc==1 leg untouched. c19/H1/H2/F9c-hunk untouched.

## H46. P0-close statement (LANE-VERDICTED 47/47+8/8+43/43; tree close R11-owed)

F10b FIX (2 hunks) + FULL REAL proof. (GAPLOG-u6x FLUSH10b + VERDICT
L83-95, FIRST-HAND. F9a/b/c ledger base L52-77, FIRST-HAND.)

- HUNK-A 51B-reopen repair (lz_u6v_q1_gate, post-edit L545-602; replaces
  F7 pre-gate L541-564): sig-branch = exact inversion of the 3 F7
  early-returns (sig rows fall through to full path UNCHANGED); non-sig
  + in-key (09/02/{00,04,08}/00/08=02) -> N-only check (tag11 FAIL,
  nn!=1 FAIL else OK-final, fail-open on missing heads); non-sig +
  out-of-key -> SKIP.
- HUNK-B B1 tc==1 narrow (lz_u6v_b1_gate, post-edit L784-793 insert
  after modes-narrow): cnt[0]!=1 -> SKIP; tc==1 leg L794-822
  byte-untouched (P1 intent kept).
- COMPILE: cc -std=c11 -Wall -Wextra -fsyntax-only + -c + link => CLEAN
  zero warnings; include -H confirms shim ./lzmesh.h; ZERO portrepo
  contact. Baseline binary reproduces F9c EXACTLY (valids + REV-8 diffs
  empty: 30/47 + 5/8 — lane continuity, no drift).
- FREEZE: not a git repo -> edit-records + behavior. Textual: only the
  two matched blocks replaced (change records L541-564, L775-783orig);
  c19/H1/H2/F9c-hunk/A2-A6 outside both, F9c hunk intact L603+ post-edit.
  Behavior: 30/30 accepting valids identical ret, 5/5 held REV-8
  identical, o79 6/6 identical, mut-spot 27/27 accepting identical + 0
  DOWN.
- VALIDS 47/47 ret==raw EXACT (verify_a8.py vs added_r10.log, bad=0):
  delta = EXACTLY 17 B1-side 0->raw (34 diff lines, nothing else). 51B
  13/13 (incl s14-n65 N=0 via L0[8]=06 split + 2 tag11) + 59B 8/8 + 75B
  5/5 + B1-side 21/21.
- REV-8 8/8 refused: delta = EXACTLY 3 keyed-path re-closes (s07-m39
  100->0, s09-m31 64->0, s15-m38 64->0 — F7 regression CLOSED on the
  keyed path); 3 sig-path (s01/s04 N, s02 A6 b8=00) + 2 59/75 ctx-arm
  (N=1!=2) held.
- O79-SHAPE 6/6 IDENTICAL pre/post (all 0/0, first-block-only + later-
  block bo!=fo path intact). 62880B scratch-ceiling vector still absent
  in rig -> gap stands (F8 gate-level proof only).
- L0CAP GREEN: A2-A6 code untouched; ARM refuse 6/6 51B (3 sig-path + 3
  keyed-path); census over 422 added MUTs: 103 51B-non-sig, 45 in-key
  ALL (N=1, no-tag11) PASS, 58 out-of-key SKIP -> repair closes EXACTLY
  the N-kill class, zero collateral on real-mutant pool.
- MUT-SPOT 43/43 agree (base 27/43): 16 UP ALL B1-side ret==raw exact
  (s01/s02/s04/s09/s11-n33-e01+e09/s11-n512/s12/s13 e05/e09), 0 DOWN.
  Monotonic: B1 widen-accept + Q1 close-on-N-kill-only.
- VERDICT U6X-REFINE LIVE: 47/47 + 8/8 + o79-shape + L0cap + 43/43 +
  freeze + compile clean. Both P0 blockers closed with zero-loss
  discriminants (B1 tc==1 per Q5(b); 51B keyed N-only per Q5(a)+(e)).
  NO commits. Proof kept under tmp/impldec/u6x_redrive/
  ({probe,verify,census}_a8.py, redrive.c, lzmesh.h, a8*.txt).
- Gaps carried (non-blocking): (1) 62880B scratch-ceiling redrive
  impossible (no such vector in rig); (2) B1 hi-leg (L>ALIGN32(ds)-4)
  vs Q5(b) no-cap-in-u8 tension UNTOUCHED (zero tc==1 large-L R10
  vectors; leg kept as proven P1 intent); (3) keyed-context sets (51B
  L0[5]{00,04,08}, 59/75 triples) exact-observed n=small -> revisit on
  new N-evidence.
- CLOSE STATEMENT: P0 is CLOSED lane-side (lane-binary proof 100%:
  47/47 ACCEPT ret==raw + REV-8 8/8 refused + 43/43 mut-spot + freeze +
  compile clean, own-rig redrive, coord-authorized). Tree close needs
  (i) M36 merge (T3..T6 owed; T5 mandatories load-bearing post-F7-
  regression), then (ii) R11 battery (same pools/seeds/pinned oracle:
  47/47 re-accept + 8/8 re-close + 422-triage + 0 new + R10R1/R10R3 +
  R9R1/R9R2 lineage). R11-owed. Never cite P0-verified before R11.

## H47. audit-R23 record (FLUSH9a + ios-R3 + specappend-R10 rigor)

Scope: FLUSH9a recon + ios-R3 GO + R10 second-hand + refresh23
weakest-2 + ONE refutation experiment. (CLAIMS-AUDIT-R23 L1-282,
FIRST-HAND. GAPLOG now carries F9b/F9c beyond brief center — used as
confirmation legs, flagged where they obsolete.)

- T1 FLUSH9a recon: method SOUND-in-design (agreement-across-sibs right
  primitive for header recon PROVIDED sibs span >1 op family; 2/2 repro
  xcheck R10R1/R10R3 REAL-but-thin, recon-grade not proof-grade) + 3
  flags: (a) thin tail unnamed (>=2 minimum, op-diversity UNSTATED —
  per-row sib+op table owed, feeds T5); (b) "51B-class REAL-PROVEN
  pending redrive" oxymoron -> DOWNGRADE "REAL-RECONNED, proof pending
  (F9a); CONFIRMED at F9b"; (c) "59/75 LIVE DEFECT CONFIRMED on real
  bytes" one grade early at F9a -> "recon-indicated (F8 Q9/Q11
  predicted exactly this)", TRUE confirmation at F9b baseline (credit
  the PAIR). Reopen-risk CORRECT + triple-agree F8->F9a->F9b (same 3
  rows s07-n100 m39 / s09-n64 m31 / s15-n64 m38; F9b = decider).
  N-alone-cannot-split MEASURED not inferred (59/75 REV-8 SHARE N=1
  with valids); F9c exact-triple arm = context split, carried as gap
  (2-sample overfit watch). R11-falsifiable YES cleanly (named falsifier
  per prediction; recon-vs-true divergence surfaces AS R11 mismatch =
  the mechanism; attribution via R10R1/R10R3 pins + T5 fence).
- T2 ios-R3: GO STANDS as floors + no-regress (regression-grade STRONG:
  558 byte-identical + set-identical imports + libSystem-only + minos
  honest + DUT triple-pinned = no-drift PROVEN, floors PROVEN; own gap
  list complete, no hidden caveat). M35-delta coverage BLIND by file's
  own record: fire-nowhere = untested-new-code YES exactly (file SAYS
  so — finding is for CITERS, not file). Inference-direction safe
  (identical-bytes firing still satisfies no-drift; coverage already
  disclaimed). M35 8-pin FAILs via shape-absence: same blind-spot class
  as unit, disclosed, carry-don't-relitigate. Verdict: GO STANDS
  floors+no-regress; ANY M35-delta citation -> CONDITIONAL (absolute
  pins owed: u32-golden + over-long-5B); qualifier-carry MANDATORY:
  "GO (no-drift + floors; new-shape coverage blind)".
- T3 specappend-R10: second-hand marks HONEST, zero unmarked (H38-H44
  re-read line by line; 4 marks all genuine: R19 cross-legs WALL-
  BLOCKED; R8-line second-hand split correct; refresh21 3xSTALE; #27
  PARTIAL-STALE x3 corrections all VERIFIED true). TC2 "PROVEN live
  port-side" = audit-R18 downgrade vocab, wall caveat in-line. Normative
  NONE holds (append-only, v2.md unedited). UPHELD.
- T4 refresh23 weakest-2: 5 substance-folds UPHELD (audit-R22 FULL
  verbatim-grade incl traps; mailbox #28/#29 staleness correct; Q7/
  IOS-R3 T3b-notes; verdict-R17 carry no grade stolen). (i) R5-SECOND-
  HAND fold: text accurate, category DOWNGRADED -> intake-fold
  ("intake-fold (audit-grade hold), direct owed"; never cite R5 numbers
  beyond audit grade; R20/R21-cut precedent). (ii) FLUSH9a fold: labels
  DOWNGRADED per T1 + row marked STALE/SUPERSEDED by F9b/F9c (R23 "fix +
  redrive + VERDICT owed" STALE on all three — fix cut, redrive run,
  partial filed; LIVE blockers exactly B1-17 + R8-3 at grade). No content
  falsified.
- T5 ONE refutation experiment: SIB-DIVERSITY fence (weakest NEW load-
  bearing = F9a thin tail: 2-3-sib / single-op rows unnamed, carrying
  R11-mismatch attribution risk). u6x lane, BEFORE R11, script-only zero
  decodes: re-run analyze.py report mode -> per-row (sib count, op-family
  list, agreeing-fields mask) -> FREEZE table; THIN = sibs<3 OR single op
  family, FAT = >=4 sibs >=2 families; publish THIN list pre-R11.
  Prediction: R11 valid-row mismatches concentrate THIN. Falsifiers: ANY
  FAT-row mismatch REFUTES recon method itself (re-open ALL 47); ZERO
  mismatches retires fence. Guard: freeze BEFORE R11 lands (post-hoc
  re-flag = M31-class tuning risk; R22-T5 discipline).
- Gaps owed (not findings): F9b/F9c fold; THIN-row table + frozen fence;
  ios absolute pins; Pass0/R16/L0[6] pre-gates CRITICAL+ (TWO hunks cut,
  second bakes exact-triple from 2 samples); F9c LIVE blockers B1-17 +
  R8-3 (N=0 shared w/ s14-n65 VALID -> L0-context split); T5-replay
  wall-lift; sanitizer PRE-M36; R11 post-M36. No fabrication signal;
  findings are label/category/staleness/qualifier, not data.

## H48. audit-R24 record (refresh24 rigor; fence + narrowing + triple-arm)

Scope: refresh24 4+1+1 grade-split + SIB-fence + narrowing/self-
correction/qualifier + ONE refutation experiment. (CLAIMS-AUDIT-R24
L1-229, FIRST-HAND. Caveat: AMENDLOG-R10 + GAPLOG-pack1 + Q7-dir NOT in
audit read-allow; R10/pack1/Q7 claims graded via audit-R23 + mailbox
corroboration, flagged where direct owed.)

- T1 grade-split 4+1+1: all closes JUSTIFIED, split HONEST. AUDIT-R23
  FULL fold FAITHFUL (T1-T5 incl arithmetic + row IDs verbatim). IOS-R3
  DIRECT fold FAITHFUL (field-by-field vs IOS-R3.md: md5s, mtimes,
  toolchain, 558/558 byte-identical, pins/mutant/M20/enc/hexpins/determ,
  fire-nowhere, floors, nm 11th round, libSystem-only, 138 = 135+3,
  sim-arm64 FOR REAL, __text +7,420, T5 GO + 3 gaps; intake-only caveat
  PARTIALLY relieved smoke-axis only — exact right scope). SPECAPPEND-
  R10 DIRECT fold FAITHFUL-as-corroborated (H38-H44 + normative NONE +
  numbering-slip + 2-rounds-stale basis via audit-R23 T3 + mailbox #31;
  perf-R5 SECOND-direct recorded WITHOUT stealing triage-direct —
  honest split, triage direct STILL OWED). u6x-FLUSH9b+9c fold FAITHFUL
  (17/47 + exact-3-reopen + B1-L0-uniform + full-SKIP-REJECTED + Q1-fix
  + 30/47 + 5/8 + 27/43 monotonic + EXACTLY-1-hunk freeze + HONEST-
  PARTIAL + B1-17/R8-3 + a8 AUTHORIZE-OWED zero bytes; overfit watch
  carried; TIMING NOTE: GAPLOG now carries FLUSH10a census shaped-uncut
  — R24 predates it, fold owed next round). Intake #30+#31 staleness
  calls VERIFIED. Q7-absent NOTE per T3b honest. Split honesty enforced
  ("4 substance + 1 intake + 1 note — never cite bare 4/5"); R23 back-
  split consistent; open-29 = 28+1 fence arithmetic HOLDS.
- T2 SIB-DIVERSITY fence: fold FAITHFUL (every element matches audit-R23
  T5); frozen-as-owed YES (NEW experiment, pre-R11 gate, no table
  claimed frozen yet); zero-decodes honest YES (report-mode re-run over
  existing 47 recons). Well-formedness GAP (inherited from audit, not
  triage's error): middle-band ambiguity — rows with EXACTLY 3 sibs
  spanning >=2 op families are NEITHER THIN NOR FAT; a mismatch there
  has NO assigned meaning. FIX before freeze: (a) conservative sibs==3
  -> THIN (recommended: one line, keeps FAT-refutes sharp) or (b)
  explicit 3-class rule. Scope check: fence covers valid-row mismatches;
  REV-8 re-close stays its own leg (M36 T5 LOAD-BEARING); R10R1/R10R3
  stay reference regardless of class.
- T3 narrowing + self-correction + qualifier: all ADEQUATE, GO SOUND.
  F9a-label narrowing verbatim (traps enforce never-cite-old; R23-u6x-
  row SUPERSEDED; vindication one round late, pair credited). R5 self-
  correction complete + enforced ("intake-fold (audit-grade hold),
  direct owed"; verdict-R18 cites at audit-grade + spec-record only —
  consistent downstream). ios qualifier enforced ("GO (no-drift +
  floors; new-shape coverage blind)" in counts + traps + OPEN-FIXES +
  intake row; M35-delta CONDITIONAL, pins owed). GO-scoped SOUND (no-
  drift PROVEN + floors PROVEN rest on byte-identical 558 + imports +
  DUT triple-pin + 12th zero-warning round; coverage honestly BLIND).
- T4 ONE refutation experiment: TRIPLE-ARM census + R11-accept-set probe
  (weakest NEW load-bearing = F9c exact-triple arm completeness: 59B iff
  (04,02,00), 75B iff (12,00,00), generalized from 2 REV-8 samples, now
  BAKED in dec.c; no frozen prediction — R11 attribution ambiguous
  without one). u6x lane, BEFORE R11, script-only zero decodes: enumerate
  every 59/75-shape row's L0[4..6] triple across 47 recons + Q1 census
  pools (59B:82 / 75B:52) + 43/422 mut-spot rows; classify on-triple ARM
  vs off-triple SKIP; FREEZE predicted-R11-accept-set + full observed-
  triple inventory with counts. Prediction if arm-complete: 59/75 valids
  13/13 ACCEPT regardless of triple (fail-open carries off-triple),
  59B/75B REV-8 2/2 HELD, no valid-row outcome depends on triple
  membership. Falsifiers: (i) ANY 59/75 valid-row R11 refusal REFUTES
  arm-sufficiency (widen to Q5(a)-keyed ctx set); (ii) ANY REV-8 ACCEPT
  on on-triple arm row REFUTES arm-safety (tighten or add N-kill); (iii)
  a 59/75 valid on an off-inventory triple DOWNGRADES the census
  (re-census before M36 bakes further). Guard: freeze BEFORE R11 lands
  (may share sib-fence freeze artifact).
- Gaps owed (not findings): FLUSH10a fold (census filed, fix shaped-
  uncut); verdict-R18 fold (9/21, G6/G16/G17 UP-in-red, G21 staler);
  fence THIN/FAT table + middle-band rule pre-R11; triple-arm inventory
  pre-R11; ios absolute pins; Pass0/R16/L0[6] CRITICAL+; a8 cut+proof
  (B1-17 + R8-3); R5 triage-direct; pack1-P1 start (S5.5-experiment +
  fallback FIRST); sanitizer PRE-M36; R11 post-M36; T5-replay wall-lift.
  No fabrication signal; findings are fold-fidelity (pass) + one fence
  well-formedness gap (inherited, fix owed pre-freeze) + timing folds.

## H49. refresh23/refresh24 fold record (open 28 -> 29; a8-owed SUPERSEDED HERE)

- REFRESH23 (fold-only delta, L0-COMP-holds, no close-count stated at
  grade; FIRST-HAND L1-500, tail beyond L500 unread/uncited): folds
  AUDIT-R22 FULL (G2-UPHELD 2-leg+corroboration + T5-replay caveat + 1
  label downgrade; R21 4+2+2 intake-split; L0-COMP sufficient + 3
  addendum gaps; R5 MUST-complete + enc-quantified; pack1-plan SOUND +
  P3 flag; S5.5-experiment) + FLUSH9a recon (47/47 + 2/2 + 51B-predicted
  + 59/75-defect + REV-8-keyed + reopen-3/6, zero edits) + R5-SECOND-
  HAND via audit T3 (R4 closed-stale; DIRECT fold owed; never cite
  beyond audit grade) + pack1 Task-1-ONLY (RUNNING net-0, P3 gated) +
  #28/#29 (#29 "R22/audit-R22 ENOENT / ends FLUSH8" all STALE; "pack1
  code-zero / ios-absent" HOLD at grade) + Q7 NOTE + IOS-R3 NOTE (NOT
  closes per T3b) + R17 carried (re-grade owed verdict lane). L0-COMP
  ticket HOLDS coordinator-owed SUFFICIENT-AS-OPEN + v2 addendum owed
  (32.9% mass-gated + B-run-list + C-criteria/deadline + Q6-cite); e00
  43B LANE-OUT, e00 RAW n+6; NO triage position; pre-gates no
  interaction. P0: a7-recon-landed / fix-owed / redrive-owed / pre-
  gates-critical / R11-post-M36. Grade split 3 substance + 1 intake + 2
  notes — never bare "4". Open 28 (R22 27 +1 S5.5-experiment). NOTE:
  audit-R23 later DOWNGRADED 2 folds (R5 -> intake-fold; FLUSH9a labels
  + STALE/SUPERSEDED by F9b/F9c) — see H47.
- REFRESH24 (4 substance + 1 intake + 1 note; FIRST-HAND L1-500, tail
  beyond L500 unread/uncited): folds AUDIT-R23 FULL (T1-T5: F9a-SOUND +
  reopen-CORRECT + R11-falsifiable + 2 downgrades; ios-R3 GO-scoped +
  CONDITIONAL + qualifier; R10 HONEST; R23 1 intake + 1 labels + 1 STALE;
  SIB-fence) + IOS-R3 DIRECT (558/558 byte-identical + floors GO +
  fire-nowhere disclosed + 8-flips shape-absence; intake-only caveat
  PARTIALLY relieved smoke-axis; grade per audit-R23 T2) + SPECAPPEND-
  R10 DIRECT (H38-H44 normative-NONE + numbering-slip + 2-rounds-stale-
  basis flagged; R10 "REFRESH22 ABSENT / #27 partial-stale x3" intake-
  lag only) + u6x-FLUSH9b+9c (baseline 17/47 + exact-3-reopen + B1-L0-
  uniform + full-SKIP-rejected + Q1-fix + 30/47 + 5/8 + 27/43 + freeze +
  HONEST-PARTIAL; overfit watch; GAP-1 COMPLIANT-by-construction) +
  MAILBOX #30+#31 intake (staleness calls) + Q7-absent NOTE (probes in
  flight: FLUSH1/2 + o7.py + probe_q7a-d + res files, dir-listing-only;
  NOT close per T3b). L0-COMP HOLDS (grade stands, addendum still owed).
  P0: a7-round-1 HONEST-PARTIAL 30/47 + 5/8 + 27/43 + freeze; a8
  AUTHORIZATION OWED repairs-NOT-cut (zero a8 bytes at grade);
  F7-regression BINARY-PROVEN (M36 T5 REV-8 re-close LOAD-BEARING);
  pre-gates CRITICAL+; 62880B-gap persists; N-alone DEAD both fronts.
  New: SIB-fence + F9a-labels NARROWED + R5 RE-GRADED intake-fold +
  R23-u6x-row SUPERSEDED + ios-qualifier ENFORCED + ios-absolute-pins
  owed (u32-golden + over-long-5B). Split enforced never bare-4/5. Open
  29 (R23 28 +1 SIB-fence; Q7 note net-0; packer net-0; ios net-0 — R3
  DIRECT replaces absent-note). NOTE: R24 P0/a8-owed rows SUPERSEDED by
  F10a/F10b HERE (census filed, hunks cut, LIVE verdicted — never cite
  a8-owed-list as current).

## H50. verdict-r18 record (9/21 HOLD; G6/G16 UP-IN-RED; premise STALE HERE)

Re-derive on refresh23 + audit-R22/R23 + specappend-R10 + ios-R3 +
u6x-FLUSH9a-c (30/47 + 5/8, a8 proving). (REFRESH18-NOTES Flush 1-4
L6-58, FIRST-HAND.)

- Flush 1 reads: refresh23 + AUDIT-R22 FULL + AUDIT-R23 + SPECAPPEND-R10
  (H38-H44, normative NONE) + IOS-R3 (first direct M35) + u6x F9a+b+c +
  pack1 Task-1-ONLY + Q7 ENOENT + MAILBOX #30/#31 + PERFMUST-R5 at
  audit-grade + spec-record (NOT direct — outside read-allow; hygiene
  "never cite R5 numbers beyond audit's grade until direct" honored) +
  R17-basis files carried (flagged, no file) + R22-notes via #30
  restatement (flagged).
- Flush 2 gate table: 9/21 hard-GREEN (G1/G2/G3/G4-STALE/G7/G9/G10/G13/
  G15 + wall/iOS). NO state flips. G6 NO-GO partial UP-IN-RED (FIRST
  real-byte decoder-differential: F9b 17/47 + F9c 30/47 delta EXACTLY 13
  59/75 0->raw + 43/422 monotonic agree-direction PROVEN + EXACTLY-1-
  hunk freeze + audit-R23 rigor + REV-8 59/75 HELD on ARM where N-alone
  MEASURED-dead; P0 still OPEN in tree at grade: ZERO merged u6x bytes,
  blockers B1-17 + R8-3 exact, pre-gates CRITICAL+ UNRUN, exact-triple
  overfit watch, 62880B gap, R11 waits M36; F7 REGRESSION PROVEN-binary
  — M36 T5 REV-8 re-close now LOAD-BEARING; HOLDS: c19-CLOSED-M35 12/12,
  P0-non-growth, s313 CLOSED, #53/#58 STANDS — R19 AND R3 run no wrap
  probes). G16 NO-GO narrow UP-IN-RED (a6 -> a7 HONEST-PARTIAL w/ REAL
  binary proof + GAP-1-compliant-by-construction; HONEST PARTIAL NOT
  LIVE — LIVE = 47/47 + 8/8; blockers + pre-gates + Q5-reconcile/GAP-2
  rework risk + 422 FULL spot owed (43/422 done) + 62880B gap; re-green:
  a7-round-2 + pre-gates + re-redrive + VERDICT + M36 + R11 + quiet-rig
  + LSan-battery/fuzz). G8 NO-GO UP-IN-PARTIAL-small (pack1-plan SOUND +
  P3-flag + S5.5-experiment + R10 record; packer STILL PRE-CODE; L0-COMP
  coordinator-owed + addendum). G12 NO-GO UP-IN-RED-small (+S5.5
  experiment + SIB-fence + R23 folds + R10 record + thin-tail FLAG;
  S5.5-accounting + tag-11-r2 + bisection + higher-u still gate). G17
  NO-GO UP-IN-RED (R5 FRESH BASIS — "R5 ABSENT" STALE: MUST COMPLETE +
  enc QUANTIFIED 1.70x/0.76x/<2x, cited at audit-grade + spec-record;
  still gates: (a)(b) UNVERIFIED, HUF-dec GAP, over-long-accept GAP, PM
  STATIC, O5 open). G2 GO labels-NARROWED (two-leg + corroboration;
  oracle-recorded + port-side value-confirmed; chain bottoms M35-T5
  single-source, T5-replay owed). G1/G3/G4-STALE/G7/G9/G10/G13/G15 hold
  (G4 GO-STALE qualifier-applied; G15 o79-guard re-proven + 62880B gap).
  G5/G11/G14/G18/G19(GO-M34-STALE)/G20 hold red. G21 DOWN-IN-RED STALER
  (6 rounds: §2/§3/§4 refresh12-basis). wall + iOS GO (staleness graded
  direct: R23 R3-absent NOTE SUPERSEDED; R23 u6x-owed list SUPERSEDED by
  F9b/F9c; R23 R5-fold tagged INTAKE-grade; R10 triage-basis 2-rounds-
  stale intake-lag; #27 corrections VERIFIED; R17 lines STALE; Q7 ENOENT;
  no new wallaudit, prior PASS stands; iOS evidence-UP with qualifier-
  carry MANDATORY; absolute pins owed; DUT M35, re-green owed final).
- Flush 3: ~95% HOLD (decoder ~96% HOLD, encoder ~94% HOLD, verification
  ~94% UP-1 to 95, publish ~55% HOLD). NOT 96%: P0-in-tree + a7-round-2-
  pending caps (capped axis = tree state, not lane proof). Verification-
  axis note: R19/Q6/R10-fold do NOT advance the S5.2 oracle axis (third
  oracle-less round incl R18; T5-replay still the closer, now load-
  bearing for G2); R10-fold advances RECORD axis (H38-H44, HONEST
  marks); UP-1 comes from MUST-complete perf + direct-M35 iOS + audit
  rigor. Publish-axis note: 55 HOLDS (B1-license undecided blocks all;
  docs 6-rounds-stale; publish-R2 gated B1+B5). Blockers ranked 1-12 +
  cheapest closes 1-17 (TOP cheap: L0[6]-boundary probe ~30 cells/<60
  decodes; S5.5 re-analysis ZERO decodes; SIB-fence ZERO decodes) + reds
  12 / greens 9 + in-flight list.
- Flush 4 draft update (header + REFRESH18-OVERALL prepended, R17
  demoted SUPERSEDED inline; §1 rows prepended; §2/§3/§4 untouched
  6-rounds-stale). No commits. Wall held.
- STALE-PREMISE FLAG (FIRST-HAND): R18 DUT = F9c (30/47 + 5/8,
  a8-proving) vs F10b LIVE (47/47 + 8/8 + 43/43) filed HERE — re-grade
  owed next verdict; never cite R18's P0-open premise as current. R18's
  grade (9/21 HOLD) + UP-deltas + staleness calls stand as graded.

## H51. ios-R3 record (GO-scoped SOUND; M35-delta CONDITIONAL)

Standalone older-iOS re-verify on M35-close DUT. No src edits (build via
ios/Makefile.ios only). No commits. No oracle contact. (IOS-R3 §0-5
L6-123, FIRST-HAND.)

- DUT: M35 CLOSED (enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept; u31/u6x 0
  refs NOT in tree). enc sha256 c605ad41… / md5 4a99a054 / 5735 lines /
  206343B / mtime 12:10:36 (= M35 T1/T2 pin verbatim). dec sha256
  e181dbf0… / md5 9d14f2c0 / 1767 lines / 63544B / mtime 12:10:52 (= M35
  c19 pin). cli c1d663cb… (== M21-M34), header c5f46459… (== M21-M34).
  DECISIONS 941e2c30… / d6487f65, ends M35 12:17:07. Re-verified twice
  post-run (shas + mtimes + DECISIONS frozen pre=post, no racer window).
  Toolchain Xcode 27.0 / clang 21.0.0 / SDK 27.0. Suite staged verbatim
  (gen11.py sha-identical to R2; runners differ paths-only; zero
  port-source contact).
- T1 build PASS exit 0, zero warnings (-O2 -Wall -Wextra, grep 0) all 3
  slices + host baseline (12th zero-warning round). Sizes vs R2: device
  lib 88,664 (+7,448) / cli 125,184 (+16,544); sim-arm64 lib 93,616
  (+8,288) / cli 126,216 (+16,672); x86_64 lib 97,832 (+7,424) / cli
  96,456 (+8,360). Binary identity sha256-16 pinned (device/sim/x86_64
  cli+lib, staged signed sim_cli, host_cli).
- T2 smoke PASS: 558/558 sim + 558/558 host, ZERO drift, PASS lines
  byte-identical diff-clean (stronger than agree). Sim-arm64 on booted
  iPhone 17 Pro sim 7AF381E4 (explicit UDID), ad-hoc-signed, stdio
  redirect. All 558 R2 pins reproduced (ascii60/n001000/n004096/n032768/
  bare-5/e02-reject/empty/p2n35/p7n100/zeros100/E2a-slivers/U10-CNT/
  run22/SHAPE-R/E2b-TERM/SHAPE-P-SUF/R12/R12B/R12CD+6-oracle-hexpins+9-
  vetoes incl cdvTR n15/n35/e00-vecs/L0-sweep/ZA-14/14). u32/c19 fire
  NOWHERE (trailing-short vetoes hold RAW — D1-family needs r2-live+
  trail, absent; zero over-long-5B forges — c19 target absent; rc-
  identical every decode cell, zero flips). Mutant 51/51 sim==host agree
  (rc in {0,10}, zero crashes) + M20 CLI-cap 4/4 via SIMCTL_CHILD_
  DECODE_SIZE. Enc bytes 231/231 identical; 14/14 hexpins; stderr silent
  every accept cell; determinism 8/8.
- T3 floor PASS UNCHANGED: verify exit 0. vtool: device
  LC_VERSION_MIN_IPHONEOS 7.0, sim-x86_64 7.0, sim-arm64 LC_BUILD_VERSION
  IOSSIMULATOR minos 14.0 (ld-enforced, no sub-14 arm64-sim runtime —
  platform reality, same R1-R2). nm -u SET byte-identical R2 all slices
  (11th round zero import delta; 19/19/18); forbidden grep empty; otool
  -L libSystem-only; 5/5/5 API; _lzmesh_* 138 per .a (was 135, +3 = u32
  funcs; c19 adds zero, harmless-in-a-.a class). sim-arm64 launched +
  passed 558/558 FOR REAL (14.0 floor exercised); device/x86_64 static-
  only (no physical device, same R1-R2).
- T4 size + warnings PASS, no anomaly: 0 warnings ios + host. Growth
  code-only (sim-arm64 __text 62,376 -> 69,796 = +7,420 u32+c19; __TEXT
  page-crosses explain CLI deltas all slices; libs +7.4-8.3KB code).
- T5 GO all floors (device 7.0 / sim-x86_64 7.0 / sim-arm64 14.0-ld),
  zero regressions (558/0 sim, 558/558 host). Spec/corpus context: v2
  has no deployment section (spec adds no OS constraint); M35's 8 unit
  FAILs = stale test-lane pins (M23/M30-class, oracle-refuted at merge:
  5 over-long-5B + 3 D1-COMP) — suite asserts roundtrip/agree, never
  oracle bytes, 8 flip shapes absent here (proven by zero-drift 558).
  SANITIZER-R1 GO stands M34-DUT; M35 delta unsanitized. Gaps (non-
  blockers): (a) no physical-device run; (b) u32-TC2 + c19-B2 NO
  absolute sim pins — no-drift-only, same blind-spot class as unit
  (M28/M32/M34); (c) M35 flips via shape-absence only; suggest u32-
  golden + over-long-5B absolute pins next round.
- GRADE (per audit-R23 T2 + audit-R24 T3, both FIRST-HAND): GO-scoped
  SOUND (floors + no-regress). M35-delta citation CONDITIONAL (absolute
  pins owed). Qualifier-carry MANDATORY: "GO (no-drift + floors;
  new-shape coverage blind)". R3 relieves intake-only on smoke/no-drift
  axis (DIRECT on M35); absolute-pins gap remains.

## H52. packer Task-2 tables + M36-checkpoint record

- packer-Task2 S3.7-tables-R1 FLUSHED (GAPLOG-pack1 Task-2 L88-106,
  FIRST-HAND; Task-1 L16-86 base): appended lzmesh_enc.c PACK1 S3.7
  region (NEW, 137 lines after u32 tail; pack1-lane enc now 5872 lines):
  lzmesh_pack1_w23 (34-clz/min exact), lzmesh_pack1_kraft_ok (==0x10000
  gate + degenerate single->two-1-bit), lzmesh_pack1_canon (canonical
  ascending bit-reversed LSB-first, Kraft-gated, maxlen 5/10 enforced),
  lzmesh_pack1_lengths (S2.6 count0 decline, degenerate 1-bit exact,
  w23->solve->double->maxlen loop) + lzmesh_pack1_solve STUB (clean
  fail). Zero behavior change: nothing calls region. HELD (M34): solver
  internals (package-merge exact steps are CR-owned; S3.7 text pins
  control flow only); stub fails clean; overflow path doubles to maxlen
  then fails clean; no fake-optimal risk (u31/u33 lesson). ## VERDICT
  owed at merge battery (P4). Compile cc -std=c11 -Wall -Wextra -I
  tmp/portrepo/include -c => CLEAN zero warnings (header allow-listed,
  no port .c touched). Untouched: u27-u32 regions, terminator. NO
  header-writer, NO smoke, NO tests this round (later attempts per
  brief). NOTE: MAILBOX-#33/#34 "Task1-only code-zero / a4 not started"
  STALE HERE (Task-2 filed). P3 stays GATED (S5.5-predicate-vs-Q6
  experiment + fallback line FIRST, per audit-R22 T4/T5 via R23/R24).
- M36-checkpoint (IN-PROGRESS, T1-T2 only; DECISIONS.md M36 L1376-1390,
  FIRST-HAND): MERGE-M36 Round-24 (dec-u6x R10 P0 over-fire refine).
  T1: u6x VERDICT U6X-REFINE LIVE verified (GAPLOG-u6x L93-94: 47/47 +
  8/8 + o79-shape + L0cap + 43/43 + freeze + compile). Port-vs-lane dec
  diff pre-merge = EXACTLY H1 (F7 Q1-51B pre-gate base) + HUNK-A (keyed
  N-only repair) + F9c (59/75 ctx-arm) + H2 (F7 B1 modes narrow) + HUNK-B
  (B1 tc==1) + standing M23 comment line (118 diff lines). Port dec 1767
  lines, lane 1879. Enc: port==lane byte-identical (cmp silent, 5735
  both); pack1 no-emission -> enc untouched this round. T2: dec
  wholesale cp lane->port + M23 1-line re-apply (port wording "both
  callers reject" kept); residual vs lane EXACTLY the M23 line
  (1317c1317). Port dec now 1879 lines / 68842B. Lane mtime 12:54,
  stable. Zero other merge edits. T3..T6 PENDING. NOTE: MAILBOX-#34
  "DECISIONS ends M35 (no M36)" STALE HERE (T1/T2 flushed). Merge-tree
  enc 5735 vs pack1-tree enc 5872 = separate trees, NO conflict (pack1
  S3.7 region uncalled, zero-behavior-change by construction; u6x lane
  never touched enc).

## H53. Open-register updates (SPECAPPEND-R11)

- O-H48 u6x-LIVE lane-verdicted, tree-pending (was O-H43 a6-PARTIAL,
  now FIRST-HAND — GAPLOG-u6x read direct this round): FLUSH8-partial
  -> F9a recon -> F9b baseline -> F9c Q1-fix (30/47 + 5/8 HONEST PARTIAL)
  -> F10a census (B1-mechanism + 51B-discriminant, shaped-uncut) -> F10b
  LIVE (47/47 + 8/8 + 43/43 + freeze + compile). Tree close = M36 T3-T6
  (O-H49) + R11 (O-H50). Pre-gates Pass0 + R16-probe + L0[6]-boundary
  STILL UNRUN, now CRITICAL+ (THREE hunks baked: F7-a5 pow2-arm + F9c
  exact-triple + F10b N-only key; run BEFORE M36). SIB-fence THIN/FAT
  table + middle-band rule UNFROZEN (owed pre-R11; recommend sibs==3 ->
  THIN). Triple-arm on/off inventory UNFROZEN (owed pre-R11). 62880B
  TRUE-vector gap stands (o79 TRUE-79B self+cross owed at M36 T5). B1
  hi-leg vs Q5(b)-no-cap tension untouched. Keyed sets n=small (revisit
  on new N-evidence). Overfit watches (F9c triples, F10b key) retire-or-
  widen at R11 (widen to Q5(a)-keyed ctx on valid-refusal).
- O-H49 M36 dec-u6x merge (was O-H44 pending; T1/T2 FLUSHED, T3..T6
  owed): T1 VERDICT-verified + diff EXACTLY 5 gate-hunks + M23 (118
  lines); T2 wholesale cp + M23 re-apply (port 1879/68842B). Owed: T3
  gates + T4 unit + T5 MANDATORIES (o79-guard TRUE-79B self+cross +
  tag-11-shape legs + REV-8 8/8 re-close LOAD-BEARING post-F7-regression
  + q1-gate review incl N-only key/triples/pow2-arm + overfit watches;
  c19a escape-31 + c19b tag-11 cheap-queue) + T6 smoke. Sanitizer re-run
  on M35 tree PRE-M36 (GO-M34-STALE until then; c19 accept-path escape-31
  full-u32 + u32 566 lines ZERO executions; F1 re-triage, F2 rides;
  R19/R3/R5 = usage evidence, NOT a run). DUT-becomes M36.
- O-H50 R11 post-M36(u6x) CRITICAL PATH (was O-H45; unrun): 0-new-rows
  gate + R10R1/R10R3 regression + REV-8 8/8 re-close + 422-mut triage +
  R9R1/R9R2 lineage; same pools/seeds/pinned oracle; R10 DUT=M33; M35
  lands first. Decides P0-close + attribution close (Pass0/R11). Fences
  decide attribution: SIB-fence (tail-vs-method) + triple-arm inventory
  (arm-vs-census). Never cite as post-M35. (R23/R24/R18/#34 carry.)
- O-H51 R7-run STAGED post-clean-dec (was O-H46; carries): re-stage
  MANDATORY (rebuild + re-freeze + re-pin + re-smoke + rm dry-run shards
  + re-point probe.py PORT); then 11-slice campaign (E1 drop u27+u29+
  u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD + TRAIL 96 + g2b growth
  + E2a hold; decode-0 MUST hold = Q1/B1 safety re-gate; s313 Adv-0
  holds; R6 DUT=M28c stale). R7-on-M35 = enc-census-only FLAG, not
  campaign. (R23/R24/R18/#34 carry.)
- O-H52 u34-shape LICENSED-target, packer-core-first (was O-H47;
  carries + Task-2 advances P1 one step): lead e05 n62/63B lit-only
  golden (LCG-u8 s7, m000a tc2 lc2 lic60 dc0 bo12 fo52, RT-OK, full bytes
  H39); 3 binding constraints stand (packer-core FIRST incl 63B/43B
  VERDICT at merge battery; exact-shape-routed never edge-gated;
  (family,k)+margin gate, litc-threshold DEAD; LCG-class detection
  u34-owned). Task-2 tables R1 cut (w23/Kraft/canon/lengths + solve
  STUB, HELD); owed: solver internals + header writer (S3.8 + S3.5
  batch-40) + P2 index/pads + P3 tests/rollback (experiment + fallback
  FIRST) + P4 self-tests + merge-battery legs per u33 Task-3 bar. e00
  43B LANE-OUT until L0-COMP rules.
- O-H53 L0-COMP-ticket OPEN coordinator-owned (carries; SUFFICIENT-AS-
  OPEN graded audit-R22 via R23; NO triage position; NO decision): mass
  4515 cells / 97.2% HUF / smallest n43; exclusion + non-transfer walls
  data-cited (Q6(a) second witness); sequence R19->packer-core->Q6->
  first-shape; options A/B/C with costs. v2 addendum owed: (i) HUF-mass-
  gated 32.9% (4389/13325); (ii) option-B run-list; (iii) option-C
  criteria + latest-decision round; + Q6 cite. e00 43B stays LANE-OUT;
  e00 stays RAW n+6; never cite e00-E1 closable; never lead any emission
  round with e00. (R23/R24/R18/#34 all HOLD.)
- Status flips vs R10 register: O-H43 u6x-proof CLOSED-lane (FLUSH8-
  partial -> F10b LIVE, SECOND-HAND -> FIRST-HAND; tree close = O-H48/
  49/50); O-H44 M36 checkpointed T1/T2 (was pending; T3..T6 owed ->
  O-H49); O-H45 R11 carries -> O-H50 (fences added: SIB + triple-arm);
  O-H46 R7 carries -> O-H51; O-H47 u34 carries -> O-H52 (Task-2 tables
  R1 cut, solver HELD); L0-COMP carries -> O-H53 (holds + addendum);
  O-H12/O-H13 over-fire CLOSED-lane (47/47+8/8 lane-verdicted H46; tree/
  battery proof rides O-H50); GAP-1 COMPLIANT-by-construction (F9c
  exact-triple + fail-open SKIP; F10b N-only key extends 51B arm);
  GAP-2 B1-pin CONSUMED (tc==1 + tok-pattern + L-form per Q5(b), proven
  F10a/b); R16-probe + Pass0 + L0[6]-boundary still owed CRITICAL+
  (THREE hunks baked); O-H26 T5-replay carries EXTENDED (TC1 + TC2/B2 +
  escape-31/tag-11/sweep; closes G2 single-source caveat); ios-absolute-
  pins NEW (u32-golden + over-long-5B sim pins next round; relieves
  CONDITIONAL); Q7 5th+ miss (probes in flight per R24 dir-listing-only;
  NOTE not close; docket = Q6-followups + dense-island + T3-4pt + SIB +
  triple-arm); refresh23-u6x-row SUPERSEDED (F9b/F9c); R24-a8-owed-list
  SUPERSEDED (F10a/F10b); R18-premise STALE (F9c-DUT vs LIVE, re-grade
  owed); MAILBOX-#34 pack1-hold STALE (Task-2 filed); MAILBOX-#34 no-M36
  STALE (T1/T2 flushed); O-H3/O-H4/O-H5/O-H8/O-H9 unchanged (STANDS:
  U10-CNT / Huffman frontier / u32-outpos-shift / primes-BLOCKED /
  #53/#58 merge-proof-only — R3 runs no wrap probes either); O-H19 s313
  CLOSED stands (ZERO action).

## H54. Consistency ledger (SPECAPPEND-R11)

FIRST-HAND (read this session, lines verified):
- H45 F10a census + discriminant + fix-shape: GAPLOG-u6x FLUSH10a L78-82.
- H46 F10b 2-hunk cut + full proof + VERDICT LIVE: GAPLOG-u6x FLUSH10b +
  VERDICT L83-95. F9a/b/c ledger base: GAPLOG-u6x L52-77.
- H46 u6v/u6w/F7 gate text (Q1/B1 regions, call sites): GAPLOG-u6x
  FLUSH2-7 L8-40 (base context, not re-folded).
- H47 audit-R23 Tasks 1-5 + §5 experiment + §6 verdicts + gaps:
  CLAIMS-AUDIT-R23 L15-282 (scope/method L1-14).
- H48 audit-R24 Tasks 1-4 + §5 verdicts + gaps: CLAIMS-AUDIT-R24 L15-229
  (scope/method/caveat L1-13).
- H49 R23 deltas + L0-COMP + counts + P0: REFRESH23-NOTES L1-353 (lines
  beyond L500 unread, uncited).
- H49 R24 deltas + L0-COMP + counts + P0: REFRESH24-NOTES L1-500 (lines
  beyond L500 unread, uncited).
- H50 R18 flush1 (reads) + flush2 (gates) + flush3 (percent/blockers) +
  flush4 (draft): REFRESH18-NOTES L6-58.
- H51 IOS-R3 DUT + T1-T5: IOS-R3 L6-123.
- H52 pack1 Task-2 tables + stub + compile: GAPLOG-pack1 L88-106
  (Task-1 L16-86 base).
- H52/H53 M36 T1/T2 checkpoint: DECISIONS.md M36 L1376-1390.
- H53/#34 MAILBOX #34 L1469-1521 (+ #28-#33 L1147-1468 context, direct).
- AMENDLOG-R10 + APPENDIX-H H38-H44 base: AMENDLOG L905-996 + APPENDIX-H
  L2016-2811 (read as base, not re-folded).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via AMENDLOG
  + GAPLOG/audit cites (SPECFINAL-v2.md body unopened).
- Q5 (a)(b)(e) mechanism content (S1 ctx tables, tc==1 gate, keyed
  predicate): via GAPLOG-u6x F10a/b cites (Q5 file unopened this round;
  H24 re-states the tables).
- Q3-QA N-regime table + P1 B1-range/tok-pattern + P1-UNSAFE: via
  GAPLOG-u6x F9a/F10a cites + H1-H4 (Q3/P1 files unopened this round).
- FUZZDEC-R10 campaign + added_r10.log + R10R1/R10R3 true bytes + 259
  e00 rows + 422-mut pool: via GAPLOG-u6x + audit cites (fuzzdec +
  vectors unopened; verify_a8.py-vs-added_r10.log = lane-side, not
  re-verified here).
- DECISIONS M35 (T1-T6, 925/8, 178/178, 5735/206343B, 1767) + M33/M34
  windows: via R18/R24/IOS-R3/MAILBOX cites (only M36 T1/T2 L1376-1390
  read direct this round).
- audit-R22 FULL (Tasks 1-5, 2-leg, downgrades, experiment): via R23
  fold + R18/R24 cites (file unopened).
- PERFMUST-R5 numbers (MUSTs, 1.70x/0.76x/<2x): via R23/R24/R18/#34
  cites at audit-grade + spec-record (file unopened; triage-direct
  STILL OWED — never cite beyond audit grade).
- Q6/Q4/census/R19/R18/u32/c19-lane detail: via H19/H20/H38-H43 + R23/
  R24/R18 cites (artifacts unopened this round).
- R14/R17/R8/R9 + M23-M32 + sanitizer-R1 + R7-stage + IOS-R2: via
  H-tables + AMENDLOG-R5..R10 + R23/R24 cites (unopened this round).
- REFRESH23/REFRESH24 lines beyond L500 (ranking tails + rerun-list
  tails): unread, uncited (cited only via R24/audit/mailbox restatements
  where overlapping).
- OPEN-FIXES rows + Q7 probes/res + q6/q5 harnesses: unopened (Q7
  dir-listing via R24 only).
- probe_a8.py / verify_a8.py / census_a8.py / redrive.c / analyze.py /
  a8*.txt / frozen binaries / .bins: probe/vector/binary files unopened
  (counts/keys via GAPLOG text; no bytes executed here).
CONSISTENCY CHECK (existing artifacts only): F10a 51B census (6xN=1 +
4xN=2 + 1xN=0 + 2x tag11) vs F9a recon 51B 13 (same split) = EXACT match
(recon vindicated on its own rows); F10b deltas (EXACTLY 17 B1-side
0->raw + EXACTLY 3 keyed re-closes) vs F10a census classes (17 L=0
all-RAW + 3 N-kill reopened) = EXACT match (fix closes exactly the
censused classes, nothing else); F10b keyed splits (s14-n65 L0[8]=06;
tag11 L0[4]=00; N=2 L0[4]/L0[6]) vs F10a census triples = AGREE (every
split attested in census); F10b baseline-reproduces-F9c (30/47 + 5/8
diffs empty) vs F9c post-fix counts = AGREE (lane continuity, no drift);
audit-R23 T1 downgrade wordings vs R24 fold wordings (REAL-RECONNED/
confirmed-at-F9b; recon-indicated) = VERBATIM match (narrowing adequate
per audit-R24 T3); audit-R23 T4 R5-intake vs R24 "intake-fold
(audit-grade hold)" vs R18 "INTAKE-grade" = AGREE (self-correction
complete, enforced downstream); IOS-R3 numbers (558/558, md5s 4a99a054/
9d14f2c0, floors 7.0/7.0/14.0-ld, nm 11th round, 138 funcs, +7,420
__text) vs R24 fold vs audit-R23 T2 = AGREE (field-by-field per
audit-R24 T1; qualifier enforced R24 + R18 + #34); R18 9/21 HOLD + NO
flips + G6/G16 UP-IN-RED + G21 staler vs #34 gate delta = AGREE (grade +
deltas restated zero-delta); R18 DUT=F9c (30/47+5/8, a8-proving) vs F10b
LIVE = RECORDED premise-staleness (re-grade owed, not a conflict);
MAILBOX-#34 "DECISIONS ends M35 (no M36)" vs DECISIONS M36 T1/T2
FLUSHED = #34 STALE (recorded correction); MAILBOX-#33/#34 "pack1
Task1-only code-zero / a4 not started" vs GAPLOG-pack1 Task-2 FLUSHED
(+137 lines, stub, HELD) = #33/#34 STALE (recorded correction); M36-T1
enc port==lane 5735-both vs pack1-lane enc 5872 = SEPARATE TREES (merge
tree vs pack1-lane tree; pack1 S3.7 region uncalled =
zero-behavior-change — no conflict); M36-T1 diff (H1+HUNK-A+F9c+H2+
HUNK-B+M23, 118 lines; port 1767, lane 1879) vs GAPLOG F7/F9c/F10b hunk
record = AGREE (5 gate hunks + M23 line; counts consistent); R23 open-28
(R22 27 +1 S5.5) vs R24 open-29 (R23 28 +1 fence) = AGREE (arithmetic
verified by audit-R24); audit-R24 middle-band FLAG (exactly-3-sibs-2-fam
NEITHER THIN NOR FAT) vs audit-R23 T5 THIN/FAT defs = GENUINE gap
(inherited from audit, fix owed pre-freeze; sibs==3->THIN recommended);
F10b gaps (62880B absent; B1 hi-leg untouched; keyed sets n=small) vs #34
gaps = AGREE (non-blocking, carried); Q7 ENOENT (R23 + R24 + #34) =
AGREE (5th+ miss; probes in flight dir-listing-only per R24; NOTE not
close); L0-COMP (R23 sufficient + addendum; R24 HOLDS; R18 HOLDS; #34
HOLDS) = AGREE (coordinator-owed, NO triage position, e00 lane-out);
T5-replay-EXTENDED + sanitizer-PRE-M36 + S5.2-OPEN + primes-BLOCKED +
#53/#58-STANDS (R23 + R24 + R18 + #34) = AGREE (all owed, zero movement);
R23 "IOS-R3-absent" NOTE vs R3 FILED = SUPERSEDED at R24 (recorded, not
hidden); R23-u6x-row ("fix + redrive + VERDICT owed") vs F9b/F9c filed =
SUPERSEDED (recorded); R24-a8-owed-list (zero bytes) vs F10a/F10b filed =
SUPERSEDED HERE (recorded). Zero normative deltas; zero live conflicts
(flags are owed probes/freezes/merges/batteries, not contradictions).
Wall: SPECAPPEND-R11 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R12 — proof-record addendum (M36-close + audit-R25 + Q7 + refresh25/26 + packer-Task3)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). P0 CLOSED-IN-TREE (M36 T1-T6
green on merged binary, FIRST decoder-differential tree-proof);
verified-close rides R11 + pre-R11 must-checks (q1-gate/T4/B1-legs +
pre-gates + fences + sanitizer).

## H55. M36 P0-closed-in-tree record (T3/T4 933-0/T5 LOAD-BEARING/T6; dec 1879/68842B)

MERGE-M36 Round-24 (dec-u6x R10 P0 over-fire refine) CLOSED T1-T6.
T1/T2 checkpoint folded R11 (H52); close legs T3-T6 HERE. (DECISIONS.md
M36 L1390-1421, FIRST-HAND. T1/T2 L1376-1390 base.)

- T3: `make clean` + `make all` exit 0, zero warnings (-O2 -std=c11
  -Wall -Wextra). clean removed results/ + unit binaries (standard).
- T4: `make unit` exit 0 (direct full loop, all 34 binaries): 933 PASS /
  0 FAIL — testlane-green baseline reproduced EXACTLY (M35's 925/8
  intended flips now pins: m24-u6q-dec 19/0, m26-shaper12b-veto 24/0;
  q1-gate 20/0 + q1-skip 17/0 + m31-b1-len 19/0 green). ANY-regression
  rule not triggered: zero FAILs, no revert needed. T4b `make selftest`
  OK. (Closes R8 second-hand green at tree level; R19 first-hand green
  corroborated on M35, now re-gated on M36.)
- T5 LOAD-BEARING redrive (transient probe vs PORT-built decoder:
  redrive.c + port sources, cap 70000, rm after, zero files kept):
  R10-47 valids 47/47 ACCEPT ret==raw EXACT (vs added_r10.log) + REV-8
  8/8 refused (incl all six 51B rows: 3 sig-path + 3 keyed-path = L0cap
  ARM cover) + o79-shape 6/6 identical to lane a8 (all refuse 0/0) +
  MUT-SPOT 43/43 accept (all oracle=ok, zero wrong-direction).
  Verdict-r18 proof bar MET ON THE MERGED BINARY. FIRST decoder-
  differential tree-proof (lane 47/47+8/8+43/43 now re-proven on port
  binary; 0 DOWN anywhere lane->tree).
- T6: `make smoke` verdict PASS (e05, oracle live). RACER RE-CHECK at
  close: dec lane stable (12:54, merge source); enc lane MOVED mid-window
  (11:49 -> 13:03, 5735 -> 5983 lines, packer-a4 P1 header-writer code,
  in-lane smoke OK, proof owed later rounds) -> NOT merged per round
  scope (dec-only; enc survey-only), port enc stays u32-final 5735 lines
  / 206343B. SATISFIES audit-R25 T3 timing note (post-T2 movement is
  pack1-only — H57).
- Close: dec == u6x-final + M23 line (1879 lines / 68842B); residual vs
  lane EXACTLY the M23 comment line. Enc untouched. Zero files kept from
  probes. No commits (not a git repo).
- SEQUENCING NOTE (recorded at R26, not a merge defect): M36 entry
  carries NO sanitizer leg — R25's MUST-run-before-T3-T6-complete gate
  is BREACHED-as-sequenced. Sanitizer now owed on M36 tree ASAP pre-R11
  (GO-M34-STALE persists; never cite GO for M35/M36). Pre-gates
  Pass0/R16/L0[6] still UNRUN (no evidence in M36 entry; THREE hunks now
  MERGED — "if editable" branch gone, results inform R11 attribution +
  q1-gate review). q1-gate review still owed (no record in T5; re-owned
  pre-R11: T4 experiment + tag11-branch + B1 lo-1/hi+1 + THREE arms +
  overfit watches). TRUE-79B self+cross still needs 62880B vector (gap
  stands, impossible in rig; o79-shape 6/6 is gate-level-equivalent
  cover). (R26 P0/must-checks, FIRST-HAND — H58.)
- Remaining lane-owned (M36 close list): packer-a4 P2-P4 + proof (then
  merge); u31 to Final (then merge); 62880B scratch-ceiling redrive gap
  (no such vector in rig, F8 gate-level only); B1 hi-leg vs Q5(b) no-cap
  tension untouched (zero tc==1 large-L R10 vectors); keyed-context sets
  n=small (revisit on new N-evidence); R10-47 battery rerun (= R11);
  U23-TOKREPEAT; u21/u23 rem<9 analogs; k>10/lit-HUF + e00-E1; U18-PMAX
  p33+; R4/R5/R7/R8 battery-rerun closure.

## H56. Q7 packer-gating tables (ORACLE-ONLY 890; UPHELD per audit-R25)

Owner oracle-rig lane; fresh harness (q7/o7.py, zero prior-rig reads
claimed) dlopening /usr/lib/libcompression.dylib; sels {E00,E01,E05,E09}
as algorithm ids (S1.2), NULL scratch (S1.6). ENC minting + DEC verdicts.
Reads: SPECFINAL-v2 (S1/S2.3/S2.5/S3/S4.1/S5.5/S5.7/App-E), App-H
(H1/H2/H10/H11), P1/Q3/Q4/Q5/Q6-ANSWERS, HUF-CENSUS-R1, REFRESH22-NOTES,
GAPLOG-u33, GAPLOG-pack1. NO port/main/evidence/.c, NO base search — all
shapes minted in-q7 (smoke 12/12 incl enc0/enc1 spec vectors, Q4a/Q6a
parity cells, win63-e05 byte-identical repro). Writes q7/ only. No
commits. Budget: smoke 5 + q7a 45 + q7b 197 + q7c 227 + q7d 130 + q7d2 4
+ q7e 110 + q7e2 95 + q7e3 48 + q7e4 0 + q7e5 0 + q7e6 29 = 890 EXACT
(<=6000 MET; enc uncounted per Q3 precedent). UB/nondet: NONE (0
crashes/timeouts/partials; re-runs identical incl B2/Q6 EXACT repro +
uc2 natives identical n90..110). (Q7-ANSWERS L1-18, FIRST-HAND; rigor
grade H57.)

- (a) HIGHER-U onset (ANSWERED: table + formula + blowup): e00
  uniform-cycle (Q4a-identical texture), ENC scan + RT'd boundaries:

| u | last RAW n | first HUF n | first-HUF shape |
| 27 | 106 | 107 | m004a 11/97/108 (same as u26) |
| 28 | 106 | 107 | +HOLE 111-113 (island, 2nd e00 family) |
| 30 | 113 | 114 | m004a 11/104/115 |
| 32 | 113 | 114 | m004a (plateau pair) |
| 40 | 130 | 131 | m004a 11/121/132 |
| 48 | 153 | 154 | m004a 11/144/155 |
| 56 | 169 | 170 | m004a 11/160/171 |
| 64 | 186 | 187 | m004a 11/177/188 |
| 96 | 303 | 304 | m000a tc1 lc5 bo15 (len leg RAW) |
| 128 | 447 | 448 | m000a tc1 lc5 bo15 |
| 192 | 1593 | 1594 | m000a tc1 lc5 bo15 |
| 256 | — | NONE<=2000 | all RAW (cycle AND q7lcg-random) |

  Plateau pairs persist (27/28 ~ Q4a 3/4,5/6). u28 island:
  107-110H/111-113R/114+H (ntrans=3). u96+ onset shape flips m004a->m000a
  (m3 1->0, bo 11->15). Blowup 448->1594 (u128->u192) = amortization
  margin (8-log2u)->0 + header growth. Dense-island (audit-R21 §5
  step-1): e05 u8 + u14 n60..130 = 142/142 COMP non-HUF, ZERO HUF ->
  dense non-existence on periodic. T3-4pt: u256 q7lcg n2000/4000 x
  seeds7/99 x e05/e00 = 8/8 RAW (Q6 n<=1200 extended to 4000 + e00).
  Rule for packer: e00 onset is the K(n) edge (see (d)), NOT a u-only
  formula; gate shapes with margin (u14/u28 islands + u96 mode flip).
  (Q7 L20-48.)
- (b) C2-vs-C4 TEXTURE mechanism (ANSWERED: k + groupspan gate): B1
  C2-novel (ucycle8,60+R novel) R0..24: ALL COMP m0200, litc 8..32,
  never HUF (Q6 extended R16->R24). B2 C2b-cycling: R7/litc15 + R8/litc16
  HUF m0202 47B, R9+ absorb m0000 fixed-39B lic8 (Q6 EXACT repro). B3
  C4-novel (lead12+body30+R): ALL COMP m0000 dc0, litc 13..37, never HUF,
  NO absorb thru R24. B4 C4-cycling: NO HUF (litc14..21 RAW), absorb
  R9-12 fixed-43B lic13 dc1, regrow R13+ (tc3). B6 core-len 40..100+R8:
  blob frozen 42B lic16 (match eats core; counts frozen as n grows,
  extends Q6a to trail textures). MECHANISM: lit-HUF needs LOW lit-leg
  k: k=8 flips at litc15 (B2); k~13 RAW thru litc21 (B4); high-k (8+R,
  13+R) RAW thru litc32/37 (B1/B3). dc (0 vs 1) co-varies here, split
  in (c). REFINEMENT (B5/D1): k alone insufficient — S3.8 header cost
  scales with groups spanned g=popcount(bitmap): n=51 HUFs at k=4 iff
  g<=2 (same-k g=4 RAW); n=60 K=5 any-g, K=6 iff g<=2. Q6 "k-gate" ->
  (k,g) JOINT gate + counts. Packer P3 MUST cost the (k,g) header, never
  litc alone (litc=37 RAW attested). (Q7 L50-67.)
- (c) H1/H2 SPLIT (ANSWERED: no class boundary; instance rule): 5 bases,
  full XOR01 maps, all RT-OK. Tolerant bytes: H1a win43-pub 8/31
  (16-19D + 27D,29D,30S,31S=ib); H1b my-uc2-n42 5/31 (27-30D + 31S) =
  Q4c-H1 EXACT repro; H1c win63-pub e05 22/50 (payload DATA + 51S=ib);
  H2a R7 4/31 (32-34D + 35S=ib); H2b R8 SAME 4. UNIVERSAL 5/5:
  footer/counts EXACT-gate (litc +-1/+-2 REF, tc REF, m1 2->0/1 REF);
  ib-low3 SAME. Q4c "H2 ZERO tolerant" REFUTED as class rule: H2a/H2b
  (same D2/D3 family, adjacent cells R7/R8) show a 3-byte index DIFF
  window + ib SAME. H1a vs H1b (SAME class/shape, diff input) map
  DIFFERENTLY (8 vs 5) -> tolerance is LAYOUT/instance-dependent, not
  class-gated: DATA bits decode-through (DIFF), STRUCTURAL bits refuse,
  pads per S3.3, counts exact. Q4c-H1/H2 gap = instance artifact of its
  two blobs. (Q4c-H2's exact R6 base unreproducible — input outside
  read-allow; adjacent-cell reproduction stands.) (Q7 L69-84.)
- (d) R-081 BISECTION COMPLETION (ANSWERED: lit closed; tok/len/dist
  cut): Lit edge CLOSED from both sides: D2 K(n) g=1: 42:2 45:2 48:2
  51:4 55:4 60:6 65:6 70:8 — PREDICTS every Q4a onset (u2:42 u3/4:50
  u5/6:58 u8:66 all inside K-flip intervals). Per-u + per-n views are
  the same edge. Test4 lower edge 11..50 (S5.5 OPEN R-081): the
  multi-distinct rollback IS the (k,g,n) surface — bisected above.
  tok/len/dist edges (lcg8-e05, NEW): tok (20,21]@n175
  (m0002->m0012); len (19,20]@n272 (m0012->m0092); dist (34,35)@n277
  (m0092->m0492, all-four). Modes path m0002->m0012->m0092->m0492. S5.5
  (13,14] is FAMILY-specific (here (20,21], census min tokc=11):
  counts never gate, 3rd instance. lorem/word: lit-HUF ONLY thru n4000
  (tc frozen 8/1) — tok-HUF needs token COUNT. Lane periodic edges
  u32/48/64: firstCOMP 59/75/91 = 27+u (joins Q6a u11/14/26; u4/6/8 on
  22+u; u2 special; u1 REPEAT; break = fo==bo->fo>bo). Sharp 1-step,
  RT'd. D5: q7lcg-u8 e05 n62 -> 63B m000a (Q6-win63 SHAPE reproduced
  with an independent PRNG at the SAME n!) + hole n68 + reflip n71
  m0202: oscillation 5th instance; gate with margin. (Q7 L86-103.)
- (e) TAG-11 ROUND-2 (ANSWERED: ACCEPT exists; 2 never-11 ctx): ACCEPT
  EXISTS, abundantly: 09/51B bit0/N=2 (AB50/ab50/A50B50/skew2/A1B): 11
  native (ff/fe) + forced-11 DIFF wherever bit0-count preserved (E6
  no-native-11 cell: H1/H2 DIFF); 09/51B bit0/N=1 (uc2 family, NEW
  regime at 51B, 5 identical cells): 11 NATIVE H1 (ff), bit0=1
  required; 01 p16: 11 native 6/7, REQUIRED (21/21 flips REF); 91 abc:
  11 native H2/H3, ACCEPT there (N=3 break elsewhere). Never-11:
  p12-ctx MEASURED (02-led, natives all-10, forced-11 7/7 REF; L1-3
  pin-10 + L4-L7 {10,01}, extends Q4d to L6/L7). s01 low2/N=1 ctx NOT
  reproduced (~370 screened, 0 sigs; L0[8]=02 alone insufficient,
  confirms Q3 no-factorization) — P1's never-11 stands P1-only there.
  Rule: 11 refused ONLY where regime count/form breaks (s01 {01,10}-
  only per P1; p12 pin-10/{10,01} per Q7); elsewhere 11 is
  data-or-native. F1 map DISCARDED (43B blob x 51B geometry). (Q7
  L105-119.)
- Still-OPEN 6 (owed, not findings): (1) island micro-mechanism (which
  table-cost step crosses 8n; 5 families: e00-u14/u28, e05-LCG, +Q6's
  2); (2) census tokc-11 texture (min tok-HUF at tokc=11 < any Q7 edge
  21; S5.5 (13,14] vs 11 vs 21 unresolved to one surface); (3) dist-HUF
  edge texture-dependence (single edge (34,35) lcg8-only); (4) s01-
  regime input (low2/N=1 unreproduced; P1 never-11 unreplicated); (5)
  exhaustive sub-43B proof (Q6 carryover stands); (6) u33 packer-side
  build (P1-P4 vs Q7 goldens/edges at merge battery). (Q7 L121-130.)
  Verdict: (a)-(e) ANSWERED; packer-gating data served: (family,k,g)+
  margin gate, exact-shape routing (never edge thresholds), (k,g,n) lit
  surface + tok/len/dist edge pins for P3 mode tests. (Q7 L132-144.)

## H57. audit-R25 record (u6x MERGE-GRADE + Q7 UPHELD + T4 experiment)

Scope: u6x-LIVE pre-M36 verification + Q7 rigor + M36-checkpoint vs
GAPLOG + refresh weakest-1 + ONE refutation experiment. (CLAIMS-AUDIT-
R25 L1-232, FIRST-HAND. Wall: GAPLOG-u6x + Q7/Q6/Q4-ANSWERS + DECISIONS
tail + REFRESH25-NOTES + MAILBOX tail; NO base search, NO main LZMESH,
NO evidence, NO .c.)

- T1 u6x-LIVE verdict audit (GAPLOG-u6x VERDICT U6X-REFINE LIVE):
  Counts CLOSE (all arithmetic exact): VALIDS 47/47 delta EXACTLY 17
  (F9c 30/47 + 17; split 13+8+5+21; F9c split 13+8+5+4; B1 4+17=21);
  34 diff lines (17 rows x pre/post, nothing else, shape-consistent);
  REV-8 5/8 -> 8/8 delta EXACTLY 3 (3 sig + 2 ctx-arm + 3 keyed; re-
  close sizes 100/64/64B match F9b reopened rows exactly); MUT-SPOT
  27/43 -> 43/43, 16 UP, 0 DOWN (27+16=43; F9c 16 stillref ALL non-e00
  B1-side -> all 16 flip B1-side ret==raw); 0 DOWN anywhere (30/30
  valids + 5/5 REV-8 + o79 6/6 + spot 27/27 identical ret); 422-census
  103 / 45+58 (45 in-key ALL (N=1, no-tag11) PASS, 58 out-of-key SKIP);
  baseline reproduces F9c EXACTLY (30/47 + 5/8 diffs-empty REAL control,
  not self-compare); compile C11 -Wall -Wextra syntax+cc+link CLEAN
  zero warnings, shim header, ZERO portrepo contact. No arithmetic gap;
  no count contradicts any other across F9b/F9c/F10a/F10b. Deltas EXACT
  (17 flips ALL B1-side 0->raw ret==raw vs added_r10.log bad=0; 3 re-
  closes EXACTLY F8-predicted + F9b-reopened rows s07-m39/s09-m31/
  s15-m38; F7-regression self-caught by own redrive, repaired, re-
  closed — self-correction signal STRONG, disclosed not buried). 0 DOWN
  direction-plausible by construction (HUNK-B pure SKIP-insertion =
  widen-accept; HUNK-A close-direction ONLY on non-sig in-key N-kill/
  tag11). Discriminants SOUND within observed set, honestly bounded: B1
  tc==1 mechanism-PROVEN not correlated (fetch lit,tok,len -> blk[10]/
  blk[11] are LIT-data for tc>1; s01-n31 worked example; Q5(b) multitok
  prediction CONFIRMED EXACTLY; all 17 refused B1 valids tc in {2,4,5,9}
  ALL tc>1 measured on real bytes; tc==1 leg byte-untouched = P1 intent
  kept; L-parse layout-WRONG for tc>1 so SKIP is the only sound action;
  zero-loss STRUCTURAL not empirical). 51B keyed N-only exact-observed
  (led=09, L0[4]==02, L0[6]==00, L0[8]==02, L0[5] in {00,04,08}; rule
  refuse-iff-tag11-or-N!=1 S1-consistent per Q5(a); splits verified on
  real rows: s14-n65 N=0 via L0[8]=06, tag11 via L0[4]=00, N=2 via
  L0[4]/L0[6]; 422-census closes EXACTLY N-kill class, zero collateral;
  fail-open design puts future-risk REV-reopen-side R11-decided, never
  valid-refusal-side). Caveats ALL CARRIED by log (none hidden): (i)
  keyed sets n=small (5 valids + 3 REV) -> overfit watch; (ii) HUNK-A
  tag11-FAIL branch ZERO real-row traversal (3 re-closes are N-kills,
  not tag11) -> untested-branch, fail-safe direction; (iii) armed-B1
  path traversed by ZERO real R10 rows post-fix (4 pre-fix accepts SKIP
  at modes-narrow; 17 SKIP at tc) -> B1-cover-kept rests on code-
  untouched argument only (M36-T5 should re-run M33 B1 lo-1/hi+1 legs —
  not in #35 T5 list, T5-completeness note). Gaps HONESTLY CARRIED:
  (1) 62880B scratch-ceiling redrive impossible (no vector in rig; F8
  gate-level only); (2) B1 hi-leg vs Q5(b) no-cap tension UNTOUCHED
  (zero tc==1 large-L vectors; leg kept as proven P1 intent); (3) keyed
  sets exact-observed n=small, revisit on new N-evidence. Freeze method
  honestly qualified (not-git -> edit-records + behavior). M36-T5 load-
  bearing items NAMED with exact rows (3 keyed re-closes, 17 B1 flips,
  o79-shape 6/6, L0cap 6/6 ARM, gaps (1)-(3)); ONE soft spot: 2 tag11
  valids triple-described but family-UNNAMED, no T5 leg proposed for
  untested tag11-FAIL branch (q1-gate review must cover — see T4).
  T1 verdict: u6x MERGE-GRADE process-conditional (M36 T3-T6 + R11 +
  pre-gates Pass0/R16/L0[6] CRITICAL+ THREE hunks baked + SIB/triple-arm
  freezes pre-R11 still owed). No FLAG on lane verdict. (Audit L7-80.)
- T2 Q7 rigor + Q7<->Q6/Q4a consistency: Rigor MEASURED, budget EXACT
  (5+45+197+227+130+4+110+95+48+0+0+29 = 890 vs <=6000 MET; enc uncounted
  per Q3 precedent disclosed; UB/nondet NONE; RT'd 1-step boundaries;
  smoke 12/12 incl enc0/enc1 spec vectors; Q4a/Q6a parity cells;
  win63-e05 byte-identical repro; B2/Q6 EXACT repro; independent-PRNG
  repro D5 q7lcg-u8 n62 -> 63B m000a at SAME n as Q6 win63 = strongest
  rigor signal). Honest negatives (Q4c-H2 exact R6 base unreproducible —
  input outside read-allow, adjacent-cell stands, disclosed; s01
  low2/N=1 NOT reproduced ~370 screened 0 sigs, P1 never-11 stands
  P1-only; F1 map DISCARDED 43B-blob-x-51B-geometry, methodology
  correction owned openly). Still-OPEN-6 is real docket, not findings-
  laundering. Consistency VERIFIED at two arithmetic pins + zero
  conflicts: K(n)->Q4a (42:2 45:2 48:2 51:4 55:4 60:6 65:6 70:8; u2:42
  AT K=2; u3/4:50 inside [48,51]; u5/6:58 inside [55,60]; u8:66 inside
  [65,70] — "PREDICTS every Q4a onset" HOLDS); 27+u->Q6a (u11:38 /
  u14:41 / u26:53 / u32:59 / u48:75 / u64:91 ALL EXACT; break-form
  fo==bo->fo>bo stated); higher-u vs first-HUF-none NO conflict
  (different selectors: Q7a e00 onset vs Q6a e01/e05/e09 never-HUF<=4000
  periodic; T3-4pt extends Q6 n<=1200 -> 4000 + e00 same direction);
  (k,g) vs Q6 k-gate explicit REFINEMENT (n51 k4 g<=2 HUF / g4 RAW;
  B2 Q6 EXACT repro kept; no refutation); H1/H2 vs Q4c: Q4c "H2 ZERO
  tolerant" REFUTED AS CLASS RULE, replaced by instance rule (H1a 8 vs
  H1b 5 same-class-different-input; H2a/H2b 3-byte DIFF window + ib
  SAME; Q4c-H1 EXACT repro kept; open refutation both-directions-
  evidenced, legit); tag-11-r2 vs Q4d/P1: p12-ctx extends Q4d to L6/L7;
  s01 never-11 NOT replicated (stands P1-only); ACCEPT-11 in 4/5
  families new measured data, no prior claim contradicted (Q4d was
  p12-pinned); islands (u28 107-110H/111-113R/114+H + u96+ m004a->m000a
  flip + dense-island 142/142 + Q6-u14 correction cohere; 5th
  oscillation instance Q7d-D5). T2 verdict: Q7 UPHELD. Live interaction
  NOTE: Q7 ACCEPT-11 (09/51B bit0 regimes incl uc2 N=1 native-11) vs
  HUNK-A tag11-refuse-in-key — no observed R10 row collides (45 in-key
  all no-tag11), but branch untested + oracle evidence new = T4
  experiment, NOT a Q7 demerit. SUPERSEDE note: R25 + MAILBOX-#35 "Q7
  ENOENT (6th+ miss)" STALE as of filing — Q7-ANSWERS EXISTS (a)-(e)
  ANSWERED; R25 docket items (tag-11-r2, bisection 11..50, tok/len/dist,
  higher-u, island-micro, dense-island, T3-4pt) move OWED->FOLD; sub-43B
  + s01-regime-input + census-tokc-11 stay OPEN per Q7 Still-OPEN
  (R26 REFINES wider — H58). (Audit L82-138.)
- T3 M36-checkpoint vs GAPLOG + refresh weakest-1: merger reads FAITHFUL
  (one prose nit, not load-bearing): T1 verdict-read matches GAPLOG
  L93-94; diff composition "H1 + HUNK-A + F9c + H2 + HUNK-B + M23 = 118
  diff lines" SUBSTANTIALLY right, prose LOOSE — HUNK-A REPLACED the F7
  pre-gate (F10b "replacing F7 L541-564"), so vs port the Q1-51B region
  is ONE combined block, not H1+HUNK-A separately; 118 count SUPPORTS
  replacement reading (~58+31+10+10 + markers ~= 118; separate H1+HUNK-A
  would exceed ~133); zero T3-T6 impact (T2 wholesale landed 1879/
  68842B, residual EXACTLY M23 line 1317c1317; lane mtime 12:54 stable);
  sizes port 1767 -> lane 1879 (+112 net) consistent with 118 diff
  lines. Enc "port==lane cmp-silent 5735" TRUE at T1/T2 time; TIMING
  NOTE (not contradiction): pack1-Task2 (+137 lines -> lane enc 5872,
  first code bytes, zero behavior change) flushed AFTER T1/T2 snapshot
  — T1 rationale "pack1 survey/planning-only" now STALE prose, harmless
  (enc untouched either way; Task2 has no want-arm/seam/emission), but
  T6 racer re-check must confirm post-T2 lane-enc movement is pack1-only
  (SATISFIED by M36 T6 — H55). R25 weakest-1: R25's u6x-F10 fold FAITHFUL
  throughout (spot-verified: B1 tc-set, s01-n31 br bytes, s14-n65 triple,
  key, hunk line-ranges, 47/47+34-lines, 3 re-closes with sizes, 43/43+
  16-UP, o79 6/6, census 103/45/58, gaps (1)-(3) all match GAPLOG text;
  M36-T1T2 + mailbox-intake folds also verify) — weakest-1 is therefore
  not a fold error but shortest-half-life item: R25's Q7-ABSENT note
  ("ENOENT verified, 5th+ miss", carried into #35 as 6th+), SUPERSEDED
  by Q7 filing (UPHELD 890 (a)-(e)); consequences: (i) R25 Q7 docket
  re-grade at R26 (most FOLD, three stay OPEN — H58 refines wider);
  (ii) live load-bearing cross-point Q7-ACCEPT-11 x HUNK-A tag11-refuse
  unowned until T4 runs (q1-gate review at M36-T5 must own — RE-POINTED
  pre-R11 HERE, T5 ran without it). Honorable mention (live-claim
  weakest, already carried): 51B keyed sets n=small (gap (3)) —
  exact-observed, R11 + triple-arm/SIB freezes pre-R11 decide. (Audit
  L139-182.)
- T4 ONE refutation experiment: Q7-native-11 x u6x-key cross-check.
  TARGET (weakest load-bearing claim): HUNK-A tag11-refuse-in-key branch
  (refuse iff tag11 OR N!=1 on 51B-non-sig in-key rows) — ZERO real-row
  traversal in R10 (3 re-closes are N-kills; 45 in-key census rows all
  no-tag11), and Q7(e) now measures oracle-ACCEPTED native-11 in 09/51B
  bit0 regimes (incl NEW uc2-family N=1 regime) — same shape class the
  branch gates. No observed collision, but branch untested + oracle
  evidence postdates it. PROCEDURE (zero oracle decodes; filed artifacts
  only): (1) from q7/ artifacts (res_q7e*.txt + probe_q7e*.py) extract
  per-cell (led, L0[4], L0[5], L0[6], L0[8], tag11?, N, verdict) for EVERY
  (e) native-11 ACCEPT cell (09/51B bit0/N=2 11 cells + 09/51B bit0/N=1
  uc2 5 cells + 01-p16 + 91-abc) and every forced-11 DIFF cell; (2)
  evaluate u6x-key membership per cell (51B-non-sig AND led=09 AND L0[4]
  ==02 AND L0[6]==00 AND L0[8]==02 AND L0[5] in {00,04,08}); (3) record
  splitting coordinate for every out-of-key cell. FALSIFIERS (any one
  REFUTES branch as baked): F1 any oracle-ACCEPTED native-11 cell lands
  IN-KEY (HUNK-A would refuse oracle-accepted shape) -> branch needs
  regime distinguisher (Q5(e)-keyed ctx) or removal before R11; F2 any
  forced-11 DIFF cell lands in-key with N=1 (HUNK-A refuses shape oracle
  decodes-through) -> same consequence. PASS = all ACCEPT-11 cells
  out-of-key WITH splitting coordinate recorded (prediction: L0[4]!=02
  or L0[8]!=02 or L0[5] outside {00,04,08}; uc2 N=1 cells sharpest test
  — same N as 5 in-key valids); pass output becomes PINNED prediction
  for R11 (any future in-key native-11 valid re-opens F1). OWNER: q1-gate
  review at M36-T5 (RE-POINTED pre-R11 HERE — M36-T5 ran without it; see
  H55/H58). Cost script-only zero decodes. May share triple-arm-inventory
  artifact (audit-R24 T4). (Audit L183-218.)
- FINAL VERDICTS: u6x-LIVE MERGE-GRADE process-conditional (M36 T3-T6
  DONE HERE + R11 + pre-gates Pass0/R16/L0[6] + SIB/triple-arm freezes
  pre-R11 still owed; T5 should ADD M33 B1 lo-1/hi+1 re-run + own T4 —
  both RE-POINTED pre-R11 HERE); Q7 UPHELD (890/6000 exact, 0 nondet,
  parity+repro discipline, K(n) and 27+u cross-pins exact, negatives
  owned); M36-checkpoint FAITHFUL (H1/HUNK-A prose double-name nit;
  pack1-Task2 timing note for T6 racer — SATISFIED HERE; neither
  load-bearing); R25 weakest-1 = Q7-ABSENT note SUPERSEDED (R26 re-grade
  delivered HERE — H58); gaps carried unchanged, all honest (62880B
  TRUE-79B vector absent; B1 hi-leg untouched; keyed sets n=small).
  (Audit L219-232.)

## H58. refresh25/refresh26 fold record (open 30 -> 29; P0 merged; Q7 re-graded)

- REFRESH25 (4 substance + 1 intake + 1 note; FIRST-HAND L1-763): folds
  AUDIT-R24 FULL (T1-T5: R24-split UPHELD + fence UPHELD + middle-band
  FLAG + narrowing/self-correction/qualifier ADEQUATE + GO-scoped SOUND
  + TRIPLE-ARM experiment) + u6x-FLUSH10a/10b (census + CUT + 47/47 +
  8/8 + 43/43 + freeze + VERDICT-LIVE; R24 "a8-owed" SUPERSEDED) +
  VERDICT-R18 DIRECT (9/21 HOLD, G6/G16-UP, G8/G12-small, G17-UP, G21-
  staler, ~95% HOLD, ver94->95; DUT=F9c premise SUPERSEDED by LIVE,
  re-grade owed) + pack1-TASK2 (S3.7-R1 137 lines + STUB-HELD + compile
  clean; tables-DONE solver-HELD; #34 "a4 not started" STALE) + MAILBOX
  #32+#33+#34 intake (#34 "no-M36 / a4-not-started" STALE; R18/R24
  DUT=F9c folds-correct) + Q7-absent NOTE (ENOENT verified, probes in
  flight, NOT close per T3b, 5th+ miss — STALE HERE, Q7 filed). P0
  VERDICTED-in-lane (47/47 + 8/8 + 43/43 + o79 + L0cap + freeze +
  compile; discriminants zero-loss B1-tc==1-per-Q5(b) + 51B-keyed-per-
  Q5(a)+(e); splits measured; gaps 62880B/hi-leg/n-small; pre-gates
  CRITICAL++; Pass0/R11 real close per audit-R20; fences pre-R11) + M36
  checkpoint T1T2 (1879/68842B, T3-T6 pending, T5 expanded, sanitizer
  URGENT) + GAP-2 CLOSED-by-construction + GAP-1 COMPLIANT + Q5-
  consumption CLOSED (a8 scope) + packer Task2 (P3-gated) + R11 HOLDS
  critical path + R7 HOLDS staged + L0-COMP HOLDS coordinator-owed
  (sufficient-as-open, addendum owed). Grade split 4 substance + 1
  intake + 1 note — never bare "4" or "5". Open 30 (R24 29 +1 TRIPLE-
  ARM-inventory). NOTE: audit-R25 later graded R25's Q7-absent note as
  weakest-1 SUPERSEDED — see H57. (REFRESH25 L1-499+.)
- REFRESH26 (5 substance + 1 intake + 1 note; FIRST-HAND L1-449+): folds
  AUDIT-R25 FULL (T1-T4: u6x MERGE-GRADE process-conditional + Q7 UPHELD
  + M36-checkpoint FAITHFUL + R25-weakest-1 + T4 experiment) +
  SPECAPPEND-R11 DIRECT (normative NONE H45-H54 + first-hand staleness
  flags; now 1-round-stale HERE on M36-T1T2 + Task2 folds — intake-lag,
  no content falsified) + M36-CLOSE T3-T6 (build + 933/0 EXACT + selftest
  + T5 port-redrive LOAD-BEARING + smoke + racer pack1-only SATISFIES
  audit timing note; SEQUENCING BREACH recorded not-a-merge-defect:
  sanitizer never ran pre-T3, owed on M36 ASAP pre-R11, GO-M34-STALE
  persists; pre-gates UNRUN "editable" branch gone; q1-gate UNRUN
  re-owned pre-R11; TRUE-79B still needs vector) + Q7 FOLDED (via
  audit-R25 T2 DIRECT-grade + #36 filed-rows intake — Q7 file outside
  triage read-allow, never cite beyond audit grade + #36 record: (a)-(e)
  ANSWERED, dense-island + T3-4pt + bisection + tok/len/dist + higher-u
  + tag-11-r2 + H1/H2 DONE, Still-OPEN-6 remain; Q7 cite UPHELD-grade
  now; live cross-point = T4 pre-R11) + GAPLOG-pack1 TASK3 (S3.8 header
  R1: 111 lines + smoke-1 OK + compile clean; non-degenerate HELD on
  solver; correctly excluded from M36) + MAILBOX #35 + #36 intake
  ("T3-T6 PENDING / R25 ENOENT / Q7 miss / Task2-latest / audit-R25
  ENOENT" all SUPERSEDED-or-STALE HERE) + sanitizer-R2 still-absent NOTE
  (ENOENT 2nd miss; pre-T3 gate sequencing BREACHED — T3-T6 ran green
  without it; NOT close per T3b; owed on M36 ASAP pre-R11, F1 re-triage,
  F2 rides). TRIAGE REFINEMENT (vs audit-R25 T2 SUPERSEDE note): audit's
  stay-OPEN list (sub-43B + s01 + tokc-11) is NARROWED too far vs Q7
  Still-OPEN-6; island-micro + dist-texture + packer-build stay OPEN too
  — verdict unaffected. P0 MERGED-in-tree (M36 T1-T6 green; audit MERGE-
  GRADE; discriminants audit-CONFIRMED; caveats + gaps carried; post-
  merge must-checks pre-R11: q1-gate review (T4 + tag11-branch + B1
  lo/hi + THREE baked arms + overfit) + pre-gates (L0[6]/Pass0/R16,
  post-merge) + fences (SIB + middle-band sibs==3->THIN + triple-arm,
  UNFROZEN, freeze BEFORE R11 results) + sanitizer on M36 ASAP) +
  Pass0/R11 still real close per audit-R20 + R11 UNBLOCKED-ON-MERGE now
  TOP critical path (DUT=M36; doubles P0-close + attribution-close) + R7
  READY to re-stage post-M36 (decode-0 = Q1/B1 safety re-gate on M36
  tree) + L0-COMP HOLDS coordinator-owed (sufficient-as-open, addendum
  owed, NO decision, triage NO position; Q7 (k,g)-gate + Task3 touch no
  e00-emission content — no interaction). Grade split 5 substance + 1
  intake + 1 note — never bare "5" or "6". Open 29 (R25 30 -1 M36-CLOSED
  +1 T4-native-11 -1 dense-island-CLOSED; Q7 note SUPERSEDED net-0;
  sanitizer note net-0; packer net-0 Task3-progress; mailbox net-0).
  (REFRESH26 L1-449+.)

## H59. packer Task-3 header record (S3.8-R1 DONE; solver HELD; lane 5983)

Task-3 S3.8 header writer R1 FLUSHED (GAPLOG-pack1 Task-3 L108-131,
FIRST-HAND; Task-1 L16-86 + Task-2 L88-106 base):

- Appended lzmesh_enc.c PACK1 S3.8 region (NEW, 111 lines after S3.7;
  pack1-lane enc now 5983 lines = M35 base 5735 + 137 + 111):
  lzmesh_pack1_lanes (8x32B + nbits), lzmesh_pack1_bitmap (32-group
  bitmap, nonzero gate), lzmesh_pack1_gather (ascending scatter-inverse,
  used=8*pop), lzmesh_pack1_put (LSB-first bit writer),
  lzmesh_pack1_header (Kraft gate -> bitmap -> gather -> meta freq ->
  a4 lengths maxlen5 -> meta-max-7 gate -> a4 canon -> lane0 11x3b meta
  + 32b bitmap -> used values dealt i%8, no re-align). Worst lane
  65+32*5=225b<256: no overflow by construction. Zero behavior change:
  no callers.
- HELD: non-degenerate meta (2+ distinct length-values) fails clean on
  a4 solver stub; degenerate-symbol headers need solver too. Meta maxlen
  5 (S3.7) + transmitted max 7 (S3.8 3b field) both gated. Solver
  internals stay CR-owned (M34; no fake-optimal risk, u31/u33 lesson).
- Compile: cc -std=c11 -Wall -Wextra -I tmp/portrepo/include -c
  tmp/implenc/lzmesh_enc.c -o /dev/null CLEAN, zero warnings (header
  allow-listed, no port .c touched).
- Smoke (1, in-lane round-trip): all-8s lens (Kraft-exact 256x8) ->
  header -> parse back lane bits (meta 11x3b, bitmap 32b, 256 vals i%8)
  -> re-scatter ascending -> byte-compare vs input. Result: SMOKE OK
  nbits97/32 used256 byte-ident (lane0 65+32=97b, lanes 1-7 32b;
  meta[8]=1 rest 0; bitmap 0xFFFFFFFF). Driver = throwaway heredoc (not
  committed); binary removed after run.
- Untouched: u27-u32 regions, terminator, S3.7 region. NO residue /
  rollback / tests / proof this round (later attempts per brief).
  VERDICT owed at merge battery (P4).
- P1-build = tables-DONE (Task-2) + header-DONE (Task-3), solver-HELD.
  P3 stays GATED (S5.5-experiment (k,g)-informed + fallback line FIRST;
  Q7 sharpens inputs: (k,g,n) surface + tok/len/dist edges + (k,g) gate
  — H56). P2 index/pads + P3 tests/rollback + solver completion + P4
  self-tests (63B/43B + Q7 edges; validity-not-identity) owed. u34 queued
  post-core (e05-63B lead; exact-shape-routed NEVER edge-gated; (family,
  k,g)+margin; litc-threshold DEAD; never e00-first). M36 T6 correctly
  EXCLUDED pack1 enc movement (port enc stays 5735 — H55). NOTE:
  MAILBOX-#36 "no a5/header" STALE HERE (Task-3 filed).

## H60. Open-register updates (SPECAPPEND-R12)

- O-H54 R11 post-M36 UNBLOCKED TOP critical path (was O-H50 staged;
  DUT=M36 dec 1879/68842B + u32 enc; pinned oracle, same pools/seeds):
  47/47 re-accept + 8/8 re-close + 422-triage + 0-new + R10R1/R10R3 +
  R9R1/R9R2 lineage. Doubles P0-close + attribution-close (audit-R20).
  PRE-R11 gate (ALL before results land): T4 native-11-x-key cross-check
  (script-only, filed q7 artifacts; F1/F2 falsifiers; uc2 N=1 sharpest;
  pass output = PINNED prediction — H57) + M33 B1 lo-1/hi+1 re-run
  (audit-T5-completeness; armed-B1 path ZERO post-fix R10 traversal) +
  q1-gate review (N-only key + 59/75 triples + pow2-arm + overfit
  watches; sign or widen to Q5(a)-keyed ctx) + SIB THIN/FAT freeze
  (+middle-band rule sibs==3->THIN) + triple-arm on/off inventory (may
  share T4 artifact). Pre-gates Pass0/R16/L0[6] STILL UNRUN, CRITICAL+
  (THREE hunks now baked IN TREE). Sanitizer re-verify + re-run owed
  (c19+u32+u6x coverage; F1 re-triage, F2 rides). TRUE-79B self+cross
  still needs 62880B vector (gap stands; o79-shape 6/6 gate-level cover).
  (R26 + #37 carry.)
- O-H55 R7-run READY to re-stage post-M36 (was O-H51 staged): re-stage
  MANDATORY (rebuild + re-freeze + re-pin + re-smoke + rm dry-run shards
  + re-point probe.py PORT); then 11-slice campaign (E1 drop u27+u29+
  u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD + TRAIL 96 + g2b growth
  + E2a hold; decode-0 MUST hold = Q1/B1 safety re-gate on M36 tree;
  s313 Adv-0 holds; R6 DUT=M28c stale). R7-on-M35 = enc-census-only FLAG,
  not campaign. Campaign owed post-M36 (post-R11 preferred: clean-dec
  proof first). (R26 + #37 carry.)
- O-H56 u34-shape LICENSED-target, packer-core-first (was O-H52;
  carries + Task-3 advances P1 header step + Q7 gating data served):
  lead e05 n62/63B lit-only golden (LCG-u8 s7, m000a tc2 lc2 lic60 dc0
  bo12 fo52, RT-OK, full bytes H39; D5 independent-PRNG SAME-n repro +
  5th oscillation instance reinforce exact-shape routing — H56); 3
  binding constraints stand (packer-core FIRST incl 63B/43B VERDICT at
  merge battery; exact-shape-routed never edge-gated; (family,k,g)+
  margin gate per Q7, litc-threshold DEAD; LCG-class detection u34-owned).
  Task-3 header R1 cut (111 lines + smoke-1 OK, solver HELD); owed:
  solver completion + P2 index/pads + P3 tests/rollback (experiment +
  fallback FIRST) + P4 self-tests + merge-battery legs per u33 Task-3 bar
  (self + oracle-dec-port + port-dec-oracle + byte-ident). e00 43B
  LANE-OUT until L0-COMP rules.
- O-H57 L0-COMP-ticket OPEN coordinator-owned (carries; SUFFICIENT-AS-
  OPEN graded audit-R22 via R23/R24/R25/R26; NO triage position; NO
  decision): mass 4515 cells / 97.2% HUF / smallest n43; exclusion +
  non-transfer walls data-cited (Q6(a) second witness); sequence R19->
  packer-core->Q6->first-shape; options A/B/C with costs. v2 addendum
  owed: (i) HUF-mass-gated 32.9% (4389/13325); (ii) option-B run-list;
  (iii) option-C criteria + latest-decision round; + Q6 cite. e00 43B
  stays LANE-OUT; e00 stays RAW n+6; never cite e00-E1 closable; never
  lead any emission round with e00. F10b/M36/Q7/Task3 touch nothing
  ticketed (dec pre-gates / recon fence / oracle census / zero-behavior-
  change tables, no e00-emission content — no interaction). (R25/R26/#37
  all HOLD.)
- Status flips vs R11 register: O-H48 u6x-LIVE lane-verdicted ->
  CLOSED-IN-TREE (M36 T1-T6 green on merged binary H55; audit MERGE-GRADE
  H57; verified-close = O-H54); O-H49 M36 checkpoint T1T2 -> CLOSED
  (T3-T6 flushed; merges-pending row CLOSES; 0 pending); O-H50 R11
  staged-post-M36 -> O-H54 UNBLOCKED TOP (+T4 pre-gate + B1-legs +
  q1-gate + sanitizer pre-conditions); O-H51 R7 -> O-H55 READY re-stage
  (post-R11 preferred); O-H52 u34 -> O-H56 (Task-3 header-DONE + Q7 (k,g)-
  informed experiment); O-H53 L0-COMP -> O-H57 (holds + addendum);
  O-H12/O-H13 over-fire CLOSED-in-tree (47/47+8/8+43/43 on PORT binary
  H55; verified = O-H54); GAP-1 COMPLIANT carries; GAP-2 CLOSED-by-
  construction carries (audit-agreed tc==1 leg untouched); R16-probe +
  Pass0 + L0[6]-boundary still owed CRITICAL+ post-merge ("editable"
  branch gone); O-H26 T5-replay carries EXTENDED (TC1 + TC2/B2 +
  escape-31/tag-11/sweep; closes G2 single-source caveat); Q7-absent
  (5th+ miss) -> FILED + UPHELD (H56/H57; docket RE-GRADED: dense-island
  + T3-4pt CLOSED-inside-Q7, Still-OPEN-6 + S5.5-accounting REMAIN);
  sanitizer GO-M34-STALE persists + PRE-T3 BREACH recorded + R2 2nd miss
  (owed on M36 ASAP pre-R11); R25-Q7-note SUPERSEDED; audit-R25 "T3-T6
  owed / T4 owner @ M36-T5" RE-POINTED pre-R11; R18-premise stays STALE
  (F9c-DUT vs LIVE+MERGED, re-grade owed); MAILBOX-#35/#36 staleness rows
  SUPERSEDED (T3T6-pending / R25-ENOENT / Q7-miss / Task2-stands / audit-
  R25-ENOENT / Q7-ungraded); SPECAPPEND-R11 M36-T1T2 + Task2 folds now
  1-round-stale (intake-lag, no content falsified); ios-absolute-pins
  carry (u32-golden + over-long-5B; R3 DUT=M35 now one-tree-behind);
  O-H3/O-H4/O-H5/O-H8/O-H9 unchanged (STANDS: U10-CNT / Huffman frontier
  / u32-outpos-shift / primes-BLOCKED / #53/#58 merge-proof-only);
  O-H19 s313 CLOSED stands (ZERO action).

## H61. Consistency ledger (SPECAPPEND-R12)

FIRST-HAND (read this session, lines verified):
- H55 M36 T3-T6 close + T5 load-bearing + racer + remaining: DECISIONS.md
  M36 L1390-1421 (T1/T2 L1376-1390 base).
- H56 Q7 wall/method/budget + (a) higher-u/d Dense/T3 + (b) (k,g) + (c)
  H1/H2 + (d) bisection/tok-len-dist/27+u/D5 + (e) tag-11-r2 + Still-OPEN
  + verdict: Q7-ANSWERS L1-144.
- H57 audit-R25 T1 MERGE-GRADE + T2 Q7-UPHELD + T3 FAITHFUL + T4
  experiment + verdicts + gaps: CLAIMS-AUDIT-R25 L7-232 (scope L1-6).
- H58 R25 deltas + P0 + counts + rank: REFRESH25-NOTES L1-763 (tail
  reruns/traps skimmed, cited only via overlapping restatements where
  beyond L500 detail).
- H58 R26 deltas + P0 + counts + rank: REFRESH26-NOTES L1-449+ (tail
  reruns/rank skimmed likewise).
- H59 pack1 Task-3 header + smoke-1 + compile: GAPLOG-pack1 L108-131
  (Task-1 L16-86 + Task-2 L88-106 base).
- H60/#35-37 MAILBOX #37 L1616-1674 (+ #35 L1523-1565 + #36 L1566-1615
  context, direct).
- AMENDLOG-R11 + APPENDIX-H H45-H54 base: AMENDLOG L998-1100 +
  APPENDIX-H L2813-3464 (read as base, not re-folded).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via AMENDLOG
  + DECISIONS/audit/Q7 cites (SPECFINAL-v2.md body unopened).
- GAPLOG-u6x FLUSH10a/b + VERDICT LIVE text (47/47+8/8+43/43, key,
  hunks): via DECISIONS-M36 + audit-R25-T1 + R25/R26 cites (GAPLOG-u6x
  unopened this round; R11 FIRST-HAND base H45/H46 carries).
- Q5 (a)(b)(e) mechanism content (S1 ctx tables, tc==1 gate, keyed
  predicate): via audit-R25 + M36 + R25/R26 cites (Q5 file unopened;
  H24 re-states the tables).
- Q3-QA N-regime table + P1 B1-range/tok-pattern + P1-UNSAFE: via
  audit-R25 + Q7 cites + H1-H4 (Q3/P1 files unopened this round).
- FUZZDEC-R10 campaign + added_r10.log + R10R1/R10R3 true bytes + 422-mut
  pool + M33 B1 lo-1/hi+1 legs: via DECISIONS-M36-T5 + audit-R25 cites
  (fuzzdec + vectors unopened; T5-vs-added_r10.log = merge-lane, not
  re-verified here).
- DECISIONS M35 (T1-T6, 925/8, 178/178, 5735/206343B, 1767) + M33/M34
  windows + M36 T1/T2 prose: via H52 + audit-R25-T3 + R25/R26/#37 cites
  (only M36 T3-T6 L1390-1421 read direct this round).
- audit-R23/R24 FULL + R23/R24 triage detail: via H47/H48/H49 + R25/R26
  cites (files unopened this round).
- PERFMUST-R5 numbers (MUSTs, 1.70x/0.76x/<2x): via R25/R26/#37 cites
  at audit-grade + spec-record (file unopened; triage-direct STILL OWED
  — never cite beyond audit grade).
- Q6/Q4/census/R19/R18/u32/c19-lane detail: via H38-H43 + audit-R25-T2 +
  Q7 cites (artifacts unopened this round).
- R14/R17/R8/R9 + M23-M32 + sanitizer-R1 + R7-stage + IOS-R2/R3: via
  H-tables + AMENDLOG-R5..R11 + R25/R26 cites (unopened this round).
- REFRESH25 lines beyond L500 detail (rerun-list tails) +
  REFRESH26 tails: skimmed, cited only via overlapping restatements
  (counts/P0/rank verified FIRST-HAND; tails uncited).
- q7/o7.py + probe_q7*/res_q7* + win63/win43 .bins + redrive.c + frozen
  binaries: probe/vector/binary files unopened (counts/keys/tables via
  report text; golden bytes via Q6 text not .bin).
- OPEN-FIXES rows + verdict-R18 detail: via R25/R26/#37 restatements
  (unopened this round).
CONSISTENCY CHECK (existing artifacts only): M36-T5 counts (47/47 +
8/8 + 43/43 + o79 6/6) vs lane VERDICT (47/47+8/8+43/43 per DECISIONS-T1
+ audit-R25-T1) = EXACT match lane->tree (0 DOWN; FIRST tree-proof, no
drift); M36-T4 933/0 (m24 19/0 + m26 24/0 + q1-gate 20/0 + q1-skip 17/0
+ b1-len 19/0) vs M35 925/8 intended flips = EXACT pin conversion (8
flips -> pins, zero reverse); M36-T6 enc-racer (lane 5735->5983, port
stays 5735) vs GAPLOG-pack1 Task-3 (S3.8-R1 +111 -> 5983) = EXACT match
(248-line pack1 delta = 137 + 111; audit-R25 timing note SATISFIED
pack1-only); audit-R25 budget arithmetic 890 = term-sum verified,
agrees Q7 header (no discrepancy); audit-R25 K(n)->Q4a pins (u2:42 AT
K=2; u3/4:50 in [48,51]; u5/6:58 in [55,60]; u8:66 in [65,70]) vs Q7(d)
K(n) table = EXACT match (prediction HOLDS); audit-R25 27+u pins
(u11:38 / u14:41 / u26:53 / u32:59 / u48:75 / u64:91) vs Q7(d) 27+u law
+ Q6a = EXACT match (law joins cleanly); Q7(b) (k,g) REFINES (not
refutes) Q6 k-gate (B2 EXACT repro kept; same-k g-split attested — no
conflict); Q7(c) instance rule vs Q4c-H1 EXACT repro = AGREE (repro
kept; class rule REFUTED both-directions-evidenced, recorded correction
not hidden); Q7(e) ACCEPT-11 vs HUNK-A tag11-refuse-in-key = NO observed
collision (45 in-key all no-tag11 per audit-R25) + branch UNTESTED (T4
experiment owns the cross-point pre-R11 — recorded, not a conflict);
Q7 dense-island 142/142 + T3-4pt 8/8 vs audit-R21 §5 experiment = EXACT
match (docket CLOSED-inside-Q7); Q7 Still-OPEN-6 vs audit-R25 stay-OPEN-3
vs R26 REFINEMENT (6 + S5.5-accounting) = RECORDED refinement (audit
narrowed too far; R26 restores island-micro + dist-texture + packer-
build; verdict unaffected); R25 open-30 (R24 29 +1 triple-arm) vs R26
open-29 (R25 30 -1 M36 +1 T4 -1 dense-island) = AGREE (arithmetic
verified; Q7/sanitizer/packer/mailbox net-0 all stated); R25 Q7-absent
NOTE vs Q7 FILED = SUPERSEDED (audit-R25 weakest-1, recorded); R26
"SPECAPPEND-R11 now 1-round-stale (M36-T1T2 + Task2)" vs HERE (M36-T3T6
+ Task3 filed) = AGREE (intake-lag, no content falsified); MAILBOX-#35
"T3-T6 PENDING / R25 ENOENT / Q7 6th+ miss" vs HERE = ALL SUPERSEDED
(recorded); MAILBOX-#36 "M36-hold / Task2-stands / audit-R25 ENOENT /
Q7-ungraded" vs HERE = ALL STALE-or-SUPERSEDED (recorded); MAILBOX-#37
rows (M36-merged + audit-R25 + Task3 + R11-next + 9/21 HOLD) vs H55/H57/
H58/H59/H60 = AGREE (counts + staleness + owners restated zero-delta;
T4 owner RE-POINTED pre-R11 in both); audit-R25 H1/HUNK-A double-name
nit (ONE combined Q1-51B block, 118 SUPPORTS replacement) vs M36-T1
prose = RECORDED nit (zero T3-T6 impact; T2 wholesale already landed);
R26 SEQUENCING BREACH (sanitizer never pre-T3) vs M36 entry (no
sanitizer leg) = AGREE (breach-as-sequenced, owed on M36 ASAP pre-R11;
GO-M34-STALE persists); L0-COMP (R25 sufficient + addendum; R26 HOLDS;
#37 HOLDS) = AGREE (coordinator-owed, NO triage position, e00 lane-out;
F10b/M36/Q7/Task3 no-interaction stated); T5-replay-EXTENDED +
S5.2-OPEN + primes-BLOCKED + #53/#58-STANDS + ios-absolute-pins (R25 +
R26 + #37) = AGREE (all owed, zero movement); R18 DUT=F9c vs LIVE+MERGED
= RECORDED premise-staleness (re-grade owed, not a conflict). Zero
normative deltas; zero live conflicts (flags are owed probes/freezes/
gates/batteries, not contradictions).
Wall: SPECAPPEND-R12 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.

# SPECAPPEND-R13 — proof-record addendum (audit-R26/R27 + refresh27 + verdict-r19 + publish-R2 + packer-Task4/5 + sanitizer-R2)

Status: RECORD, not normative. Normative deltas: NONE. Grades per §H
preamble. v2.md body unedited (append-only). P0 HOLDS MERGED-in-tree
(M36 T1-T6 green; R11 UNRUN — VERIFYING-conditional NOT triggered);
verified-close rides R11 + pre-R11 must-checks (T4 + T5-FROZEN + q1-gate/
B1-legs + pre-gates + fences + sanitizer-M36). Refresh26 carried from R12
(H58; its R2-absent rows SUPERSEDED HERE by R2 direct).

## H62. audit-R26 record (refresh26 + R2-GO + specappend rigor)

Scope: refresh26 5+1+1 split (T1) + sanitizer-R2 GO (T2) + specappend
R11/R12 second-hand (T3) + M36-T5 citation fidelity (T4) + ONE refutation
experiment (T5). (CLAIMS-AUDIT-R26 L1-283, FIRST-HAND. T1/T2 PRELIM
T1-final/T2-final confirm.)
- T1 refresh26 5+1+1 split: ALL UPHELD. (1) AUDIT-R25 FULL fold — UPHELD
  (restatement exact vs R25 direct; triage stay-OPEN 3->6 refinement
  disclosed as triage's own, verdict unaffected — honest note-grade).
  (2) SPECAPPEND-R11 DIRECT — UPHELD (AMENDLOG R11 verified normative NONE
  H45-H54 + 2 FIRST-HAND staleness flags both genuine, see T3; triage
  one-round-stale intake-lag note honest, now confirmed M36-T3T6 + Task3).
  (3) M36-CLOSE T3-T6 — UPHELD (DECISIONS M36 T1-T6 verified: T3 exit-0
  zero-warnings; T4 933/0 EXACT m24 19/0 + m26 24/0 + q1-gate 20/0 +
  q1-skip 17/0 + b1-len 19/0; T4b selftest; T5 47/47+8/8+o79-6/6+43/43;
  T6 smoke + racer dec-12:54-stable/enc-5735->5983-pack1-only-excluded;
  #37 second-reader same counts; sequencing-breach disclosure confirmed
  correct process record). (4) Q7 audit-grade fold — UPHELD (triage never
  cites beyond audit-grade; (a)-(e) matches R25 T2 + #36 + #37; 890
  arithmetic 5+45+197+227+130+4+110+95+48+0+0+29 = 890 verified; K(n) +
  27+u pins verified; Still-OPEN-6 refinement #38-adopted downstream).
  (5) pack1-TASK3 lane-report fold — UPHELD as lane-report (corroborated,
  not proven: #37 independently same content = 1 source + 2 readers;
  arithmetic 5983-5735 = 248 = 137+111 EXACT verified HERE supports
  M36-exclusion; weakest of 5 by evidence distance but proportionate, no
  overclaim). Intake (#35+#36) staleness calls VERIFIED vs text; note
  (R2-absent 2nd miss, NOT close) TRUE-at-time, STALE-as-of-filing (R2
  exists; triage could not have folded it — not an error). Split 5+1+1
  HONEST; open-29 arithmetic 30-1+1-1 = 29 HOLDS; #38 adopts R26 wholesale.
- T2 sanitizer-R2 GO: UPHELD as M35-scoped. 933/0 under ASan/UBSan both
  platforms + strict 34/34 + 2698-op corpus (TC2-pinned + B2-540x-executed
  + lenc-BYTES proof — H68). Gaps G1-G4 ALL self-disclosed (honesty high):
  G1 F2-by-signature (corroborated-not-proven; R1 zero-port-frames);
  G2 STALE-1 (live dec moved M36 — R2 says NOTHING about M36 dec; u6x
  hunks + c19-on-new-tree + u32 still zero-coverage-per-triage);
  G3 ENV-1 (staging deleted, no M35 re-run, logs-only evidence —
  acceptable, single-copy fragility noted); G4 no MSVC/BSD/32-bit/
  gcc-13/14, no source Darwinism scan, unit blind spots test-lane-owed.
  #38 sharpening: "c19-executed-540x + u32-COVERED" closes the two R26
  execution gaps FOR M35 (precision: c19a-escape-31 / c19b-tag-11 EXPLICIT
  legs stay owed — B2 forges are not those forges). Required: roll
  GO-M34-STALE -> GO-M35 (M36/u6x-128 ZERO executions; never cite R2-GO
  for M36). Pre-T3 sequencing breach STANDS (R2 DUT=M35 predates M36 T3-T6).
- T3 specappend R11/R12: HONEST, zero unmarked second-hand. R11 H45-H54
  normative NONE; 2 FIRST-HAND flags genuine (verified vs mailbox text:
  #34 L1471 no-M36 vs M36-T1T2; #33/#34 Task1-only/a4-not-started vs
  Task-2 flushed; record-folds correctly categorized, no stolen grade).
  R12 H55-H61 normative NONE; staleness flags ALL FIRST-HAND genuine
  (#35/#36 M36-pending / Q7-miss / R25-ENOENT / Task2-stands / audit-ENOENT
  / Q7-filed-grade-only ALL superseded-correct; R18 DUT=F9c STALE carried;
  R25 T4-owner RE-POINTED pre-R11 matches #37 independently). R12 Q7/M36
  lines DIRECT, consistent with triage audit-grade folds. UPHELD both.
- T4 M36-T5 citation fidelity: FAITHFUL, all four citers (triage R26 +
  #37 + #38 + AMENDLOG R12 all match DECISIONS counts verbatim incl
  six-51B 3+3 split + T4-unit pins + T6 racer + 118-line composition;
  audit-R25 H1/HUNK-A double-name nit honestly carried everywhere). Zero
  contradictions, zero fabrication in whole chain.
- T5 ONE refutation experiment: M36-T5-FROZEN replay. TARGET = weakest
  load-bearing = M36 T5 transient record-only ("rm after, zero files
  kept") — corroboration-count 1 as TREE proof (lane F10b agrees counts,
  no re-executable tree artifact; = audit-R18/R22 G2-caveat class; P0
  MERGED-in-tree rests on it). PROCEDURE (zero NEW oracle decodes; port
  redrive + filed records): freeze M36 identity + rebuild T5 probe
  (redrive.c + port sources, cap 70000) + re-run 4 legs vs PORT-built M36
  decoder (47/47 vs added_r10.log + 8/8 six-51B-3+3 + o79 6/6 + 43/43;
  oracle=ok legs from FILED verdicts) + ADD M33 B1 lo-1/hi+1 leg
  (single-L0 zeros-100: base both-accept + lo-1/hi+1 both-refuse) +
  FREEZE all as kept T5 battery R11 re-executes. FALSIFIERS: F1 any row
  flips vs T5 record (P0-in-tree re-opens); F2 B1 lo/hi fail M33 repro
  (armed-B1 cover gap); F3 any accept->refuse vs lane F10b (tree/lane
  divergence). OWNER q1-gate review pre-R11 (rides T4 + tag11-branch; may
  share freeze artifact). Honorable mention (second-weakest, correctly
  non-load-bearing): pack1-TASK3 smoke-1 single-vector — re-proof owed at
  P4 (repro nbits97/32-used256 + non-degenerate clean-fail), not pre-R11.
- Gaps carried (unchanged, honestly held): 62880B TRUE-vector absent; B1
  hi-leg untouched; keyed n-small (overfit watch); tag11-FAIL ZERO
  traversal (R25-T4 owed); armed-B1 ZERO post-fix R10 traversal (T5-FROZEN
  F2 + M33-leg owed); pre-gates Pass0/R16/L0[6] UNRUN post-merge; SIB +
  triple-arm UNFROZEN pre-R11; sanitizer on M36 ASAP; unit blind spots
  TC1/TC2/trailing-short.

## H63. audit-R27 record (refresh27 + publish-R2 + R19 + Task5 rigor)

Scope: refresh27 5+1+1 split (T1) + publish-R2 drift (T2) + verdict-r19
citation + Task5 fidelity (T3a/b) + ONE refutation experiment (T4).
(CLAIMS-AUDIT-R27 L1-272, FIRST-HAND. #41's DRAFT-1-prelim SUPERSEDED by
this Final; its R12-DIRECT-label flag RESOLVED below.)
- T1 refresh27 5+1+1 split: ALL UPHELD. (1) AUDIT-R26 FULL fold — UPHELD
  (T1-T5 restatement exact incl T5-FROZEN F1/F2/F3 + q1-gate pre-R11 +
  zero decodes). (2) VERDICT-R19 DIRECT fold — UPHELD (9/21 NO flips +
  G6/G16 up-in-tree + G12 UP + G8 small-UP + G19 GO-M35 + ~96% UP-1 all
  match R19 Flush2/3 verbatim; packer one-round-stale note honest; G21
  count-note verified BOTH sides: R19 "7-rounds-stale" = verdict
  refreshes vs #38 "13 rounds" = mailbox rounds, direction STALER agreed).
  (3) SPECAPPEND-R12 fold — UPHELD as fold (substance exact, corroborated
  1-source-2-readers: R26 T3 direct + #39 AMENDLOG-R12-tail direct both
  confirm normative NONE H55-H61 + same 7 entries; triage labels DIRECT —
  audit READ-PATH note: triage's own read path unverifiable from audit
  allow-list, NOT contradicted = RESOLVED as label-unverifiable,
  substance-exact). Intake-lag note honest. (4) TASK4 fold — UPHELD
  (verified VERBATIM vs GAPLOG Task4 direct THIS audit: 53 lines, enc
  6036, lane_of/residue/suf/counts, base 5/2 + j%8, 40/16 restart lane 0,
  counts-only, S3.5 pin ONLY, zero behavior change, C11 clean, untouched
  u27-u32 + terminator + S3.7/S3.8, NO rollback/tests/proof/smoke;
  arithmetic 6036-5735 = 301 = 137+111+53 EXACT verified; grade lane-
  report single-source, correctly graded, weakest of 5). (5) R2
  audit-grade fold — UPHELD (matches R26 T2-final + #38 + R19 G19; triage
  explicit second-hand-by-design; "c19/u32 executed FOR M35" matches #38
  with same c19a/c19b precision). Intake (#37+#38) staleness VERIFIED;
  note (R5-direct still-absent, NOT close) TRUE + UPHELD (#39 + R19 both
  still audit-grade-only). Split 5+1+1 HONEST; open-30 arithmetic 29+1 =
  30 HOLDS (+1 = T5-FROZEN NEW); #39 correctly NOT folded (post-snapshot
  parallel, owed R28); P0 VERIFYING-conditional correctly NOT triggered
  (R11 UNRUN per #38/#39; zero running evidence anywhere).
- T2 publish-R2 drift audit: UPHELD on spot-check basis. D1 DUT pins
  UPHELD (M36 enc-u32 5735/206343B + dec-u6x 1879/68842B match R19 + #37 +
  #38 verbatim; enc-M35/dec-M36 provenance split correct). D2 floors
  UPHELD (IOS-R3 558/558 + floors GO + 135->138 match #31 verbatim;
  DUT-M36-stale flag honest; qualifier-carry mandatory matches audit-
  R23/R24). D3 verdict UPHELD (R19 9/21 + ~96% UP-1 dec97/enc94/ver95/
  pub55 match R19 + #39 G-delta EXACT). D4 P0 UPHELD (M36 T5 counts vs
  PORT decoder + NOT-verified match R19 + #37 + R26 T4 consensus verbatim).
  D6 apifuzz-stale flag HONEST (APIFUZZ-R4 GREEN per #10; "11 merges stale"
  = M26..M36 EXACT; no-newer consistent all lanes; flagged-not-dropped =
  correct). M36-stale flags (D2/D7/B9/B10) HONEST (R3/R2 DUT=M35 one-tree-
  behind closed M36; re-run-owed + never-cite-GO-for-M36 carried; no
  softening). Spot notes: D5 R18/R19 consistent; D8 iOS sizes/globals
  consistent; D14/B11 pre-R11 bundle consistent with #39 + R27 reruns;
  B5 "14-rounds-stale" matches #39 G21; §5 second-hand disclosure honest.
  (8 unspot-checked items + header/Makefile transcription legs rely on
  publish-lane direct reads — corroborated-not-proven there.)
- T3a verdict-r19 citation fidelity: FAITHFUL, all 7 inputs (checked vs
  allowed-lane ground #36/#37/#38 + R26): M36 (T3/T4/T5-six-51B/T6-racer
  match #37 verbatim); audit-R25 (MERGE-GRADE + Q7-UPHELD + FAITHFUL +
  T4 etc match #37; R25 file outside audit allow, graded via #37
  consensus); Q7 (890 + 142/142 + 8/8 + K(n)/(k,g)/H1-H2/lit/tok-len-dist/
  27+u/D5/tag-11-r2/uc2/p12/s01/F1 + Still-OPEN-6 match #36); R2 (933/0 +
  2698 + TC2-195 + B2-540 + 360 + lenc-BYTES + 0-DIFF + 62880/62881/65536
  + Linux + F2-pattern 806 + F1/F2 + STALE-1 + BREACH match #38); R26
  (5+1+1 open-29 + five + intake + sanitizer-note; "absence STALE HERE,
  breach STANDS" honest, match #38); Task3 (111 + 5983 + header comps +
  225b + zero-behavior + HELD + CLEAN + SMOKE-1 + untouched + NO-residue
  match #37); #37 (M36-MERGED + UP-pressure + R11-UNRUN + pre-R11-gate +
  sanitizer-NOW-STALE + R7-STAGED + 9/21 + G21-12 + ~95% match #37 direct).
  Zero contradictions, no fabrication in R19's read chain.
- T3b packer-Task5 fold fidelity: faithful BY CORRECT ABSENCE. GAPLOG
  read direct THIS audit contains Task5 (S3.3 94 lines, enc 6130,
  index_bits/index_size/index_pack + ib5 pins, lane7 remainder, zero
  behavior change, C11 clean, NO tests/proof/smoke) + ROLLBACK HELD (S3.3
  text holds no rollback rule; pins live S5.5/S3.12 outside round allow;
  brief-label re-scope owed coordinator). Triage R27 folds Task4 ONLY,
  makes ZERO Task5 claims — CORRECT (Task5 postdates R27 snapshot; #39
  likewise Task1-3 basis). Fold owed R28 (delivered FIRST-HAND HERE at
  H67 — this supersedes the R28-owed note for the spec lane). Task5
  arithmetic 6130-6036 = 94; 6130-5735 = 395 = 137+111+53+94 EXACT
  verified HERE (audit verified same). Incoming R28: triage Task5 fold +
  coordinator re-scope (S3.3-rollback label vs S5.5/S3.12 read grant).
- T4 ONE refutation experiment: PACK1-COUNT-REPLAY. TARGET = next-weakest
  load-bearing (weakest-UNPROVEN stays M36-T5 transient with T5-FROZEN
  owned-but-unrun — no redesign owed): packer Task2->5 arithmetic+counts
  chain — every link record-only (flushed log + compile-clean, throwaway
  drivers removed, zero kept artifacts) = same transient single-source
  class as M36-T5 (R26 T5 G2-caveat class). Load-bearing for: (a) M36-enc-
  exclusion (port enc stays 5735 -> R11 DUT + enc provenance); (b) future
  P3 residue emission (Task4 counts feed P3); (c) P2 index framing (Task5
  index_pack). Currently HONEST (counts-only, HELD postures, VERDICT owed
  P4) but zero independent legs. PROCEDURE (zero oracle decodes; lane
  sources + filed records): freeze lane enc 6130 + port enc 5735
  identities + re-derive region boundaries from filed GAPLOG (S3.7 137 ->
  5872; S3.8 111 -> 5983; S3.5 53 -> 6036; S3.3 94 -> 6130; total 395 =
  137+111+53+94) + no-callers grep (expect zero call sites) + pure-fn
  spot-checks vs spec formulas (lane_of/residue/suf n=0..80; index_bits/
  size on c_code200k ib5 expecting 25,17,18,17,17,15,17 + ib5 hi5; w23/
  kraft/canon on filed all-8s expecting smoke-1 nbits97/32 used256 byte-
  ident) + FREEZE all as kept packer battery P4 re-executes. FALSIFIERS:
  F1 any delta mismatch (provenance re-opens, M36-exclusion re-proven);
  F2 any caller found (zero-behavior-change REFUTED); F3 any pure-fn diff
  vs spec/filed (counts/index REFUTED). OWNER packer lane at P4 battery
  (NOT pre-R11 — correctly non-urgent; P3 stays gated S5.5-experiment +
  fallback FIRST).
- Score: UPHELD 5+1+1 closes + R2-GO-M35 + R12-HONEST + R19-FAITHFUL +
  R2-drift-spot-4 + stale-flags; FLAGGED none blocking (R12 DIRECT label
  unverifiable-from-allow substance-exact; Task4 lane-report single-source
  correctly graded); DOWNGRADED none. Gaps carry += Task5 + #39 folds owed
  R28 (triage-side); R5-direct still absent (audit-grade hold);
  coordinator re-scope S3.3-rollback label; L0-COMP v2 addendum (32.9% +
  B-run-list + C-criteria/deadline + Q6-cite).

## H64. refresh27 record (5+1+1, open 30; R2 + R19 + Task4 folded)

AUDIT-R26 FULL + VERDICT-R19 DIRECT + SPECAPPEND-R12 DIRECT + pack1-TASK4
+ SANITIZER-R2 audit-grade + #37/#38 intake + R5-direct note. (REFRESH27-
NOTES L1-740, FIRST-HAND full incl reruns 1-25 + traps.)
- 5 substance: (1) AUDIT-R26 FULL (T1 R26-5+1+1 ALL UPHELD + open-29 HOLDS
  + Still-OPEN-6 ADOPTED; T2 R2-GO UPHELD M35-scoped + GO-M34->GO-M35 +
  breach STANDS; T3 R11/R12 HONEST zero unmarked; T4 M36-T5 FAITHFUL
  4-citers; T5 T5-FROZEN replay NEW — H62). (2) VERDICT-R19 DIRECT (9/21
  NO flips + G6/G16 up-in-tree + G12 UP + G8 small-UP + G19 GO-M35 + G2
  HOLDS 5th leg + ~96% UP-1 + blockers/cheapest — H65; packer one-round-
  stale noted = Task3-basis vs Task4 filed, intake-lag). (3) SPECAPPEND-
  R12 DIRECT (normative NONE H55-H61 + 7 entries + first-hand staleness
  genuine; M36/Task3 folds one-round-stale = Task4 + R2 filed since,
  intake-lag). (4) TASK4 (S3.5-R1 53 lines + counts-DONE + 301=137+111+53
  EXACT + compile clean + solver-HELD + P3-gated + M36-excluded carries —
  H67). (5) R2 audit-grade (GO-M35 + c19/u32 executed FOR M35 + G1-G4
  carried + c19a/c19b owed + M36/u6x ZERO execs + breach STANDS — H68;
  triage explicit second-hand-by-design: R2 file outside triage read-
  allow, cites audit-R26 T2 + #38 only). 1 intake #37+#38 (R26-must-
  regrade SATISFIED; sanitizer-ENOENT SUPERSEDED; #38 9/21 HOLDS CONFIRMED
  by r19; cleanup-HOLD + breach + L0-COMP HELD verified). 1 note R5-direct
  still-absent (intake-hold MUST-COMPLETE + enc-QUANTIFIED carries; NOT
  close per T3b). Split 5+1+1, never bare-5/6. Open 30 = R26 29 +1
  T5-FROZEN-replay (all else net-0).
- P0 HOLDS MERGED-in-tree (4-citer FAITHFUL; VERIFYING-conditional NOT
  triggered — R11 UNRUN per #38, no running evidence in ANY allowed lane).
  Discriminants CONFIRMED + caveats + gaps-x3 carry (62880B TRUE-vector;
  B1 hi-leg; keyed n-small + overfit). Weakest ROTATED M36-T5 transient ->
  T5-FROZEN re-proof owed pre-R11. T5-FROZEN (M36-tree re-proof, zero
  oracle decodes) vs T5-replay-EXTENDED (wall-lift oracle legs) DISTINCT —
  both owed, never conflate. Must-checks EXPANDED (+T5-FROZEN): q1-gate
  review (T4 + T5-FROZEN + tag11-branch + B1 lo/hi + THREE arms + overfit)
  + pre-gates (L0[6]-URGENT + Pass0 + R16, all UNRUN) + fences (SIB +
  middle-band sibs==3->THIN + TRIPLE-ARM + T4 pins, freeze BEFORE R11) +
  sanitizer-M36 ASAP (GO-M35 now; u6x-128 ZERO executions).
- GO-M35 ROLL (M35 fully covered; M36/u6x re-run URGENT pre-R11; breach
  STANDS) + G21 count-note (mailbox-13 vs verdict-7 = different counters,
  mailbox rounds vs verdict refreshes since refresh12-basis, direction
  STALER agreed — never cite either as other's basis; coordinators pick
  one counter at rewrite) + R11 UNRUN TOP critical path (DUT=M36; doubles
  P0-close + attribution-close) + R7 READY re-stage (post-R11 preferred;
  decode-0 = Q1/B1 re-gate) + L0-COMP HOLDS coordinator-owed sufficient-
  as-open (addendum owed; no audit/R19/R12/Task4/mailbox content on
  ticket — no interaction). Reruns 1-25 + traps carry (pre-R11 gate items
  2+3+4+5 FIRST before R11 results land; S5.5-experiment (k,g)-informed +
  P3-fallback BEFORE P3; Q7-followups; T5-REPLAY-EXTENDED; S5.2 battery;
  wrap/M12/R-R15/R-116; C-NEW1 docket + D-G1..D-G4 application + Q1
  family-gating rule + S5.7c L1-ticket + S5.2 spec + L0-COMP addendum;
  o79-guard; testlane pins; primes; R5-direct; IOS-R2/R3; publish-R2;
  R20 re-grades).

## H65. verdict-r19 record (9/21 NO flips, ~96% UP-1; G6/G16 in-tree)

FIRST verdict-owned grade since R18 (direct reads: M36 + audit-R25 + Q7 +
R2 + R26 + pack1-Task3 + #37). (REFRESH19-NOTES Flush 1-4 L6-56,
FIRST-HAND. PERFMUST-R5 NOT direct — cited audit-grade + spec-record only;
SPECAPPEND-R11 intake-grade via R26.)
- 9/21 hard-GREEN (G1/G2/G3/G4-STALE/G7/G9/G10/G13/G15 + wall/iOS). NO
  state flips — R11/R7 gate the real closes (P0-verified needs R11; G5
  needs R7-two-build; no flips on merge alone).
- G6 NO-GO partial UP-IN-RED-TO-IN-TREE (FIRST decoder-differential
  TREE-proof: M36 T5 47/47 + 8/8 six-51B + o79-6/6 + 43/43 vs PORT-built
  decoder; r18 bar MET ON MERGED BINARY; audit-R25 MERGE-GRADE no-FLAG;
  F7-regression REPAIRED; discriminants zero-loss STAND; NOT verified —
  R11 campaign proof + pre-R11 gate UNRUN + gaps carry + T4 live
  cross-point could force distinguisher-or-removal rework; c19-CLOSED-M35
  + P0-non-growth + s313-CLOSED HOLDS; #53/#58 STANDS — M36 T5 runs no
  wrap probes either).
- G16 NO-GO narrow UP-IN-RED-TO-IN-TREE (P0 CLOSED in tree: M36 T1-T6 ALL
  green; ZERO reverse anywhere. NOT verified — R11 proof owed DUT=M36;
  PRE-R11 GATE first: T4 + M33 B1 lo-1/hi+1 + q1-gate review THREE arms +
  pre-gates + fences frozen BEFORE results land. Gaps carry. Re-green:
  pre-R11 gate -> R11 -> P0-verified -> R7 decode-0).
- G12 NO-GO UP-IN-RED (Q7 UPHELD direct-read 890/6000 0-nondet both
  cross-pins EXACT: dense-island 142/142 + T3-4pt 8/8 + lit edge K(n) +
  tok/len/dist NEW + 27+u joins Q6a + D5 independent-PRNG SAME-n
  (strongest rigor) + (k,g) REFINES Q6 + H1/H2 instance rule Q4c-H2-ZERO
  REFUTED-as-class + tag-11-r2 ACCEPT + p12 never-11 to L6/L7 + honest
  negatives; T4 experiment NEW; R26 TRIAGE REFINEMENT carried stay-OPEN-6;
  S5.5-accounting + followups still gate general emission; #69 PROVEN
  held; #60/#53 open; R-015 PROBABLE; R-116 executable).
- G8 NO-GO partial UP-small (pack1 Task3 S3.8-R1 CUT at grade; Q7 gating
  data SERVED + UPHELD; audit-R25 timing SATISFIED M36-excluded correct.
  STILL PRE-EMISSION: solver BLOCKS meta; P2/P3/P4 + VERDICT owed; P3
  gated S5.5-experiment (k,g)-informed + fallback FIRST. L0-COMP HOLDS.
  NOTE: Task3-basis now 1-round-stale HERE — Task4/5 filed H67.)
- G19 NO-GO UP (sanitizer-R2 GO-M35: 933/0 both + 2698-op clean + c19
  540/540 GENUINELY EXERCISED + u32 TC2 covered + F1/F2 lane-owned + Linux
  green + pedantic clean. BUT pre-T3 BREACH + STALE-1 DUT=M35 one-tree-
  behind (u6x 128 lines unsanitized) + ENV-1 F2-by-signature. Grade GO-
  M35, M36-STALE — re-run ASAP pre-R11. Never cite GO for M36.)
- G2 GO HOLDS (M36 T4 933/0 = 5th corroboration leg; single-source caveat
  STILL carries, T5-replay owed). G15 GO HOLDS (o79 6/6; 62880B gap).
  G17 HOLD/UP-carry (R5 audit-grade + spec-record; direct owed; next perf
  round owed post-M36). G21 DOWN-IN-RED STALER (§2/§3/§4 7-rounds-stale
  refresh12-basis). G1/G3/G4-STALE/G7/G9/G10/G13 all HOLD (T3 witness /
  T4b / T6-smoke qualifier / u6x-landed / enc-untouched+zero-behavior /
  header-frozen / mtf-green). G5/G11/G14/G18/G20 HOLD red.
- ~96% UP-1 (dec96->97 lane-proof->in-tree; enc94 HOLD zero merged bytes;
  ver95 HOLD; pub55 HOLD). NOT 97% (verified-close + campaign + emission
  bytes owed; moves on tree-verified state, not merge state). Blockers
  ranked (pre-R11 gate TOP -> R11 -> P0-verified -> S5.5+P3 -> packer ->
  T5-replay -> R7 -> L0-COMP -> wrap -> pins -> Q7-followups -> two-build/
  docs/license) + 16 cheapest closes (T4 ZERO-decodes TOP cheap). Draft
  update: REFRESH19-OVERALL prepended (R18 SUPERSEDED inline), Open list
  rewritten, §1 rows evidence-delta prepended; §2/§3/§4 untouched.

## H66. publish-R2 record (M36-DUT release prep; D1-D14 + B1-B14)

Second standalone-release prep (docs-only, no code changes; drafts in
publish dir; LICENSE TBD-OWNER not chosen here). DUT basis: M36 state
(enc-u32 5735/206343B + dec-u6x 1879/68842B) + SPECFINAL-v2 + AMENDLOG
through R12 + lzmesh.h + Makefile + IOS-R3 + R19 + MAILBOX #39.
(PUBLISH-R2 L1-92, FIRST-HAND. audit-R27 T2 spot-4/4 UPHELD — H63.)
- Drafts: README-DRAFT (M36 re-pinned, IOS-R3 floors + staleness flag,
  R19 verification) + BUILD-DRAFT (Makefile 73 lines verbatim hash-match
  + sanitizer R1/R2 GO section, still no target + iOS R3) + API-DRAFT
  UNCHANGED from R1 (header frozen sha c5f46459 M21-M35, R5-R12 normative
  NONE — re-verified, not re-written) + CHANGELOG-SKELETON NEW (M1-M36
  one-liners from DECISIONS) + PUBLISH-R2 (drift + blockers + R3 preview).
- Drift D1-D14 ALL FIXED: D1 DUT re-pin (enc 5735, dec 1879) + D2 IOS-R3
  floors (558/558, GO unchanged, 135->138, M36-stale flag, qualifier-
  carry) + D3 R19 9/21 ~96% (was R15 ~95%) + D4 P0-in-tree (was R10
  regression open) + D5 R18/R19 (TC1/TC2+B2 port-side; R17 demoted) +
  D6 apifuzz-stale-flag (R4 M25 = 11 merges stale, flagged not dropped) +
  D7 sanitizer R1/R2 GO + breach (still no Makefile target; M36 re-run
  owed) + D8 iOS sizes (+7.4-8.3KB libs, 138 globals +3 u32, 12th zero-
  warning round) + D9 API frozen (R5-R12 normative NONE → scratch table +
  edge vectors unchanged) + D10 Makefile verbatim identical + D11
  LICENSE-CHOICE dangling cite REMOVED (file never existed; B1 owns) +
  D12 B6 CLOSED as R18-leg (wrap-rerun -> B12) + D13 B7 CLOSED (c19
  VERDICT + merged M35 + R19 B2 LIVE) + D14 B2 advanced merged-verify-owed
  (TRUE-79B gap + q1-gate UNRUN + B1-legs-not-in-T5 explicit).
- Blocker register B1-B14: B1 LICENSE owner UNCHANGED gates G20, blocks
  every publish claim + B2 P0-verify-owed (pre-R11 gate -> R11 -> P0-
  verified; gaps 62880B/hi-leg/n-small) + B3 R11 UNRUN TOP (DUT=M36;
  47/47 + 8/8 + 422 + 0-new + R10R1/R10R3 + R9R1/R9R2; B11 freezes FIRST) +
  B4 R7 + TWO-BUILD (re-stage + rm dry-run + re-point; 11-slice; decode-0
  = Q1/B1 re-gate; post-R11 preferred; single-build-only blocks ship) +
  B5 GO-verdict (§2/§3/§4 14-stale-at-R2, was 3 at R1; no release without
  GO) + B6/B7 CLOSED + B8 DERIVATION promote + B9 cleanup HELD + pins
  (unit 933/0 + smoke 1232/0 PROVEN-BLIND to R10 shapes) + B10 perf+R2+
  breach + B11 pre-R11 bundle NEW (T4 + T5-FROZEN + q1-gate + pre-gates +
  fences + sanitizer-M36; post-hoc = M31-class risk) + B12 wrap-rerun
  (#53/#58 STANDS) + B13 L0-COMP (addendum 32.9% + B-run-list + C-criteria/
  deadline + Q6-cite; e00 lane-out meanwhile) + B14 packer P2-P4 (solver +
  index/pads + tests/rollback + P4 63B/43B validity + VERDICT; P3 gated
  S5.5-experiment + fallback FIRST; then u34 e05-63B exact-shape-routed).
- R3 preview: R11 -> B2/B3; R7 -> B4; sanitizer-M36 -> B10/B11; promote
  ONLY after B1+B5; API frozen unless header moves; drop B6/B7; fold
  L0-ruling. Gaps (§5, honest): verification summary still second-hand
  (DUT-pinned for re-verify); API rests R5-R12 normative-NONE record +
  R1 transcription (full spec re-read not in wall); iOS slice table +
  M36-stale flag mandatory; Q7 packer-gating only (no oracle numbers as
  release claims).

## H67. packer progress record (Task4 S3.5-R1 + Task5 S3.3-R1; enc 6130)

P1-build CONTINUED (zero behavior change by construction, no callers;
VERDICT owed at merge battery P4; P3 stays GATED). (GAPLOG-pack1 Task-4
L133-148 + Task-5 L150-175, FIRST-HAND. Task-1/2/3 L16-131 base.)
- Task-4 S3.5 batch residue R1 (FLUSHED): PACK1 S3.5 region NEW 53 lines
  after S3.8 (enc 6036): lane_of (i%8 exact) + residue (n%40) +
  suf_residue (n%16) + lane_counts / suf_counts (full-batch base 5/2 per
  lane + residue dealt j%8; 40 and 16 are multiples of 8 so residue
  restarts at lane 0). Counts ONLY, no emission. Spec pin S3.5 batching
  ONLY (40/batch i%8, suffix 16/batch all-lanes refill, per-symbol refill
  forbidden). Compile C11 -Wall -Wextra CLEAN zero warnings. Untouched
  u27-u32 + terminator + S3.7/S3.8. NO rollback/tests/proof/smoke.
  Arithmetic 6036-5735 = 301 = 137+111+53 EXACT (audit-R27 T1 verified).
- Task-5 S3.3 lane index R1 (FLUSHED) + rollback HELD: PACK1 S3.3 region
  NEW 94 lines after S3.5 (enc 6130): index_bits (minimal ib 1..23 for
  max L0..L6, 0 on ib24+/ib0) + index_size (max(4,(7*ib+12)>>3) exact) +
  index_pack (7 LSB-first fields L0..L6 + ib in top 5 bits of last byte,
  middle bits zero; payload>=1 gate, starts<=payload gate, outcap gate).
  Layout pinned by c_code200k ib5 dissection `39 ca 18 5f 2c` (fields
  25,17 + ib5 in last-byte hi5). lane7 = remainder (unstored). ROLLBACK
  HELD (M34): S3.3 spec lines 223-244 (ONLY spec read this round) contain
  NO rollback rule — lane framing + index only; rollback pins live S5.5
  (speculative HUF + rollback iff bits>=8n) + S3.12 (restore recents on
  RAW fallback) per Task-1 pins, both outside round read allow → NO
  rollback code written; brief "S3.3 rollback" label mismatches spec text,
  needs coordinator re-scope to S5.5/S3.12 read grant. Locating reads (S1
  head + S2.6-S3.13 window scan) discarded, not relied on. Compile CLEAN.
  Untouched u27-u32 + terminator + S3.7/S3.8/S3.5. NO tests/proof/smoke.
  Arithmetic 6130-6036 = 94; 6130-5735 = 395 = 137+111+53+94 EXACT
  (audit-R27 T3b verified same).
- Posture: non-degenerate meta + degenerate-symbol headers still solver-
  HELD (unchanged); solver internals CR-owned (M34; no fake-optimal).
  Still P3-gated (S5.5-experiment (k,g)-informed + fallback line FIRST,
  both owed). M36-exclusion carries (port enc stays 5735/206343B; lane
  enc 6130 UNMERGED — never cite 6130 as merged). T4 PACK1-COUNT-REPLAY
  experiment (audit-R27 — H63) owns the chain's independent legs at P4.
  #40 "a10 ZERO in-file bytes" HOLDS (GAPLOG ends Task5 L175; a10 fold on
  flush).

## H68. sanitizer-R2 record (GO-M35; 933/0 both + 2698-op corpus)

M35-DUT round (closes R1 M34->M35 staleness). Verdict GO: zero memory-
safety findings in port code on M35, macOS + Linux ASan/UBSan (+LSan
signal Linux). (SANITIZER-R2 L1-113, FIRST-HAND. audit-R26 T2 UPHELD
M35-scoped — H62; triage holds audit-grade — H64.)
- DUT frozen 12:55Z: M35 (enc-u32 TC2 + dec-c19 B2-accept); enc 5735
  c605ad41…, dec 1751 e181dbf0…, port_cli 226 + lzmesh.h 70 (c5f46459) +
  Makefile 73 all =R1 hashes. Method: portrepo copied to build/ (repo
  untouched); all builds via make with CLI-passed vars only. No source
  read (build+run only).
- Unit 933/0 under ASan/UBSan BOTH platforms (macOS Apple clang 21.0.0
  arm64: exit 0, per-binary EXACTLY M33/M34 baseline — m24 19/0 + m26
  24/0 confirm R19's live test-lane re-pin of M35-T4 925/8; zero
  sanitizer hits) + strict re-run 34/34 clean (strict_string_checks +
  stack_use_after_return + invalid_pointer_pairs, UBSan halt_on_error).
- Corpus 2698 ops (gen_run_r2.py black-box; enc 496 ok/0 bad; dec 1341
  ok/861 refuse/0 bad): 0 crashes, 0 ASan/UBSan hits, 0 roundtrip
  mismatches. Phase A TC2: FLIP [A14,X2,B14,Y1] n31 + D1-D5 proxies +
  lead-sweep x R1..9 x 2 patterns x e01/e05/e09 + veto shapes; 195 COMP
  collected; FLIP/D1/D2 emit at EXACT lane-pinned sizes (31/31/32B);
  all self-decode byte-exact. Phase B B2 over-long: 900 forged from port
  COMP (bo==fo RAW-len, S2.3/S2.5 framing): 540 accept / 540 byte-
  identical to 1B short form (c19 accept path GENUINELY EXERCISED); 360
  no-fixup FF-flips refuse fail-closed; lenc-counts-BYTES PROVEN
  black-box (lenc+4 accepts, lenc-same refuses); 0 B2-DIFF. Phase C
  R10-47 proxies (15 sizes x sparse/period/alphabet x 4 sels) + E1
  zeros-43/runs-24 + edges n=0,1,2,21,22,24,25 + multi-block
  4096/16384/62880/62881/65536: all roundtrips exact. Phase D mutants
  (8 R10 ops + truncations + garbage, 80 sampled COMPs): all
  fail-closed-or-exact, 0 bad.
- Linux (docker bookworm-slim gcc 12.2.0): make all exit 0; make unit
  933/0 per-binary identical macOS; pins enc0=`ff`, enc1=`00 01 00 00 00
  41 ff`. Sanitized unit: 806 then stops at test_roundtrip = 33/34 clean
  + roundtrip-only trip = EXACT R1 F2 pattern (933-127=806). Symbols/link:
  libSystem-only (+ASan rt), pure-libc undefs, zero Darwin-only.
  -std=c11 -pedantic rebuild zero warnings. Makefile GNU-isms carried
  (BSD-make incompatible, not a Linux blocker).
- Findings (carried, lane-owned): F1 enc-lane low (same 2 gcc-only
  -Wmaybe-uninitialized lenb[1..2] in lzmesh_u16_l0_emit, now lines
  2143-2144, -O2-only; clang + ASan -O1 silent; zero runtime evidence) +
  F2 test-lane nit CARRIED-BY-SIGNATURE (R1 frames 100% test-lane zero
  port frames; frame re-capture blocked by ENV-1; signature + R1
  attribution stand) + ENV-1 (staging build/linbuild/pedchk deleted
  mid-round by unknown external actor AFTER evidence flushed to logs/;
  no M35 re-run possible; single-copy fragility) + STALE-1 (live dec
  moved during R2: now 1879 2724056c… = M36; enc still M35 — next round
  re-baselines on new dec). Gaps: LSan frame text not re-captured; no
  MSVC/BSD/32-bit/gcc-13/14; no source Darwinism scan; unit blind spots
  TC1/TC2/trailing-short test-lane-owed (corpus covers shapes
  behaviorally, 195 TC2 COMPs).
- Scope: GO-M35 covers c19 accept-path (escape-31 full-u32, NOW EXECUTED
  540x) + u32 566 lines (NOW COVERED). Does NOT cover u6x 128 lines
  (F7-a5/F9c/F10b — ZERO sanitizer executions). Never cite GO for M36.
  Sanitizer owed on M36 tree ASAP pre-R11 (F1 re-triage, F2 rides).
  Pre-T3 sequencing BREACH stands (R2 DUT=M35 predates M36 T3-T6).
  Artifacts: logs/00/01/02/02b/03/04/04b/04c/04d/04e + gen_run_r2.py
  (build/linbuild/pedchk deleted externally — ENV-1).

## H69. Open-register updates (SPECAPPEND-R13)

- O-H58 R11 post-M36 UNBLOCKED TOP critical path (was O-H54; UNRUN —
  VERIFYING-conditional NOT triggered, zero running evidence in ANY
  allowed lane; #41 confirms): DUT=M36 dec 1879/68842B + u32 enc; pinned
  oracle, same pools/seeds: 47/47 re-accept + 8/8 re-close + 422-triage +
  0-new + R10R1/R10R3 + R9R1/R9R2 lineage. Doubles P0-close +
  attribution-close (audit-R20). PRE-R11 gate (ALL before results land;
  post-hoc = M31-class tuning risk): T4 native-11-x-key (script-only,
  filed q7e; F1/F2 falsifiers; uc2 N=1 sharpest; PASS = PINNED R11
  prediction) + T5-FROZEN replay (freeze M36 identity + rebuild probe +
  4 legs + M33 B1 lo-1/hi+1 as kept battery; may share T4 artifact; F1
  row-flip / F2 B1-lo-hi / F3 tree-lane-divergence) + M33 B1 lo-1/hi+1
  re-run + q1-gate review (THREE baked arms HUNK1-pow2/F9c-triples/F10b-
  key + overfit watches + 2 tag11 valids UNNAMED + c19a/c19b; sign or
  widen to Q5(a)-keyed ctx) + pre-gates (L0[6]-boundary URGENT arbitrates
  THREE MERGED arms + Pass0 259+21 + R16 <50; all UNRUN) + fences frozen
  (SIB THIN/FAT + middle-band sibs==3->THIN + TRIPLE-ARM inventory + T4
  predictions PINNED) + sanitizer re-run on M36 (F1 re-triage, F2 rides).
  TRUE-79B legs need 62880B vector (gap stands). (R27 + R19 + #38-41.)
- O-H59 R7-run READY to re-stage post-M36 (was O-H55; zero running
  evidence): re-stage MANDATORY (rebuild + re-freeze + re-pin + re-smoke +
  rm dry-run shards + re-point probe.py PORT); then 11-slice campaign (E1
  drop u27+u29+u30+u32 + TC1/TC2 flips + E2b-640/E2c-108 HEAD + TRAIL 96 +
  g2b growth + E2a hold; decode-0 MUST hold = Q1/B1 safety re-gate on M36
  tree; s313 Adv-0 holds; R6 DUT=M28c stale). R7-on-M35 = enc-census-only
  FLAG, not campaign. Campaign owed post-M36 (post-R11 preferred:
  clean-dec proof first). (R27 + R19 + #38-41.)
- O-H60 u34-shape LICENSED-target, packer-core-first (was O-H56;
  carries + Task-4/5 advance P1 residue + P2 index steps): lead e05 n62/
  63B lit-only golden (LCG-u8 s7, RT-OK, full bytes H39; D5 independent-
  PRNG SAME-n repro + 5th oscillation reinforce exact-shape routing);
  3 binding constraints stand (packer-core FIRST incl 63B/43B VERDICT at
  merge battery; exact-shape-routed never edge-gated; (family,k,g)+margin
  gate per Q7, litc-threshold DEAD; LCG-class detection u34-owned).
  Owed: solver completion (non-degenerate meta + degenerate-symbol
  headers BLOCKED) + P2 pads (index R1 DONE) + P3 tests/rollback
  (S5.5-experiment (k,g)-informed + fallback FIRST) + P4 self-tests +
  merge-battery legs per u33 Task-3 bar. PACK1-COUNT-REPLAY experiment
  (H63) owns chain legs at P4. e00 43B LANE-OUT until L0-COMP rules.
  a10 ZERO in-file bytes (GAPLOG ends Task5 L175; fold on flush).
- O-H61 L0-COMP-ticket OPEN coordinator-owned (carries; SUFFICIENT-AS-
  OPEN graded audit-R22 via R23-R27; NO triage position; NO decision):
  mass 4515 cells / 97.2% HUF / smallest n43; exclusion + non-transfer
  walls data-cited (Q6(a) second witness); sequence R19->packer-core->Q6->
  first-shape; options A/B/C with costs. v2 addendum owed: (i) HUF-mass-
  gated 32.9% (4389/13325); (ii) option-B run-list; (iii) option-C
  criteria + latest-decision round; + Q6 cite. e00 43B stays LANE-OUT;
  e00 stays RAW n+6; never cite e00-E1 closable; never lead any emission
  round with e00. No audit-R26/R27 / R27 / R19 / R12 / Task4/5 / #38-41
  content on ticket (dec pre-gates / recon fence / oracle census / zero-
  behavior-change tables / docs-only prep — no interaction). (R27 carries
  #31-#41 unchanged.)
- Status flips vs R12 register: O-H54 R11 -> O-H58 (UNRUN confirmed,
  VERIFYING NOT triggered; gate EXPANDED +T5-FROZEN); O-H55 R7 -> O-H59
  (READY, no running evidence); O-H56 u34 -> O-H60 (Task4 residue-DONE +
  Task5 index-DONE rollback-HELD; lane 6130; P3 still gated); O-H57
  L0-COMP -> O-H61 (holds + addendum); O-H12/O-H13 over-fire HOLDS
  merged-in-tree (verified = O-H58); P0 weakest ROTATED lane-T5-record ->
  T5-transient -> T5-FROZEN experiment owed; sanitizer GO-M34-STALE ->
  GO-M35 (H68; M36/u6x re-run URGENT); pre-T3 BREACH STANDS; audit-R27
  DRAFT-1-prelim -> FINAL (R12-label flag RESOLVED substance-exact);
  R19 verdict-OWNED (R18 SUPERSEDED inline); #38 9/21-~95%-holds ->
  SUPERSEDED by R19 (~96% UP-1); #41 R20 next-verdict queued (G16/G6/G12/
  G8/G19/G5/G17 scope); publish-R2 FILED (B1-B14 feeder; promote only
  after B1+B5); R5-direct still-absent NOTE (intake-hold carries);
  coordinator re-scope S3.3-rollback label (S5.5/S3.12 read grant owed);
  G21 two counters recorded (mailbox-16 vs verdict-7, STALER agreed);
  O-H3/O-H4/O-H5/O-H8/O-H9 unchanged (STANDS: U10-CNT / Huffman frontier
  / u32-outpos-shift / primes-BLOCKED / #53/#58 merge-proof-only — M36 T5
  runs no wrap probes either); O-H19 s313 CLOSED stands (ZERO action);
  O-H26 T5-replay carries EXTENDED (TC1 + TC2/B2 + escape-31/tag-11/sweep;
  DISTINCT from T5-FROZEN, both owed); ios-absolute-pins carry (u32-
  golden + over-long-5B; R3 DUT=M35 one-tree-behind M36).

## H70. Consistency ledger (SPECAPPEND-R13)

FIRST-HAND (read this session, lines verified):
- H62 audit-R26 T1 prelim + T1-final + T2 prelim + T2-final + T3 + T4 +
  T5 + verdicts + gaps: CLAIMS-AUDIT-R26 L10-283 (scope L1-8).
- H63 audit-R27 T1 prelim + T1-final + T2 + T3a/b + T4 + verdicts + gaps:
  CLAIMS-AUDIT-R27 L10-272 (scope L1-8).
- H64 R27 deltas + L0-COMP + P0 + counts + rank + reruns 1-25 + traps:
  REFRESH27-NOTES L1-740 (full).
- H65 R19 flush1 (reads) + flush2 (gates) + flush3 (percent/blockers) +
  flush4 (draft): REFRESH19-NOTES L6-56.
- H66 publish drafts + D1-D14 drift + B1-B14 blockers + R3 preview +
  gaps: PUBLISH-R2 L11-92 (header L1-9).
- H67 pack1 Task-4 residue + Task-5 index + rollback-HELD + compiles:
  GAPLOG-pack1 L133-175 (Task-1/2/3 L16-131 base).
- H68 R2 verdict + DUT + ASan-build + unit + corpus A/B/C/D + Linux +
  findings F1/F2/ENV-1/STALE-1 + gaps + artifacts: SANITIZER-R2 L1-113.
- H69/#38-41 MAILBOX #38 L1676-1727 + #39 L1729-1790 + #40 L1792-1850 +
  #41 L1852-1914 (rounds 31-34, direct; #35-37 L1523-1674 context).
- AMENDLOG-R12 + APPENDIX-H H55-H61 base: AMENDLOG L1102-1249 +
  APPENDIX-H L3466-4107 (read as base, not re-folded).
SECOND-HAND (cited via another artifact; unopened or out-of-wall):
- S-clause numbers (S1.x/S2.x/S3.x/S4.x/S5.x) + Q-numbers: via AMENDLOG
  + GAPLOG/audit/publish cites (SPECFINAL-v2.md body unopened).
- DECISIONS M36 (T1-T6, 933/0, 47/47+8/8+43/43, 1879/68842B): via audit-
  R26-T1/T4 + R27 + R19 + #38/#39 cites (DECISIONS unopened this round;
  R11/R12 FIRST-HAND base H52/H55 carries).
- audit-R25 FULL (MERGE-GRADE + Q7-UPHELD + FAITHFUL + T4): via R26 + R27
  + R19 + #38/#39 cites (file unopened; R12 FIRST-HAND base H57 carries).
- Q7 (a)-(e) + 890 tables + Still-OPEN-6: via audit-R26/R27 + R19 + R27
  cites (Q7 file unopened; R12 FIRST-HAND base H56 carries).
- GAPLOG-u6x FLUSH10a/b + VERDICT LIVE (47/47+8/8+43/43, key, hunks): via
  audit + R19 + R27 cites (GAPLOG-u6x unopened; R11 FIRST-HAND H45/H46).
- Q5 (a)(b)(e) + Q3-QA + P1 mechanism content: via audit + H1-H4/H24
  (files unopened this round).
- FUZZDEC-R10/R11 + added_r10.log + 422-mut pool + M33 B1 legs: via
  audit-R26-T5 + R27 + R19 cites (fuzzdec + vectors unopened).
- IOS-R3 numbers (558/558, floors, 138 funcs): via PUBLISH-R2-D2 + audit-
  R27-T2 + #31 cites (IOS-R3 unopened; R11 FIRST-HAND H51 carries).
- PERFMUST-R5 numbers (MUSTs, 1.70x): via R27-note + R19 + #38-41 cites
  at audit-grade + spec-record (file unopened; triage-direct STILL OWED —
  never cite beyond audit grade).
- Q6/Q4/census/R18/R19-compverify/u32/c19-lane detail: via H38-H43 +
  audit + R27/R19 cites (artifacts unopened this round).
- R14/R17/R8/R9 + M23-M35 + sanitizer-R1 + R7-stage + IOS-R2: via
  H-tables + AMENDLOG-R5..R12 + audit cites (unopened this round).
- R27 beyond L740 (none — file read full); REFRESH26 tails: carried from
  R12 H58 (R26 file not re-read; R2-absent rows SUPERSEDED HERE).
- OPEN-FIXES rows + gen_run_r2.py + logs/ + redrive.c + .bins + frozen
  binaries: probe/script/log/binary files unopened (counts via report
  text; no bytes executed here).
CONSISTENCY CHECK (existing artifacts only): audit-R26 5+1+1 UPHELD vs
R27 fold of R26 (T1-T5 restated) = AGREE (audit-R27 T1 verifies exact);
audit-R26 T5 T5-FROZEN (F1/F2/F3, q1-gate pre-R11, zero decodes) vs R27
open-30 +1 (T5-FROZEN NEW) vs #40/#41 carry = AGREE (experiment owns the
count move; T5-FROZEN vs T5-replay-EXTENDED DISTINCT in all three);
R26 open-29 arithmetic (30-1+1-1) vs R27 open-30 (29+1) = AGREE (both
verified by audits; T5-FROZEN sole move); R2 GO-M35 (933/0 both + strict
34/34 + 2698-op + B2-540x + lenc-BYTES) vs audit-R26 T2 vs #38 R2 rows vs
R19 G19 vs R27 fold = AGREE (all five cite identical counts; G1-G4 + F1/
F2 + ENV-1 + STALE-1 + breach carried verbatim everywhere — no softening);
R2 DUT (enc 5735 c605ad41 + dec 1751 e181dbf0) vs M36 tree (dec 1879
2724056c) = RECORDED STALE-1 (one-tree-behind; u6x-128 ZERO executions;
never cite GO for M36); R19 9/21 NO flips + ~96% UP-1 (dec97/enc94/ver95/
pub55) vs R27 fold vs #39 G-delta vs audit-R27 T1/T3a = AGREE (grade +
deltas restated zero-delta; 7/7 inputs FAITHFUL); #38 "9/21 HOLDS ~95%
HOLD" vs R19 = SUPERSEDED (recorded; #39 owns the re-grade); R19 Task3-
basis packer fold vs GAPLOG Task4/5 filed = RECORDED intake-lag (no
content falsified); pack1 arithmetic 6036-5735 = 301 = 137+111+53 (Task4)
+ 6130-6036 = 94 (Task5) = 395 total vs audit-R27 verification = EXACT
match (both rounds); Task5 ROLLBACK-HELD (S3.3 223-244 framing+index only)
vs Task-1 S5.5/S3.12 pins = AGREE (pins outside round allow; coordinator
re-scope owed, not a conflict); R12 M36/Task3 folds vs Task4/5 + R2 filed
= RECORDED intake-lag (no falsification); #41 audit-R27-DRAFT1 (Task1-
prelim, R12-label flag) vs R27 FINAL (T1-T4 + verdicts, flag RESOLVED
substance-exact) = SUPERSEDED (recorded); G21 mailbox-16 (#41) vs verdict-
7 (R19) = RECORDED counting-note (different counters, STALER agreed —
never cite either as other's basis); publish-R2 D1-D14/B1-B14 vs audit-
R27 T2 spot-4/4 vs #40 publish rows = AGREE (drift + blockers + R3
preview restated zero-delta; §5 second-hand disclosure honest); R27
VERIFYING-conditional NOT triggered (R11 UNRUN per #38) vs #39/#40/#41
R11-UNRUN rows = AGREE (zero running evidence in every allowed lane);
L0-COMP (R27 sufficient + addendum; R19 HOLDS; R2/publish/pack1 no-touch;
#38-41 HOLDS) = AGREE (coordinator-owed, NO position, e00 lane-out);
T5-replay-EXTENDED + S5.2-OPEN + primes-BLOCKED + #53/#58-STANDS + ios-
absolute-pins + R5-direct-owed (R27 + R19 + #40/#41) = AGREE (all owed,
zero movement); a10 ZERO bytes (GAPLOG ends Task5 L175 per #40/#41) vs
GAPLOG direct = AGREE (fold on flush). Zero normative deltas; zero live
conflicts (flags are owed probes/freezes/gates/batteries/re-scopes, not
contradictions).
Wall: SPECAPPEND-R13 read-allow only. No lane .c, no port src, no evidence
dirs, no base search, no forbidden contact. No commits.


