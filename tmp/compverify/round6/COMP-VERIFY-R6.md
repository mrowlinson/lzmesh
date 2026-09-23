# COMP-VERIFY-R6.md — COMP-byte verification round6 (2026-09-17, M21)

Harness: `harness.py` + `m12proof.py` R5-verbatim (cmp-clean) ->
`results.jsonl`, `exp.jsonl`, `SUMMARY.txt`, `m12proof.json`; new
`shapesuf.py` -> `shapesuf.jsonl` (175 cells), `SHAPESUF.txt`; new
`e00za.py` -> `E00ZA.txt` (+ boundary rows). Flushes FLUSH1-4.
Binaries: port_cli sha256 27f9ed01… (75256 B, built 07:46:21, M21) +
oracle_probe 5bd4fef5… (R3/R4/R5-identical black-box stdio). Frozen
copies in `bin-freeze/` (sha256 re-verified).
No source read (DECISIONS.md tail + stat metadata only). No commits.
No `make clean` (preserves results/r9shape/ merge evidence).

Corpus: R5's 179 cells byte-verbatim (delta-exact) + same EXP sweep +
M12/u16 legs + NEW 175-cell SHAPE-P-SUF corpus (2 families x 72 sweep
+ 31 aux) + 13 wrap-mutant spot cells.

## 1. Merge confirm (M21 closed, built immediately)

DECISIONS MERGE-M21 T1–T6 flushed: enc-u18 SHAPE-P-SUF (lanes stable
enc 07:18:32, u18 07:22:24) + dec-u6p wrap-split (dec 07:25:03, u6p
07:34:54, FINAL Flush4; u6o never landed). `make all` nothing-to-do;
`make unit` exit 0: 474 PASS / 0 FAIL
(64/84/4/18/18/3/7/47/17/16/9/55/5/127 — merge-gate totals reproduced
exactly, full log `unit.log`).

## 2. SHAPE-P-SUF proof POSITIVE (exceeds 70/72-class claim)

Two families (A = merge family tile(bytes(range(p))); B = independent
LCG-offset family), legs self-exact + oracle-accepts + p_dec_o +
byte-ident + determinism:
- FamA p9..32 x n100 x e01/e05/e09: 72/72 COMP (was 0/72 RAW), self
  72/72, ORACLE-ACCEPTS 72/72, p_dec_o 72/72, ident 71/72, nondet 0.
  Single NONIDENT = p31/e01 (port 60B bo44/fo49 vs oracle 61B
  bo45/fo50) — merge T6 take-point delta reproduced EXACTLY (both
  sides decode exact both ways; enc-lane follow-up, not blocking).
- FamB (independent): 72/72 COMP, self 72/72, oracle-accepts 72/72,
  ident 72/72. Full parity. Lane's 70/72 was its family's p27
  slots-dirty pair; both families here slots-clean at n100.
- Boundaries: p9n35 RAW / p9n36 COMP both fams x e01/e05/e09; p9n36
  layout EXACTLY lane-predicted (ds36 bo21 fo26, 37B = fo+11) and
  oracle-byte-identical. p32n58 RAW both; p32n59 input-dependent
  (famA port-RAW fail-closed vs oracle-COMP; famB COMP ident) =
  G4 rep2-live, matches merge note.
- Len-esc p12n200 41B (lc2) + p9n400 42B (lc6): COMP, byte-ident,
  both fams. L0 p9/p32 n100 e00: port-RAW by design (oracle COMP for
  p9 = open Huffman gap, legal RAW); all legs PASS. G4-short
  (AABCDEFGA n40): port-RAW by design vs oracle-COMP, PASS.
- Harmonic guard: p2/p4/p6 fo==bo (u12 shape frozen, byte-ident),
  p12 fo==bo+5 (u18 shape, byte-ident). p<=8 never reaches u18_emit.
- Zero crashes, zero nondet, zero misses in 175 cells.

## 3. e00-REV8 / ZA-417 spot-checks: SPLIT (lit leg PASS, match leg DIVERGES)

