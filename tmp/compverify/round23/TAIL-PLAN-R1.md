# TAIL-PLAN-R1 — R7-tail-reverify plan (compverify round23, PLAN ONLY)

Role: compverify planner. BIG: R7-TAIL-REVERIFY-PLAN.
Gate: u7-fix (P0-R7R1 owner-lane fix) gates the run — this file is PLAN ONLY,
no run authorized until fix lands + freeze recorded.
Wall: sibling ONLY. No commits. Zero contact with `/Users/mrowlinson/Projects/LZMESH/`,
evidence, or any lane/round outside read-allow.

## Sources (read-allow) + provenance flags

- `tmp/compverify/round7/`: DIVERGENCE-R7.md + RUN-R7.md **ENOENT** (dir listed,
  22 entries, neither file present). Per brief: R7 substance used SECOND-HAND
  (flagged SH below) from brief inline record + REFRESH28-NOTES.md (direct).
- `tmp/verdict/REFRESH28-NOTES.md`: read direct FULL. Blocker-1 = P0-fix +
  R7-tail-reverify. R7 COMPLETE VALID (77/77 slices, stall ended); DEC-29 tail
  FAIL-valid; pool-artifact REFUTED; P0-R7R1 RESURRECTED (pools/decode-0,
  G6-owned, NOT G16); R7-ENC 16794 (−937) is pool-measure NOT emission;
  dec98->99 path via fix+reverify; G5 decode-leg DONE-WITH-P0.
- `tmp/testlane/PINSET-R12.md`: read direct FULL. Format precedent for all
  pin tables below (file/clen/sha256/oracle-legs/lane-verdict + self-contained
  census bytes + freeze block + repro commands). Anti-regression counts sourced
  here (direct, not SH).
- M36-freeze (via PINSET-R12, direct): `tmp/impldec/lzmesh_dec.c` 68842 B /
  1879 lines, sha256 `be43628b6a3633eebe35023c7b5cf9665e192b1d411c8dc3bb7465270f106aa2`,
  cmp-identical to `u6y_work/dec_m36.c`. Redrives `redrive_live`/`redrive_recon`
  `-std=c11 -O2 -Wall -Wextra`, zero warnings, own-rig main, zero oracle contact.
  Convention: ret 0 = REFUSE, ret N = ACCEPT N bytes. Cap 70000 = full decode.
- MAILBOX #56/#57 R7 rows: NOT FOUND in wall-permitted listings (verdict/,
  triage/, lanes/ tops contain no MAILBOX file; broad search forbidden by wall).
  SH substance below comes from brief inline record instead — same FLAG applies.
- SH (second-hand, unverified) R7 substance: R7 COMPLETE VALID 59752/59752;
  P0-R7R1 29 DEC_A e00 rows 29/29 redrive-confirmed; repro `r7r1-e00-n50-olen51.bin`;
  470 51B shapes, 441 accepted; ENC 16794; COMP-match 45.2%.

## Pre-run freeze (runner MUST record before any redrive)

1. Fix diff: file(s) touched, unified diff hash (sha256), one-line cause.
2. Post-fix decoder freeze: path, byte size, line count, sha256 (PINSET-R12
   §Freeze format). MUST differ from M36 sha above in exactly the fixed file.
3. Build log: flags `-std=c11 -O2 -Wall -Wextra`, zero warnings, both trees
   rebuilt from same source (LIVE=post-fix file; RECON=post-fix file — recon
   is a second build of the SAME source, not M35; M35-recon comparison is
   informational only, never GREEN-gating).
4. Oracle contact budget: oracle used ONLY for the 29 R7R1 rows (confirm ACC +
   capture expected bytes) if expected bytes not already pinned in R7 record;
   everything else is port redrive vs pinned expectations, zero oracle.

## Block 1 — R7R1-29 battery (P0-close leg)

Goal: assert post-fix port == oracle ACC, byte-exact, on all 29 rows.

- Vectors: the 29 DEC_A e00 rows (SH: 29/29 redrive-confirmed pre-fix as
  port-REF vs oracle-ACC). Runner enumerates row IDs + clen + sha256 from R7
  record direct (owed) into a table in PINSET-R12 Block-1 format
  (pin | file (clen) | sha256 | oracle leg | lane 70000).
- Repro anchor: `r7r1-e00-n50-olen51.bin` (SH name) redrives FIRST as smoke;
  its post-fix ret+out-sha MUST equal oracle ACC bytes.
- Per-row assertion: ret == oracle olen (SH: 51 for the n50 family; runner
  confirms per-row olen from record, never assumes 51 for all 29) AND
  out-sha256 == oracle out-sha256. Verdict match alone (ACC vs ACC) is NOT
  enough — byte-exact or FAIL.
- Both trees: LIVE and RECON must agree ret+bytes on every row (cross-tree
  agree is the harness-sanity leg; oracle-agree is the P0-close leg).
- GREEN count: **29/29 rows port==oracle ACC byte-exact, both trees agree.**

## Block 2 — 470-shape 51B census (no over/under-fire)

Goal: full-shape census post-fix; fix must close exactly the 29-gap, nothing else.

