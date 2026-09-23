# GAPLOG-pack4 — encoder PACKER-R4: Q9-CONSUME + Q10-DESIGN + TEST4-RESCOPE + H-GATE

Owner: enc-pack4. Scope: consume Q9 + design Q10 + rescope Test4 +
H-gate update. No enc edit, no commits.
Priors frozen: pack3 (Q9 filed 21/60, rig run_q9ab PENDING, H1/H2
HELD, H3 filed) + Q9-ANSWERS (24/24 container-RAW, oracle
e01, c11 level-probe byte-identical x4).
Wall: sibling ONLY. Reads: Q9-ANSWERS + Q9-REQUEST + SPECFINAL-v2
S5.5 (L569-581) + S5.6 (L583-598) + S3.12 (L367-373) +
GAPLOG-pack2 + GAPLOG-pack3. FORBIDDEN: main project, evidence,
all other lanes/rounds/pins. No read grant on enc/rig this
round -> zero edits there; rig changes filed as patch-spec.

## Task 1 — Q9-CONSUME (FLUSHED)

- Leg (a) precedence: 13 + 3 fault-probe. ALL container-RAW
  (outlen n+6, tag 00, verbatim + END, rt-ok). c11 control
  (n=11 alleq) MISSED under both readings (pred REPEAT) ->
  per request decision rule NO ruling. c05 control PASS.
  Precedence (S5.5 alleq-gate vs n<=10 floor order) still
  AMBIGUOUS. No split (unanimous RAW) -> shared assumption
  (n=11 alleq yields byte-visible REPEAT) refuted at
  container layer.
- Leg (b) T5 pads: 4 encodes, ALL container-RAW (outlen 57).
  Pads NOT pinned (no lanes, no Q00/R02 residue). Rollback
  taken/not NOT distinguishable in-wall. len[44] NOT
  provisionable (no HUF bytes emitted). b1 bytes = PROPOSED
  P-T5 only (conditional on oracle-suite T5 == b1 shape).
- Leg (c) T1/T5 replay: c1..c4 (n=11..14 mixed) ALL
  container-RAW. Byte-HUF predictions AS CONTAINER-LAYER
  CLAIMS refuted -> Test4 re-scope (Task 3). Tok-domain
  reading NOT confirmed either (no HUF bytes, no tok counts
  observable). P-T1 NOT provisionable (T1 canonical input
  undefined in-wall).
- MASKING RULE (new pin): container-RAW-store for n<=51 at
  alg e01 regardless of content (alleq 1..11, mixed 5/11..14,
  T5-shape n=51 u=44 x4 arrangements). Level qualifier: e01
  canonical full level (e00 excluded as fast-level outlier
  per rig README; e01 reproduces S3.13 spec bytes -- Q9
  header). Level-independence proven ONLY at n=11 (c11 @
  e00/e01/e05/e09 byte-identical sha12 fe0aad9aa6c8).
  Upper edge UNBRACKETED: 51 < N* <= ? (owed to Q10 leg d).
- Budget consumed: 24/60. Headroom into Q10: Q10 is a new
  request; cap 60 applies per-request per Q9 precedent --
  Q10 files 30, see Task 2.
- ## VERDICT (Task 1): Q9 consumed. Precedence AMBIGUOUS-
  standing; pads unpinned; byte-HUF container-claims
  refuted; masking rule n<=51 RAW-store @e01 recorded.

## Task 2 — Q10-DESIGN (FLUSHED)

- Filed: `tmp/queryprobe/q10/Q10-REQUEST.md` (new dir q10/).
- Leg (d) alleq boundary hunt, 17 encodes: alleq 0x41 n in
  {12,14,16,18,20,22,24,26,28,30,32,40,48,56,64} + 0x00
  controls x{16,48}. Forces COMP by scale (REPEAT cheapest
  token cost; fixed framing amortizes). Yields N* (Q9
  already implies N*>11) + first-COMP golden + Cmin. A/B
  identical (token REPEAT both). Cmin>16 proves precedence
  moot at container layer.
- Leg (e) T5-shape at scale, 6 encodes + len[44] x2: b1
  x{2,4,10} (e1..e3) + b3 x10 skewed (e4) + repeats-first
  (e5) + reversed (e6); u=44 fixed, n scales. Forces HUF
  emission (fixed table + n*H payload beats n+6). Yields
  H1 len[44] (e3 canonical + e4 skewed) + H2 pad map +
  rollback margins (two H values). A/B identical
  (spec-HUF both).
- Leg (f) periodic at scale, 4 encodes: 'AB'x256, 'ABCD'
  x128, 00..0F x32, A-x256+B-x256 (n=512). Forces COMP via
  match/literal structure; yields tok-mode-at-scale data.
  A/B identical (COMP expected all four).
- Leg (g) high-entropy control, 3 encodes, expect RAW:
  00..FF x2 (n=512), x8 (n=2048), 512 LCG bytes (seed 1,
  bits 23..16). Negative control: stays RAW iff framing
  size-driven; any COMP falsifies size-driven selection.
  A/B identical.
- Budget: 30 encodes + provisions vs cap 60. HEADROOM 30
  (N* refine, analog lengths, level probe, re-runs).
- ## VERDICT (Task 2): Q10-REQUEST filed, 4 legs, 30/60.
  All legs A/B-identical by construction (n>10 or alleq
  n>=12); precedence resolves via mootness proof, not a
  flip.

## Task 3 — TEST4-RESCOPE (FLUSHED)

- Rule applied (Q9-REQUEST leg-c rule): byte-RAW outputs
  REFUTE byte oracle AS CONTAINER-LAYER CLAIMS -> Test4
  re-scoped to container-layer expectations. Token-layer
  spec-HUF/REPEAT predictions STAND as token-layer claims
  (unrefuted -- no token bytes emitted to contradict them);
  they just cannot be asserted at container layer for
  n<=51.
