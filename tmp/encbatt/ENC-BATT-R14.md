# ENC-BATT-R14 -- QM-GAP3 force-rung TRUE bytes + occ model + xfam + 3D + T2-new (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R13 (COMPLETE
172L: 47,740 cells, 3,957 ENC_DIFF, FIXED-0 vs R12, REGRESSED-0; QM-GAP3
quintuple-negative on 220 cells; T2-seq untestable).

STATUS: COMPLETE (R14 battery: 47,740 cells, 3,957 ENC_DIFF, zero
every other bucket; vs R13: FIXED 0 / REGRESSED 0 / 0 moves).

## 1. RESULT (headline)

- R13 READ FULL; verdict ADOPTED (COMPLETE-172L) + R13 section 7 taken as
  orders. R12 READ FULL (170L) for baseline context. (Verdict-file
  cross-cite not checked: outside lane read-allow; restraint, not gap.)
- R13-verify: 172L, STATUS COMPLETE, closed tail (ARTIFACTS); covers
  GAP3-BIG census + SYM/DEAL/FRAME fits + T2-seq probe. No R13-retry needed.
  R14 target was ABSENT at dispatch: fresh R14, no duplicate number.
- Baseline: R13 47,740 cells, 3,957 ENC_DIFF (e00 137 / e01 1,821 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.71%.
- R14 legs (R13 section 7 order): QM-GAP3 force-rung TRUE counterfactual
  bytes + occurrence x codelen data model + cross-family census + 3D fit
  on 220 cells + T2 new-idea-only probe + SUB WONTFIX record-only + spec
  R3-A1/R2 record-only. PAD all CLOSED, no legs.
- Offline-first: no landing without offline preservation proof. Battery
  into `results/encbatt-r14/`.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R13:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: NO LAND on any leg (quintuple-negative round 2).
  FORCE TRUE-argmin REFUTED (DN 4/61 singles); OCC corroborates
  (DN 6/61); XFAM finds 7 cross-family DN (pop exists, no fit);
  combined FIT 1D 27 / 2D 18 / 3D 17, zero <8; T2-new untestable
  + position = GAP3 n.s. Battery identical: 3,957, 0/0/0 moves.
- Pass%: 43,783/47,740 = 91.71% (R13: 91.71%).

## 2. FIXES APPLIED (this round: NONE — all legs negative)

### FORCE: NO LAND (TRUE-bytes argmin REFUTED on 220 cells)

- Force binaries built via TEMP edits (2 qm sites forced 4 / 5),
  saved to r14work/port_force4+5; source restored md5-identical
  (b245de3e…), diff vs R11 still 27. port_cli rebuilt clean.
- Regen 220/220 asserts pass. f4-vs-f5 differ 173/220 (binaries
  genuine). TRUE-argmin correct 124/220 (ties 47): DN 4/65, UP
  120/155. Single-HUF subset (197): 108/197, DN 4/61.
- Oracle picks the LARGER rung on 43/47 non-tie DN cells
  (oracle>min(f4,f5) on 52 singles). Oracle does NOT minimize
  total bytes. REFUTED decisively (r14force.py + r14force1.py).

### OCC: NO LAND (occurrence x codelen argmin REFUTED, corroborates FORCE)

- Scoped 197/197 singles (all bs==size, block bytes = full input).
  Per-lane table replica + dealt occurrence data, rounded per lane
  + idxsz. Argmin 120/197 (ties 34): DN 6/61, UP 114/136.
- Model-vs-TRUE sign agreement 164/197; mean abs 26B (systematic
  framing offset, rung-invariant). Replica-with-data corroborates
  the FORCE refutation. REFUTED (r14occ.py).

### XFAM: NO LAND (census finding: 7 new gap>=3-DN cross-family)

- 360 inputs (zipf/mix90/runs x 1000/4097/9999, seeds 300..339):
  85 nonconv 4v5. mix90 ZERO nonconv (hot-symbol converges).
- runs: gap>=3 DN 4 (gaps 3..5, nz=6, n=1000), UP 0. zipf:
  DN 3 (gaps 36/41/49, nz=10, n=1000), UP 73. Port misses all 7
  (pqm=5). Gap>=3-DN is NOT alphabet-specific (r14xfam.py).
- Census only, no fit on new cells yet (no sym-side enrich).

### FIT: NO LAND (combined 47 feats: 1D 27 / 2D 18 / 3D 17)

- Greedy 1D->3D: best 1D err=27 (gap45>=9→UP); 2D 18; 3D 17
  (confusion TP154 FP16 FN1 TN49). Exhaustive 2D over 1081
  pairs: global best 18, ZERO combos <8 (land bar). No
  separator at any depth tried (r14fit3d.py + r14fit2d.py).

### T2-NEW: NO LAND (nonfirst thin again; position = GAP3, n.s.)

- 240 inputs (seeds 340..399, sizes to 65536): 120 multi-HUF
  frames but only 32 nonconv blocks, 4 nonfirst, all (5,5)
  on-rule. Prev-conditioned split untestable 3rd round.
- Frame-position: single 0/12 miss vs first-in-multi 3/16 —
  all 3 are ordinary GAP3-DN (gaps 5/7/12, mf6 10..15;
  p~0.23 n.s.). No T2 effect beyond GAP3. Bonus: +3 fresh
  gap>=3-DN cells (n=20000 blk-1). Residue ACCEPTED stands.

### Not landed / record-only

- R13-SUB sparse (WONTFIX stands).
- R14-QM-GAP3 residue (2 battery + 65 alpha + 7 xfam + 3 t2new
  fresh-seed gap>=3-DN; no fit at any depth).
- R3-A1/R2 (spec lane): record-only, not this lane.

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: up to date, zero warnings (no source change).
- `make unit`: exit 0; 943 PASS; 6 XPASS; fail=0 all 35 suites; m30-E
  XFAIL KEPT (shaper12cd-L0 E n=315; matches R13 baseline exactly).
- Source state: FIX-L + FIX-M present in `tmp/portrepo/src/lzmesh_enc.c`.
  Diff vs R11 baseline copy (r11work/enc.R11.c, post-FIX-L pre-FIX-M) =
  27 lines = FIX-M 2 clauses + comments ONLY. Zero drift from R13-final.
  (FORCE temp edits restored md5-identical before battery.)

## 4. FIX-VS-SPEC LEDGER (rev R13 section 4)

| Item | R13 disposition | R14 disposition |
| R4-A4 (Huffman limit rule) | T2-seq untestable; QM-GAP3 220 cells, sym/deal/frame negative | TRUE-argmin REFUTED (FORCE+OCC); combined fit 1D27/2D18/3D17; xfam +7 DN; T2-new untestable, residue 2+75 |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | L1/L5/L9 all CLOSED | unchanged (no legs) |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| R13-SUB sparse-subopt (~106 cells) | WONTFIX stands | record-only this round |
| R13-QM-GAP3 (gap>=3 oracle-DN) | census 220, quintuple negative | census 230 (220+10), argmin dead (TRUE bytes), fit dead to 3D |

## 5. RESIDUAL NOTES (R14)

- QM-GAP3 population: 2 in-battery + 75 fresh-seed gap>=3-DN
  (65 alpha k=256 gaps 3..36; 7 xfam gaps 3..49; 3 t2new n=20000
  blk-1 gaps 5/7/12). Port misses all 77. Argmin hypotheses dead
  on TRUE bytes; threshold fits dead to 3D on 47 feats.
- QM-GAP3 next angles (untried): local-sensitivity boundary hunt
  around DN cells (single-byte/size flips DN->UP map); enrich 10
  new cells + refit 230; in-battery 2-cell deep dive; per-mfreq
  exact-shape matching (nearest-UP-neighbor per DN cell).
- T2: residue ACCEPTED (stands). Nonfirst nonconv untestable 4th
  round (4 blocks, all on-rule); position angle = GAP3, n.s.
  Park unless new data surfaces nonfirst signal.
- PAD-L1/L5/L9: CLOSED — no further legs. SUB: WONTFIX stands.
- Tooling on disk: tmp/encbatt/r14*.py (force, force1, occ, xfam,
  fit3d, fit2d, t2new, diff) + r14work/ (port_force4+5,
  enc.R14base.c, force/occ/xfam/t2new.pkl, 7 logs, shard_r14.sh
  + shards.txt).
- Plan order executed: (1) FORCE binaries + TRUE-argmin; (2) OCC
  model; (3) XFAM census; (4) FIT 3D + exhaustive 2D; (5) T2-NEW
  probe; (6) unit + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R14)

