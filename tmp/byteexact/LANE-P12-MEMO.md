# LANE-P12-MEMO (p12-memo, research-only; base e89f3a11; ZERO port/src)

STYLE: caveman. wall: black-box + own-source + literature only. No Air compute.
NO port/ delta (verified: diff HEAD -- port/ empty at commit).

## 0. verdict

- Mailbox: 0 OPEN at open/mid/pre-commit polls (newest Q p10-tabinit-1
  already answered; no p12 questions filed). 0 answers filed.
- Memos: 2 HINT-P12 filed (PACK1, SPANFUSE), each BUILDING ON (not
  repeating) HINT-P9/P10/P11 + LANE-P11-WINS/PROBE beds.
- Web: 1 search + 1 fetch (package-merge O(nL) linear-merge, verified
  in page text + paper snippet).

## 1. new findings (theory + own-source @e89f3a11)

- PM theory: port full-sorts per PM level O(L·n log n); paper merges
  linear O(nL). sort->merge output-identical (total order, P2-bitio arg).
- 2x insertion->msort swaps (pm_sort base, rank_assign; distinct keys =
  unique permutation). 1x final-level quickselect.
- W8 binding probe designed: calls/site, n-dist, qq-rebuild, n==2 rate,
  tie mass (mixed 14-16% vs text 1-3% => calls scale w/ blocks).
- F1 cross-loop identical store: span big[s]=i always re-stored by
  win2 big[s]=i (same slot+value, last-writer pinned) — new bed, not
  covered by D5a-DEAD (intra-site). Overlap-range predicate sketched.
- F2 unfused sites: i5_direct + i5_span 3-load chains (C2 pattern left).
- F3 span heq3 evaluated up to 4x/i identical args (asm-first gate).
- Query side CLOSED except D5d full-battery census (still open).
- h3split/probe micros: realloc-growth, per-literal bounds hoist.

## 2. memos (tmp/hints/, literature + own-source shapes)

- HINT-P12-PACK1: T1 theory + T2 3 sort swaps + T3 W8 probe + T4 micros.
  Expect H2 30-60% of solve-self => 0.5-8% enc mixed, less text.
- HINT-P12-SPANFUSE: F1 cross-loop bed + F2 2 fuse sites + F3 CSE +
  F4 query-closed. Expect F1 0-5%, F2 1-3%, F3 0-2% e09.
- All takes-gated: FULL 0 NEW + holdout 0 NEW before timing.

## 3. files

- tmp/hints/HINT-P12-{PACK1,SPANFUSE}.md
- this file: tmp/byteexact/LANE-P12-MEMO.md
- all force-added (tmp/ ignored). port/ untouched.

## 4. APPLIED-HINTS

- none consumed as code (memo lane produces).
- HINT-P11-STORES extended (K1/K2 cited, D5a/D5b verdicts respected).
- HINT-P11-PARSE-NEON applied (no NEON anywhere; P2-closed cited).
- ANSWER-p10-tabinit-1 applied as method (bed-first routing in ORDERs).
- Evidence consumed: LANE-P11-WINS (re-profile + census1/2 + picks),
  LANE-P11-PROBE (P11-A fusion proof), HINT-P10-MF-L9 (F1/F2/F4),
  HINT-P10-TABINIT (Q2 bounds method), port/README ## Performance
  @e89f3a11 (gap numbers this wave targets).
- Mailbox: none (0 open all polls; Q/A diff 0).
