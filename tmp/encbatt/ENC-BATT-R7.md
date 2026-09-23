# ENC-BATT-R7 -- R6b confirmation re-run (v3 tree + phantom-zero) (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R6 (R6b Final:
47,740 cells, 4,036 ENC_DIFF, zero every other bucket).

STATUS: COMPLETE (R7 battery: 47,740 cells, 4,036 ENC_DIFF, zero
every other bucket; failset BYTE-IDENTICAL to R6b: 0 FIXED / 0 REGRESSED
/ 0 same-key byte diffs).

## 1. RESULT (headline)

- R6 READ FULL; verdict ADOPTED (COMPLETE) + R6 section 7 taken as orders.
- R6-owed encoder fixes: NONE outstanding -- FIX-F v3 (2-ladder + refit
  tree + M-ladder qm) + FIX-G (phantom-zero) both verified IN-TREE in
  `tmp/portrepo/src/lzmesh_enc.c`; zero source edits this round
  (confirmation run on clean rebuild).
- Battery reproduces R6b EXACTLY: 4,036 fail cells incl identical
  (o_len,p_len,o_sha,p_sha) per (input,selector) key; e00 215 /
  e01 1,822 / e05 996 / e09 1,003; e00 kinds sparse 111 + textlike 74
  + alphabet 30 (all equal R6b).
- Pass%: 43,704/47,740 = 91.55% (unchanged).
- `make unit` green (exit 0; fail=0 all suites); m30-E XFAIL KEPT.

## 2. FIXES APPLIED (this round: none -- verified landed)

R6 section 2 ships FIX-F v3 + FIX-G as "in-tree, uncommitted"; R6
section 7 (owed-next) names investigation legs only (R6-A4b/c/d/e
residue, multi-block walk, spec-lane R3-A1/R2 L3-L9) -- no specified
encoder change. Verified present in `lzmesh_enc.c` (8,066 lines):

- FIX-F: `lzmesh_u35_tryq` (~line 7330: single-q pipeline
  solve->canon->bitmap->gather->mfreq/nz->qm->bitc->layout probe) +
  `u35_lengths` rewrite (~line 7470: solve(10)->umax->L, try both rungs,
  memcmp-converge->L, else v3 tree DOWN iff dD<=0 OR (n2>=1 AND dD<=2)).
- FIX-F v3 qm: nz<=5 M-ladder (M<=3: qm=3; M==4: 2D gap/zf rule; M==5:
  UP(5) iff meta(4)-meta(5)>=3); nz>=6: qm=5 iff meta(4)-meta(5)>=3.
- FIX-G: phantom-zero (nz==1 singleton mfreq[0]=1, fully-packed only).
- No test changes; m30-E XFAIL KEPT per R6.

## 3. VERIFICATION BEFORE BATTERY

- `touch src/lzmesh_enc.c && make port_cli`: rebuilt, zero warnings
  (cc -O2 -Wall -Wextra), zero errors.
- `make unit`: exit 0; no `fail=[1-9]` in any suite (roundtrip 128/0,
  comp-roundtrip 87/0 + XFAILs, others green); m30-E XFAIL still
  XFAILs correctly.
- Rationale for re-run: R7 confirms R6b (4,036) on a clean rebuild
  with zero source drift; any delta vs R6b failset would be real signal
  (observed: none).

## 4. FIX-VS-SPEC LEDGER (carried from R6 section 4, unchanged)

| Item | R6 disposition | R7 disposition |
| R4-A4 (Huffman limit rule) | RULE FITTED + LANDED; residue R6-A4b/c/d/e | unchanged (no new fit this round) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | open; u35 keeps declining | unchanged |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |

## 5. RESIDUAL NOTES (carried from R6 sections 5/7; R7 adds section 6 data)

- R6-A4b (qm splits), R6-A4c (tree residue), R6-A4d (ultra-skew),
  R6-A4e (ties), multi-block per-block walk (105 residual multis),
  R3-A1 P0-hunt, R2 L3-L9, e01/e05/e09 general COMP -- all still open,
  investigation legs for R8+.

## 6. RE-RUN RESULTS (FINAL)

Command (same 10-shard layout as R2/R3/R4/R5/R6b):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r7/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent per-shard runner
/tmp/encbatt_shard_r7.sh; shards.txt offsets 0/8/16/24/32/40/48/56/64/71
= 8/8/8/8/8/8/8/8/7/6 seeds; shard exit=1 throughout is battery.py's
FAIL-verdict code for fail_cells>0, not a crash -- all 10 summaries OK.)

- Cells: 47,740. ENC_DIFF: 4,036. Every other bucket zero
  (single-bucket findings files).
- By selector: e00 215, e01 1,822, e05 996, e09 1,003 (all equal R6b).
- vs R6b failset keyed on (input,selector): FIXED 0 / REGRESSED 0 /
  SAMEKEY-DIFFBYTES 0 (o_len/p_len/o_sha/p_sha identical all 4,036).
- e00 residual 215: sparse 111 + textlike 74 + alphabet 30 (equal R6b;
  small/multi split likewise unchanged by failset identity).
- Determinism note: clean-rebuild re-run reproduces R6b bit-for-bit at
  failset level -- encoder + battery pipeline both deterministic; R6b
  numbers CONFIRMED as the standing baseline.

## 7. REMAINING CLASSES + NEXT LEGS (rev R6 section 7, unchanged)

- R6-A4b (qm residue): r-s48-n255 gap-2 qm5 outlier; M==4 2D-rule
  (gap/zf thresholds fit on 22 samples -- needs wider validation).
- R6-A4c (tree residue): 7 corpus textlike (n2>=1, dD<=2, oracle-UP;
  no separating feature in (dD,dT,dC,dM,dP,n2,n,L,marginals)).
- R6-A4d (ultra-skew override): m30-b21/b22 (+2/+3B DOWN); ratio
  maxf/f2 flip band (13.04,13.08) unfitted; zero battery impact.
- R6-A4e (ties): PM tie-break key differs (12 data-tie + s00-n4096
  alphabet-class same-cost assignment diffs + 4 worse-than-PM);
  likely bulk of sparse-111 + alphabet-30 residual.
- Multi-block per-block walk (105 residual multis) to confirm
  tie-class vs rule-miss per block.
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP.

## 8. ARTIFACTS

- Report: this file (INTERIM sections 1-5 flushed pre-battery, FULL on
  completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r7/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R6b dir untouched.
- No source edits; no new tooling.
