# HINT-P14-STRUCT (p14-memo, parse-scale structural — S1 build-fusion + S2 chain-census)

BUILDS ON: ANSWER-p10-tabinit-1 (6-parse backlog — this is its
grandchild) + LANE-P11-PROBE (P11-A census: 3 builds->2, 67%/92%
parses killed, x1.42-1.48 enc) + HINT-P13-SPANFUSE2 (store-side now
CLOSED, see ANSWER-p14-f2sites-1) + HINT-P13-PACK2 (pack-side owned
by p14-s3huff, FIRST slot — do not touch). Refs enc.c @12c845b0
(read first-hand, this worktree). Wall: own source + committed
beds. No Air, no port/.

## S0. GAP + THESIS (numbers first)

Gap (README @12c845b0, Air n35 SEP, Apple pipe-floor understates):
text-enc L1/L5/L9 +78/+125/+314%, mixed L5/L9 +26/+138%. 5 cells.
Thesis: micro era over (store-side ledger 0 shipped, 5 closed:
D5a bankrupt -17.7%, F1 dead 0/918032, F2 V1/V2 killed + V3
mechanism-dead, F3 moot, F4 closed). Remaining duplication is
BUILD-level: every kept u37 encode pays 2 full u37_builds (probe
:17895 + emit :17914); the probe's front-half (parse+F1+split+
tables) is thrown away. P11-A killed the re-want (3 builds->2).
S1 kills probe-vs-emit duplication (2 fronts->1). S2 sizes the
want-chain decline tax (~5-10% derived, bed-first).

## S1. P11-B: WANT/EMIT BUILD FUSION (headline, +35-45% DERIVED)

