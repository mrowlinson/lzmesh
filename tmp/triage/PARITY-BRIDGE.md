# PARITY-BRIDGE — why u12/u15/u18 fire on 0/288 matrix cells + u19/u20 guidance

Owner: cleanroom-re (parity bridger). Date: 2026-09-17. No commits.
Wall: allowed-reads ONLY — PERFMUST-R3.md, perfmust.c (inputs only),
GAPLOG-u12/u15/u18/u19 headers, DIVERGENCE-R4.md, SPECFINAL-v2.md (S5).
No port src, no evidence, no other .c, no search outside lane.

Status: ALL TASKS FLUSHED. Doc complete.

## Task 1 — inputs read (FLUSHED)

Matrix (perfmust.c, 288 cells = 6 fam x 4 sizes x 3 seeds x 4 levels):
sizes 1024/16384/65536/262144; seeds 0/38/76; levels L0/L1/L5/L9.

| fam | generator (gen_input) | texture |
|---|---|---|
| text | word salad from ~70-word dict + ./space/newline seps, rng order | long-period general LZ, irregular word repeats |
| random | rng byte per pos | incompressible; oracle RAW too |
| zeros | memset 0 | all-equal; is_run TRUE (run-path owned) |
| runs | run lens 16+rng%240 (16..255), byte v=v*31+17 evolving | multi-run, k large, all r>=16 |
| mixed | alternating 512B text / 512B random chunks | half-compressible, block-alternating |
| edge | AA/55 alternation + sparse rng byte every i%97==0 | near-period-2 with 1/97 noise |

R3 verdicts (PERFMUST-R3.md): enc-parity (a) FAIL 90/288 UNCHANGED R2->R3,
port byte moves 0/288, Apple bytes 0/288 (both bit-stable). New shapes
u12/u15/u18 fire on ZERO matrix cells (predicted: E-B2 seq/text general
COMP still open). Extra probe (37 cells): u18 P-SUF parity 14/15
(P31/L1 1B style delta), u15/u12 pins reproduced, M12 L0 window holds
62881..65535, >=65536 still RAW.

Shape gates (gaplog headers ONLY):
- u12 SHAPE-P: EXACT p-periodic non-run, p 2..8, L1/5/9 only.
  Single-token new-dist no-H COMP. Min fire p=2 n>=23. L0 excluded
  (TIER-2 veto). Fires only where want_comp==0 (!is_run arm).
- u15 SHAPE-P-LONG: SAME bytes as u12; gate diff = SKIP G4
  (rep2-live at p/p+1/p+2) iff long-take ml>38 (R-026 observed).
  Fires only where u12_want==0. Short-G4 stays RAW by design.
- u18 SHAPE-P-SUF: EXACT p-periodic non-run, p 9..32, L1/5/9 only.
  Single-token new-dist + suffix lanes (1 lane byte, index 4B ib=1,
  fo=bo+5). Min fire p=9 n>=36. PMAX=32 (p33+ deferred U18-PMAX).
- u19 SHAPE-R (lane-side, planned): k-run rep-chain, k>=2, all r_i>=3,
  L1/5/9, rep tokens, bo==fo no-suffix. Targets E1 runs, NOT periodic.

E1 (DIVERGENCE-R4.md): 20372 cells port-RAW-stored (n+6) where Apple COMP.
Per-selector e00 4749 / e01 5306 / e05 5268 / e09 5284. Sizes 24..262145,
ALL 6 input kinds affected. Pure encoder match-finding gap (zero DEC/CROSS
rows). Smallest: e00 s01-n43-zeros (Apple 44B vs port 49B); e01/e05/e09
s03-n24-runs (Apple 25B vs port 30B, fo=14, 5B payload no-H).
E2a: 234 cells e00 missed multi-block split (S5.4c tok-cap). E2b: 1 cell
packing diff (n37 mixed e01, bo/fo 21 vs 19).

