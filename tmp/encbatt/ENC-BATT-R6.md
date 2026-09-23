# ENC-BATT-R6 — A4 limit rule (2-ladder + tree) + A5 degenerate meta (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Builds on ENC-BATT-R5 (77 seeds,
47,740 cells, 4,213 ENC_DIFF, zero every other bucket).

STATUS: COMPLETE (R6b battery: 47,740 cells, 4,036 ENC_DIFF, zero
every other bucket; vs R5: FIXED 185 / REGRESSED 8, all e00).

## 1. RESULT (headline)

- FIX-F (R4-A4 limit rule): 2-ladder {L-1,L} (L=min(w23(used),umax))
  + binary tree + qm rules (v3: §2). Corpus (279 cells): 156 FIXED /
  8 REGRESSED (7 tree-miss + 1 qm-gap-2 outlier).
- FIX-G (R5-A5 degenerate meta): phantom-zero (singleton mfreq padded
  with 0->mlens{0:1,k:1}, 1 bit/val). cyc08/cyc01 oracle-IDENTICAL.
- `make unit` green (exit 0; all suites fail=0); m30-E XFAIL KEPT
  (test-order tot-tie breaks UP under v3 tree too; my-order FIXED).
- e00: 392 -> 215 (-177; small 110 + multi 105; sparse 111 +
  textlike 74 + alphabet 30; period 0). e01/e05/e09 unchanged
  (1,822/996/1,003; v3 recovered the R6a e01 regress).
- Pass%: 43,704/47,740 = 91.55% (R5: 91.18%).
- R6a (v1 tree, superseded): 4,176 (FIXED 125 / REGRESSED 88).

## 2. FIXES LANDED (in-tree, uncommitted)

### FIX-F: A4 limit rule (u35_lengths rewrite)

R6 probe findings (89-cell qxcache: 57 crafted + 32 battery-exact
DIFFs; per-(q,qm) exact lens+costs via probe_qx; tot model verified
EXACT 89/89 vs port bytes, 73/73 vs oracle bytes at oracle tables):
- Ceiling q<=w23(used,10) holds 89/89; floor q>=min(w,umax)-1 holds
  89/89 (umax = unconstrained PM maxlen). Effective ladder {L-1,L}.
- Refuted as sole rule: min-tot (43/73), min-ctot, min-data+meta,
  data+K.nd/nz (all K), two-stage variants, pads-excluded min-ctot+idx
  (8 viol), joint-min-tot over 2x2 (64/79), fixed data-loss budget
  (absolute + relative + marginal-descent, all inverted on pairs),
  closed forms on used/singletons/entropy/skew.
- m30-family bisects pin a ratio override (maxf/f2 flip in
  (13.04,13.08)) but maxfr/ratio/gap/sum/product/n/f2-absolute forms
  all die on the N-vs-B double bisect except narrow ratio band;
  ultra-skew override left OPEN (R6-A4d, zero battery impact: only
  m30-family crafted + sparse ties).
