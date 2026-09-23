# COMPVERIFY-R17 — COMP rule-batch verification round17 (2026-09-17, M32 / DUT=M32)

DUT: M32 tree (u29 SHAPE-R-TRAIL merged; M32 T3-T6 never ran — this
round runs the gates). Method: R14 scripts logic-verbatim where
reused (r12cd 1-pin adaptation, diff-verified 5-line pin-only delta;
1 sed mis-pin caught pre-verdict, killed, fixed, rerun). Binaries:
port_cli 4724fc9c (92776 B, built 11:06) DIFFERS from R14 frozen
(92616 B) — u29 landed; oracle_probe 5bd4fef5 R3–R14-identical.
Frozen in bin-freeze/ (sha re-verified, cmp-identical to live). ALL
probes vs frozen binary. No source read (build+run only: one early
grep-count + one unit-test read, then clean). No commits.

Corpus: 1574 cells — R12CD-R17 1210 (R14 method: 15 pins + 18
vetoes + 5 e00 + 1172 sweep) + TRAIL grid 192 (4 prefixes x R1..12
x 3 sels + e00 + freeze) + TRAILPROOF 172 (126 live + 6 freeze + 6
bound + 18 veto + 12 spot + 4 e00) + 288-cell enc-only discovery.

SCOPE NOTE: "R12EF + R13 legs per c19" and primes r0l/r3c/x8vo have
ZERO hits in all READ-ALLOW (specfinal, round14/13/12, portrepo,
P1-ANSWERS, triage/). Next-batch = R14-handoff named item now
merged: u29 trailing-short terminator. Primes re-check BLOCKED
(see §4); coordinator must supply definitions/claim-sets.

## 1. Build + unit gate (M32 T3/T4, first run)

`make all`: nothing to do (binaries current). `make unit` exit 0:
933 PASS / 0 FAIL over 34 binaries (M31: 869/0 over 30). New green:
m30-shaper12cd 21/0 + veto 18/0, m31-b1/b3/q1 suites, m26-shaper12b-
veto 24/0 (G3 repin landed per R14 ask). XFAIL 25, XPASS 6 —
gate-neutral. First fully-green gate this lane. Log: unit-make.log.

## 2. ANTI-REFUTATION: R12CD HOLDS on M32 (re-proof)

PRE=R14-frozen M30 vs POST=R17-frozen M32 vs live oracle, 1210 rows:
PINS 15: flips 0, pinok 15/15 (27/30/31/30/34), frameok 15/15, 4
legs 15/15, ident 15/15, PINSEL 5/5, pin BYTES 15/15 equal to
R14-post full-hex. VETOES 18: flips 0, rawok 18/18 (incl TRAIL1/
TRAIL2 still port-RAW), legs 18/18. E00 5: RAW n+6 5/5. SWEEP
1172: flips 0, taglen frozen 1172/1172, legs 1172/1172 x4, ident
995/1172 (=R14 count), nondet 0. R12CD: NOT REFUTED, byte-frozen.

## 3. TRAIL batch: PROVEN (96 flips, 96/96 oracle-identical)

Discovery (288 cells): u29 fires ONLY trailing R∈{1,2} on gapless
all-long prefixes (24/24 R1/R2; gap/lead/xyz families silent).
Proof (172 rows): LIVE 126 → flips 96 RAW→COMP, ident 96/96,
fliplegs 96/96 (self+o_dec_p+p_dec_o), alllegs 126/126, nondet 0,
REFUTES 0. NONFLIP 30: oracle agrees RAW 30/30 (size gate). FREEZE
6: flips 0, ident 6/6. BOUND R3 6: pre-COMP (u28 land), ident 6/6.
VETO short-prefix 18: flips 0, oracle agrees RAW 18/18. SPOT
gap/lead+R1/R2 12: port RAW vs oracle COMP — fail-safe gap, legs
exact, lane follow-up. E00 4: RAW n+6 ident (L0 out holds).
First grid (192 rows, prefixes missed lane): flips 0, 42 FAILSAFE
(B35+R1..9 oracle-COMP/port-RAW = wider R3–R9 trail gap on wide
prefixes; n24/run22+R both-RAW). Kept as gap record, not proof.

Acceptance-proof ledger (all 1574 cells): 514 POST-COMP cells, ALL
514 dual-decode byte-exact (port-dec + oracle-dec); every
oracle-COMP cell port-decodes exact. Ledger failures: 0. No leg
failing → no REFUTE; nothing to name.

## 4. Primes re-check: BLOCKED (no definitions in wall)

r0l/r3c/x8vo appear nowhere in READ-ALLOW; "NOT in oracle-accept
paths" cannot be confirmed or denied for unidentified shapes.
Observable proxy (reported, NOT a substitute): across 1574 cells,
zero POST-COMP emissions are oracle-refused, zero oracle-COMP cells
are port-undecodable, zero crashes/nondet, and all R14 veto shapes
hold port-RAW — no new accept-path anomalies in view. NEED from
coordinator: prime shape definitions (bytes) or claim-set pointer.

## 5. Residual gaps (lane-owned)

Enc: trail R3–R9 on wide/gap/lead prefixes (oracle COMP, port RAW,
legs exact); U25-HUF litc>10; U23-TOKREPEAT; rem<9 analogs; U10-CNT;
Huffman shapes; seq/text general COMP; U18-PMAX p33+; G8 identity.
Dec: none (M30 state, untouched). Tests: none (gate fully green).
Battery: E1 growth re-baseline (96 new trail idents).

## R14 → R17 delta

| metric | R14 (M30) | R17 (M32) |
| R12CD | PROVEN (185 flips) | HOLDS (0 flips M30→M32, bytes frozen) |
| trail R1/R2 | OPEN (RAW) | PROVEN — 96 flips, 96/96 oracle-ident |
| unit gate | 827/3 stale | 933/0 green |
| corpus POST-COMP legs | 185/185 | 514/514 (cumulative) |
| refutes | 0 | 0 |

VERDICT: M32 TRAIL-R1R2-CONFIRMED + R12CD-REPROVEN — u29 emits
oracle-byte-identical COMP on 96/96 R1/R2 trailing-short flips with
exact legs and zero refutes, short-prefix vetoes and e00/L0 hold
with oracle agreement, R12CD is byte-frozen with full legs, and the
unit gate is green 933/0. Open: wider trail (R3–R9/gap/lead),
primes (needs definitions), battery re-baseline. DUT=M32 frozen.
