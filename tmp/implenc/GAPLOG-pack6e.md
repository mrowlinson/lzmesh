# GAPLOG-pack6e — H2-FLAG ATOMIC: rollback-taken? + RULE-PAD1 on HUF vectors (FINAL)

Owner: enc-pack6e. Scope: H2-FLAG ONLY. No solver (rides next). No enc edit, no commits.
Priors frozen: pack5 (H2-clean PINNED / H2-rollback HELD, Test4-N asserted,
Test4-T COMP half asserted, precedence MOOT-PROVEN) + Q11-ANSWERS (18 encodes Final).
Wall: sibling ONLY. Reads: Q11-ANSWERS + SPECFINAL-v2 S5.5 (L569-581) +
S3.12 (L367-373) + GAPLOG-pack5. FORBIDDEN: main project, evidence, all
other lanes/rounds/pins, ALL .c.
DISCLOSURE: S5.6 lines visible incidentally in one read window (offset
spill); RULE-PAD1 used ONLY as already quoted in pack5 Task-2. Full S5.6
NOT consumed. No other spill.
Encodes spent: 0 (pure analysis). Runner: throwaway only.

## Task 1 — COUNT-REPLAY on 18/18 (GREEN)

- Runner: `tmp/implenc/tmp/run_pack6e_replay.py` (throwaway,
  uncommitted, no enc import; parses Q11-ANSWERS Appendix A ONLY).
  Result: 329/329 PASS, exit 0.
- Checks per COMP vector (17x): hexlen==out, tag, ds==n, bo/fo
  header echo, fo-replay (fo+10+1==out), tail-suffix, 11B tail,
  footer modes, m1m2m3m4 decode (u16le 3b/stream, pack5 map),
  footer tc/lc/litc/dc, END ff, body FULL-consistency, true
  body len == out-20. l2 (RAW): tag/ds/n+6/payload-len/END.
- Modes value map CONFIRMED on HUF vectors: m1: 2=HUF / 0=RAW(h6);
  m4: 0@dc=0 (empty->RAW gate) / 1@dc=1 (single->REPEAT); m3:
  1@lc=1 (j1 single->REPEAT), 0@lc 3-8, 2@lc=53 (h4); m2: 1@tc=1
  (single->REPEAT), 0@tc 6/8 (k1/k2), 2@tc 36/38 (h4/h5).
- ERRATUM Q11-BODY1 (to queryprobe owner): printed BODY drops the
  LAST body byte on ALL 17 COMP (BODY==FULL[9:-12], true body is
  FULL[9:-11] = out-20). FULL authoritative; tail parses exactly
  (modes+4counts+END, fo-replay green). No verdict depends on the
  carve. Lane work MUST use FULL[9:-11], never printed BODY.
  Dropped bytes: h1/h2/h3/h5/i1/i2/i3/i4/l1=32, h4/k1/k2=31,
  h6=08, j1=2e, j2=39, j3=40, k3=33.
- ERRATUM Q11-COUNT1 (to queryprobe owner): headline "17/18
  lit-HUF" vs enumerated+replayed 16/18 (m1=2 on
  h1-h5/i1-i4/j1-j3/k1-k3/l1 = 5+4+3+3+1 = 16; h6 m1=0, l2
  block-RAW; Q11's own sub-lists sum to 16). Brief's "17 HUF"
  inherits the headline. H2-rollback data = 16 HUF-bearing
  outputs, of which 14 dc=0 baselines (all but h4/h5).
- ## VERDICT (Task 1): 329/329 green FULL-authoritative; 2 Q11
  errata flagged (BODY carve, 17->16 count).

## Task 2 — ROLLBACK-TAKEN? (VERDICT)

- Rule (S5.5): speculative HUF write + rollback iff bits>=8n. Lit
  has NO count gate in S5.5 (gates are: empty->RAW, alleq->REPEAT,
  n<=10->RAW) -> lit-RAW at scale ⟹ rollback TAKEN, by elimination.
- h6 lit: m1=0 @litc=51, 51 verbatim NON-alleq lits (01 01 02 02
  ... 07 07 08..2c per Q11) -> none of the 3 direct gates apply
  (51>0, multi-distinct, 8*51=408 > 51+73=124) -> ROLLBACK TAKEN.
  Shape matches S5.5 Test4 multi-distinct arm (T5 n=51 u=44)
  EXACTLY (litc=51, u44-range values). SOLE taken case in Q11.
- 16 HUF lit (m1=2): speculative write KEPT -> rollback NOT taken.
- Tok/len small-count RAW (m2=0 @tc 6/8 k1/k2; m3=0 @lc 3-8):
  count-gate RAW per S5.5 tok tests (10-13 RAW / HUF at 14),
  NOT rollback. Q11 tc 6/8 ->RAW consistent (below edge); NO Q11
  tc in 9..35 -> (13,14] single-step edge unbracketed further
  (GAP g4). Clean pads predicted (extends H2-clean).
- Dist: m4=0 @dc=0 = empty->RAW direct (NOT rollback); m4=1 @dc=1
  = single->REPEAT. 14 dc=0 vectors = clean no-dist baselines.
- S3.12 recents: h6 rollback path obliges encoder save/restore on
  RAW fallback (S3.12); Q11 vectors single-block, tc=1/dc=1 on h6
  -> recents traffic minimal, cross-block/cross-RAW carry (S3.12
  b/c) UNOBSERVED here (noted, not owned).
- ## VERDICT (Task 2): rollback TAKEN exactly once (h6 lit,
  T5-shape); NOT taken on 16 HUF-kept lit, gate-RAW tok/len,
  empty-gate dist. Residue confirmation -> Task 4 gap.

## Task 3 — MARGINS

