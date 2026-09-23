# GAPLOG-pack2 — encoder PACKER-R2: RUN + PRECEDENCE + SOLVER-ATTEMPT + FLUSH

Owner: enc-pack2. Scope: RUN pack1 oracles (no enc edit) + SPEC-v2
precedence ruling + T5 solver-attempt + verdict line. No commits.
Priors frozen: pack1 8 oracles + selftest_s55/s56/pack1 (enc 6356,
compiles clean) + u27-u32/terminator/S3.7/S3.8/S3.5/S3.3 as-is.
Wall: sibling ONLY. No main-project contact. No evidence. No other
lanes/pins/rounds.

## Task 1 — RUN pack1 oracles (FLUSHED)

- Build: `cc -std=c11 -Wall -Wextra -I tmp/portrepo/include -c
  tmp/implenc/lzmesh_enc.c` CLEAN, zero warnings; linked throwaway
  runner `tmp/implenc/tmp/run_pack2.c` (extern decls, per-oracle
  vectors mirroring selftest checks) against enc object unmodified.
- Per-oracle fail counts: mode=0 tokmode=0 rollback=0 pad0=0
  btab=0 padhi=0 padk=0 final=0.
- Aggregates: selftest_s55=0 selftest_s56=0 selftest_pack1=0.
  Runner exit 0.
- Zero behavior change: enc untouched (6356 lines before/after);
  runner + .o live in tmp/implenc/tmp/ (throwaway, uncommitted).
- ## VERDICT (Task 1): pack1 oracle RUN green 8/8 + 3/3 aggregates.

## Task 2 — PRECEDENCE alleq-vs-n<=10 (FLUSHED)

- RULING: AMBIGUOUS (SPEC-v2 text alone does not decide).
- Text (S5.5, L570-571): "Mode tests MUST be exact: 0->RAW;
  all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW". "MUST be exact"
  pins boundary exactness, NOT evaluation order — no "in this
  order" / "tested first" clause anywhere in L569-581.
- Overlap set: n in 1..10 AND all-equal (genuinely both rules
  apply). n=0 is NOT an overlap: "0->RAW" covers it fully and
  alleq over zero elements is vacuous, so pack1's mode(0,1)==RAW
  assert sets no positional precedent.
- Reading A (alleq wins): list-positional — earlier-listed rule
  decides first; n=5 alleq -> REPEAT. Current oracle encodes A
  (alleq gate L6148 before n<=10 gate L6150), but NO selftest
  asserts the overlap (pack1 HELD "order unasserted"), so Task-1
  green does not prejudice this ruling.
- Reading B (small wins): n<=10 is a cost floor (const73 header
  L576 can never amortize) dominating content; n=5 alleq -> RAW.
  Supported as rationale by tok-RAW at counts 10-13 (L572-573),
  but that is token-domain, not a mode-order statement.
- Supporting AMBIGUOUS: L579 OPEN "test4 lower edge 11..50
  unbisected" — small-n edges lack bisecting probes.
- Distinguisher: n in 1..10 all-equal vector (e.g. 5x'A', plus
  n=1 and n=10 edges): A -> REPEAT tag, B -> RAW tag. Controls:
  n=11 alleq -> REPEAT under both; n=5 mixed -> RAW under both.
- Owed: merge-battery oracle leg decides A-vs-B (byte-ident per
  S5.2); oracle code left as-is (A) pending that decision.

## Task 3 — SOLVER-ATTEMPT T5 (n=51 u=44 rollback) (FLUSHED: HELD)

- Paper-trace (no enc edit; reuse as-is only, tail-read wall kept):
  mode(51,0)=spec-HUF per RUN-verified oracle; rollback gate is
  bits>=408 (8*51) per rollback oracle (RUN green at 407/408/409).
- BLOCK #1 (solver): T5 bit-cost needs 44-symbol Huffman lengths
  (S3.7 package-merge). `lzmesh_pack1_solve` is a clean-fail STUB
  (pack1 Task-2 HELD: exact package-merge steps CR-owned, outside
  read-allow). Writing a textbook solver risks fake-optimal bytes
  (u31/u33 lesson: clean negative beats defect) — NOT written.
- BLOCK #2 (emission seam): rollback needs speculative HUF byte
  write + counts-restored/bytes-stale (S5.5 L571-576) + recents
  restore on RAW fallback (S3.12 L368-373 J/K/L) + residue-into-
  pads (S5.5.b L575-576). Pack1 has header/index/pad oracles but
  NO payload byte emission; u27-u32/terminator frozen + outside
  tail-read wall, so no sight-unseen wiring (wall + zero-behavior-
  change). STOP per brief.
- T5 NOT affected by Task-2 AMBIGUOUS (n=51>10, alleq=0 ->
  spec-HUF under both readings).
- HELD-shape (what input/bit unblocks):
  H1 solver: golden len[44] for T5 freq profile (maxlen<=10,
  Kraft==0x10000) OR CR S3.7 exact-step read grant.
  H2 seam: speculative-buffer identity + stale-byte window (which
  bytes survive into which pad positions) + S3.12 restore point.
  H3 oracle: merge-battery byte-ident legs + Q00/R02 pad vectors
  (S5.5 L580-581 gate: T1/T5 + pad vectors).
- ## HELD (Task 3): T5 stops at solver stub + emission seam; shape
  H1/H2/H3 above. No fake solver, no enc edit (still 6356).

## Task 4 — VERDICT-line (FLUSHED)

- P4-merge-battery status: ORACLE-gate GREEN (8/8 oracles +
  s55/s56/pack1 aggregates all 0, exit 0, enc 6356 untouched,
  -Wall -Wextra clean); SOLVER-gate HELD (stub + H1/H2/H3);
  PRECEDENCE-gate OWED (AMBIGUOUS A-vs-B, distinguisher spec'd
  Task 2, oracle leg decides). Tests pass; solver not done.
- PACK1-COUNT-REPLAY readiness: READY as validity checks
  (S3.7/S3.8/S3.5/S3.3 regions + oracles compile-clean, zero
  behavior change, lane-decode round-trip per pack1 P4 plan);
  byte-ident verdict awaits merge-battery oracle legs (H3) +
  A-vs-B ruling + T1/T5 + Q00/R02 pad vectors (S5.5 L580-581).
- u34-handoff: enc 6356 frozen; this log = state; throwaway
  runner + .o in tmp/implenc/tmp/ (rerun: cc ... && ./run_pack2,
  expect all-zero exit 0). Next owed: H1 golden len[44] or S3.7
  grant; H2 seam + S3.12 restore point; H3 oracle legs; A-vs-B
  distinguisher (5x'A', n=1/10 edges; controls n=11 alleq, n=5
  mixed). No commits this round.
- ## VERDICT (pack2): RUN green, precedence AMBIGUOUS-recorded,
  T5 HELD-shaped, merge-battery oracle-gate green / solver owed.
