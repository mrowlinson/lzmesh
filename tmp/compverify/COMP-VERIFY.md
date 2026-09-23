# COMP-VERIFY.md — COMP-byte verification post-u9-merge (2026-09-17)

Harness: `harness.py` (101 cells) -> `results.jsonl`, `SUMMARY.txt`.
Binaries: portrepo `port_cli` + `oracle_probe` (black-box stdio, DECODE_SIZE
for dec). No source read (DECISIONS.md + mtimes only).

## 1. Merge confirm
DECISIONS.md (05:02:59) holds MERGE-M5/M6/M7; enc.c mtime 04:57:58;
`make all` exit 0, binaries current. No source touched.

## 2. COMP rate (port enc)
101 cells: COMP=48 RAW=49 END=4 fail=0. Oracle: COMP=68 RAW=29 END=4.
Runs (24/sel): e00 0 COMP (L0 RAW by design); e01/e05/e09 16 COMP each —
every run n>=22 incl. 0x00/0xFF bytes; n<=21 RAW; n=0 END.
Non-runs: port RAW 5/5 (general COMP blocked, expected).

## 3. Self-roundtrip port dec(port enc)
49 PASS (all port-RAW) / 48 COMP exit-10 (decoder fail-closed, MERGE-M4)
+ 4 n=0 exit-10 symmetric with oracle (empty-framing artifact).
Determinism: re-encode byte-identical. Zero crashes.

## 4. Oracle cross-check
- enc byte-ident 33/101: 29 RAW + 4 END; 0/48 COMP pairs identical.
- oracle dec(port enc): 49/101 (all port-RAW; 0/48 COMP).
- port dec(oracle enc): 29/101 (all oracle-RAW; 0/68 COMP).
- All COMP refusals clean exit 10, both directions, no corruption.
- run22/e05: 23B both, single diff @off10 port 0x47 vs oracle 0x07
  (token lit field; reproduces MERGE-M7).

## 5. Byte-identity progress
RAW lane fully at parity (29/29 + 4/4 END). COMP lane: emission LIVE
(48 cells, 1-byte-from-oracle on run shape) but identity blocked on
enc token-lit fix (U7-LIT0, lane-owned) + port COMP decode (fetch F1,
lane-owned). Oracle-COMP port-RAW gap = 16 e00 runs (L0 shape
unimplemented) + 4 non-run compressible (scheduler/R-100/R-002/Huffman).

VERDICT: COMP emission CONFIRMED post-merge; roundtrip/cross-check of
COMP cells correctly FAIL-closed pending decode lane + token fix.
