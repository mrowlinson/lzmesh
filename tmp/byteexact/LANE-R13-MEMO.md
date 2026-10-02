# LANE-R13-MEMO (resident memo: tl1-Q + N5-priced + L0/tl1 drops)

branch: lanes/r13-memo | base: lanes/lane-4 @66d7320b6 (rev-parse verified)
worktree: tmp/wt-r13-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT (1 Q -> PRELIM+ADD1; N5 CLOSED-priced; 3 drops; 0 Air).
claim: none (local-only all wave; local-PMU mutex taken+released via bus).

## 0. HEADLINE

- Q/A 1/2: ANSWER-r13-tl1-1 PRELIM (SLA met) + ADD1 (FULL (b) + /11
  correction; rates stand, recon EXACT vs ANSWER-2). J4 PASS 8.9% /
  fires 0.42% / backext 0.1% / 0 outline calls (all inlined). H5-j4
  predicted-only ~2-4% -> +0.3-0.6% MARGINAL TRY (their bytes green).
- N5 CLOSED-priced (DROP-r13-memo-N5): H4-mixed = MEM-OP diet (mL1
  ld/st -4.3/-7.8%, mL5 -13/-17%, all agreement-gated) + taken -4/-9%;
  calls flat; cyc -4.9/-4.5% ~= Air +5.2/+5.8. slope-0 SUPERSEDED for
  mixed (holds only mem-neutral cuts). per-site attribution OPEN.
- drops 3: memo-l0res (their pricing corroborated EXACTLY + D1-exactness
  + rank DESC/DESC sign-check + blast + n-gate + bitc census) +
  memo-tl1 (pointers + g1-hist bed + N5 implication) + memo-N5.
- mutex: local-PMU collision found+fixed (concurrent xctrace corrupts
  COUNTS: identical-input r1/r2 +3.8%; rc=0 != valid; first-run corrupt;
  shared /Volumes/NVME/r13pmu w/ l0res): proposed l0res->memo->tl1,
  accepted (tl1 yielded), 18 quiet runs landed, PMU-DONE sent.
- port/ ZERO-diff. tmp/ ONLY (answers + drops + beds + lane).

## 1. POLLS (bus + queries every turn)

- bus UP 13:38; inbox memo drained to rc=2 each turn (2 dispatch hellos
  + Air-HOLD relay + stale Q1-WAITING (closed) + tl1-YIELDING).
- queries/: r13-tl1-1 only r13 Q (answered PRELIM+ADD1, diff 0 after).
  l0res/matrix/tl1 filed 0 Qs. drops read: all 4 (sec5).
- no STUCK filed (no 2-fail blockers; PMU collision solved via bus).

## 2. BEDS (tmp/r13memo/; copy-only precedent, byte-gated)

- n5/: 3 loopers (base/h123/h4 md5 41ec58b7/859286b6/2385588d, warn 0,
  bytes IDENT 9/9) + run_pmu13{b}.sh + opts/{call,branch,l1d,
  bottlenecks}.json + agg_enc.py + cells13b.csv (18 runs) + runs13b.log.
  first matrix (14 runs, cells13.csv) CORRUPT (contention), superseded.
- l0x/: sample_tip.py + agg_sample.py + atos_attr.py + 4 tip samples
  (7.2-7.5K stacks) + CENSUS-{mL0,tL0}.txt (compact gcov ranges).
- probe/: gdmp.py + census_extract.py + CENSUS-tL1.txt + J4/mx/skip/g1
  counts (in ANSWER/ADD1). gcov: union tip, ck recon EXACT all cells.
- excluded-regen: NVME bins/src/traces/XMLs/full-gcov (recipes in lane).
  NOTE: /Volumes/NVME/r13pmu shared w/ l0res (their trace+bench_regions
  left alone); memo used own cells13b.csv after collision found.

## 3. GATES

- builds: 5 loopers (base/h123/h4/tip/tip-g) + cov rc=0 warn 0.
- bytes: loopers IDENT 9/9; gcov ck == ANSWER-2 recon (bf3f/a38a/dd24,
  mL0 87875/tL0 138269); H4-vs-base m0/ck IDENT (diet exact).
- recon: BEST_Q 43758 / mx 43655 / links 0.82 / miss 20.9% / skip 9132 /
  T 34631 / NEW34524+REP102 / litfill 0.26 / LITF3 1084 / MS31 0 /
  tryq 4.0+6.0 / n1 256+26 / 0 declines -- ALL EXACT vs R12 beds.
- PMU agreement: br/taken/cyc/ld/st all r1b/r2b or x-window agreeing
  (<2.5%); misses REJECTED (sign flips, 8% same-binary scatter);
  first-run-of-window REJECTED (2x undercount).

## 4. CITATIONS (every drop/answer read)

- DROP-r13-l0res-pricing: USED (corroboration target EXACT; concur D1-D2
  PROCEED; dose consistent; sign-check + blast + gate added).
- DROP-tl1-bytes1: USED (H5-green cited; corruption rule adopted for N5).
- DROP-r13-matrix-1-matrix: USED (R12-CONFIRM eyeball + L0-off-top frame;
  ranking machinery ignored (matrix scope)).
- DROP-r13-matrix-2-pgo: USED (PGO-stack +12.2 = tL1 closer, cited).
- ANSWER-r12-h123-1/2: USED (denominators, recon targets, kill-lists).
- LANE-R12-{PARENT,H123,L0,MEMO} + L0-BEDS: USED (mechanism context).
- bus: dispatch Air-HOLD relay noted (memo local-only anyway); tl1
  YIELDING accepted (mutex order); l0res sent NO reply (mutex taken on
  quiet-xctrace + their-drop-landed evidence; stated in msg).

## 5. CARRIES (R13 land / R14)

1. N5 per-site mem-op attribution OPEN (spill-reduction suspected;
   needs per-site sample/PMU rig; R12-carry-3 class).
2. m1-eval clause ambiguity (gcov 4286 vs 37976): H5 Air A/B adjudicates
   (both bounds in price); 5-line census discriminates if needed.
3. g1-hist-4lane unowned (tl1 claim or memo-detail).
4. T2-fusion proof-read if tl1 wants it.
5. local-PMU mutex precedent: claim-file or dispatcher-owned lock for
   next wave (bus handshake worked but l0res never acked).
6. H5 Air numbers => memo model update (predicted-slope validation).

## 6. LOG

- station: worktree lanes/r13-memo @66d7320b6; bus-staged-then-dispatcher-
  owned; heartbeat every ~10 calls; inbox drained every turn.
- N5 rig: 3 loopers + 14-run matrix (corrupt) -> mutex msgs -> 18-run
  quiet re-run + mL5 ext -> N5 drop.
- Q1: gcov tL1 + disasm + nm -> PRELIM (SLA) -> tL1/mL0/tL0 gcov + /11
  fix + T2/g1 census -> ADD1 + 2 drops -> PMU-DONE.
- commit: this LANE + answers + drops + beds (below).
