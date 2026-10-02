# LANE-R11-MEMO (resident memo: r10-textdec-2 first + R11 mailbox)

branch: lanes/r11-memo | base: lanes/lane-4 @4962f2277 (rev-parse verified)
worktree: tmp/wt-r11-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT-OPEN (JOB0 done; polling R11 Qs).
claim: tmp/CLAIM-r11-memo.md (main; parent removes at land).

## 0. HEADLINE

- JOB0 CLOSED: Q-r10-textdec-2 answered (post-patch PMU + per-path takes).
  PMU 30/30: dBr -13.5/-13.4/-12.8 (static -14.4 CONFIRM), dCalls
  -0.87/-0.86/-0.78 (static -1.0 CONFIRM w/ rounding note).
  census 12/12 IDENT: generic shares 11.79/12.82/20.55% (text),
  gen take<=16 99.8%+, last-token leg = match-site ROOMMATCH (all 6).
- Q/A: 1/1 (r10-textdec-2). R11 Qs: none yet. polls: P1 diff 0 (r11).
- port/ ZERO-diff (beds copy-only; build artifacts ignored, untracked).

## 1. ANSWERS + HINTS (main tmp/; parent lands)

- ANSWER-r10-textdec-2: PMU table (br/taken/calls/cyc/delivery/discarded
  new+base r1/r2) + static verdict (deltas CONFIRM; absolute static owes
  ~12 pedestal; -43% pct does not transfer, PMU -29%) + residual call
  decomposition (7623/dec, 5 PCs PC+4==BL, DWARF line 2687) + 6-cell
  per-path take tables + lastblock sizing (+0.94 holds) + TOK_SLOW label
  bug note. owed: NONE for Q2.

## 2. RIGS (tmp/r11memo/; copy-only precedent, byte-gated)

- pmu/dec_loop.c: R4-shape looper (via r10-textdec; links port sources).
- pmu/opts/*.json: P22 CPU-counter opts (branch/call/bottlenecks).
- pmu/agg_dec.py: MetricTable -> CSV (thread-filter dec_loop).
- pmu/run_pmu11.sh: matrix new-18 + base-12 (NVME P, watchdogs).
- pmu/cells11.csv + runs11.log: 30/30 evidence (4 kperf-voids refilled).
- pmu/ip/: ip1.c/ip2.c (r10 verbatim carry), ip3.c (+R11 teardown-freeze,
  documented), ip4.c (memset, R11 new).
- dec-census/mkdec11.py: mkdec10 + G take buckets + cap legs (29 anchors,
  DEC_SRC env; ran on dec-base.c 5fa2dea5 from r10-textdec branch).
- census/*.cnt: 12 exact-cap + n+1024 counts (6 cells x 2 caps).
- EXCLUDED-regen: bins (dec_loop11*, census11_cli, dylibs), traces/xmls,
  blobs/outs/refs, dec_census11.c (generated), NVME scratch (recipes in).

## 3. GATES

- builds: loopers new/base/-g rc 0 warn 0; dylibs x3 rc 0; census rc 0.
- bytes: census-vs-patched-port 12/12 IDENT; PMU loopers memcmp every rep.
- recon: TOK_G == gen-buckets+1 6/6; PC counts EXACT vs census 5/5;
  PMU-delta vs interpose-delta 1.4%; cross-mode cyc agree.
- flag-off: port/ tracked zero-diff (git status clean except -f beds).

## 4. LOG

- claim + worktree @4962f2277 (131573 files).
- PMU matrix 26/30 (kperf contention w/ r11-l1cont2 sibling) + retry 4/4.
- census mkdec11 (29/29 anchors) + lit/room legs (proves ROOMMATCH).
- interpose: ip3 teardown-freeze fix + lldb ASLR-off + DWARF PC resolve.
- filed ANSWER-r10-textdec-2; commit; resident poll continues.
