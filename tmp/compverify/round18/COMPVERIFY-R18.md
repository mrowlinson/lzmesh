# COMPVERIFY-R18 — post-M34 round (2026-09-17, M34 / DUT=M34)

DUT: M34 tree (enc-u30 SHAPE-R-TC1 merged, 5158 lines; MERGE-M34:
enc-u30 TC1 live, T5 279/279). Method: fresh scripts (rig.py + 5
probes, this dir). Binaries: port_cli cee3bfa3 (93048 B, built 11:36)
DIFFERS from R17 frozen (92776 B) — u30 landed, expected. Frozen in
bin-freeze/ (cmp-identical to live). ALL probes vs frozen binary. No
source read (build+run only). No commits. No `make clean`.

WALL (first oracle-less round): NO oracle_probe rig, NO lane/evidence
contact — port-built binaries + in-allow docs only. Oracle cross-legs
(o_dec_p / p_dec_o / byte-ident) WALL-BLOCKED, not attempted. Port-side
first-hand legs: SELF (port-dec-port) + GOLDEN-byte (size/mode/counts
pins) + FRAMING-spec (C1-C12/TIER/END/walk) + DETERM + PINSEL +
e00-RAW. Oracle-accepts evidence = M34-T5 279/279 (merge record,
oracle live, SECOND-HAND here). R18 adds first-hand port-side
size/leg/framing proof over ~3100 enc events.

Corpus: 264 TC1 (18 golden + 216 sweep + 24 veto + 6 e00) + 220 TRAIL
(21 T + 192 grid + 7 e00) + 108 R12CD-family (18 recon + 60 wgrid +
6 WL + 6 REM9 + 18 e00) + 21 L1-ticket + 15 freeze/edge + ~2700
solve/diag encs. 0 crashes, 0 nondet (every re-enc identical).

## 1. Build + unit gate (M34, first compverify run)

`make all`: nothing to do (binaries current). `make unit` exit 0:
933 PASS / 0 FAIL over 34 binaries, per-binary EXACTLY the M34
baseline (64/84/4/18/18/3/7/47/17/16/9/55/91/8/27/42/12/18/19/15/18/
16/24/21/25/20/21/18/19/8/20/17/5/127). Gate stays green. No TC1
pin yet covers short-live+trail shapes (blind spot same class as
M28-n39/M32 notes; test-lane follow-up). Log: unit-make.log.

port_cli contract (black-box probe): `enc {e00,e01,e05,e09}`
stdin->stdout rc 0/10; `dec <any-sel>` rc 0/10 (level arg arity-only,
selector-blind), cap via DECODE_SIZE else walk. run22 A22 e05 -> 23B.

## 2. TC1 census: PROVEN live (18/18 pins + 132 flips, 0 refutes)

Goldens C1-C6 (GAPLOG-u30 run-structures) x e01/e05/e09: sizes EXACT
(26/29/30/28/30/34), tag 01, ds==n, bo==fo, distc 0, modes EXACT
(C1/C2/C4 0x40 len-REPEAT / C3/C5/C6 0x00), tokc==nLong+1, litc ==
sum(pend+1)+R (3/5/6/4/3/10), term tok 0x40/0x80/0xC0 by R (R>=3 ->
0xC0). SELF-exact + envcap + determ 18/18. PINSEL 6/6. e00 6/6 RAW
n+6 + SELF (L0 out holds). Harness note: lead-long run0 contributes
pend+1 = 1 (no first-byte-free cut); initial formula off-by-one on
LC2-family, fixed pre-verdict, rerun green. C2 len region 1B/2 takes
= len-REPEAT, consistent with modes 0x40.

Vetoes 8x3: V-tier2/V-R10/V-interior2/V-adj/V-blocked RAW n+6 + SELF;
V-exact-u21 COMP + SELF; V-u29 COMP + SELF; V-allshort COMP 25B (u12
branch) + SELF. 24/24 legs clean.