- Arithmetic (SH, runner verifies from record): 470 shapes − 441 accepted =
  29 refused pre-fix = the R7R1-29 set. Runner MUST confirm the refused-29 set
  equals the R7R1-29 row set (by vector sha256) — if the sets differ, STOP and
  re-triage (shape census and R7R1 battery disagree on P0 scope).
- Vectors: all 470 51B shapes (SH count). Table in PINSET-R12 census format;
  self-contained hex bytes for every shape OR a manifest sha256 per shape file
  (470 hex rows bloats the record — manifest + per-shape sha table is the
  PINSET-R12 Block-2 precedent via MANIFEST-R12-CC.txt).
- Per-shape assertion: port ret+out-sha == oracle ret+out-sha (SH expectation:
  ALL 470 ACC post-fix). Under-fire = any shape still REF/divergent. Over-fire =
  any shape whose ACCEPT bytes differ from oracle (wrong accept) or any shape
  outside the 29-set whose verdict moved vs pre-fix baseline.
- GREEN count: **470/470 port==oracle (verdict+bytes), 29/29 fixed-set flips
  REF->ACC-exact, 441/441 prior-accepts byte-identical to pre-fix baseline.**

## Block 3 — anti-regression (frozen boundaries must not move)

Runner re-runs ALL of the following post-fix, unchanged-expectation. Any flip
= fix over-reach, reopens P0 (see §5).

| leg | source (direct) | GREEN count |
| Q8-30 refuse | PINSET-R12 Block 1, R12-R01..R18 (18 pins / 17 vectors, 30 oracle refuse legs) | 30/30 legs refuse, 18/18 pins ret 0/0 @70000 |
| CC-accept | PINSET-R12 Block 2, 96 pins (6+6 replicas byte-exact; 29+13 twin pairs agree; accept-sets EXACTLY u=2,3,4 @31B + R19 u=18/19/20 @45B) | 96/96 unchanged (replicas byte-exact, accept-sets exact, pair-outs byte-identical) |
| floors-refuse | Q13 F1/F2/F3 9/9 REF, both-refuse magnitude+shape (REFRESH28; Q13 vectors NOT in planner read-allow — runner sources bytes from Q13 record) | 9/9 refuse both trees, verdict+ret unchanged |
| REV-8 | PINSET-R12 Block 1, R12-V01..V08 | 8/8 refuse 0/0 @70000 |
| R10-47 | HYPOTHESIS (flagged): `mint_b1.py` MINT-B1-ALL-OK 47/47 checks (PINSET-R12 reconstruction note) — runner confirms R10-47 identity from R10 record; if identity differs, run the TRUE R10-47 and note correction | 47/47 checks unchanged |
| PINSET-124 | PINSET-R12 Block 4: 124 pins = 26 refuse + 96 CC-accept + 2 U18; `score_r12.py` exit 0 | 124/124 pin verdicts unchanged AND `score_r12.py` 90/90 OK exit 0 |

Notes: U18 twin-cap leg (R12-U18a cap31 ACC-identical + R12-U18b cap70000
refuse) rides inside PINSET-124 — cap31 ACC bytes must be byte-identical
pre/post (sha256 `7fe76d37…414a81` per PINSET-R12), catching ds-cap-path
disturbance. Score 90/90 (not 124/124) is the PINSET-R12-committed scorer
count — runner uses the committed scorer unmodified.

## Block 4 — R7-tail slice re-run list (targeted vs full re-grind)

Unit mapping (SH, runner confirms from RUN-R7.md direct, owed): R7 COMPLETE
VALID is reported BOTH as 59752/59752 (brief: rows) and 77/77 (REFRESH28:
slices). Planner assumes rows=slices×seeds-cells; runner records the TRUE
mapping in TAIL-RUN-R1 and corrects counts if assumption is wrong.

Slice selection RULE (slice IDs unknowable second-hand — runner enumerates
from R7 record direct):

- S-A (P0 slices, MANDATORY): every slice containing ≥1 of the 29 R7R1 rows.
- S-B (e00/pools-tail slices, MANDATORY): every remaining slice in the
  pools/decode-0 tail family (SH: e00 class; runner lists slice IDs).
- S-C (51B-shape slices, MANDATORY if distinct from S-A/S-B): slices hosting
  the 470-shape census vectors.
- S-D (full-tail remainder, MANDATORY for GREEN — see justification): all
  other R7 slices, all R7 seeds.

Seed rule: reuse R7's EXACT seed list from RUN-R7.md (owed) — no new seeds,
no dropped seeds. New-seed extension is OPTIONAL and never GREEN-gating
(record under separate header if run).

Justification (targeted-first, full-to-close): targeted slices (S-A+S-B+S-C)
are the cheap pre-gate (fast signal on P0-close + over/under-fire), but GREEN
requires the FULL re-grind (S-D included) because (a) the P0 fix touches the
shared decode path — any pools/B2 row could move, and Block-3 pins sample
boundaries, not the full row space; (b) R7's VALID claim is full-span
(59752/59752), so reverify must be full-span to re-earn it; (c) cost is bounded
(R7 already ground once — replay cost is known-affordable, and redrive is
oracle-free except Block-1 budget). Targeted-only GREEN would leave silent
regressions in un-re-run slices undetectable. Order: S-A smoke (Block-1) ->
S-B+S-C (Block-2) -> Block-3 pins -> S-D full remainder -> GREEN tally.