## Task 2 — why 0/288 + gap map (FLUSHED)

### Why u12/u15/u18 fire on zero matrix cells (per-fam gate analysis)

Size gates PASS everywhere (matrix n>=1024 >> u12 min n23 / u18 min n36).
The blockers are texture (exact-period test) + level + dispatch arm:

- zeros (48 cells): is_run TRUE -> run path (u9/u10/u16) owns; the
  !is_run arm where u12/u15/u18 live is never reached. 42 pass via run
  shapes; 6 L0-cutoff misses are a split-schedule gap (M12 window
  62881..65535 only; >=65536 RAW), not a shape gate.
- random (48): incompressible; oracle emits RAW too -> parity passes
  with no shape. Nothing to fire on.
- text (48): rng-ordered word salad, long period. No EXACT p-period for
  any p in 2..32 -> period test rejects at the front door. Needs
  multi-token + Huffman (general COMP), which no u12/u15/u18 shape has.
- runs (48): multi-run, rl 16..255 rng + evolving byte values. Not
  single-run (u9 rejects: k==1 only) and not exactly periodic for any
  p 2..32 (rng lens + rng values) -> u12/u15/u18 period test rejects.
  This fam is u19's class (rep-chain), not a periodic class.
- mixed (48): 512B text / 512B random alternation. No exact period ->
  rejects. Needs scheduler + Huffman.
- edge (48): the near-miss. Base AA/55 is period-2, BUT every 97th byte
  is replaced with rng noise -> EXACT-period test fails (one corrupt
  byte per 97 kills p=2; no other p fits either). Needs
  mismatch-tolerant multi-token or Huffman; single-tok exact shapes
  cannot cover it by construction.
- L0 column (72 cells across fams): level gate excludes regardless of
  texture (all three shapes L1/5/9-only; L0 litonly non-run always
  TIER-2-vetoes per u12 header argument).

So: 96 cells (zeros+random) need no periodic shape; 144 cells
(text+runs+mixed+edge, L1/5/9) fail the exact-period test; 48 L0 cells
of those same fams are level-excluded anyway. 0/288 follows. The R2->R3
join (port bytes 0/288 changed) is the mechanical confirmation.

### Gap map: which input classes lack ANY shape coverage

| class | coverage today | owner / gap |
|---|---|---|
| periodic exact p2-32, L1/5/9 | CLOSED (u12/u15/u18; E-B2-periodic closed) | none; do NOT extend |
| runs multi-run k>=2 all r>=3, small-k (E1 n24 runs etc) | NONE pre-u19 | u19 SHAPE-R targets exactly this |
| runs multi-run large-k (matrix runs, k>=14) | NONE (u19 fail-safes: tok HUF at count 14, S5.5) | needs HUF tok lane; after u19 |
| runs with r_i<3 (single/doubleton runs) | NONE (U19-R12: needs trailing-lit/multi-parse) | u19 follow-up, not u19 proper |
| text general (matrix text, E1 seq/text) | NONE (needs scheduler + Huffman + R-100/R-002) | rank-1 general COMP; out of u19/u20 |
| mixed general | NONE (same as text) | same |
| edge near-periodic + noise | NONE (exact-period rejects; mismatch handling open) | future multi-tok/HUF |
| L0 non-run COMP (all fams; e00-E1 n43 zeros) | NONE (S5.7c L0 no finding; needs Huffman lit) | out of no-H scope entirely |
| zeros L0 >=64K (6 matrix misses) | PARTIAL (M12 window only) | G8 split-schedule; lane-owned |
| E2a e00 multi-block split (234 cells) | NONE | u20 owns (S5.4c tok-cap 16384 + tail race) |
| E2b packing 1 cell (n37 mixed e01) | NONE (mode/pad detail) | small; mode-pack follow-up |

## Task 3 — gate-condition guidance for u19/u20 (FLUSHED)

