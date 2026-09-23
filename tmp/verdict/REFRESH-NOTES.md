# REFRESH-NOTES.md — verdict refresh checkpoint log

Task: refresh VERDICT-DRAFT.md with 6/21 gates + refreshed triage + round4
M1-revert + R2/COMP/PERF + percent-complete + done-definition status.
Wall: read_file ONLY on allowed lanes. No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.

## Flush 1 (gate table + header)
Reads complete:
- tmp/verdict/VERDICT-DRAFT.md (base: NO-GO general, 3/21 green, ~45%)
- tmp/derivation/DERIVATION.md + PROMOTE-CHECKLIST.md + REFRESH-NOTES.md
  (6/21 GREEN: G1-G4, G7, G10; DERIVATION §A 7 MISSING→0, §B runs CLOSED)
- tmp/triage/OPEN-FIXES.md + REFRESH-NOTES.md (13 closed + 3 ruled, 16 open;
  sources M1-M13, predates M14 — lists M1-REVERT OPEN)
- tmp/portrepo/DECISIONS.md (M1-M14; M14 round-4 M1-revert closes triage-open
  M1-REVERT: lane-identical both trees, header+CLI+unit re-pinned, unit
  127/0/4, smoke PASS 1232/0)
- tmp/compverify/round2/COMP-VERIFY-R2.md (64 COMP, 64/64 self, 97/101 ident,
  95/101 port-dec-oracle, residual 4 enc + 2 Huffman dec pre-M13)
- tmp/perfmust/PERFMUST.md (a 90/288 FAIL, b 105/288 FAIL STALE pre-M13,
  c 288/288 PASS both, xAP 288/288, A1 PASS, A2 PASS*, A5 WARN, PM STATIC,
  §3 perf gaps)
- tmp/specfinal/APPENDIX-F-ADJUD.md (R-E-B1 SPEC-WINS PROVEN, R-E-B8 DEDUP
  PROBABLE-strong, R-D-B7 T-PIN, C-ADJ1 resolved, C-ADJ2 guidance, C-ADJ4
  non-conflict)
Rewrote header (refresh sources + M14 note) + OVERALL (run+L0+Huffman parity)
+ §1 gate table to 6/21 GREEN (G1, G2 127/0/4, G3, G4 newly GREEN, G7 newly
GREEN, G10 newly GREEN; G6 partial, G8 partial, G9 nearly, G13 escalated live
bug, G15 spec-closed; G5/G11/G12/G14/G16/G17/G18/G19/G20/G21 RED; wall + iOS GO).

## Flush 2 (blockers)
Replaced §2 12-blocker list with 10-blocker list + CLOSED preamble:
- CLOSED: D-B1/B2/B3/B4/B5, U7-LIT0, self-roundtrip 64/64, U9-R1-run,
  Huffman-reverify, E-B3, E-B7, e00-L0, DEC_ZERO_ASYM-effectively, M1-REVERT.
- OPEN ranked: 1 DEC-MTF live bug, 2 E-B2-general, 3 L0-62881, 4 R3/FUZZDEC
  reruns, 5 D-B7-IMPL, 6 models (R-002/R-100/Q26/E-B4/U9-beyond), 7 G5+R-130,
  8 perf G17/G18+§3+D-B10, 9 G19+minors, 10 G20/G21+DOCS batch.
Sequencing note recorded: triage 16-open predates M14; M14 closes M1-REVERT
→ 15 effective open post-M14 (triage file itself unedited, outside allow).

## Flush 3 (percent-complete)
Replaced §3: ~45% → ~60% (decoder ~60%→~85%, encoder ~35%→~40%,
verification ~25%→~35%, publish ~20%→~25%). Basis rebuilt from R2
(64/64, 97/101, 95/101), M10/M11 sweeps (8/8 + 9/9), M13 Huffman (25/25 +
8/8), M14 API closure, PERFMUST (a/b/c, xAP, A1/A2*/A5, §3 gaps),
DERIVATION coverage deltas (§A 0 MISSING, §B 1 MISSING limb). Gate-count
sanity: 8/23 ≈ 35% lower bound → ~60% capability-weighted. NOT-80% guard kept.

## Flush 4 (done-definition)
Replaced §4 checklist: kept all boxes unchecked (re-verify on final tree),
added per-item (Now: GREEN/RED…) state + M14/R2/PERFMUST/F-ADJUD specifics
(127/0/4 baseline, corpus-identical smoke, R3 proof, L0 cap, E-B4 gate, dedup
confirmatory vector, T/R pairs, R3+A2 reruns, PM dispositions, LSan, DOCS
batch + E-B11, waiver log empty).

## Flush 5 (this file — DONE)
Refresh COMPLETE. No new gates added. No commits. Wall kept (read_file on
allowed lanes only; writes to the 2 allowed files only).
Effective open count post-M14: 15 (triage 16 minus M1-REVERT closed by M14).
Top risks unchanged in kind, narrowed in scope: DEC-MTF live bug (new #1),
E-B2-general, L0-62881, R3 proof, D-B7-IMPL, R-002/R-100 models, G5 two-build,
fuzz-rerun, perf numbers, re-audit, license/docs.
