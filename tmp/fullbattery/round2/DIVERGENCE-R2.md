# DIVERGENCE-R2 — full-battery round 2 triage (STAGE-6)

## Campaigns

| attempt | port build | scope | status |
|---|---|---|---|
| 1 | mixed (rebuilt 2x mid-run) | seeds 0-13 | KILLED, archived `attempt1/`, NOT evidence |
| 2 | 04:49/57000B | seeds 0-5 | KILLED by 04:54 rebuild, archived `attempt2/` (seeds 0-5 valid single-build) |
| 3 | snapshot `bin-port-0454-57000` (port_cli @04:54) | FULL 77 seeds + adv | COMPLETE — triaged below |
| 4 | snapshot `bin-port-0542-57624` (port_cli @05:42) | FULL 77 + adv | COMPLETE §6 |
| 5 | snapshot `bin-port-0648-74856` (port_cli @06:48) | FULL 77 + adv | COMPLETE §7 |
| 6 | snapshot `bin-port-0730-75256` (port_cli @07:30) | FULL 77 + adv | COMPLETE §8 |
| 7 | snapshot `bin-port-0824-75448` (port_cli @08:24) | FULL 77 + adv | COMPLETE §9 (latest) |
| — | snapshot `bin-port-0931-75768` (port_cli @09:31, probed only) | probe delta exists | re-dispatch for attempt8 |

Fix-lane rebuilds (~5 min cycle, `make clean` deletes `port_cli` mid-run →
harness FileNotFound → exit 1) killed attempts 1-2. Attempts 3+ run vs
frozen snapshots (immune). No port source read in any attempt (CLI only).

## Attempt3 verdict: FAIL (valid campaign)

- Cache audit: 1232/1232 live==cache PASS → oracle-enc cache admissible.
- Full tier: cells 59752/59752, skipped 0. Adv: 180/180. Seconds 3475.2.
- Buckets: ENC_DIFF 30432, DEC_A DEC_ZERO_ASYM 30432, ADV DEC_ZERO_ASYM 12.
- Zero: ENC_ZERO_ASYM, DEC_DIFF, CROSS_FAIL, ROUNDTRIP_FAIL, ORACLE_BAD,
  NONDET, CRASH, TIMEOUT. Port self-consistent; oracle self-consistent;
  failure is port behavior, not harness.
- Per-selector ENC_DIFF: e00 6827, e01 7889, e05 7850, e09 7866.
- Failing sizes 22..262145; all input kinds affected.

## Class E1 — ENC_DIFF x30432 (port never emits COMP)

Behavior: port emits stored RAW (`00` + u32LE(n) + data + `ff`, len n+6)
for every input where Apple emits COMP (tag `01`).

Proof (independent of harness cell logic, oracle-cache census over ALL
59752 cells): failing ⟺ oracle first tag == 0x01 exactly —
tag01+fail 30432, tag01+pass 0, tag00+fail 0, tag00+pass 28704, plus 616
empty-input lone-END (`ff`) cells all passing. Per level:
e00 comp-FAIL 6827/raw-pass 7957, e01 7889/6895, e05 7850/6934,
e09 7866/6918. RAW-form exact-match sample 24/24 via snapshot re-encode.

Smallest repro: `s00-n000022-mixed` (22B) any selector, e.g. e05:
Apple 23B COMP vs port 28B RAW. Vector: `vectors/s00-n000022-mixed-e05.bin`.
Synthetic: 22xA (same shape as round 1).

Spec clauses (SPECFINAL-v2):
- S5.3 TIER-1/TIER-2 — port never takes COMP; never applies D>fo gate.
- S5.2 — conformance is byte-compare vs Apple per cell: 30432 cells differ.
- S3.13 — fresh-22 pair (n21 RAW 27B / n22 COMP 23B), E00-flip pair: port
  emits RAW on both sides of each boundary.
- S2.3 — COMP header shape the port never emits.
- S5.9 — a non-identical encoder MUST NOT gate conformance on byte-identity.
- P-E1..P-E10 (byte-identity encoder MUSTs) unmet on all COMP cells.

## Class D1 — DEC_A DEC_ZERO_ASYM x30432 (port refuses Apple COMP)

Behavior: port `dec` refuses (exit 10) every Apple COMP stream; oracle
decodes each to the exact input. Direction 30432/30432 oracle-ok /
port-refused. Failing-cell set == Class E1 set EXACTLY (0/0 symmetric
difference): every input the port mis-encodes is also undecodable from
Apple's bytes, and vice versa.

Spec clauses:
- S1.4 — one shared decoder MUST decode all four levels' streams; port's
  decoder handles the RAW subset only.