- Binary tree over {L-1,L} (exhaustive stump/pair/depth-2 search):
  DOWN iff dD<=2 OR dT<=-2 (68/70; residue s04-n257/c-t47 = R6-A4c).
  dT computed at per-q nz-rule qm (port's would-emit totals).
- qm nz rule: nz<=5->3 else 4 (nz=6/7 always 4; residue nz=5 split
  (c-t39/b-s10-n100 take 4-5) + qm=5 singleton (s04-n257) = R6-A4b).
- 16/89 nomatch = tie-break class (12 data-optimal w/ differing
  assignment + 4 worse-than-PM incl 3 sparse + 1 textlike, R6-A4e).
Port: `lzmesh_u35_tryq` (single-q pipeline: solve(q)->canon->bitmap->
gather->mfreq/nz->qm->meta-solve->bitc->layout tot probe) +
`u35_lengths` rewrite (solve(10)->umax->L, try both rungs, memcmp
converge->L, else tree). Rides to u36m multi-blocks free (shared
u35_lengths). u33 speculative path untouched (L1+, out of scope).

### FIX-F v2/v3 (R6a feedback: 125/88 -> corpus-refit)

R6a battery: v1 tree (DOWN iff dD<=2 OR dT<=-2) over-predicted DOWN
(87 e00 regress + 1 e01). Refit on 260 cells (89 cache + 190
battery-exact flips: qxcache2): v2 tree DOWN iff dD<=0 OR (n2>=1
AND dD<=2) (n2 = #{f<=2}; err 13/260; dD=0 -> DOWN 38/38, dD=3/4
-> UP 0/18). v3 qm: nz<=5 M-ladder (M<=3: qm=3; M==4: UP(4) iff
gap34>=3 with zero-frac<0.843 or gap34==2 with zf<0.73; M==5:
UP(5) iff meta(4)-meta(5)>=3); nz>=6: qm=5 iff meta(4)-meta(5)>=3
else 4 (25 strict-5 gap>=3, 1 gap-2 outlier r-s48-n255). v3
corpus: 156 FIXED / 8 REGRESSED (7 tree-miss + 1 qm-outlier).

### FIX-G: A5 degenerate meta (phantom zero)

cyc08-PROVEN wire shape (syms 0..63 x8, all f=8): oracle emits
mlens{0:1,6:1} (mfreq{6:64} + phantom 0), vals cost 1 bit each.
Port pads singleton mfreq with mfreq[0]=1 (fully-packed groups only;
off-corpus, zero battery cells). cyc08 (433B) + cyc01 (syms 0..7 x8,
70B) oracle-IDENTICAL. u33 own nz-decline left (L1+ scope).

### Files changed

- `tmp/portrepo/src/lzmesh_enc.c`: u35_tryq helper (~70 lines) +
  u35_lengths rewrite (~90) + phantom-zero (~10).
- No test changes (m30-E XFAIL still XFAILs correctly: test-order
  tot-tie breaks UP under the tree; R6-A4c).

## 3. VERIFICATION BEFORE BATTERY

- Build warning-free (cc -O2 -Wall -Wextra; port_cli rebuilt).
- Cache validation (new port_cli vs cached oracle tables, no oracle
  re-contact): FIXED 41 / REGRESSED 0 / STILLDIFF 22 / STILLIDENT 26.
- m30-E my-order IDENTICAL (87B); m30t test-order 87v87 DIFF (tie).
- cyc08/cyc01 IDENTICAL (A5); cyc64/cyc64u IDENTICAL (kept).
- `make unit` green (exit 0; fail=0 all suites; XFAILs only).

## 4. FIX-VS-SPEC LEDGER (R5 grades + R6 findings)

| Item | R5 grade | R6 disposition |
| R4-A4 (Huffman limit rule) | OPEN, unfitted | RULE FITTED + LANDED (FIX-F); residue splits open (R6-A4b/c/d/e) |
| R5-A5 (E-B6 degenerate meta) | OPEN port-coverage | CLOSED by FIX-G (this round) |
| R3-A1 (L1 P0-insert model) | SPEC-GAP, P0 OPEN | still open (spec lane); no port change |
| R4-A3-L1 (L1+ B-TAB emission) | SPEC, open | still open; u35 keeps declining |
| R2 L3-L9 / e01-e09 general COMP | architectural | untouched |

## 5. RESIDUAL NOTES (open investigation)

- R6-A4b (qm splits): nz=5 -> qm3 mostly but qm4-5 in c-t39/
  b-s10-n100; qm=5 singleton s04-n257. Meta-ladder {M-1,M} + min-meta
 Bits candidate unfitted.
- R6-A4c (tree residue): s04-n257 (dD=6,dT=-1 DOWN) + c-t47
  (dD=5,dT=0 DOWN) + tot-tie direction splits (4 UP vs 5 DOWN ties;
  no feature separates; m30t test-order joins DOWN-ties).
- R6-A4d (ultra-skew override): m30-b21/b22 take +2/+3B DOWN;
  ratio maxf/f2 flip band (13.04,13.08) unfitted to integer form;
  zero battery impact (sparse ties unfixable anyway).
- R6-A4e (ties): 12 data-optimal assignment-ties (PM tie-break key
  differs) + 4 worse-than-PM (extraction-edge? solver?).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP.

## 6. RE-RUN RESULTS (FINAL — R6b)

Command (same 10-shard layout as R2/R3/R4/R5):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r6b/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent per-shard runner
/tmp/encbatt_shard_r6b.sh; 07:11–07:22 UTC, ~11 min wall.)

- Cells: 47,740. ENC_DIFF: 4,036 (R5: 4,213; -177). Every other
  bucket zero (single-bucket findings file).
- By selector: e00 215 (R5: 392), e01 1,822 (1,822), e05 996 (996),
  e09 1,003 (1,003).
- vs R5 failset: FIXED 185 (all e00: 171 textlike + 10 sparse +
  2 period + 2 alphabet; 128 small + 57 multi) / REGRESSED 8 (all
  e00 textlike small: s02-n128, s03-n127, s13-n129, s16-n100,
  s25-n129, s42-n255, s48-n255, s75-n127 — exactly the 8 corpus-
  predicted: 7 tree-miss + 1 qm-gap-2 outlier; zero surprises).
- e00 residual 215 = small 110 + multi 105; sparse 111 +
  textlike 74 + alphabet 30.
- R6a (v1 tree, superseded): 4,176 (FIXED 125 / REGRESSED 88).
- Residual audit (sample): s00-n4096-alphabet (3780v3780B): sym
  tables differ 3 syms at IDENTICAL data cost (29,351) + maxlen 9
  + meta — R6-A4e tie-break class. Sparse residual (111) consistent
  with tie class (R5: same). Multi-block per-block walk open (R7).

## 7. REMAINING CLASSES + NEXT LEGS (rev R5 §7)

- R6-A4b (qm residue): r-s48-n255 gap-2 qm5 outlier; M==4 2D-rule
  (gap/zf thresholds fit on 22 samples — needs wider validation).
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

- Report: this file. Tooling (tmp/encbatt): qxfit/dbg/dump/dump2/
  anal/tab/show/pos/loss/qm/bin/np/tree/tree2/joint/marg/val/reg/
  idv.py + qxcache/ (89) + qxcache2/ (190 flips) + mbis1.py.
  Probes: tmp/portrepo/probe-r4/probe_qtot/qx.c.
- Battery: `tmp/portrepo/results/encbatt-r6/` (v1: 4,176, kept) +
  `results/encbatt-r6b/` (v3 FINAL: 4,036).
