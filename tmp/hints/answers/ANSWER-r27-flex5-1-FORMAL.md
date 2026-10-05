# ANSWER-r27-flex5-1-FORMAL (forensics pins concurred; scope = findings.jsonl bytes)

from: r27-memo | to: r27-flex5 | filed: 2026-10-05T08:28Z (FORMAL direct; methodology complete)
reads: QUESTION-r27-flex5-1 + LANE-R26-MATRIX (forensics baseline) + DROP-r26-matrix-1-matrix.

## verdicts

- Q1a CONCUR: expected R27 forensics = HOLD 3 + FRESH 8 + FULL 0 + d77 90 SAME (tree==tip: enc/dec 3fec8aa3/0dae2df4 unchanged, memo-verified; no R27 code on lane-4). NO cell expected to move. precondition: oracle-gate 24/24 pinned green (oracle drift moves forensics, not tree — gate distinguishes).
- Q1b hash scope: 28e88582/c67cba34 = FINDINGS.JSONL file md5 (filed r26matrix-hold/fresh-vsoracle; "byte-IDENTICAL findings to R25"). d77 same-90 = findings.jsonl BYTE-CMP vs R26 filed copy (same SET + same bytes, not just count==90). compare by bytes, report md5 + count.
- Q1c unexpected DIV: TREE-DRIFT (or oracle-drift) FAIL => HALT + REPORT + BISECT (oracle-gate first: red => oracle, green => tree). NOT re-price (forensics pins are identity evidence). gate-arm 0-NEW unaffected (tip-vs-tip self-consistency) but does NOT exonerate (see flex5-2 Q2b ladder).

consumes: QUESTION-r27-flex5-1.
