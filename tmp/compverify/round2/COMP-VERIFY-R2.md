# COMP-VERIFY-R2.md — COMP-byte verification round2 (2026-09-17 05:33)

Harness: `round2/harness.py` (101 cells) -> `results.jsonl`, `SUMMARY.txt`.
Binaries: portrepo `port_cli` (rebuilt 05:24:36, newer than src) +
`oracle_probe` (black-box stdio, DECODE_SIZE for dec). No source read
(DECISIONS.md + stat/wc metadata only).

Corpus note: reconstructed from COMP-VERIFY.md §2 (24 runs/sel x4 =
16 n>=22 + 7 n1..21 + 1 n0, bytes rotating 41/00/FF; + 5 e05 non-runs:
seq/text/altAB/period7/lcg). Round1's exact cell bytes were not re-read;
oracle histogram reproduces round1 EXACTLY (68/29/4), supporting delta.

## 1. Merge confirm (close-pending)

DECISIONS.md still M10 (05:18:08) after 8-min poll — mergebuild close
entry lagging. Src quiescent 11 min at verify time:
- src/lzmesh_dec.c 05:22:07 1063 lines = u6b-flush4-final (D-B1 RAW/REPEAT
  + D-B2 + D-B3-RAW + D-B4/D-B5; Huffman held fail-closed per GAPLOG-u6b).
- src/lzmesh_enc.c 05:22:42 1513 lines = u10-L0 + u11-0x07 (M9 u11-only
  was ~1410; +~100 = u10 L0 section; GAPLOG-u10/u11 both flushed final).
`make all` exit 0 (nothing-to-do; binaries current). Verified on this
state; re-run if mergebuild lands further bytes. No commits.

## 2. COMP rate (port enc): 48 -> 64

101 cells: COMP=64 RAW=33 END=4 fail=0. Oracle: COMP=68 RAW=29 END=4
(identical to round1). Per-selector port COMP: e00/e01/e05/e09 = 16 each
(e00 was 0 — u10 L0 run shape live; all n>=22 runs COMP all levels).
Non-runs: port RAW 5/5 (general COMP still blocked, expected).

## 3. Self-roundtrip port dec(port enc): 0/48 -> 64/64

97/101 PASS (all n>0); 64/64 COMP + 33/33 RAW. The 4 n=0 cells exit-10
symmetric with oracle (empty-framing artifact, same as round1).
Determinism: re-encode byte-identical (0 nondet). Zero crashes/timeouts.

## 4. Oracle cross-check

- enc byte-ident 33/101 -> 97/101 (+64: every run COMP now byte-exact
  vs Apple, incl L0 0xC0 shape; only 4 non-run cells differ).
- oracle dec(port enc): 49/101 -> 97/101 (Apple accepts ALL port output
  incl 64 COMP — U7-LIT0 fix + L0 shape verified against real Apple).
- port dec(oracle enc): 29/101 -> 95/101 (+66). 2 residual refuses (below).
- All refusals clean exit 10, no corruption anywhere.

## 5. Residual gaps (lane-owned, all fail-closed)

- Enc (E-B2-general): 4 non-run cells port-RAW vs oracle-COMP (seq 285B,
  text 61B, altAB 29B, period7 29B; lcg random is oracle-RAW too -> ident).
  Needs scheduler + R-100/R-002 + Huffman packer. Matches round1's "4".
- Dec (Huffman): port refuses 2 oracle-COMP non-runs (altAB, period7 —
  tiny Huffman-packed shapes; u6b held Huffman fail-closed). seq/text
  oracle-COMP (REPEAT/RAW-lane shapes) decode PASS.
- e00-run gap (16) CLOSED. Run-shape lane fully at parity: emission,
  roundtrip, cross-checks, byte-identity 64/64.

## Round1 -> Round2 delta

| metric | R1 | R2 | delta |
| port COMP emitted | 48 | 64 | +16 (L0) |
| COMP self-roundtrip | 0/48 | 64/64 | FIXED (u6b fetch) |
| oracle dec(port) | 49 | 97 | +48 (U7-LIT0 + L0) |
| port dec(oracle) | 29 | 95 | +66 |
| enc byte-ident | 33 | 97 | +64 |
| crashes/nondet | 0 | 0 | clean |

VERDICT: decoder fix CONFIRMED merged + effective; COMP self-roundtrip
PASSES 64/64; cross-checks improve on all axes; byte-identity at parity
for all run shapes. Remaining 4+2 non-run cells are known lane-owned
gaps (E-B2-general enc, Huffman dec), correctly fail-closed.
