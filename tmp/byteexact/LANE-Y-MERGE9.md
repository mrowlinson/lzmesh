# LANE-Y-MERGE9 (wave-Y F2 merge-9; branch lanes/y-merge9; base c64ea926)

Heads merged (green only):
- y-e01quad bcd60e41 (L1 mid-sea twin remain>=43; 16->14 NEW 0)
- y-e09finder 1c23ac47 (L9 walk-phase + h3 source-gate; 16->12 NEW 0)
- y-s07small e9b73829 (bed-only, no port delta; 16=16 NEW 0)
Skipped RED/excluded: y-divexp 040e9f6f (experiment, never merge).

Conflicts: 1 hunk port/src/lzmesh_enc.c ~15223 (seacut-lookahead twin).
HEAD adds L1 twin (level==1, l1mid, remain>=43); e09finder adds L9 twin
(level==9, f1mid==2, l9cut-gated). Disjoint levels -> kept BOTH with
separate bodies. Commit 9e90b544.

Gates: build 0 warnings; unit all suites fail=0 (2 XFAIL expected).
Default env (LZMESH_F2_KEYED/LZMESH_F3_STOREG unset).

FULL (seeds 17 off 0, e00/e01/e05/e09, 661.3s): 16->10 NEW 0.
HEALED 6 (exact union): s04/s07-e01 (quad) + s05/s09big/s14/s15-e09 (finder).
EVO 2 lane-SAME CONV: s12-e01 p32178 edff9a5bdd9e, s13-e01 p33091 3e06c26d5be8.
SAME 8 byte-identical (all e09 residue + e01... cf findings.jsonl).
Holdout (seeds 4 off 17): 7->7 NEW 0.
EVO 2 lane-SAME CONV: s17-e01 p33136 9d6fed3229cd, s18-e01 p33098 a81a17a12787.
SAME 5 byte-identical.
EVO adjudication: 4 CONV lane-SAME (shas match y-e01quad finals EXACT),
0 LAT, 0 DIV, 0 interaction. Merge = exact union of lane heals.

Mailbox: Q-y-merge9-1 (L1/L9 precedence) + Q-y-merge9-2 (s05-keep +
holdout-consume) filed, quota 2/2. Consumed ANSWER-y-s07small-1 +
ANSWER-y-e09finder-1 (inspected). No ANSWER-y-merge9-* at commit
(memos async; answers/ re-checked <=15min + pre-commit).

Findings: tmp/y-merge9-final-full/findings.jsonl (10) +
tmp/y-merge9-final-hold/findings.jsonl (7).