Per-slice assertion: every row port verdict+bytes == oracle verdict+bytes,
EXCEPT rows whose pre-fix state was port-REF-vs-oracle-ACC inside the R7R1-29
set (expected flip, covered by Block-1). Any OTHER row delta vs EITHER oracle
or pre-fix baseline = FAIL.

GREEN count: **59752/59752 rows match oracle post-fix (SH denominator —
runner corrects to TRUE R7 row count from record direct), 77/77 slices clean
(SH denominator — same correction rule).**

## Block 5 — GREEN bar (exact counts + what reopens)

TAIL-GREEN requires ALL of the following in ONE post-fix freeze (single
decoder sha, single scorer run per block — no mixing freezes across blocks):

1. Block-1: 29/29 R7R1 rows port==oracle ACC byte-exact, both trees agree.
2. Block-2: 470/470 shapes port==oracle; 29/29 fixed-set flips exact;
   441/441 prior-accepts byte-identical to baseline.
3. Block-3: Q8 30/30 refuse; CC 96/96 unchanged; floors 9/9 refuse; REV-8 8/8
   refuse; R10-47 47/47 unchanged; PINSET-124 124/124 + scorer 90/90 exit 0.
4. Block-4: full tail 59752/59752 rows (TRUE-count-corrected) oracle-match,
   77/77 slices clean (TRUE-count-corrected), exact R7 seed list.
5. ENC invariance: post-fix R7-ENC == 16794 EXACT (SH value; fix is decode-side
   — ANY ENC delta = build contamination or shared-code disturbance).
6. COMP-match invariance: post-fix COMP-match == 45.2% EXACT (SH value; same
   reasoning — decode fix must not move compression-side measure).
7. Build hygiene: `-std=c11 -O2 -Wall -Wextra` zero warnings both trees;
   freeze sha recorded; fix diff hash recorded.

What REOPENS (any one reopens P0-R7R1 and voids TAIL-GREEN):

- Any Block-1 row still REF, or ACC with bytes != oracle.
- Any Block-2 shape mismatch (under-fire) or out-of-set movement (over-fire);
  refused-29 set != R7R1-29 set by sha.
- Any Block-3 flip on any leg (refuse->accept, accept->refuse, accept-bytes
  drift, cap31-prefix drift, scorer non-90/90 or non-exit-0).
- Any Block-4 row delta vs oracle outside the 29-set; any seed added/dropped.
- ENC != 16794 or COMP-match != 45.2% (exact; no tolerance — decode-side fix).
- Freeze mixing (blocks run under different decoder shas) or missing freeze record.
- Reopen disposition: file TAIL-FAIL-Rn (which bar item, row/pin IDs, pre/post
  bytes), return to owner lane; do NOT re-run GREEN tally on a silent re-fix —
  each fix attempt gets a fresh freeze + full Blocks 1–4.

## Gaps / runner-owed (planner wall limits)

1. R7 record direct (DIVERGENCE-R7.md + RUN-R7.md) OWED — all SH counts
   (59752, 29-row IDs, 470-shape IDs, 441, 16794, 45.2%, 77, seed list, slice
   IDs, per-row olens) need first-hand confirmation; runner corrects this plan's
   counts where SH is wrong and flags each correction.
2. R7R1-29 row IDs + oracle ACC bytes: runner pins table (Block-1 format) from
   record direct; oracle re-query allowed ONLY for these 29 if bytes unpinned.
3. Q13 floors vectors: bytes outside planner read-allow; runner sources 9/9
   F1/F2/F3 vectors from Q13 record (both-refuse magnitude+shape).
4. R10-47 identity: planner hypothesis = mint_b1 47/47 (flagged); runner runs
   TRUE R10-47 and corrects if hypothesis wrong.
5. 59752-vs-77 unit mapping: planner assumption rows-vs-slices (flagged);
   runner records TRUE mapping.
6. `r7r1-e00-n50-olen51.bin` bytes: SH name only; runner pins sha256 + hex in
   TAIL-RUN-R1 (PINSET-R12 census-bytes precedent).
7. No new oracle legs beyond Block-1 budget; no emission claims (R7-ENC stays
   pool-measure per REFRESH28 — never cite as emission).

## Repro / format precedent (from PINSET-R12)

- Redrive: `redrive_live|redrive_recon <cap> <outbase> <vec files...>`;
  scorer exits 0 = all green. TAIL-RUN-R1 MUST ship an equivalent one-command
  repro + per-block score lines (B1/B2/B3-style) + full log.
- Every vector table: pin | file (clen) | sha256 | oracle leg | lane verdict.
- Every accept: out-sha256 pinned; every census: bytes self-contained or
  manifest-sha'd. No verdict-only rows.
Status: PLAN ONLY. u7-fix gates the run.
