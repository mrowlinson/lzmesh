# GAP-RUN-1 — port-vs-Apple gap sweep (PORTGAP-1)

Date: 2026-09-18. Lane: PORTGAP-1. Confinement: cleanroom only; zero
main-LZMESH contact. No commits. No port_cli rebuild while R14 runs.

## PARTIAL-1 (triage done, probe running)

- Full-tier latest = encbatt-r13 (47,740 cells, fresh ~12:36): triaged
  findings.jsonl first-hand (10 shards, 3,957 rows):
  - DECODER buckets: ZERO rows (no DEC_DIFF/DEC_ZERO_ASYM/CROSS_FAIL/
    ROUNDTRIP_FAIL/ORACLE_BAD/NONDET/CRASH/TIMEOUT). Decoder-vs-Apple
    full-tier status now CONFIRMED clean on battery (was unconfirmed).
  - ENCODER: 3,957 ENC_DIFF only (e00 137 / e01 1,821 / e05 996 / e09 1,003).
- Smoke tier PASSES (1,232 cells, e05 only, seeds 0/76/77).
- ENC-BATT-R14 PARTIAL-2 (all legs negative, §3 unit green); r14 battery
  STARTED 12:36 (empty shards). Freeze: no src edits, no port_cli
  rebuild until r14 summaries land (else confound their failset diff).
- Plan: decoder-first beyond battery coverage (battery DEC checks only
  valid encoder outputs). Own black-box probe decprobe.py: valid Apple
  bytes + truncations / bitflips / splices / empty / foreign × 4
  selectors, oracle dec vs port dec status+bytes. Binaries used
  read-only (no rebuild). Encoder: no touch (encbatt owns lzmesh_enc.c;
  R13/R14 residue = architectural, no cheap gap per reports).

## PARTIAL-2 (root causes pinned, 3 classes)

- Probe dg1: 8,233 malformed-input dec cases, 40 gaps, ALL oracle-ok /
  port-refused, all single-bit flips. Battery DEC still zero (valid
  streams unaffected by design; fixes widen accepts only).
- Class-1 SUFFIX-OVERREAD (7: U3FAIL src1481): index mutant empties
  suffix lane; Apple reads THROUGH lane end into neighbor bytes
  (proven: double-mutant b29=0x03,b30=0x00 refuses = read-through-1
  -> C13; zero-fill would accept). Fix: lane readers bound at bs end.
- Class-3 HUFFMAN-OVERREAD (32: U3FAIL src1066): lane-data flips push
  Huffman consume past lane end; Apple reads through (full-len out,
  differs). Same fix (peek/read_bits/decode_sym/suffix all bs-bound).
  Peek change safe: valid streams' consumed bits always real, so sym
  identical; only overread cases change (were refuses).
- Class-2 LIT-RUN-CLAMP (1: U3FAIL src1608): lenbytes u32 overhang.
  Apple accepts u s.t. wblk+run <= round32up(ds) (pinned N=500/1000/
  2000: caps 508/1020/2012 = round32-4 exactly), clamps copy to ds
  (emits ds exactly). Port pre-rejects any overhang. Fix: round32
  validation + take=min(run,ds-wblk,lit-room). Match path verified
  symmetric-AGREE (256/256, no fix). ds-vs-litc bound ambiguity noted
  (unobservable: end-checks mask; chose ds = output staging).
- R14 battery execution COMPLETE (10/10 shards, sum ENC_DIFF 3,957,
  other buckets TBD by owner lane). No src/port_cli touch until R14
  file marks COMPLETE; fixes verify first in tmp/portgap/dbg copy.

## PARTIAL-3 (round32 refined to REPEAT-only, re-verify running)

- Full neighborhood (20 fresh blobs, 116,612 single-bit mutants +
  truncs): gated-ungated fix left 835 gaps, 0 over-accepts, all at the
  round32 check (multi-token e01/e05/e09, ds=4096 aligned), all final-
  fill overhangs (take fills ds AND litc). round32up(ds) as universal
  bound REFUTED (4th kill: aligned ds has zero slack yet Apple
  accepts overhang 128+).
- Root split by LIT MODE (mechanism: memset-size validation vs
  streaming copy): P1 streaming-lit (e01-4096-textlike HUF lit)
  br[14] sweep: oracle 254/256 (refuses only 0x00 short-run C18-end
  + 0xFF 5B-overrun C16) = pure clamp, no declared validation. P2
  REPEAT-lit (e00 run-4096, ds aligned): oracle EXACTLY 1/256 (zero
  slack) = round32 bound holds 4/4 (caps 512/1024/2016/4096).
- Fix refined: round32 check gated on ss[2].mode==REPEAT; streaming
  lit pure-clamps. P1-gated re-sweep: 256/256 agree, 0 divergences.
  dg1 40/40 still closed byte-exact. Full neighborhood + valid-192
  re-run in flight; land to src after 0-gap confirm.

## PARTIAL-4 (TRUE bound = lit_used+run <= r32(ds), all domains fit)

- Gated fix produced 109 OVER-ACCEPTS (e00 blen-188: 5B-u32 overhangs
  in HUF-lit single-token block, oracle refuses). Lit-mode theory
  DEAD; form theory also dead (e01 5B run=2512 accepted). Decisive
  data: bounds triples (wblk,run,lit_used,litc) x835 fit ONE rule:
  lit_used+run <= round32up(ds) -- exact on REPEAT e00 (lit_used=1:
  caps 512/1024/2016/4096), on e00-HUF 5B (lit_used=1, refuses
  u>=2020: 1+2023>1024), and on all 835 multi-token (e.g. 1577+2512
  =4089<=4096 accept; P1 96+257<=4096 all accept).
- Mechanism: Apple lit staging buffer = round32up(ds), validated on
  DECLARED run at lit-stream position, then clamped copy to ds-room.
  Fix: single check, no mode gate. e00-188 full flips: 0 div (was
  22). dg1 40/40 + P1 256/256 hold. Full 116k neighborhood + valid
  re-run in flight.