Steering principle: the periodic line (u12/u15/u18) is DONE as far as
the parity matrix and E1 are concerned — E-B2-periodic closed, 0/288
matrix yield, E1 remainder is runs/general/split classes. u19/u20 must
NOT extend p-range or G4-relaxation further; they must open NEW texture
classes (rep-chain runs for u19, multi-block splits for u20).

### u19 (E1 rep-chain) — endorse SHAPE-R direction, with these gates

1. Fire LAST in the !is_run arm (u12 -> u15 -> u18 -> u19). Periodic
   overlap is safe only if u19 never shadows a periodic want: u19's
   runs-scan must run after (and only where) u12/u15/u18 return 0.
   Encode seam must route (u12||u15)->u12_emit, u18->u18_emit, else
   u19_emit, so prior bytes stay verbatim (byte-freeze u9-u18).
2. Keep the r_i>=3 / k>=2 scope cut. Single/doubleton runs (U19-R12)
   need trailing-literal and multi-parse machinery that does not exist
   yet; admitting r<3 risks invalid COMP (C18 consumed==litc, total==ds
   accounting breaks). Fail-safe 0 outside k>=2/minr>=3.
3. Keep L0 excluded. S5.7c L0 does no finding; e00-E1 needs Huffman lit,
   which no-H shapes cannot emit. L0 COMP is a Huffman-lane project,
   not a u19 gate tweak.
4. Keep the HUF->0 fail-safe on ALL FOUR lanes (lit/tok/len/dist via
   mode_trivial). Consequence implementers must internalize: S5.5 puts
   tok-RAW at counts 10-13 and HUF at 14, so SMALL-k E1 cells (n24 k=2,
   tok count 2 -> REPEAT/RAW) convert, but LARGE-k matrix runs cells
   (k>=14 -> tok HUF) stay RAW under SHAPE-R. That is correct posture
   (valid COMP or RAW, never invalid COMP); the tok-HUF lane is the
   named follow-up, not a reason to loosen the gate.
5. Keep measure-then-gate (comp_keep / TIER-1 D>fo + TIER-2 outpos<=n,
   S5.3; D=ds single-block, outpos=fo+10). No COMP-vs-RAW size compare
   anywhere (S5.3 forbids it). n24 two-run r12+r12 gives bo=fo=14,
   need=25B on the TIER-2 equality (fo+10==n keeps) — the gate must
   treat equality as KEEP per S5.3, matching the E1 smallest repro.
6. Parse assumptions must stay labeled S5.9.a (rep takes table-free,
   +1-rep0 order U19-REP1, L1 VIS assumed U12-L1VIS, F5-none R-002,
   L9-short U19-L9S). u19 emits ONE valid parse; byte-identity on duel
   cells is decided by oracle at merge, never asserted in-lane.
7. Perf: R3 §3.1 shows shape-analysis overhead already costs ~2x on
   enc-zeros. Keep the u19 runs-scan single-pass and AFTER the cheap
   want==0 fast path (is_run check first); do not add period-style
   dual-hash probing to the run path.

### u20 (E2a multi-block split) — separate region, separate class

1. u20 owns ONLY the E2a split: e00 first-block ds=16385 (S5.4c tok-cap
   interior tok<=16384 + tail race), sizes to 65535. 234 cells, all e00.
2. Region discipline (per u19 header): u20 edits ANOTHER region
   concurrently — the budget/split-schedule region (S5.4), NOT the
   mode-select/COMP-decision region. Re-read before each edit; small
   unique-match edits; never touch want_comp arms or the encode seam.
3. Do not fix E2a by widening single-block shapes: port's 1x27B block is
   valid COMP the oracle decodes (zero DEC rows) — the gap is purely
   the S5.4c split point, i.e. stop/spend/x1 mechanics (S5.4), not mode
   selection.
4. G8 split-schedule (L0 zeros >=64K, M12 window remainder) is adjacent
   but distinct from E2a e00 tok-cap splits; u20 should close E2a first
   and leave G8 to its lane unless the same hunk provably covers both.