Wrap-mutant forges from real frames (offsets asserted): M-site p9n400
match-len extra, L-site L0-62881 blk1 lit extra, R-site run5000
rep-esc7 extra (lane's exact P2 form), N-site aaba1000 new-len extra.
- e00 REV-8 (L1/L2 lit-wrap FF/FE, e00 L0): port exit-10 + oracle
  exit-10, both-refuse, agree. u6p lit-FAIL CONFIRMED live and
  oracle-aligned (pre-fix port-accepted plen==raw is gone).
- ZA-417 (M1/M2/M3 e05, M4 e01, R1 rep-esc7, N1 G4LONG — all escape
  kinds, both overflow points incl mc+2-only M2): port ACCEPTS
  byte-exact on all six, oracle REFUSES exit-10 on all six.
  DIVERGENCE in the REV direction. Pre-fix port refused these
  (wrapped-small -> C21) and AGREED with oracle. Lane P2/P4
  "flip to both-ok-equal" rerun prediction FALSIFIED for this class.
- Clamp controls: M5 overhang-1 + M6 2G no-wrap giant both-accept
  exact (S4.4 term-clamp live BOTH sides — "any amount" holds absent
  overflow); M7 short-total both-refuse (C21). So Apple = u32-wrap
  (w-register natural) then C21 refuse = pre-fix port behavior. S6.3
  blesses wrap only for distance, but lengths wrap in u32 just the
  same; absence of a clause is not wide arithmetic.
- Spec note: S4.4 "MUST truncate" evidence covers overhang 1..3+
  only; wrap-derived lengths refuse on Apple. Rule over-generalizes,
  needs a wrap carve-out (spec-side owned).
- Recommendation (dec-lane owned): match path should FAIL on
  (wrapped || mc+2-overflow) like the lit path, not saturate. As
  landed, u6p-match converts agree-refuse cells into REV divergences
  (and risks DEC_DIFF in multi-token frames where a wrap-short match
  continues into later tokens). Fuzzdec rerun should expect 0
  wrap-class ZA flips; match-FAIL should land before it. Real R4R6
  rows stay fuzzdec-rerun owned (mechanism there was never wrap
  confirmed — lane never saw the rows).

## 4. Full corpus: byte-identical to R5 (zero drift)

179 cells: SUMMARY.txt + results.jsonl + exp.jsonl + m12proof.json ALL
diff-clean vs R5. COMP=130 RAW=45 END=4 fail=0; COMP self 130/130;
o_dec_p=175, p_dec_o=175, ident=162, nondet=0, crashes=0. M12 legs +
L0 sizes + U15 pins + N35 pins (7f00, 25B ident) + EXP capped all
hold verbatim. The 179-corpus holds no p9..32 cells, so u18's lift
(+144/144 COMP) lives in the additive shapesuf record, not here —
by design, corpus kept verbatim for delta-exact comparison.

## 5. Residual gaps (lane-owned)

- Enc E-B2 remainder: seq/text + L0-periodic still port-RAW vs
  oracle-COMP (Huffman lane/bit packer + scheduler; unchanged).
- Enc: U18-PMAX p33+, U18-PADHI, p31/e01 L1 take-point note, U15-G4LONG
  1B style delta, G8 split-schedule identity (2-blk 53B vs 3-blk 79B,
  roundtrip-closed).
- Dec: u6p match-saturate MUST become match-FAIL (this round's
  finding — reverses a fresh REV divergence); then giant-ds ds-only
  cap512 strictness (S5) + u6j T/R proof + ZA fuzz-rerun closure
  count + REV-16 count (carried).
- Spec: S4.4 wrap carve-out (term-clamp MUST NOT cover 32-bit
  overflow lengths — Apple refuses them).

## Round5 -> Round6 delta

| metric | R5 (179) | R6 (179 + 175 + 13) |
| port COMP emitted (179) | 130 | 130 (zero drift) |
| COMP self-roundtrip (179) | 130/130 | 130/130 |
| SHAPE-P-SUF (new, 144 sweep) | n/a (RAW 0/72-class) | 144/144 COMP, self 144/144, oracle-accepts 144/144, ident 143/144 |
| oracle dec(port) (179) | 175 | 175 |
| port dec(oracle) (179) | 175 | 175 |
| enc byte-ident (179) | 162 | 162 |
| EXP capped | 32/32 legit ident; 1 mutant edge | byte-identical file |
| M12 / pins | CLOSED / hold | byte-identical proof |
| wrap mutants (new, 13) | n/a | lit 2/2 agree-refuse; match 0/7 agree (port-accept/oracle-refuse); clamp 3/3 agree |
| crashes/nondet | 0 | 0 |

Row-level diff on 179: ZERO (four files byte-identical). All R6
movement is in the two new additive corpora.

VERDICT: M21 encode half CONFIRMED — SHAPE-P-SUF 144/144 COMP across
two families with oracle accepting every byte (only the known p31/e01
take-point style delta). M21 decode half SPLIT — lit-FAIL leg verified
oracle-aligned (REV-8 direction correct), but match-SATURATE leg
DIVERGES from Apple on all 7 wrap probes (pre-fix agreed; needs a
match-FAIL correction before the fuzzdec rerun). Valid-shape corpus is
frozen solid: four files byte-identical to R5, M12 closed, all pins
hold, expansion capped.
