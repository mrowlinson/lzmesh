# COMP-VERIFY-R13.md — COMP-byte verification round13 (2026-09-17, M29 / DUT=M29)

DUT: M29 tree (u28-rework merged, E2b-TERM fix).
Harness: R12's 12 scripts with 1-line PORT/POST pin each
(diff-verified logic-verbatim, 12/12, PRE pins untouched) →
`results.jsonl`, `SUMMARY.txt`, `exp.jsonl`, `m12proof.json`,
`shaper.jsonl`, `SHAPER.txt`, `shapesuf.jsonl`, `SHAPESUF.txt`,
`e2a.jsonl`, `E2A.txt`, `sliver8.jsonl`, `SLIVER8.txt`,
`e00za.jsonl`, `E00ZA.txt`, `shaper12.jsonl`, `SHAPER12.txt`,
`shaper12b.jsonl`, `SHAPER12B.txt`, `tokrepeat.jsonl`,
`TOKREPEAT.txt`, `e2c.jsonl`, `E2C.txt`, `e2c-bandext.jsonl`,
`E2C-BANDEXT.txt`; new `e2b_r13.py` → `e2b_r13.jsonl`, `E2B-R13.txt`;
new `rsw2.py` → `rsw2.jsonl`, `RSW2.txt`; new `keptlegs.py` →
`KEPTLEGS.txt`. Flushes FLUSH1-3. Binaries: port_cli 36ab84f4…
(92456 B, built 10:20, M29) DIFFERS from R12 frozen binary (75768 B)
— merge landed; oracle_probe 5bd4fef5… (R3–R12-identical black-box
stdio). Frozen copies in `bin-freeze/` (sha256 re-verified,
cmp-identical to live). ALL probes run vs frozen binary. E2b probes
use R12 frozen binary as PRE for direct pre/post merge proof. No
source read (build+run only). No commits. No `make clean`.

Corpus: R12's full set byte-verbatim (delta-exact): 179 cells + EXP
sweep + M12 proof + SHAPE-R 124 + SHAPE-P-SUF 175 + E2a 36 + sliver-8
+ e00/ZA 283 + SHAPE-R12 40 + SHAPE-R12B 45 + TOKREPEAT 40 + E2c 21
witnesses + 2132 sweep + 116 bandext + NEW E2b-R13 36 cells (21 merge
+ 3 pin + 5 sweep spots + 7 rsweep) + R2 7 cells + kept-legs 64.

## 1. Merge confirm (M29 = u28 ACCEPTED, E2b behavior flipped)

`make all` = nothing to do (M29 binaries current); freeze OK with
POST differing from R12 frozen binary (expected — u28 merged).
`make unit`: 807 PASS / 3 FAIL over 27 binaries (XFAIL 14, XPASS 6,
gate-neutral, unchanged) — full per-binary run with set -e bypassed
(make-run log stops at first fail; all post-fail binaries run clean).
Per-binary delta vs R12: 26/27 binaries IDENTICAL counts; only
m27-e2c-veto 21/0 → 18/3. All 3 FAILs = F5-E2bE1 n39 (e01/e05/e09):
outlen=32 tag=01, test wants M27-true 45/RAW or drift 35/COMP.
32/COMP is the u28 oracle-32B target — stale test pin, not breakage.
Log `unit.log`. Test-lane ask: repin F5 to 32/COMP (+ the M28-T4
n39-shape pins, now answerable by behavior).

## 2. E2b verdict: CLOSED (independent 3-leg confirmation)

New `e2b_r13.py` (PRE=R12-frozen M27 vs POST=R13-frozen M29 vs live
oracle) + `rsw2.py` follow-up.

MERGE 21 cells (7 witnesses × e01/e05/e09): flips EXACTLY 3 = F5-n39
×3 RAW45→COMP32 (the fix), flipmatch 21/21. Non-F5 prebytes 18/18
(F1 RAW35, F2 RAW38, F3 RAW30, F4 RAW39, F6 COMP27 kept, W-6x6
RAW42). Pins 21/21 (F5 pin now 32/COMP), self/o_dec_p/p_dec_o 21/21,
ident 21/21 (F5 ×3 now oracle-identical), nondet 0.

PIN P32-n39 ×3 (e01/e05/e09): e05 oracle 11/11 M28-T5b checks
(re-corroborated on live oracle) AND port 11/11 same checks AND
port==oracle full-hex identical
(`01270000…0700c01604…ff`). e01/e09 also byte-identical 32B (same hex
all 3 selectors — terminator layout is selector-independent here).
Legs 3/3 each selector.

