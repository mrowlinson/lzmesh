# V1: u32 peek (HINT-P10-SYMDEC S1)

File: lzmesh_dec.c (md5 7b7ce763b3666938e4b87ef11106a208). Diff: v1-vs-base.diff.
One file, dec-only, no table/build change (Moffat do-not-bed honored).

## Design

- `lz_u6h_decode_sym_unchecked` -> `..._unchecked32`: 3 byte loads +
  shift/or -> one `lz_u3_mc_ld32` memcpy-u32 (P6-W5 idiom; BE leg
  byte-assembles for LE-correctness). Peek value-identical: sh<=7,
  maxlen<=10 => peek bits live in bytes [off,off+2]; 4th byte unread.
- `lz_u6h_unchecked_budget` gains `margin` (4): byte leg
  room=(cap-margin)*8 proves the u32 window; margin=2 reproduces P10
  exactly. Conservative by design (sufficient, never wrong).
- Checked-tail ladder in `decode_sym_fast`: +4 (u32) / +2 (3-byte,
  verbatim) / guarded (verbatim). Same peek all three legs.
- FAIL parity by construction: same guards, same len FAIL, same bpos;
  fuzz-proven (see below).

## Prescreen (local, load-robust)

- Build: 0 warnings. Units: 1076 PASS (base-identical count).
- Smoke base-vs-V1: 1088 cells, buckets {}, PASS (tmp/r2decode/pre-v1-smoke/).
- FULL base-vs-V1 (seeds 0..16, e00,e01,e05,e09): 12784 cells, buckets {},
  PASS (tmp/r2decode/pre-v1-full/summary.json). NEW=0 FIXED=0.
- FAIL-parity fuzz (truncated bytes, 482 vectors incl. cuts 0..n):
  482/482 identical rc+bytes (tmp/r2decode/failparity-v1.tsv).
- Census deltas (probe, 24 cells): sym totals + len hists IDENTICAL;
  only L0 round->tail shift -80 (text) / -56 (mixed) syms = 0.03%
  (margin-4 byte leg; predicted ~13/substream, measured 13.3).
  tmp/r2decode/census.tsv (base) + census-v1.tsv.

## PMU (local xctrace, decode-only looper, text-256k L9 x300, r1..3)

- ld_uop_spec: 8.356e8 -> 8.144e8 = -2.53% = 1.01 loads/sym
  (base fuses ldrh+ldrb = 2 loads/sym per .s audit; V1 one ldr).
  Spreads 0.28%/0.58% — effect >> spread.
- branch retired -0.3% (within V1 run spread 0.65%): NO CLAIM, as
  designed (V1 targets loads, not branches). Cycles noisy (load): no claim.
- Method/cells: tmp/r2decode/{r2dec_loop.c,run_pmu.sh,agg_dec.py,pmu/}.

## Ask of gate lane

Air matrix-gated base-vs-V1 (decode cells L1/L5/L9 + L0); byte gate
FULL/HOLD/FRESH NEW=0. Expect: small L1/L5/L9 dec win (1 load/sym off
the hottest loop), ~neutral L0 (coverage shift 0.03%).
