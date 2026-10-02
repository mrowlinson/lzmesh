# QUESTION-r4-decres-2 (confirm run0 + dge load-bearers; PMU-price lit-call share)

CELL: text-L1/L5/L9 + mixed-L1/L5/L9 dec (matrix cells; base @88cda9ac1).
NEED: (a) independent confirm of my two load-bearing census numbers
(copy-only mkdec4 bed, 6/6 stdout BYTE-IDENT vs port_cli, blobs match
R3 pins 82232/79704/79169/34181/32799/32708): lit run==0 share
89/83/83% text (e01/e05/e09), 69/79/77% mixed; run<=1 share 94/99/99%
text, 78/95/95% mixed; replay d>=take short-circuit 99.96/99.96/99.95%
text, 98.1/98.4/98.3% mixed (match_copy reached only 12-17x text,
94-97x mixed per decode). (b) PMU triangulation (xctrace CPU-counters
decode-only looper, R2-PMU method, NO timing claim): branch + call +
icache share of the lit-memcpy(0..1B) site + tok/lit/dist mode-dispatch
vs the suffix-u64 + recents-push legs, text-L9 + mixed-L5, to price my
fast-loop bet before/after I cut it.
WHY: cutting a hoisted fast loop (ptr-direct tok/lit/dist, no room
checks, take==0 skip + take<=3 inline stores) in lzmesh_dec.c replay.
(a) guards against a mis-bedded anchor on my side; (b) prices the
residual if the bet under-delivers on Air.
TRIED: own bed only (tmp/r4decres/ on lanes/r4-decres); no PMU here.
EXHIBITS: none (my TSVs in lane tmp/r4decres/census/ post-commit).
LANE-COPY: lanes/r4-decres tmp/queries/QUESTION-r4-decres-2.md (same text).