SWEEP (r0,3,4) e05 n=19/27/39/107/307: post RAW25/RAW33/COMP32/
COMP32/COMP36 = oracle sizes EXACT, ident 5/5 (n≥39 byte-identical,
stronger than size match), all four legs 5/5.

RSWEEP (32,3,R) R=3..9 e05 (trailing sums 6..12): COMP + byte-ident
6/7, legs3 7/7. R9 (trailing 12) post RAW50 vs oracle COMP36 —
fail-safe at the documented U25-HUF boundary (litc=13>10 veto), legs
exact, not a regression (unchanged fail-safe direction, R12 was RAW
there too via veto).

R2 (32,R) R=3..9 e05 (u28 Task-3 shape, trailing 3..9): COMP 7/7,
ident 7/7, legs3 7/7 — u28's "all 7" claim independently confirmed
with byte-identity against the live oracle (stronger than u28's
self-decode-only probe). Term extra R-3 generalizes across R=3..9.

E2b-TERM status: CLOSED on M29. n39-class emits oracle-byte-identical
COMP through both real decoders (self + oracle-dec-port +
port-dec-oracle + o_self). E2b-459 ENC_DIFF → resolved (was fail-safe
RAW vs tighter COMP; now identical).

## 3. Full corpus: 20/24 row-identical, 4 improved, ZERO regressions

179 cells: `results.jsonl` ROW-IDENTICAL (COMP=130 RAW=45 END=4 fail=0;
self 130/130; o_dec_p=175 p_dec_o=175; ident=166; nondet=0 crash=0).
`SUMMARY.txt` identical, `exp.jsonl` row-identical (34 rows, incl
giant-ds), `m12proof.json` identical. No E2b-shape overlap in the 179
corpus — M29 changes nothing there.

E2c witnesses + sweep: `e2c.jsonl` diffrows EXACTLY 3 = F5-e2bmove ×3
(post RAW45 → COMP32 oracle-ident, legs PASS; stale R12 pins expect
RAW45 so WIT pinok reads 18/21, ident 21, flip 15 — all three deltas
are the fix). Sweep 2132 rows UNTOUCHED: FLIPBAND 173/173 inband +
rlast<10, KEPT min-rlast 10 badkept 0 keptident 143/143, VETOEXACT
173/173. E2c veto fully live.

Bandext 116: diffrows EXACTLY 40, all flip→kept-COMP oracle-identical
(2-run (24..28,3..9) + 5 3-run E2b-term shapes). flips 82→42 (ident
39/42, legs 42/42), kept ident 64/64. `keptlegs.py` closure (bandext
runs legs on flips only): 64/64 kept-COMP ident + self + o_dec_p +
p_dec_o + o_self. 3 remaining ODDFLIP (specs (18,10,9),(20,6,9),
(20,10,9), trailing sums 15/19/19) = HUF-veto boundary, fail-safe
RAW, legs PASS — documented U25-HUF gap, rows UNCHANGED from R12.
"badkept=40" is a stale E2c-model label (rlast<10 must-flip rule
predates E2b-term COMP; oracle agrees byte-exact on all 40).

## 4. Cross-checks (all other files row-identical to R12)

- TOKREPEAT 40 rerun: ROW-IDENTICAL (merge-7 21/21 ident + pins +
  modes, e00 7/7, vetoes 6/6, extras 6/6 with E-long ident).
- SHAPE-R 124, SHAPE-R12 40, SHAPE-R12B 45 (incl carried g2b ×3
  TAGDELTA), SHAPE-P-SUF 175 (incl carried p31/e01 delta), E2a 36
  (34 ceiling + 2 U10-CNT), sliver-8 (8/8 ident, TAIL12 pin), e00/ZA
  283 (37/37 valid, 246/246 mutant): ALL ROW-IDENTICAL files.
- SPECFINAL-v2 triage reference unused (no spec triage needed — every
  delta is port==oracle byte-exact or a documented fail-safe with
  exact legs; F5/bandext moves are no longer moves but identities).

## 5. Residual gaps (lane-owned)

