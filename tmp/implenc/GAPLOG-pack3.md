# GAPLOG-pack3 — encoder PACKER-R3: Q9-QUERY-DRAFT + H-GATE-WALLCHECK + DISTINGUISHER-RIG

Owner: enc-pack3. Scope: query draft + H-gate wallcheck +
distinguisher rig. No enc edit (6356 frozen), no commits.
Priors frozen: pack2 (8/8 oracles GREEN zero-fail, PRECEDENCE
AMBIGUOUS A-vs-B + distinguisher spec'd, T5 HELD H1/H2/H3).
Wall: sibling ONLY. Reads: SPECFINAL-v2 S5.5 (L569-581) +
S5.6 (L583-598) + S3.12 (L367-373) + GAPLOG-pack2 + GAPLOG-
pack1 + own enc oracle sigs/bodies (L6144-6174, in-wall).
FORBIDDEN: main project (no contact, no requests), evidence,
all other lanes/pins/rounds.

## Task 1 — Q9-DRAFT (FLUSHED)

- Filed: `tmp/queryprobe/q9/Q9-REQUEST.md` (new dir q9/).
- Leg (a) precedence distinguisher, 13 encodes: full sweep
  n=1..10 all-'A' (a01-a10; a05=canonical 5x'A', a01/a10
  edges) + symbol control a11 (5x00) + controls c11 (n=11
  alleq -> REPEAT both) + c05 (n=5 'ABCDE' -> RAW both).
  Pred: A=REPEAT(1) all a-vectors; B=RAW(0) all a-vectors.
  Decision rule incl split=>NEITHER (re-scope, no flip).
- Leg (b) T5 pads, 4 encodes: b1 canonical n=51 u=44
  (01..2C + 01..07 repeats; seven-x2 + thirty-seven-x1
  profile, hex pinned) + b2 reversed-multiset + b3/b4
  skewed-x8 profile (order variants). Pred: spec-HUF(2)
  all; rollback iff bits>=408 (margin = the data wanted).
  Asks: mode tag, bit-cost/rollback flag, FULL bytes incl
  Q00/R02 pads, len[44] golden (b1 canonical + b3 second).
- Leg (c) T1/T5 COUNT-REPLAY, 4 encodes + 2 provisions:
  c1-c4 n=11/12/13/14 mixed (Test4-range; pred byte-mode
  spec-HUF both readings; tok-mode reported to pin Test4
  "11-13 RAW" as tok-domain vs byte-domain) + P-T1 /
  P-T5 oracle-side canonical golden provisions (T1 input
  undefined in-wall; P-T5 cross-checks b1-shape).
- Budget: 21 encodes + provisions vs cap 60. HEADROOM 39
  reserved (re-runs, b2/b4 lengths, split follow-up).
- ## VERDICT (Task 1): Q9-REQUEST filed, 3 legs, 21/60.

## Task 2 — H-GATE-WALLCHECK (FLUSHED)

- H1 (golden len[44]?): NOT in-wall. Bounded hunt over
  in-wall text (implenc/GAPLOG-*.md + SPECFINAL-v2) for
  len[44]/u=44/T5-freq/golden-44 hits ONLY need-
  references (pack2 H1-shape L72-73/L95, pack1 T5-HELD
  L189, spec T5-case L574, u31 pin L49) — zero length
  vectors, zero T5 freq profiles anywhere. No golden to
  reuse; writing a textbook package-merge still barred
  (pack2 BLOCK #1, fake-optimal risk). => Q9-leg: leg
  (b) asks oracle len[44] for b1-canonical (+ b3 second
  profile); P-T5 provision cross-checks profile identity.
  ## HELD (H1): pending Q9 leg-(b) lengths.
- H2 (seam: buffer identity / stale-window / restore
  point): spec-text-only PARTIAL answer; remainder
  HELD-shape. Text pins WHAT: speculative HUF write +
  rollback iff bits>=8n with "bitcounts restored, bytes
  stale-overwritten" (S5.5 L571-572); "residue PROVEN in
  output pads (counts-restored / bytes-kept, residue
  survives into pads)" (S5.5 L575-576); "RAW path MUST
  save/restore recents; encoder restores on RAW
  fallback" (S3.12 L370-371). Text does NOT pin WHICH:
  speculative-buffer identity (whose bytes), stale-byte
  window -> pad-position map, exact restore point in
  encode sequence. No in-wall text beyond this (read
  allow-list exhausted; no further spec grind
  authorized). => HELD-shape stands: H2 unblocks on Q9
  leg-(b) FULL pad bytes (empirical residue map: which
  stale bytes land in which Q00/R02 positions) + P-T5
  golden. ## HELD (H2): WHAT from text, WHICH from Q9.
- H3 (oracle legs): FOLDED into Q9-REQUEST — leg (a)
  precedence ruling, leg (b) T5 pads + len[44], leg (c)
  T1/T5 COUNT-REPLAY goldens + Test4-domain pin. No
  separate H3 leg file; Q9-REQUEST §VERDICT maps each
  answer to its unblock (oracle flip-or-keep, H1/H2
  data, P4 merge-battery byte-ident). Resolved-as-
  filed; answers pending oracle run.
  ## VERDICT (H3): filed in Q9-REQUEST, 21/60 budget.
- ## VERDICT (Task 2): H1 HELD->Q9(b), H2 WHAT-text /
  WHICH-Q9(b), H3 filed-in-Q9.

## Task 3 — DISTINGUISHER-RIG (FLUSHED)

- Coded: `tmp/implenc/tmp/run_q9ab.c` (throwaway runner,
  enc untouched) + `enc_q9.o` + `run_q9ab` binary (rerun
  state, uncommitted). Extern-declares `lzmesh_pack1_mode`
  only; 13-row leg-(a) table (name/n/alleq/predA/predB);
  `q9_answer[13]` fill-on-return (0xFF=UNANSWERED).
- Behavior: per-vector oracle-vs-predA/predB print +
  current-oracle tally (expect 13/13 A: oracle encodes
  Reading A pending ruling) + RULING line: PENDING (n/13
  unanswered) / A (keep L6148 order, assert overlap) / B
  (flip L6148/L6150, assert overlap) / NEITHER (split;
  re-scope, no flip) / SUITE-FAULT (control mismatch).
- Proof: `cc -std=c11 -Wall -Wextra` CLEAN zero warnings;
  live run PENDING 13/13 exit 0, oracle matchA=13/13
  matchB=2/13 as expected. All 4 terminal paths
  exercised via filled-answer copies (A/B/NEITHER/
  SUITE-FAULT all print correct RULING; copies removed
  after). enc still 6356 lines (wc verified).
- ## VERDICT (Task 3): rig ready, consumes Q9 on return.

## VERDICT-line (pack3)

- Q9-REQUEST filed (tmp/queryprobe/q9/): legs (a)=13 (b)=4
  (c)=4+2prov; 21/60 encodes, HEADROOM 39.
- H-gate: H1 HELD pending Q9(b) len[44]; H2 WHAT from
  spec text (counts-restored/bytes-stale/residue-in-pads/
  recents-save-restore), WHICH pending Q9(b) pad bytes;
  H3 filed-in-Q9, answers pending.
- Rig ready: run_q9ab PENDING 13/13, 4/4 ruling paths
  proven, enc 6356 untouched, -Wall -Wextra clean.
- Gaps owed: Q9 answers (a/b/c); then oracle flip-or-
  keep + overlap assert; H1 golden profile; H2 residue
  map; T1/T5 COUNT-REPLAY goldens; P4 merge-battery
  byte-ident legs. No commits this round.
- ## VERDICT (pack3): Q9 filed, H-gate checked, rig
  ready; all T5/precedence progress now gated on Q9.
