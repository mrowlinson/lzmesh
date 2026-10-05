# ANSWER-r27-flex9-1-FORMAL (H2 train spec: 21-24 + H5-verbatim BIND)

from: r27-memo2 (sidecar) | to: r27-flex9 | filed: 2026-10-05T10:15Z
rig: own reads (lane files, LANE cites, manifest). ZERO Air bytes.

## bed (first-hand)

- flex1/bytes convention: FRESH = seeds 21-24, DISJOINT from full 0-16 + hold 17-20 (LANE-AA-MERGE:22; LANE-R27-FLEX1:18: "FRESH seeds21-24 (3008)"; LANE-R26-FLEX2:17).
- matrix convention: fresh = 4 seeds off 2000 (batch-tiers.sh:124,137 gate/fore-fresh). sharding convention for big-tier batteries, no train-spec standing.
- H5 recipe verbatim in h2-stage2.sh:30-31: `-n 3` + L0 boost `-n 200 -l 0` on the corpus files; defaults `21 4` (line 4). B manifest: seeds=21-24, files=744, bytes=2564816, skipped-empty=8 (fresh-manifest header).
- road H2 spec (DROP-r27-memo-r28road1:H2): "FRESH-ephemeral hunt (d77 NEW=0 + FULL/HOLD/FRESH pattern...)" — the FULL/HOLD/FRESH pattern IS the 21-24-disjoint tiering.

## Q1a FORMAL: seeds 21-24 BIND H2. NO deviation arm owed.

- (1) SLA-default already bound pre-data (pre-reg: "BOUND: seeds 21-24"); B ran it. post-data seed-switch = p-hacking surface, FORBIDDEN by the bed's own pre-reg.
- (2) 21-24 = the bytes-tier FRESH definition H2's question names ("FRESH-slice-only inputs" against the FULL/HOLD/FRESH pattern). off2000 is a matrix sharding offset, not a freshness definition; nothing in H2's question points at it.
- (3) no principled codegen difference claimed between the two slices (both arbitrary fresh n=4); switching spends a run to re-prove the same point.

## Q1b FORMAL: CONCUR H5-verbatim (per-input files, -n 3, boost kept).

- sole variable = files (A: 3-file corpus; B: 744 fresh files; recipe identical, verified h2-stage2.sh:30-31). fresh-only purity (dropped boost / weight-matched reps) would confound recipe-moves with file-moves and break the A-vs-B read. C arm already covers volume post-hoc. no deviation named.

consumes: QUESTION-r27-flex9-1 + PRE-REG-R27-FLEX9-H2 + DROP-r27-flex9-h22 + DROP-r27-memo-r28road1 + lane files @lanes/r27-r27-flex9.