- Enc: E2b-TERM CLOSED (this round). U25-HUF OPEN (litc>10 term
  shapes fail-safe RAW: RSWEEP-R9 trailing-12 + 3 bandext ODDFLIP;
  oracle emits tighter COMP, legs exact both directions); j==0
  blocked-first (TIER/exact-end fallback); g2b reverse style delta
  (carried); U23-TOKREPEAT (unobserved); u21/u23 rem<9 analogs;
  U23-R12C (interior G≥3); U23-R12D (lead L≥3); trailing shorts;
  n>65535 U10-CNT RAW (2 E2a cells, frozen); k>10 + e00 Huffman +
  e00-E1 (Huffman lane); seq/text general COMP; U15-G4LONG 1B delta;
  p31/e01 L1 take-point; U18-PMAX p33+; G8 split-schedule identity;
  R-002 F5. R5/R7/R8 battery-rerun closure (E2c-120 ident count + E1
  growth decided there — note E2b/bandext ident counts moved this
  round, battery baseline must re-freeze).
- Dec: none — no dec merge this round; e00/ZA + wrap splits re-frozen.
- Tests: m27-e2c-veto F5 pins STALE (want 45/RAW or 35/COMP, behavior
  is 32/COMP) — test-lane repin needed to restore green gate; M28-T4
  n39-shape pins (unit + battery corpus) now pin-able against 32B
  behavior.

## Round12 -> Round13 delta

| metric | R12 (M27 DUT, M28-refused) | R13 (M29 DUT, u28 merged) |
| E2b-TERM | OPEN-PENDING-U28 (NO FLIP, revert proof) | CLOSED — n39-class oracle-byte-identical, 3 legs pass |
| E2b merge proof (21 cells) | 0 flips, prebytes 21/21, ident 18/21 | EXACTLY 3 flips (F5 ×3 RAW45→COMP32), prebytes 18/18 non-F5, ident 21/21 |
| 32B pin | oracle 11/11, port RAW45 | oracle 11/11 AND port 11/11 AND full-hex ident, ×3 selectors |
| Sweep (r0,3,4) e05 | post RAW ×5, oracle 25/33/32/32/36 | post = oracle sizes exact, ident 5/5 |
| R-sweep (new) | n/a | (32,3,R): 6/7 ident + R9 fail-safe (U25-HUF); (32,R): 7/7 ident, legs 7/7 |
| port COMP emitted (179) | 130 | 130 (row-identical file) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| enc byte-ident (179) | 166 | 166 (zero drift) |
| oracle dec(port) / port dec(oracle) | 175 / 175 | 175 / 175 |
| E2c witnesses | pins 21/21, ident 18/21 | 3 rows → COMP32 oracle-ident (stale pins read 18/21) |
| E2c sweep 2132 | VETOEXACT 173/173 | row-identical (veto live) |
| Bandext 116 | 82 flips (39 ident + 43 mapped) | 42 flips (39 ident + 3 HUF-boundary fail-safe), kept ident 64/64 + legs 64/64 |
| SHAPE-R/R12/R12B/SUF/E2a/sliver/e00-ZA/TOKREPEAT | frozen per R11 §5 | row-identical files (20/24 total; 4 diffs = E2c+bands only) |
| EXP / M12 / pins | hold | identical files |
| unit gate | 810 PASS / 0 FAIL (27 bin) | 807 PASS / 3 stale-FAIL (m27-e2c-veto F5 pins; other 26 bin identical) |
| crashes/nondet | 0 | 0 |

Row-level drift on 179+40+45+124+175+36+8+283+40+21+2132+116+EXP+M12:
43 rows, ALL improvements toward oracle-identity (3 E2c witnesses +
40 bandext), each with exact legs; zero regressions. New this round:
36-cell E2b-R13 proof + 7-cell R2 sweep + 64-cell kept-legs closure
+ this report. POST binary differs from R11/R12 (merge landed);
oracle unchanged.

VERDICT: M29 E2b-CLOSURE CONFIRMED — the u28 terminator rework emits
oracle-byte-identical COMP on the full n39-class probe (21-cell merge
proof with exactly the 3 expected flips, 32B pin 11/11 on port and
oracle with full-hex match across e01/e05/e09, sweep ident 5/5,
R-sweeps 13/14 ident with the 1 miss a documented HUF-veto fail-safe
with exact legs), the E2c veto is fully live (sweep untouched,
VETOEXACT 173/173), bandext flips collapse 82→42 with all 64 kept
COMPs oracle-identical and leg-closed, the 179-cell corpus and all
other cross-checks reproduce R12 with zero drift (20/24 files
row-identical), and the unit gate shows only 3 stale F5 pins (behavior
is the 32B target the test predates). E2b-459 is resolved; remaining
work is follow-ups (U25-HUF litc>10 terms, test-lane F5 repin +
n39-shape pins, U23-TOKREPEAT, rem<9 analogs, U23-R12C/D, trailing
shorts, U10-CNT, Huffman shapes, battery-rerun re-baseline), not
blockers. DUT=M29 frozen for the next round.
