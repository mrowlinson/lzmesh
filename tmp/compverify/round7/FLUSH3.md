# FLUSH3 — R7 task 3: E2a split corpus (2026-09-17)

Probe `e2a.py` -> `e2a.jsonl` (36 cells), `E2A.txt`, vs FROZEN M22
bin-freeze/port_cli (pinned after sibling 08:19 decode relink; see
note below). Legs: tag, self-exact, oracle-accepts, p_dec_o,
byte-ident, determinism, first-header ds + frame hex.

- 36 cells: port COMP 34/34 self, ORACLE-ACCEPTS 34/34, p_dec_o 36/36,
  ident 29/36, nondet 0, crash 0.
- o53 PIN EXACT: n=22027 -> 53B byte-identical, ds chain [16385,5642]
  (first header ds0=16385 both; tail = n-ds0 by exact decodes).
  2-block onset n=16398 49B ident; 16400/32768/32780/49153/49154 53B
  ident; zeros texture ident everywhere.
- U20-B1 CONFIRMED: 3-block cells 49166/49170 75B + 62880/62881/65535
  79B ALL byte-identical (both textures). Middle header `01 00800000`
  = ds 32768, Apple's own bytes. o79 count+shape exact.
- U20-TAIL13 FALSIFIED (new, precise): oracle has NO tail minimum
  beyond TEST2. Tail 9..12 -> oracle splits with a RAW tiny-tail block
  (n=16394..16397: 41/42/43/44B = 27 + RAW(1+4+9..12); n=49162..49165:
  67/68/69/70B = 27+26 + RAW tail; tail-12 hex shows tag `00` +
  12 literals). Port absorbs tail<13 -> single-27B / 2-block-53B.
  Divergence windows: r1 in 9..12 (n 16394-16397) + r2 in 9..12
  (n 49162-49165) = 8 cells in L0-run space. All port-side frames
  legal (self + oracle-accepts PASS); fix = drop TAILMIN to TEST2
  (absorb tail<=8 only) + RAW tiny-tail shape (enc-lane owned).
- Boundaries agree: r1=8 (16393) single-27B ident; r2=8 (49161) 2-block
  53B ident; r2=1 (49154) 2-block [16385,32769] ident.
- L1/5/9 no-split guards: 6/6 single-27B ident. Small singles frozen:
  n=22/258 23B ident, n>=259 27B ident. n>65535: port-RAW vs
  oracle-COMP = carried U10-CNT open (unchanged).
- Note: my e2a.py `blocks()` offset parser mis-fires on multi-block
  frames (later-block layout != assumed 26B slots) — reported as None
  in E2A.txt. Verdict rests on byte-identity + first-header ds0 +
  frame hex, all unambiguous. No rerun needed.

MID-RUN EVENT (08:19): sibling lane rewrote src/lzmesh_dec.c + rebuilt
port_cli (hash dc32d2bb -> 34960235, same size). Encode-side spot check
old-vs-new identical (SHAPE-R 25B, E2a 53B, u15 shape). R7 stays pinned
to frozen M22 binary for all probes (shaper rerun vs freeze:
byte-identical files). HEAD-vs-freeze valid-shape diff sweep runs in
task 4 to certify the decode change moves nothing here.

VERDICT task 3: E2a SPLIT-POSITIVE — budget schedule + o53 + U20-B1
middle confirmed byte-identical with Apple; only the 8-cell sliver
windows diverge (port-absorb vs oracle-RAW-split, legal both sides).

Next: task 4 full COMP corpus (R6-verbatim harness + m12proof) +
shapesuf cross-check + HEAD-vs-freeze sweep + delta.
