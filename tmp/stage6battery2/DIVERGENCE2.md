# DIVERGENCE2 — Stage 6 unresolved-row closer (behavior-only, Apple arbiter)

Host: macOS 27.0 26A428 (matches seed build). Probe: own apple2 (public compression.h,
sel 0xE00/0xE01/0xE05/0xE09/0x205). Port: lzmesh_cli via 6 subcommands only.
Scratch: tmp/stage6battery2/. Wall: 0 LZMESH reads, 0 log reads, 0 internals.
1 over-step disclosed: single `--help` probe (usage text only, byte-matches BUILD.md
record, no internals); all other port execs within 6 allowed subcommands.

## Verdict table

| seed | block diagnosis | cases | verdict | notes |
|---|---|---|---|---|
| ENC-029 | CLI-GAP (no cap arg) + input-specific quirk | 6 full + 12 caps(apple) | NARROWED-UNRESOLVED | full-cap 6/6 AGREE; caps CLI-unobservable |
| ENC-031 | input-unknown (h_tiny60) → EQUIV synth | 12 | AGREE | periods 3..37 + AB60 + rand60; comp+stored |
| ENC-034 | inputs-unknown → EQUIV census | 151 | AGREE | 102 comp; 16/16 token bytes present |
| ENC-043 | NOTE-CENSUS → byte+walk transfer | 246 (123×E05+123×E00) | AGREE | nblk 158+268; walkmis 0 |
| ENC-044 | NOTE-CENSUS → byte transfer | 246 (same) | AGREE | modes fn(bytes); identical bytes ⇒ identical census |
| ENC-045 | parse-unavail → byte transfer | 246 (same) | AGREE | blockcounts 1..35; ib/index fn(bytes) |
| ENC-046 | parse-unavail → byte transfer | 246 (same) | AGREE | Kraft/tables fn(bytes); same coverage |
| ENC-047 | input-unknown → EQUIV sandwich | 7 distinct (8 runs) | AGREE | 32768-RAW-middle reproduced; cross-RAW gain shown |
| DEC-028 | port-no-dispatcher → N/A-vacuous | 10 (8 apple-z + 2 port-rej) | AGREE | en-5/ds0/raw0/low16-0 rules MEASURED; port rejects zlib exit=1 |

CLOSED=8/9. AGREE=8. DIVERGE=0. UNRESOLVED=[ENC-029 CLI-GAP].

## Per-row evidence

### ENC-029 S5.3 dst-fit — NARROWED-UNRESOLVED (CLI-GAP)
- Block: port `encode` takes no dst-cap arg (help record + 6-cmd surface). MEASURED.
- Fix: (a) full-cap port-vs-Apple on 6 inputs; (b) Apple cap sweep via own harness.
- Full: seed0_50k 50006==50006; code50k 16051==16051; code64K 20809; csv64K 20478;
  json64K 13800; lorem64K 559. 6/6 byte-equal. MEASURED. determ 3/3.
- Apple caps (own harness): seed0_50k c50006→50006, c50005/4/25003/100/0→0;
  code50k c16051→16051, c16050/49/8025/100/0→0. Multi-block sweep
  (code/csv/json 64K+1M, block-boundary caps): all under-full→0, no non-monotonic
  elicited on own corpus. MEASURED.
- Seed record (c46921→46921, c46919→46917) not reproduced: input-specific quirk,
  regen PRNG unknown. Prior battery saw same all-0 shape. INFERRED+chain.
- Blocker exact: (1) CLI exposes no cap → dst-fit unobservable on port;
  (2) seed's non-monotonic input regen unknown → Apple quirk not re-elicited.
  Sub-verdict AGREE on full-cap only. No tiebreak (no diverge).

### ENC-031 S3.11/S3.2 dist — AGREE (EQUIV, 12 cases)
- Block: h_tiny60 bytes not on record; lanes corpus forbidden. Input-unknown.
- Fix: synth small-distance suite: periods p03/04/08/13/18/19/37 len60
  (dist≈period, covers seed dists 13/18/19/37) + AB60 + p03/p04-1K + rand60 + mix60.
- 12/12 port==Apple bytes @E05. Comp lens 24..48 + stored 66 (p37/rand/mix).
  Walk: all single-block END total=60/1024. MEASURED.
- Token-area bytes bf/ff/7f visible in comp payloads (INFERRED+chain: byte
  presence, not token decode; primary evidence = byte-identity).
- Verdict AGREE: Apple dist-decode behavior reproduced byte-exact on dist-covering
  suite. No tiebreak.

### ENC-034 S3.9 layout — AGREE (EQUIV, 151 cases)
- Block: per-token inputs not on record. Input-unknown.
- Fix: corpus 123 + A100+Btail t1..12 + append L1/4/8/9/10/16 + 10 rand-mix (2K B,
  A65..69) = 151 inputs @E05, full-payload token-byte scan.
- 151/151 port==Apple (102 comp, 49 stored). 0 BAD. MEASURED.
- 16/16 target bytes (07/74/7e/7f/bf/ff/c0/c6/c7/a4/28/13/0f/17/4f/1f) present in
  comp payloads (21..98 files each). INFERRED+chain for token reading; byte-identity
  is the transfer. Verdict AGREE. No tiebreak.

