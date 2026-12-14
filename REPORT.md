# pmine — A4 offline log mining: pmirror3 go/no-go (MEASUREMENT ONLY)

Base `ccf08c78d` (lanes/pmine). No encoder changes. No new encodes on
tuning beds beyond feature regeneration with existing pmirror-branch
binaries (`dual-tip` + `tokdump` copies in scratch; every regenerated
token dump decode-verified byte-identical to source, 315/315).

Sources (read-only; copies in scratch
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pmine/tmp-api-tmp/data/`):
pmirror v1 dual TSVs (`fresh-tip/v1`, `heldout-tip/v1`), pmirror2
profiler TSVs (`prof4-e09` 8-leg + features, `prof3-e05`,
`census2-v1repro`), ABBA logs. Corpus files read read-only from the
pmirror lane corpus copies for the gate replica.

Discipline: **holdout2 not used at all** — no holdout2 file contents
were opened, joined, or encoded in this lane; every number below keys
to fresh / heldout / census2 only. Fresh = training-legal per brief.

Criteria (Opus R4-A4, verbatim thresholds): (2) top-2 legs cover ≥90%
of violation fixes; (3) fire ≤5% at recall ≥80% of the 39 fresh
violations v1 fixed (44→5); (4) proceed iff (2)∧(3) ∧ f·L·c ≤0.10.
Labels verified from bed TSVs: fresh tip viols 44 (e09 37, e05 6,
e00 1), v1 fixed 39 (e09 32, e05 6, e00 1), 5 resisters =
013-079/042-072/062-076/115-060/deepseek-llm (all e09), exactly as
briefed. Heldout 15→0.

## (1) Fire rate f per bucket (measured, shipped gate)

Exact Python replica of `lzmesh_pm_gate_pass` + eligibility
([1KiB,8MiB), bare5/9, non-periodic) from lanes/pmirror tip
(`pmine_gate.py`); cross-validated: census fires 0 files, matching
pmirror2 REPORT §8/§9. Gate decisions are level-independent in
practice (e09 and e05 rows identical; the ratio branch never splits
a bucket): the probe is an input statistic.

| bucket (<256KiB unless noted) | files | eligible | file% (elig) | byte% (bucket) |
|---|---|---|---|---|
| e09 fresh small | 254 | 241 | 76.3% | 83.8% |
| e09 tuning (fresh+held) small | 265 | 252 | 77.4% | 85.4% |
| e09 combined (+census) small | 335 | 286 | 68.2% | 81.6% |
| e09 census small | 70 | 34 | 0.0% | 0.0% |
| e05 (all rows above) | — | — | identical | identical |
| e09 fresh all sizes | 315 | 293 | 78.8% | 46.4% (95.0% of elig bytes) |
| e09 census all sizes | 140 | 63 | 0.0% | 0.0% |

The inferred f≥0.65 is confirmed and understated: measured
combined-small file-f = 0.682, and the cost-relevant byte-weighted
f = 0.82 (combined) / 0.84 (fresh) / 0.85 (tuning). Census bucket
f = 0 measured (cost there is gate-probe overhead only).

## (2) Winning-leg histogram — FAIL (43% top-2, need ≥90%)

Winner = smallest-plen leg ≤ Apple (argmin; ties → lowest index),
prof4 e09 8-leg profiler on tuning beds. Fresh violation fixes in
profiler universe = 30 (bed e09-fixed 32 minus ctest/command-r,
≥8MiB dispatch-class cells outside the profiler window).

| leg | mask | fresh fixes | tuning fixes | fresh saves≥1B |
|---|---|---|---|---|
| 0 | LAG0\|TC1\|SB0 | 9 | 18 | 61 |
| 1 | F2NS | 2 | 2 | 14 |
| 2 | F3NS | 4 | 4 | 18 |
| 3 | TC1 | 4 | 5 | 12 |
| 4 | TC7 (TC1\|TC2\|TC4) | 4 | 5 | 10 |
| 5 | RUN2 | 4 | 4 | 24 |
| 6 | RSPAN3 | 3 | 5 | 12 |
| 7 | RSPAN3\|RMO3 | 0 | 1 | 17 |

Top-2 argmin coverage: fresh 13/30 = **43.3%**; tuning 23/44 = 52.3%.
Generous membership bound (cell credited to every leg that alone
≤Apple; best pair by coverage): fresh best pair (F2NS,TC1) 20/30 =
66.7%; tuning best pair 30/44 = 68.2%. Every leg is a sole fixer
(sole-fixer counts fresh: legs 0–6 each ≥1; tuning: all 8 legs ≥1),
so no 2-leg subset preserves the fixes under any counting rule.
Criterion (2) fails by ≥23 points under the most generous reading.

## (3) Separability — FAIL (best fire 24–27% at 80% recall, need ≤5%)

Fits: exhaustive single thresholds + depth-2 trees (frontier search)
on fresh violators (v1-fixed) vs non-violators; fire = overall
flagged fraction of the evaluated universe (FPRs also shown — the
verdict is the same under an FPR reading). Resisters excluded from
positive/negative denominators (they are v2 SBB-healed, not in the 39).

| feature set | universe | P | best single @rec≥80% | best depth-2 @rec≥80% | best depth-2 @fire≤5% |
|---|---|---|---|---|---|
| input probe (prof4, 14 feats) | fresh e09 prof4, N=301 | 30 | fire 48.8% (`n≥51713`) | fire 27.2%, FPR 21.4% | recall 33.3% |
| stock-parse moments (23 feats) | fresh e09 all, N=310 | 32 | fire 48.7% (`ntok≥789`) | fire 25.2%, FPR 18.7% (`logdist_std≥3.12` → `n≥253759` / `dist_ent≥3.38`) | recall 34.4% |
| parse+input combined (36 feats) | prof4 fresh, N=301 | 30 | fire 48.8% | fire 23.9%, FPR 17.7% (`sdist≥255` → `frac_dist_ge64k≥0.0043` / `frac_lit0≥0.535`) | recall 33.3% |

Parse features (match-length moments, literal-run stats, distance
entropy, parse density from regenerated stock token dumps) buy
~2–3 points over input features and nothing more: residual files
are ordinary same-class files (fonts/docs/macho) whose parses are
statistically indistinguishable from non-residual same-class files
at depth ≤2. Shipped gate point on the input universe: recall 100%
at fire 79.1% (FPR 76.8%). No single threshold or depth-2 tree on
any measured free feature set gets within 4× of the (fire ≤5%,
recall ≥80%) box. Criterion (3) fails.

Note on the 39 denominator: fits above use the e09 subsets of the
39 (30–32 cells; the 6 e05 + 1 e00 dispatch fixes plus 2 ≥8MiB e09
dispatch fixes need level-specific parses). Including them as
positives raises the TP bar to ≥32/39 while adding FP surface, so
the all-39 reading is strictly harder than the numbers above.

## (4) f·L·c arithmetic — FAIL by >12× even at L=2

- f (byte-weighted, combined-small e09) = 0.816 measured above
  (fresh-small 0.838; same to 3 points either way).
- L = legs run per firing: shipped final 10 (8 v1 + SBB1/SBB4) at
  bare9; v1 = 8; hypothetical top-2 trim (already refuted by (2)) = 2.
- c = per-leg cost / base cost, ABBA-implied from pmirror2 logs
  (REPORT §9: combined-small ratios e09 ×7.333 at L=10, e05 ×1.621
  at L=1): c = (7.333−1)/(0.816×10) = 0.776; fresh e09:
  (7.500−1)/(0.838×10) = 0.776; e05: (1.621−1)/0.816 = 0.761.
  Consistent c ≈ 0.78 (legs are full encodes; <1.0 from memo reuse).

| L | f·L·c (f=0.816, c=0.78) | vs ≤0.10 |
|---|---|---|
| 10 (shipped) | 6.36 | 64× over |
| 8 (v1) | 5.09 | 51× over |
| 2 (hypothetical trim) | 1.27 | 13× over |

Passing would need f ≤ 0.10/(L·c): 1.3% at L=10, 6.4% at L=2.
Measured f is 82%. (At the brief's hypothetical f=5%, L=2, c=0.78
the product would be 0.078 — pass — but (2) and (3) show no measured
route to f=5% at usable recall, and no 2-leg subset exists.)

## Verdict

(2) FAIL, (3) FAIL, f·L·c FAIL — each by a wide measured margin, in
agreement with pmirror2's §8 overlap finding, now quantified on
parse features as well as input features. The replica legs are
real (fresh 44→5, heldout 15→0 ungated) but there is no measured
free-feature signature that fires rarely enough, and no leg subset
small enough, to bound the cost. Park permanently; resurrecting
would need a signature outside every measured feature family
(input probe + stock-parse moments at depth ≤2), which is a new
research problem, not a tuning pass.

`PMINE-CALL: PARK-PERMANENT`

## Reproduction

Scripts (this branch): `pmine_analyze.py` (labels, histogram, gate
approximation, input-feature fits), `pmine_parse.py` (tokdump parse
features + fits), `pmine_gate.py` (exact gate replica + fire rates).
Inputs are scratch copies listed above; token dumps regenerated in
scratch by copied `dual-tip`/`tokdump` (`--dump -l 9` on the fresh
corpus, 315/315 decode-verified; regenerated plens match
`fresh-tip` e09 on 314/315 — the one mismatch,
`fresh-sqlite-turn_metadata_1-001`, differs identically between
pmirror's own prof and tip logs and is a non-violator).
No code changes; branch is measurement-only by construction.