- Exact bit-margins (8*litc - C_lit) need lane bit-counts C ->
  GAP g1 (S3.3 lane-split grant / solver round). NOT computed.
- Byte proxies (SAVE = n+6-out, from green replay): h1 114, h2
  116, h3 116, h4 289, h5 196, h6 432, i1 101, i2 115, i3 127,
  i4 137, j1 38, j2 276, j3 597, k1 276, k2 217, k3 78, l1 103,
  l2 0 (RAW exact). Min HUF SAVE = j1 38B = 304 bits >> seed
  jitter 2B (h1/h2, i1/l1 pairs) -> all 16 emissions STABLE,
  nowhere near a keep/rollback flip at byte level.
- h6 near-tie HYPOTHESIS (estimate, NOT verdict): threshold
  8*51=408 bits; rough HUF cost ~275b payload (51 syms x ~5.4b)
  + ~120b table (~15B H1 estimate) ~= 395b -> within a hair of
  the threshold; byte-level tie 51B vs 51B. Observed rollback
  REQUIRES true cost >= 408. FALSIFIER for solver round: if
  h6 lit-C < 408, S5.5 bits-rule as stated BREAKS -> fall back
  to lit-count-gate theory.
- Rollback side single-sampled (h6 only) -> residue pattern
  unpinned (GAP g5).
- ## VERDICT (Task 3): keep-side margins wide (>=38B); h6 take-side
  plausibly near-tie (hypothesis + falsifier filed); exact
  bit-margins ride g1.

## Task 4 — RESIDUE-IN-PADS (PREDICTED, UNCONFIRMED)

- S5.5.b: counts-restored / bytes-kept -> stale speculative-HUF
  bytes survive into pads on the rollback path.
- h6 PREDICTED: stale bytes in/around lit-lane pads. Raw anchors
  (no lane parse attempted): body tail `...292a2b2cff2fffaa01000
  001207010000` + dropped byte 08 (true body end). Residue-vs-pad
  delineation needs lane split -> GAP g1.
- H2-clean EXTENDED by prediction: all non-rollback lanes (16 HUF
  vectors + gate-RAW streams) should show RULE-PAD1-exact pads;
  verify rides g1. Consistent with pack5 T5-pads precedent (zero
  stale window, zero residue on non-HUF paths).
- ## VERDICT (Task 4): residue predicted @h6 only; ZERO residue
  observable in-wall. Unconfirmed.

## Task 5 — RULE-PAD1 on HUF vectors (PREDICTIONS FILED, VERIFY RIDES NEXT)

- Rule (per pack5 Task-2 quote): padbit0 = 1 iff lane
  suffix-assigned ((distc>=8) OR (lane<distc)), else 0.
- dc=0 (14 vectors: all m1=2 except h4/h5): NO lane assignable ->
  padbit0 = 0 on EVERY k>0 lane. Falsifiable.
- dc=1 (h4/h5/h6): lane0 ONLY -> padbit0 = 1 iff lane0 (k>0).
- Hi bits: Q11 L00-path status unknown in-wall -> B-TAB vs
  zero-hi undetermined (GAP g1; needs full S5.6 grant, GAP g6).
- BLOCKED on lane split (S3.3, forbidden this round). Q11
  Appendix A gives no lane C/m/padbit returns; bodies alone
  insufficient without grammar. Use FULL[9:-11] carve (Task 1
  erratum) when the grant lands.
- ## VERDICT (Task 5): predictions filed (dc=0->all-zero,
  dc=1->lane0); full verify rides g1+g6.

## Gaps (owed, parent-side)

- g1: S3.3 lane-split grant -> exact bit-margins, h6 residue
  confirm, PAD1 full verify (16 HUF + h6). Biggest single
  unblock; bundles Tasks 3/4/5 remainders.
- g2: solver (symbolic len[44]) rides next per brief. Carries
  h6-C falsifier check (Task 3).
- g3: Q11 errata to queryprobe owner: BODY-carve -1B (17/17
  COMP); headline 17/18 -> 16/18 (lists+replay agree on 16).
- g4: tok (13,14] edge still single-sourced (S5.5); Q11 adds no
  tc in 9..35. Needs bisect round (parent owns queries).
- g5: h6 single-sample rollback; 2nd T5-shape vector would pin
  residue pattern (recommend, parent owns).
- g6: full S5.6 read grant for PAD1-verify round (L00-path hi-bit
  gate); S5.6.b replacement text NOT consumed this round.
- Test4 ledger: T4-C stands; Test4-N stands (N*=22/Cmin=23);
  Test4-T HUF half: rollback-taken/assertable @h6 (flag+counts),
  margins+residue still HELD on g1/g2.

## VERDICT-line (pack6e)

- H2-FLAG: rollback TAKEN exactly once (h6 lit, T5 n=51 u=44
  multi-distinct arm); NOT taken on 16 HUF-kept lit, gate-RAW
  tok/len, empty-gate dist. Residue predicted @h6, UNCONFIRMED.
- REPLAY: 329/329 green, 18/18 vectors, FULL-authoritative,
  `tmp/implenc/tmp/run_pack6e_replay.py`, exit 0, enc untouched.
- H2-clean extends by prediction to HUF vectors; H2-rollback has
  first data (h6 flag+counts), residue+margins HELD on g1/g2.
- Gaps owed: g1 lane split, g2 solver, g3 two Q11 errata, g4
  tok-edge bisect, g5 2nd rollback sample, g6 S5.6 grant.
- ## VERDICT (pack6e): H2-FLAG SET (h6-taken / 16-kept); margins
  proxied + falsifier filed; residue predicted; PAD1 predicted;
  all confirmations ride g1/g2. No commits (none allowed).