- Test4-C (container layer, assert NOW; Q9 goldens):
  T4-C1 mixed n=11..14 (c1..c4 vectors) -> container-RAW,
  tag 00, outlen n+6, verbatim + END, rt-ok. sha12: c1
  964cf09b776a, c2 24b3c7d561d4, c3 46dd1411705b, c4
  641daaa3e08c.
  T4-C2 T5-shape n=51 u=44 (b1..b4) -> container-RAW outlen
  57, rt-ok. sha12: b1 54e3d4614810, b2 4e58eb797786, b3
  f80b878bafe9, b4 48c80dd8b436.
  T4-C3 alleq n=1..11 (a01..a10 + c11; a11 0x00 symbol twin
  of a05) -> container-RAW outlen n+6, rt-ok.
  Level qualifier all T4-C: e01 canonical; c11
  level-independence spot (e00/e01/e05/e09 byte-identical).
- Test4-T (token layer, HELD pending Q10): spec-HUF /
  REPEAT / rollback / pad assertions apply ONLY to
  COMP-framed vectors (Q10 legs d/e/f). Filed as shape,
  not asserts: mode tags + rollback flag + FULL pad bytes
  + len[44] per Q10-REQUEST returns. Test4-T asserts get
  written when Q10 answers land.
- Test4-N (boundary, OWED to Q10 leg d): alleq flip N* --
  n<N* alleq -> RAW, n>=N* alleq -> COMP; assert exact N*
  + Cmin once pinned. Q9 already constrains N*>11.
- Oracle update: NONE. enc untouched (last known 6356 per
  pack3; no read grant this round so no line re-verify --
  zero edits made). Rationale: byte-oracle token-layer
  predictions unrefuted; only container-layer test
  expectations changed, and those live in selftest text,
  not oracle order.
- Rig update (PATCH-SPEC for runner owner; NOT applied --
  no read grant on run_q9ab.c): (i) leg-(a) table gains
  container-kind expectation column (all 13 expect
  container-RAW per T4-C3; fill from Q9-ANSWERS kind/mode
  columns); (ii) RULING line gains MOOT outcome: if all 13
  container-RAW, print MOOT-container-layer (A-vs-B
  unobservable in bytes; token-layer ruling needs
  oracle-internal mode tags, still PENDING); keep
  A/B/NEITHER/SUITE-FAULT paths for a future internal-tag
  provision; (iii) add T4-C1/C2 rows (c1..c4, b1..b4
  sha12/outlen above) as container-golden checks.
- ## VERDICT (Task 3): Test4 rescoped (Test4-C asserts now,
  Test4-T held for Q10 COMP vectors, Test4-N owed to leg
  d). enc untouched; rig patch-spec filed, not applied.

## Task 4 — H-GATE update post-Q9 (FLUSHED)

- H1 (golden len[44]): still HELD. No HUF bytes emitted in
  Q9 (all RAW) -> no lengths observable. Unblock path
  REFINED: Q10 leg (e) e3-canonical + e4-skewed len[44]
  provisions (COMP-framed u=44 at n=510).
- H2 (seam: buffer identity / stale-window / restore
  point): still WHAT-text / WHICH-HELD. WHAT stands (S5.5
  counts-restored/bytes-stale/residue-in-pads + S3.12
  recents-save-restore). WHICH unblocks on first COMP pad
  bytes: Q10 leg (d) first-COMP + leg (e) T5-scale pads.
- H3 (oracle legs): Q9-CONSUMED (negative answers recorded
  above). H3-now = Q10 filed 30/60, answers pending:
  (d) N*/Cmin/golden, (e) H1+H2 data, (f) tok-at-scale,
  (g) size-driven confirm/falsify.
- Precedence: AMBIGUOUS-standing + MOOT-FOR-BYTES (pending
  Cmin proof). Q9 shows container-RAW for the full overlap
  set (alleq n=1..10) + n=11 alleq + mixed controls ->
  A-vs-B has NO byte-visible consequence at container
  layer for n<=11. Proof completes when Q10(d) measures
  Cmin>16 (then no n<=10 input can go COMP). Oracle order
  stays as-is (A) + comment owed. Token-layer A-vs-B
  would need oracle-internal mode tags (optional; byte-
  ident needs nothing).
- ## VERDICT (Task 4): H1/H2 HELD with refined Q10 unblock
  paths; H3 = Q10 pending; precedence moot-for-bytes
  pending Cmin>16.

## VERDICT-line (pack4)

- Q9 consumed: masking rule n<=51 RAW-store @e01 (level-
  independence only at n=11); precedence AMBIGUOUS; pads
  unpinned; byte-HUF container-claims refuted. 24 spent.
- Q10 filed (tmp/queryprobe/q10/): legs (d)=17 (e)=6+2prov
  (f)=4 (g)=3; 30/60 encodes, HEADROOM 30. All legs
  A/B-identical by construction.
- Test4 rescoped: Test4-C asserts now (Q9 goldens),
  Test4-T held for Q10 COMP vectors, Test4-N owed to leg
  (d). enc untouched; rig patch-spec filed, not applied.
- H-gate: H1/H2 HELD (Q10 unblock paths), H3 Q10-pending,
  precedence moot-for-bytes pending Cmin>16.
- Gaps owed: Q10 answers (d/e/f/g); N* + Cmin; len[44]
  (e3/e4); first-COMP pad maps; T1 canonical (still
  undefined in-wall); rollback margins; optional
  oracle-internal token mode tags. No commits this round.
- ## VERDICT (pack4): Q9 folded, Q10 filed, Test4
  re-scoped, H-gate updated; all progress now gated on
  Q10.