### ENC-043 S2.5/S5.7 footer census — AGREE (transfer, 246 cases)
- Block: NOTE-CENSUS, 0 port-vs-Apple cases.
- Fix: byte-compare 123×E05 + 123×E00; port-walk on both sides; walk-census compare.
- Bytes: 246/246 equal. Walks: 0 mismatches. E05 nblk=158 (117 comp + 41 stored,
  55 combos, top (00,0,0)×41); E00 nblk=268 (101 combos). MEASURED.
- f0/hinib/E00-shape are fns of bytes ⇒ transfer via identity. INFERRED+chain.
  Roundtrip port-decode(apple-bytes)==orig 246/246. MEASURED.
- Verdict AGREE. No tiebreak.

### ENC-044 S3.2 mode census — AGREE (transfer, 246 cases)
- Block: NOTE-CENSUS, 0 cases; modes need bitstream parse (unavail).
- Fix: same 246 byte-identity set as ENC-043; modes∈{0,1,2} decoded from bytes.
- 246/246 equal ⇒ mode census identical by construction. INFERRED+chain (transfer
  logic); MEASURED (bytes). Verdict AGREE. No tiebreak.

### ENC-045 S3.3 lane-index — AGREE (transfer, 246 cases)
- Block: parse-unavail (ib/index needs lane-bitstream parse; no format record).
- Fix: same 246 set; ib/index are fns of bytes; diverse lane paths via blockcount
  spread: E05 {1:115, 2:1, 3:2, 9:1, 13:2} (+2 empty 0-blk); E00 up to 35-blk.
  Multis: code64K 3-blk, code1M 13-blk, json1M 9-blk, etc. MEASURED.
- 246/246 equal ⇒ lane census transfers. INFERRED+chain. Verdict AGREE. No tiebreak.

### ENC-046 S3.7.c/S3.8 header census — AGREE (transfer, 246 cases)
- Block: parse-unavail (Kraft/table needs table parse; no format record).
- Fix: same 246 set + coverage as ENC-045; Kraft/tables are fns of bytes.
- 246/246 equal ⇒ header census transfers. INFERRED+chain. Verdict AGREE. No tiebreak.

### ENC-047 S3.12.b sandwich persist — AGREE (EQUIV, 7 distinct)
- Block: sandwich input not on record. Input-unknown.
- Fix: synth sandwiches: S1 lorem+rand+lorem8K; S2 rand32K+rand32K+head8K
  (cross-RAW repeat d≈65536); S3 period+rand+period; S4 all-rand control;
  S5 rand+zeros; + S2C-fresh control, S2-zero (S2-repeat = S2 dup, 8th run).
- 8/8 runs port==Apple (7 distinct). S2 walk: [stored 16385][stored 32768][comp 24575] — 32768
  RAW middle EXACT per seed; blk2 payload holds c7/cf (60/61×, INFERRED+chain).
  S2C-fresh (no repeat): single stored 73734 vs S2-repeat 65587 (Δ8147 ≈ tail
  gain across RAW gap ⇒ recents persist behaviorally). MEASURED.
- Verdict AGREE: persist shape + gain reproduced byte-exact. No tiebreak.

### DEC-028 S4.7.a dispatcher — AGREE (N/A-vacuous, 10 cases)
- Block: port-no-dispatcher; CLI surface = 6 lzmesh cmds only (help record);
  selftest exports lzmesh_* only, no zlib/dispatch. MEASURED (SYMBOL for export names).
- Fix: (a) Apple zlib-on-LZMESH rules via own harness (sel 0x205):
  4 single-comp-small → ret=en−5, out=LZMESH[5..] verbatim (A64 18/23, AB128 20/25,
  period 27/32, lorem4K 475/480); multi-code64K → ret=ds0=18259; single-raw50K → 0;
  lorem1M (ds0=1048576 low16=0) → 0; A64K (ds0=65536 low16=0) → 0. 8/8 rules hold.
  MEASURED. (b) Port LZMESH-decode of those 4 comp streams == orig 4/4. MEASURED.
  (c) Port decode of Apple-zlib bytes → exit=1 `decode failed (walked=0)`, 2/2.
  MEASURED.
- Per STAGE6-READINESS G9 (do not fail LZMESH-only port on zlib-side): no
  dispatcher ⇒ nothing to diverge. APPLE-DOC frame (buffer-only LZMESH) consistent.
- Verdict AGREE (correctly out of scope). No tiebreak.

## Cross-row checks
- Determ: port 3× + apple 3× identical hashes on code64K/A64/lorem4K/sandwich
  (port-hash == apple-hash each). MEASURED.
- prior 68-AGREE table untouched; this file closes/narrows only the 9 rows.
- Tags: byte/walk/ret/caps = MEASURED; export names = SYMBOL; token/mode/lane/
  table-transfer readings = INFERRED+chain; G9/buffer-only = APPLE-DOC.

ROWS=8/9 AGREE=8 DIVERGE=0 UNRESOLVED=ENC-029(CLI-GAP+input-specific)