Command (same 10-shard layout as R2-R13):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r14/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
tmp/encbatt/r14work/shard_r14.sh; all shard exit=1 = battery
FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 3,957 (R13: 3,957; +0). Every other
  bucket zero (single-bucket findings files).
- By selector: e00 137, e01 1,821, e05 996, e09 1,003
  (all equal R13).
- vs R13 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0
  (bit-identical failset; expected — zero source changes).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1 (same as R13).

## 7. REMAINING CLASSES + NEXT LEGS (R15 orders)

- R14-QM-GAP3 (77 cells: 2 battery + 75 fresh-seed gap>=3-DN):
  TRUE-argmin, occ model, xfam census, 3D fit — all NEGATIVE.
  Next: BOUNDARY local-sensitivity hunt (staged r15boundary.py) +
  ENRICH 10 new cells + refit 230 (staged r15enrich.py,
  r15fit230.py) + nearest-UP-neighbor per DN cell if boundary
  flops. Datasets: r13work/g3enrich.pkl (220), r14work/xfam.pkl
  + t2new.pkl + force.pkl (TRUE bytes), port_force4+5.
- R14-PAD (L1/L5/L9 all CLOSED): no legs.
- R14-T2 (residue ACCEPTED, stands): PARKED — 4 rounds thin/
  negative. Next: new ideas only; byproduct watch on boundary
  (blk-1 cells) for nonfirst signal. No dedicated probe.
- R14-SUB (sparse oracle-subopt, ~106 cells): WONTFIX stands (record;
  fixing = oracle-mimicry).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  nz<=5 M==5 qm clause still zero-sample (kept symmetric, either rule
  unvalidated there).

## 8. ARTIFACTS

- Report: this file (PARTIAL-1 scope+verify, PARTIAL-2 legs+unit,
  FULL on R14 completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r14/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R13 dir untouched.
- Source: UNCHANGED from R13-final (FIX-L + FIX-M; zero diff;
  FORCE probe edits restored md5-identical).
- Tooling: `tmp/encbatt/r14*.py` (force, force1, occ, xfam,
  fit3d, fit2d, t2new, diff) + `r14work/` (2 force binaries,
  base-source copy, 4 pickles, 7 logs, shard_r14.sh + shards.txt).
