# REFRESH-NOTES.md — OPEN-FIXES refresh (stale -> M9-M13+)

Date: 2026-09-17. Prior OPEN-FIXES predates M9-M11 (froze at u6b PLAN-only,
M1-M8, R1 COMP-VERIFY). This refresh folds: DECISIONS M9-M13, gaplog
headers+fix-claims u6b/u6h/u10/u11 (u12 absent), APPENDIX-F-ADJUD rulings,
COMP-VERIFY-R2, PERFMUST, VERDICT-DRAFT. No .c read. No commits.

## Source-by-source delta

- M9 (dec u6b + enc u11): D-B4/D-B5/D-B2 + D-B1 RAW/REPEAT fetch landed;
  U7-LIT0 0x47->0x07. M10 gates: unit 115/0/5 (12 M6 FAILs resolved),
  smoke PASS 1232/0, run probes byte-ident 8/8 both legs.
- M11 (dec D-B3 + enc u10): suffix bitpos0 + L0 run COMP (tok 0xC0,
  extra=n-4, U10-CNT 65535). Unit 116/0/4, smoke PASS, L0 sweep 9/9 ident.
- M12 (finding, no fix): L0-62881 boundary — port COMP >=62881 rejected by
  oracle AND self; root S4.2 62880 ceiling vs U10-CNT 65535; oracle splits
  at 32768/ds-16384. New enc-lane item.
- M13 (dec u6h Huffman): ~290-line Huffman section + fetch wiring +
  suffix-continued; 8/8 oracle probes byte-exact; ASan (macOS, no LSan)
  clean. u6h Flush-4 (25/25 probe) landed post-merge; Linux LSan re-check
  still owed. Enc untouched (M1-only 6 hunks).
- F-ADJUD (docket CLOSED): R-E-B1 SPEC-WINS (revert M1, re-pin port to
  full-only; coordinator work); R-E-B8 DEDUP (dec plain-shift now a LIVE
  bug — fetch landed without the ordered fix); R-D-B7 T-PIN (implementable
  general rule + gate pairs). C-ADJ1 resolved, C-ADJ2 guidance, C-ADJ4
  non-conflict. v2.md unedited (coordinator applies D1/D2 drafts).
- R2 (binary 05:22, = post-M11 / pre-M13): port COMP 48->64, self 64/64,
  oracle-dec-port 97/101, port-dec-oracle 95/101, enc ident 97/101.
  Residual: 4 non-run enc + 2 Huffman-shape dec refuses. Oracle histogram
  reproduces R1 exactly (68/29/4), supporting delta. Close-pending at
  verify (DECISIONS still M10); M11/M13 landed around it.
- PERFMUST (DUT = 05:22 binary, pre-M13): (a) 90/288 enc parity, (b) 105/288
  port-dec-apple STALE, both self-roundtrips 288/288 PASS, xAP 288/288,
  A1 PASS, A2 PASS* (noise tails, quiet rerun advised), A5 WARN (zeros
  run-path), PM-D STATIC. §3 perf gaps recorded (same-work decode gap
  real; raw-enc ratios VACUOUS pre-parity). L0 64K/256K misses = U10-CNT
  raw-fallback vs Apple multi-block (consistent with M12).
- VERDICT-DRAFT: NO-GO general (~45%), run-shape parity noted; gates G7/G8
  partial, G5/G11/G12/G16-G20 NO-GO. Consistent with this refresh; G7-decoder
  partial now further closed by M13 (Huffman) except MTF + T-cap.

## Counts

- Closed fully this refresh: 13 (D-B1/B2/B3/B4/B5, U7-LIT0, self-roundtrip,
  U9-R1-run, Huffman-reverify, E-B3, E-B7, e00-L0-gap, DEC_ZERO_ASYM-effectively).
- Ruled (spec closed, action open): 3 (E-B1->M1-REVERT, E-B8->DEC-MTF,
  D-B7->D-B7-IMPL).
- Open: 16 (ranked § in OPEN-FIXES.md). Core battery-blocking: 5 (DEC-MTF,
  E-B2-general, M1-REVERT, L0-62881, PORT-DEC-R3).

## Ranking rationale (battery impact)

Correctness-on-HEAD first (DEC-MTF = live misdecode risk on landed path),
then emission coverage (E-B2-general = all non-run COMP), then conformance
violation (M1 dual-accept vs PROVEN MUST), then boundary over-emit
(L0-62881), then proof-of-landing (R3 rerun: R2 residuals + stale PERFMUST
predate M13), then newly-implementable bounds (D-B7), then models needing
general cells, then perf/docs.

## Reruns owed (verify lanes, not triage)

1. R3 COMP-verify on M13+ binary (close R2 2-cell residual claim).
2. PERFMUST (b) + A2 quiet-rig rerun post-M13 (105/288 stale).
3. FUZZDEC rerun on final build (G16; §5 corrupt vector likely closed by u11).
4. Linux LSan/ASan on u6h malloc paths (macOS lacks LSan).
5. 64K-run unit case (cover M12 boundary; current max vector 4096).
6. Q26 collision cell + F §2 MTF confirmatory vector vs Apple.

## Staleness traps avoided

- PERFMUST (b) 105/288 cited as OPEN but flagged STALE pre-M13 (not regress).
- R2 95/101 + 2 Huffman refuses predate M13 (not open fetch gaps).
- u6h Flush-4 probe note postdates M13 merge text ("Remaining: Flush-4").
- "L0 ~16K cutoff" (PERFMUST) = U10-CNT 65535 vs test sizes (16K ok / 64K+ raw),
  consistent with M12 bisect (62880 ok / 62881 reject).
- u6b F4 "1063 lines" vs merged "1003 pre-Huffman": count-only, bytes verified.