### Explicit non-goals (for both)

- No p33+ periodic extension (U18-PMAX): zero matrix yield (no exact
  periodic inputs at any p) and ~zero E1 yield (E1 is runs/general).
- No short-G4 relaxation (u15 deliberately keeps short-G4 RAW).
- No Huffman emission in u19/u20: HUF candidacy + rollback (S5.5) is a
  lane/bit-packer project; the correct interim is fail-safe RAW.
- No L0 finding: L0 litonly non-run COMP without Huffman lit always
  TIER-2-vetoes; do not chase it with no-H layouts.

## Task 4 — S5 cross-check: every guidance claim pinned, nothing invented (FLUSHED)

| guidance claim | v2 clause | status |
|---|---|---|
| TIER-1 D>fo (D==fo RAW); TIER-2 outpos<=n keep (equality keeps); no size compare | S5.3 + S5.3.a | EXACT; n22/fresh-21 boundary pair cited |
| n24 r12+r12 bo=fo=14 need 25B on TIER-2 equality | S5.3 (<= keeps) + E1 smallest repro length class | arithmetic from gaplog; gate behavior per S5.3 |
| tok-RAW counts 10-13, HUF at 14; large-k stays RAW | S5.5 single-step (13,14] | EXACT; small-k converts, large-k fail-safe |
| 0->RAW; all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW; HUF+rollback iff bits>=8n | S5.5 | EXACT; u19 mode_trivial follows it |
| L0 no finding (tc1/dc0); L0 excluded from u19 | S5.7c parse rows | EXACT |
| L1 rep0-2B + single-hash, no lazy, VIS-gated; L5/L9 3rep+3hash + lazy | S5.7c / S5.8 | EXACT |
| floors E05 fresh3/rep2; E01 fresh (3,7]-nominal-6, rep2 | S5.7c + S5.8 + Q34 | nominal-6 labeled PROBABLE per spec, not asserted universal |
| long-take ml>38 skip-G4 (u15 precedent, inherited by u19 scope) | S5.8 + R-026 (implement OBSERVED 38->39 flip) | EXACT per OPEN R-026 instruction |
| backext extend-to-mismatch + take immediately; cost score strict > | S5.8 (Q35 PROVEN) | EXACT |
| +1/+2 rep/hash order, short rules L5/L9 | S5.8 (Q27/Q33/Q36 PROBABLE interim) | cited as interim; duel cells not claimed |
| F5 finder-skip assumed none | S5.8 OPEN MAJOR R-002 (interim normative: implement AND-gate, NO byte-identity claim on skip-affected cells) | labeled OPEN, S5.9.a posture |
| h1-last-win / slot agreement (slots_clean inherit) | S5.8 GUESS Q26 (one-line flip, do NOT assert) | labeled GUESS, dual-hb check retained |
| emit ONE valid parse; oracle at merge decides ident; never gate conformance on byte-identity | S5.9 / S5.9.a / S5.9.b | EXACT |
| E2a split: tok pre-check interior <=16384, tail race 16385; stop/spend/x1 mechanics | S5.4 / S5.4c | EXACT; ds=16385 first block cited |
| Suffix lanes/pads (u18 context only, not u19/u20) | S5.6 RULE-PAD1/PADHI, S6.1 | not invoked by guidance; no new pad rules |
| r>=3/k>=2 scope cut, HUF->0 fail-safe, fire-last order | NO v2 clause — engineering fail-safes | labeled as fail-safes, NOT spec rules; narrow the shape, never widen beyond v2 |

Invented-rule audit: PASS. All gate behaviors come from S5.3/S5.5/S5.7c/
S5.8/S5.9/S5.4c as tabulated; all assumptions carry their v2 OPEN/GUESS
labels (R-002, Q26, Q34, U-codes); scope cuts are explicitly fail-safes,
not spec claims. No new distance/token/mode/pad rule introduced.