- S2.1/S4.3 — valid tag-`01` streams MUST take the COMP replay path
  (C13-C21); port refuses instead of replaying.
- S4.4/S4.8 — term-clamp, END-return: unreached on COMP (refusal precedes).
- P-D2/P-D3/P-D4 (selector-blind decode, check order, Huffman/lane replay).

## Class A1 — ADV DEC_ZERO_ASYM x12 (S3.13 family refused)

All 12: oracle ok / port refused, on the 27B S3.13-family forgeries x4
selectors; remaining 42 adv vectors agree (both refuse → clean):

- `dec-s313-control` x4: THE S2.7/S3.13 min2-ACCEPT vector (27B → 16777216,
  sha e6c907c2). Port refuses a MUST-decode canonical vector.
- `dec-s313-flip09` x4: oracle ACCEPTED-CORRUPT (sha12 c936c3195c79).
  S4.6 data-bit flips MUST decode silently; port refuses. (Corpus `expect`
  tolerates refused-or-corrupt, but oracle accepted → behavior diverges.)
- `dec-s313-flip16` x4: oracle ACCEPTED-IDENTICAL (footer0 9→8 benign).
  S4.6 pad/benign flips MUST decode byte-identical; port refuses.

## Attempt3 artifacts (this dir)

- `findings.jsonl` (60876 rows), `adv_findings.jsonl` (12 rows),
  `summary.json`, `cache_audit.json`, `counts.json`, `run.log`,
  `checkpoints/seed-*.json` (77), `vectors/` (30444: 30432 inputs + 12 adv).
- `bin-port-0454-57000`: exact port binary tested. `FLUSH.md`: run log.

## §5 — Attempt4 (vs 05:42 fixed build) — PENDING APPEND

Live port @05:42/57624 probe (40-cell synthetic matrix, all selectors):
decA IDENT on every stream incl COMP (decode fixed); enc IDENT on
empty/runs/period100/rand1k/zeros1k; enc DIFF only on text1000
(port 1006B RAW vs oracle 622/78/79/79B COMP — match-finding gap).
Full rerun vs `bin-port-0542-57624` in `attempt4/`; triage appended on
completion. If live rebuilds again mid-run, snapshot stays valid evidence
of the 05:42 build; newer builds get their own snapshot + rerun per task 5.

## §6 — Attempt4 triage (vs 05:42 build): FAIL, decode largely fixed

Valid campaign: cache audit 1232/1232; 59752/59752 cells + 180/180 adv,
0 skipped; zero ORACLE_BAD/CRASH/TIMEOUT/NONDET/ROUNDTRIP/ENC_ZERO_ASYM.
2704s. All decode findings on DEC_A (Apple bytes); DEC_P clean; ADV
clean 180/180 (s313-control/flip09/flip16 FIXED — S2.7/S3.13/S4.6 now
hold on canonical vectors). Every decode-failing cell also fails ENC.
No failing input ≤21B anywhere.

Buckets: ENC_DIFF 21040 (e00 4749 / e01 5451 / e05 5412 / e09 5428);
DEC_A DEC_DIFF 3272 + CROSS_FAIL same 3272 (side=port); DEC_A
DEC_ZERO_ASYM 1713 (all oracle-ok/port-refused).

### E2a — ENC RAW-vs-COMP x20806 (match-finding gap)

Port still emits stored RAW where Apple emits COMP (196/200 sample;
full scan: 20806 RAW-tag vs 234 COMP-tag of 21040). Single-byte runs now
IDENT (probe), but corpus runs/text/edge/mixed still RAW (e.g. text1000
→ 1006B RAW vs 78-622B COMP; s54-n000039-runs e01 → 45B vs 28B).
Smallest: 22B inputs persist from attempt3 set.
Clauses: S5.7/S5.8 (finder/lazy/parse rows), S7.3 (economic floors),
S5.3 TIER-1 (D>fo never fires — no matches found), P-E5/P-E6/P-E1.

### E2b — ENC COMP-vs-COMP x234 (e00 block-split gap; exact class)

ALL e00, ALL runs/zeros kind, n 22027..65535: port emits ONE 27B COMP
block where Apple emits 2-3 COMP blocks (53B x135 / 79B x99).
Port fires TIER-1 but never splits; byte-compare fails (S5.2).
DEC_P clean → port's single-block form is self-consistent, just not
Apple's emission. Smallest: s00-n022029-runs e00 (vector in attempt4/).
Clauses: S5.4 (budget machine B0/B1/caps/TEST2/tail split rule), S5.3
block loop, S2.8 (multi-block walk), S5.2, P-E1/P-E2.