Sweep 216 (LC1-4 x R1..9 x 2 patterns x 3 sels): 132 flips / 84 RAW
(42 HUF-veto litc>10 exact-boundary + 42 TIER-veto = LC4-R1..7
small-n, as predicted). EVERY flip: framing + counts + SELF-exact.
Every veto: RAW n+6 + SELF. PINSEL 44/44 unanimous-COMP cells, zero
mixed-tag. Log: TC1-CENSUS.txt.

## 3. TRAIL R1/R2 + R12CD anti-refutation: HOLDS, 0-flip

TRAIL (H5 identities hold on M34):
- T-goldens 7/7 x3 sizes EXACT (T1 n31 25B R1 / T2 n42 28B R2 /
  T3 n33 28B R3 / T4 n41 27B R1 / T5 n301 29B 5B-esc / T0 n28 28B
  lenC0 / T9 n39 34B R9): inputs reconstructed (T2/T4 = 2-long
  [A20,B20]+trail; T0 = [A9,B9,C9,Y1], lenC0 CONFIRMED), all framing
  + dc0 + bo==fo + SELF + determ + PINSEL 7/7 + e00 RAW+SELF.
- 192-grid (RUN22/N24/A30/B35RUN x R1..12 x3 + e00): 54 COMP / 90
  RAW / 48 e00-RAW. Fire matrix: A30/B35RUN R1-9 COMP ladder
  25..34, R10-12 RAW (HUF veto, 0 R10+ COMP); RUN22/N24 all-RAW
  (TIER size-gate, matches R17 n24/run22 note). PINSEL 18/18. Every
  COMP framing-clean + SELF-exact; every RAW n+6 + SELF-exact.
- 0 flips vs R17 behavior: R1/R2 fire where firable, vetoes hold,
  no COMP->RAW regression. Log: TRAIL-R12CD.txt.

R12CD (lane-exact BLOCKED, family HOLDS):
- Golden INPUT bytes not in-wall (GAPLOG-u27 out of wall). Two solve
  rounds (~2500 encs) vs (n,size,modes) pins (r12_solve*.py): A1-size
  class hits (27 shapes @n33 27B, modes 0x40 not 0x08); B/C/LR/E/VETO
  zero hits in 3-run interior/lead + 2-run lead + 4-run + big-gap
  spaces. Lane shapes structurally richer. STOPPED per budget; solve
  scripts kept as gap record.
- Family proxy on M34: 6 recon wide-gap x3 COMP + framing + SELF
  (sizes recorded vs pins as INFO input-gap); wgrid 51 COMP + 9
  TIER-RAW (n23/n25, relation-checked) all legs-clean; lead-gap 6
  COMP; REM9 rlast-8/9 6 VETO-RAW + SELF. 0 refutes.
- Stability (structural, FIRST-HAND DECISIONS): M34 enc diff =
  u30-only additive-LAST (want u29->u30 LAST, seam else-route);
  R12CD exact-end shapes carry no trailing short -> u30 R-gate 0;
  M34-T4 933/0 per-binary frozen + T5 freeze spots + R18 freeze
  battery (run22 23 / altAB23 24 / u19n24 25 / u28n39 32 / AABA100
  28 / o53 53B / o79 79B / sliver16394 41B / enc0 ff / enc1 7B /
  bare+e02+e0f rc10, ALL EXACT + SELF; p9n100 38B COMP recorded).

Acceptance-proof ledger (all batches): 336 POST-COMP events ALL
SELF-exact (port-dec, byte-identical): TC1 159 (18 pin + 132 sweep
+ 9 veto-COMP) + TRAIL 75 (21 T + 54 grid) + R12CD-family 75 (18
recon + 51 wgrid + 6 lead) + L1 18 + freeze 9. 287 RAW/edge events
ALL SELF-exact. Determinism: every re-enc byte-identical (0 nondet).
Oracle/lane legs: WALL-BLOCKED (M34-T5 279/279 stands second-hand).
Ledger failures: 0. No leg failing -> no REFUTE; nothing to name.

## 4. S5.7c L1-row ticket: DENIED for M34 (no L1-row movement)

