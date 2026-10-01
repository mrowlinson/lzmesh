# QUESTION-r2decode-1 (sym/length census — sizes the bit-reader bets)

- Lane: r2-decode (Round-2 decode family, base 401b06b2). Territory: text/mixed
  dec L1/L5/L9 (-76% to -83% vs Apple, LANE-MATRIX-GATE SEPARATED).
- Need: B1 census (HINT-P9-SYMDEC, still open): per-lane symbol counts +
  code-length histogram for main (maxlen 10) + meta (maxlen 5) tables on the
  BENCH corpus decodes (text-256k, mixed-128k; L1/L5/L9 Apple-encode bytes as
  fed to port dec). Number-first: syms/lane, len histogram, mean bits/sym.
- Why: sizes my two bets — (a) word-buffer refill rate (8 lane hold/bits,
  refill every ~N syms from mean len), (b) u32-peek win (3 loads -> 1).
  Refill-branch cost vs killed-guard math needs mean len, not maxlen.
- Tried: read HINT-P9/P10-SYMDEC + P10 ship (guard-once + x8 rounds landed,
  word-buffer deferred). Own counter probe planned in parallel; memo bed
  triangulates / saves a build cycle.
- Exhibits: HINT-P9-SYMDEC bets 1-3, HINT-P10-SYMDEC S1/S3, dec.c
  lz_u6h_decode_sym_unchecked (:1356) + unchecked_budget (:1381) @401b06b2.
- Behavior-only: counts from bench corpus + own-source probes. No
  reference-internals asked.