Mech: u37_want = u37_build(dst=NULL) (:17895); u37_emit =
u37_build(dst) (:17914). Front (tables :17185-17213, parse :17214,
F1 :17268-17395 incl up to 2 re-parses :17326, split :17247) is
deterministic in (src,size,level) [fixpoint comment :17264-17267;
P11 purity precedent]. Probe-front takes == emit-front takes BY
CONSTRUCTION. Design: probe copies takes at success points; emit
resumes tail at h3_multi-entry :17414, skipping front.
- Stash point P1: h3_multi-entry :17412-17418. Resume inputs:
  toks/ntok/h3b/h3n/src/size/level + emit's own fresh stream bufs
  (malloc'd as today). Everything downstream recomputed identically.
- Copies: h3b (h3n x 40B, trivial) at P1 pre-call (h3b is freed at
  :17418 on ALL paths, so success-point copy is impossible; decline
  waste ~= 1KB + 1 malloc, negligible); toks (ntok x 20B; struct
  :10629-10635) LAZY at success points only — multi-emit :17419-17423
  and single :17777 (need set, pre-copy-tail; probe never fails
  post-need via :17778-17779). Decline paths copy no toks.
- Pristine proof (own-source audit): h3_multi/h3_probe/f1_rescue
  take const toks (:16843-16844, :16220-16222, :16818-16826 —
  bed MUST verify no cast-away); streams/suffix/gates read toks
  read-only (:17470-17550, :17646-17654); F1 paths restore
  toks0->toks (:17432-17434, :17440-17443); tail touches
  head/prev/big/small/vis ONLY in out:-free (audited :17412-17886).
- Probe tail(NULL) 100% UNTOUCHED => verdict identical guaranteed;
  emit tail inputs identical => bytes identical. FULL+holdout+fresh
  0 NEW doubles as proof; +1 ASAN battery (no-table-read proof).
- Plumbing: new statics (want_stash/emit_stash or build_split/
  resume); public u37_want/emit keep signatures (all callers
  in-file :1506/:1652/:1662/:1808/:1817/:1939, zero external —
  grep-verified). Stash escapes p11_arm via out-param (heap,
  same-call handoff, thread-safe, freed by emit). ~40 lines.
- D5a-compat: O(1) branches/encode added, O(M) work removed =
  branch-NEUTRAL class (D5a killed per-STORE branches; N/A here).
- h3_multi NULL-contract verified: measure loop, then
  `if (dst == NULL) return need;` :16934-16936. Probe behavior kept.
- Ceiling (DERIVED from W8 re-profile, bed-first): parse 38/33 +
  catchup 29/25 tx/mx (P13-SPANFUSE2 S0, both builds) => halving
  fronts ~= -30% enc => +35-45% on kept-u37 cells. Table
  malloc/memset halved on top (L9-hb21 big = 8MB/build). Covers
  ALL 5 gap cells (P11 census: bench large = u37 at L1/L5/L9
  text/mixed). vs gaps: mixed-L5 +26% could FLIP (no-claim, still
  progress); text-L1 +78% halves; text-L9 +314% -1/4 (log).
  L0/zeros untouched (0 builds — negative controls hold).
- FIRST bed: emit-front share via timers (expect 50-65% of B_full)
  + ntok dist (stash volume) + FULL decline-rate (confirm ~0 waste).

## S1-EXT (piggyback beds, not headlines)

- E1 est-stash: f2_est_total (:13622: 4-stream Huffman-length solve
  + packphase) runs 1x/build x 2 builds. Inputs all-const,
  deterministic => stash est_total, emit skips. BED est share (no
  profile split exists — NO number claimed).
- E3 decline-stash (1 bit): want-via-u36-fallback (:17899-17901)
  ==> emit re-runs declining build (:17914->0) then u36_emit — full
  front WASTED. Stash decline ==> emit skips straight to u36_emit.
  BED fallback rate on FULL (expect small-cell-only; gap value TBD).
- E2 d1-stash: PARKED (d1 n<=62 only :1489; front trivial;
  complexity > gain). Cite, don't chase.

## S2. WANT-CHAIN DECLINE CENSUS (secondary, bed-only first)

Mech: p11_arm runs ~14 wants before u37_19 fires at L1 (:1768-1819);
each decliner = O(n) scans. Chain share DERIVED ~5-10% of post-P11
enc (from P11-A x1.42-1.48: C ~= 0.1-0.35B; sensitive — range, not
point; arithmetic in LANE-P14-MEMO). Realistic capture +3-5%.
Bench-cheap already: u35/u35m NCAP-decline (16393 < 128K, :8777,
u35m_prepare cap) — bench-irrelevant. Suspects: u35m6_want IN range
(16393 < n <= 1M :10447-10451; is_run + p12 + p18 + fresh6 +
h6-plan loop :10441-10470+) is #1 at L1; e2_single_outlier FULL
scan (:1771); shape-chain u12..u33 (mostly early-exit on text —
VERIFY, don't assume).
- Bed (NO design until numbers): per-want decline-stage + cycle
  timers on 5 gap cells; chain-vs-build split. GREEN iff chain
  >=10% AND one want >=3%.
- Designs IF green: (a) memoize pure sub-verdicts (is_run/p12/p18/
  e2-outlier — P11-A purity argument, same (src,size)); (b) fuse
  scans (one pass, many verdicts); (c) cert-cascade (prove
  no-run+no-periodic ==> rep-chain wants decline — per-want
  fire-condition audit, byte-proof each). ORDER a->b->c. NO reorder
  (order is semantic — first-fire wins).
- Rider: resolves PACK2-B6 anomaly (u35_lengths 63.7% tx-e00 — e00
  = L0 no-claim; census shows whether lengths-mass exists on gap
  cells; don't lead there).

## S3. PARKED (cite, don't chase)

- F1-conv-predict: front-internal; S1a halves its count; skip-conv
  is byte-risky (takes ==> bytes). PARK.
- qlink-removal (D5d 0/319600 walks, 3.3M writes/enc): traffic-only
  ~1-2%; removal needs MECHANISM proof (census != proof over all
  inputs). Follow-up lane, not struct. PARK.
- align-bed (+2.4-2.7% SEP layout hint, ANSWER-p12-stores-1): small,
  needs takes-proof design. PARK.
- n==2 analytic (PACK2 B4), s3_huff/rank/PM: sibling p14-s3huff's.
  DON'T TOUCH (rank SHIPPED p13).
- L5 g6-fuse / all store-side: CLOSED, see ANSWER-p14-f2sites-1.
  DON'T TOUCH.

## ORDER (for p14-struct, THIRD slot)

1. S1 bed: emit-front timers + ntok + decline-rate (1 bed).
2. S1a implement (~40 lines) => FULL+holdout+fresh 0 NEW + ASAN
   => Air A/B (byte gate doubles as takes-correctness proof: any
   NEW = stash bug, not a bed).
3. E1/E3 piggyback beds on the S1 rig (est timers, fallback rate).
4. S2 chain census (per-want timers, 5 cells) => green/park w/ data.
Expectation: S1a +35-45% kept-u37 (derived); E1 +? (bed); S2
+3-5% iff green; S3 0 (parked).