### D2 — DEC_DIFF x3272, e05/e09 ONLY (silent wrong bytes)

Port decodes e05/e09 Apple COMP to WRONG bytes, same length as input
(3272/3272 o_len==p_len; CROSS_FAIL side=port on identical cells).
e00/e01 ZERO. e05/e09 cell sets near-identical (1639/1633, 1606 shared
inputs, ALL shared have identical Apple bytes) — one e05/e09 emission
feature mishandled. First-diff lands mid-stream (n47@27, n55@37/18,
n56@39-41): replay/copy divergence, not header refusal.
Smallest: s43-n000047-random-v1 e05+e09 (47B; vectors in attempt4/).
FLAG: on the 1606 shared inputs port's e05-output ≠ e09-output on 544
(identical input bytes, different selector → different bytes): decoder
uses level input — S1.4/P-D2 selector-blind violation symptom.
Clauses: S4.3 (C13-C21/order), S4.4 (copy/clamp/overlap), S3.11
(distance/lanes), S3.7/S3.8 (Huffman), P-D3/P-D4; S1.4/P-D2 for the
selector-dependence flag.

### D3 — residual DEC_ZERO_ASYM x1713 (small COMP refused)

Port refuses Apple COMP on small inputs (22-64B: 1323; 65-256: 214;
257+: 176), selectors e01 778 / e05 467 / e09 468 / e00 ZERO, all
oracle-ok/port-refused. Smallest: s17-n000023-edge-v1 e01/e05/e09
(23B input → 24B Apple COMP; e00 Apple emits RAW → pass).
Over-strict header gates on small COMP. Clauses: S2.3 (C2/C4/C5/C6),
S2.5 (C8-C12 counts), S2.6 (count0-RAW), S4.1 (first-byte/lit0), P-D3.

### Attempt4 artifacts

`attempt4/`: findings.jsonl (29297 rows), adv_findings.jsonl (0 rows),
summary.json, cache_audit.json, counts.json, run.log, checkpoints/ (77),
vectors/ (21040+ inputs + adv). Binary: `bin-port-0542-57624`.

## §7 — Attempt5 triage (vs 06:48 build): FAIL, decode clean except 8 adv

Valid campaign: cache audit 1232/1232; 59752/59752 + 180/180 adv, 0 skipped;
zero ORACLE_BAD/CRASH/TIMEOUT/NONDET/ROUNDTRIP/ENC_ZERO_ASYM/DEC_DIFF/
CROSS_FAIL. 2785s. Full-tier decode ZERO findings (D2+D3 fixed); min
failing input now 24B (22-23B cells fixed).

Buckets: ENC_DIFF 20607 (e00 4749 UNCHANGED / e01 5306 / e05 5268 /
e09 5284); ADV DEC_ZERO_ASYM 8, direction oracle-refused/port-ok.

### E3a — ENC RAW-vs-COMP x20372

Same finder gap as E2a, slightly shrunk (20806→20372). Clauses: S5.7/S5.8,
S7.3, S5.3 TIER-1, P-E5/P-E6/P-E1.

### E3b — ENC COMP-vs-COMP x235 (E2b persists + first e01 near-miss)

234 e00 single-27B-vs-Apple-53/79B multi-block (n 22027..65535, UNCHANGED
class) + 1 NEW e01: s21-n000037-mixed (37B → port 30B vs Apple 32B):
port now emits COMP at e01 on small mixed input, 2B short/different
(modes/pads/parse near-miss). Clauses: S5.4/S5.3/S2.8/S5.2/P-E1/P-E2 for
the e00 splits; + S5.5 (mode tests/rollback), S5.6 (RULE-PAD1/PADHI),
S5.7c (L1 parse) for the e01 near-miss.

### A2 — ADV over-accept x8 (NEW direction: port accepts, Apple refuses)

dec-s313-trunc26 x4 (expect `refused`) + dec-s313-flip26 x4 (expect
`refused-or-corrupt`): oracle exit 10; port exit 0 with 1024B output.
Blobs: trunc26 = S3.13 27B minus trailing END (`...0000`, 26B);
flip26 = END flipped `ff`→`fe` (27B). Port's END/truncation gates
over-accept. Clauses: S4.5 (truncation MUST return 0), S2.4 (C7 strict,
decoder exhaustion rule), S2.1 (bad tag → 0), S4.8 (bad-tag → ret0 at
big cap), P-D3/P-D8. (Already fixed in live 07:30 build — see §8.)

### Attempt5 artifacts

