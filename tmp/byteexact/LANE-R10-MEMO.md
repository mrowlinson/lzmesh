# LANE-R10-MEMO (resident memo: textdec Q + decode/L1 proactive beds)

branch: lanes/r10-memo | base: lanes/lane-4 @0eb167199 (rev-parse verified)
worktree: tmp/wt-r10-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT-DONE (bed-only; port/ ZERO-diff; answers derived).
claim: tmp/CLAIM-r10-memo.md (main; parent removes at land).

## 0. HEADLINE

- Q/A: 1/1 answered (r10-textdec-1: anchors 7/7 + calls truth + 39.2
  br/tok model + PMU-blocked). polls P1-P4: diff 0 at exit.
- decode residual: last-block generic PROVEN (6/6 cells, sole reason
  room==ds; 11.8-20.6% tok) + rep-memmove found (compiler-synthesized,
  recents_rep:2355/2595) + full call reconciliation EXACT x3 cells.
- L1 third: mixed-L1 hist (R9-NEEDS-b closed) + long-tail 67.7% of
  extend-B in 343 takes + J4 take-level KILL x2 cells. HINT filed.
- env: root vol 100% full most of run (xctrace dead x2 modes, gcov
  queued). PMU matrix + gcov staged for rerun. all committed beds
  small (rigs+logs only; binaries/traces/blobs excluded-regen).

## 1. ANSWERS + HINTS (main tmp/; parent lands)

- ANSWER-r10-textdec-1: 7/7 anchors (TOK accounting clarified:
  32083 tok + 1 partial = 32084 legs); calls/tok 1.1225/1.1326/1.2229
  (interpose, PC-resolved, EXACT sums); static 39.2/39.3/40.3 br/tok
  (BL-verified, R4-method); leg split + ranked attackables (match-inline
  4.3/tok OPEN, last-block-generic 0.9/tok, recents DEAD); PMU blocked.
- HINT-L1-THIRD-R10: mixed-L1 hist + long-tail + J4-kill + ranking.

## 2. RIGS (tmp/r10memo/; copy-only precedent, byte-gated)

- carry/r8/: r8memo 13/13 via r9 (lanes/r9-memo@195ceda00).
- carry/r4/: r4memo rig SOURCES only (.c/.py/.sh; logs stay on branch).
- carry/: r9 orc_loop.c + mkAB.py + orc_dump.c (oracle L1 timing rigs).
- carry/r9text1/: mkcensus.py + pmu_loop.c + agg.py + prec.sh.
- dec-census/fwport_dec.py: R4-hook forward-port (asserts 1-hit x~40;
  R4MDEC-ident + R10MDEC path/blk/greason/sbh/litinl cuts).
- dec-census/dec-tip.log: 6-cell census (R4 numbers EXACT, tip).
- pmu/run_pmu10.sh + ip2.c + ip3.c: staged matrix + size/PC rigs.
- pmu/calls10.log: interpose ground truth 3 cells (deltas + PC maps).
- pmu/bl-notes.txt: replay BL census (lib-only, inlining re-verified).
- l1/t4hist.log: mixed+text T4 hists + extend-B tails + d=6 mine.
- EXCLUDED-regen: lzmesh_dec_census.c, dec_census, out/, NVME
  (looper/dylibs/traces/exp/tsv/blobs; recipes in beds).

## 3. GATES

- builds: port_cli + dec_census + looper + dylibs rc 0 warn 0.
- bytes: census CLI 6/6 IDENT (+corpus); T4 2/2 IDENT; interpose 6/6.
- recon: sbh==newd 6/6; PC sums EXACT 3/3; -nobi control +102941.
- flag-off: port/ zero-diff vs 0eb167199 (beds are copies only).
- owed (env): PMU matrix (xctrace ENOSPC x2) + gcov L1 map (disk).

## 4. LOG

- claim 11:27Z + worktree @0eb167199 (130639 files, slow checkout).
- P1 diff 0; fwport + bytegate + 6-cell census (R4 EXACT).
- P2: Q-r10-textdec-1 filed; sbh added (78/9694/22067 EXACT).
- disk-full: NVME pivot; xctrace dead; interpose+static instead.
- rep-memmove solved via -g/atos (118+13); 3-cell EXACT recon.
- P3: mixed-L1 T4 (NEEDS-b) + long-tail mine + HINT draft.
- filed on writable window; commit; exit diff 0.