Audit-R16 Task 1 (u23/M26 e01 skew) folded. Q: does M34 move L1
rows? Measured NO (l1_ticket.py + grid_breakdown.py):
- TC1 new emissions PINSEL-uniform: 44/44 sweep + 6/6 goldens.
- Grid PINSEL 18/18; zero mixed-tag in 700+ multi-sel cells.
- L1-sensitive priors frozen AT e01: p31n100 e01 60B bo44/fo49
  EXACT (M21 L1 take-point pin); g2b COMP29 x3 (M26 reverse-delta);
  u23-G2 COMP29 x3; u23-adjlead COMP27 x3 (M26 flip cell); u21-lead1
  COMP25 (M27 pin); T-goldens e01 == pins; e01-freeze 23/25/32 EXACT.
- Port lanes emit selector-independent bytes; the e01 skew is
  oracle-side arbitration (E2b packing, needs Apple-parse cells).
  Ticket stays lane-owned; u30 (additive-last, short-live+trail
  only) cannot move it, footprint confirms zero movement.

## 5. Primes re-check: BLOCKED (no definitions in wall)

r0l/r3c/x8vo have ZERO hits in every in-allow read this round
(SPECFINAL-v2 1222L, AMENDLOG, H-PROOFS incl O-H8, R17, R14,
DECISIONS M1-M34, GAPLOG-u30, AUDIT-R16, P1, Q3). Absence can be
neither confirmed nor denied for unidentified shapes. Port-side
proxy (reported, NOT substitute): 336 POST-COMP ALL SELF-exact, 0
crash/nondet, all veto/R10+/reject/e00 directions hold, 0 refutes.
Oracle half wall-blocked. NEED: prime shape definitions (bytes) or
claim-set pointer.

## 6. Residual gaps (lane-owned)

Enc: R12CD lane-exact inputs (GAPLOG-u27 out of wall); wide-gap-live
+ trailing combos (beyond TC1 short-live); R>=10/HUF trailing; k>10/
lit-HUF + e00-E1; seq/text general COMP; U23-TOKREPEAT + u21/u23 rem<9
analogs; U18-PMAX p33+; G8 split-schedule; p31e01 oracle-side delta
(port frozen 60B); R-002 F5. Dec: none (M33 u6w state, untouched).
Tests: short-live+trail unit pins (test lane; unit blind same class
as M28/M32). Battery: E1 re-baseline (132 new TC1 idents pending
oracle-confirm at rerun) + R6 rerun still owed post-M32.

## R17 -> R18 delta

| metric | R17 (M32) | R18 (M34) |
| TC1 (u30 short-live+trail) | OPEN (lane-final) | PROVEN-live port-side: 18/18 pins + 132 flips, 0 refutes |
| TRAIL R1/R2 | PROVEN 96 flips | HOLDS: T 7/7 x3 + grid fire-matrix, 0-flip |
| R12CD | HOLDS (0 flips, bytes frozen) | HOLDS-family (lane-exact blocked on inputs; 75 legs clean) |
| L1-row ticket | n/a (audit-R16 new) | DENIED for M34 (e01 frozen everywhere) |
| unit gate | 933/0 green | 933/0 green, per-binary identical |
| corpus POST-COMP legs | 514/514 dual-decode | 336/336 SELF-exact (oracle legs wall-blocked) |
| refutes | 0 | 0 |

VERDICT: M34 TC1-CONFIRMED + TRAIL/R12CD-REPROVEN (port-side) — u30
emits valid COMP on 18/18 goldens at exact pinned sizes/modes/counts
with SELF-exact + PINSEL-uniform legs and zero refutes across 216
sweep cells with exact HUF/TIER veto boundaries; TRAIL T-goldens
reproduce M32 sizes 21/21 with the R1-9 fire ladder intact and R10+/
e00/TIER vetoes holding; the rep-chain wide-gap family fires 75
SELF-exact COMP legs with veto directions holding while R12CD
lane-exact inputs stay out-of-wall; the L1-row ticket is denied for
M34 (e01 frozen on every sensitive shape incl p31-60B); unit gate
green 933/0 per-binary identical; primes still blocked on
definitions. Open: oracle cross-legs (wall-blocked this round),
R12CD lane inputs, battery re-baseline. DUT=M34 frozen.