`attempt5/`: findings.jsonl (20615 rows), adv_findings.jsonl (8 rows),
summary.json, cache_audit.json, counts.json, run.log, checkpoints/ (77),
vectors/ (20615 inputs+adv). Binary: `bin-port-0648-74856`.

## §8 — Attempt6 triage (vs 07:30 build): FAIL, encode-only

Valid campaign: cache audit 1232/1232; 59752/59752 + 180/180 adv,
0 skipped; SOLE bucket ENC_DIFF 20473 (e00 4749 / e01 5260 / e05 5224 /
e09 5240; min failing 24B). 2750s. Decode FULLY clean: zero DEC/CROSS/
ADV findings (A2 fixed, D2/D3 still fixed).

### E4a — ENC RAW-vs-COMP x20238

Finder gap, shrunk again (20372→20238; e01/e05/e09 ≈ -45 each, e00 RAW
4515 flat). Clauses: S5.7/S5.8, S7.3, S5.3 TIER-1, P-E5/P-E6/P-E1.

### E4b — ENC COMP-vs-COMP x235 (E3b unchanged)

Same 234 e00 single-27B-vs-53/79B splits (n 22027..65535) + same e01
near-miss s21-n000037-mixed (30-vs-32B). Clauses: S5.4/S5.3/S2.8/S5.2/
P-E1/P-E2 (splits); S5.5/S5.6/S5.7c (e01 near-miss).

### Attempt6 artifacts

`attempt6/`: findings.jsonl (20473 rows), adv_findings.jsonl (0 rows),
summary.json, cache_audit.json, counts.json, run.log, checkpoints/ (77),
vectors/ (20473). Binary: `bin-port-0730-75256`.

## §9 — Attempt7 triage (vs 08:24 build): FAIL, encode-only (LATEST)

Valid campaign: cache audit 1232/1232; 59752/59752 + 180/180 adv,
0 skipped; SOLE bucket ENC_DIFF 18768 (e00 4515 / e01 4771 / e05 4733 /
e09 4749; min failing 24B). 3297s. Decode FULLY clean (full + adv).

### E5a — ENC RAW-vs-COMP x18189

Finder gap keeps shrinking (20238→18189: -683 each on e01/e05/e09,
e00 RAW 4515 flat). Clauses: S5.7/S5.8, S7.3, S5.3 TIER-1, P-E5/P-E6/P-E1.

### E5b — ENC COMP-vs-COMP x579, e01/e05/e09 (e00 splits FIXED)

e00 count fell exactly 234 → the E2b/E3b/E4b single-vs-multi-block class
is GONE (e00 COMP-vs-COMP now 0). New e01/e05/e09 class 579 (195/192/
192): port FINDS matches and emits COMP but differs from Apple —
bulk runs/v1-kind inputs n26..9504, port 2-8B shorter (top shapes
25-vs-29/30/31/32/33/34, 28-vs-36, 27-vs-35); 182 inputs shared 3-way.
Smallest: s19-n000026-runs e01/e05/e09 (26B → port 25B vs Apple 32B).
Includes the persisting e01 near-miss s21-n000037-mixed (30-vs-32B).
Parse/mode/pad near-miss on small COMP. Clauses: S5.7c/S5.8 (L1/L5
parse, lazy chooser), S5.5 (mode tests/rollback), S5.6 (RULE-PAD1/
PADHI), S5.3 TIER-1 (now fires), S5.2, P-E1/P-E3/P-E4/P-E5/P-E6.

### Attempt7 artifacts

`attempt7/`: findings.jsonl (18768 rows), adv_findings.jsonl (0 rows),
summary.json, cache_audit.json, counts.json, run.log, checkpoints/ (77),
vectors/ (18768). Binary: `bin-port-0824-75448`.

## §10 — Round-2 progress ledger + live-newer note

| build | ENC_DIFF | DEC_DIFF | DEC_ASYM | ADV | note |
|---|---|---|---|---|---|
| 04:54 (att3) | 30432 | 0 | 30432 | 12 | stored-only port |
| 05:42 (att4) | 21040 | 3272 | 1713 | 0 | decode lands w/ replay bugs |
| 06:48 (att5) | 20607 | 0 | 0 | 8 | decode clean; adv over-accept |
| 07:30 (att6) | 20473 | 0 | 0 | 0 | decode fully clean |
| 08:24 (att7) | 18768 | 0 | 0 | 0 | e00 splits fixed; e01+ COMP near-miss |

Live @09:31/75768 (snapshotted, NOT full-run): probe 3/12 enc differ vs
0824 (outputs grew: 25→60, 28→44, 25→50B); s00-n39-runs e01 changed
27→45B still DIFF; text1000 still RAW. Needs attempt8 on re-dispatch.
