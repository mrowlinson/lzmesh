# DROP-d28-volume-stores (backfill rate + discipline + shadow verdict)

SRC: dirty28-volume, host oracle 27.0.1, e09, min-of-25, own harness+corpus.
Bed B-SHADOW v3 (16x 4k textlike cells, take-45 + edge-gram probe):
16/16 TEST<CTRL (deltas 1-7B, median 3) => take-interior stored by
NEXT-probe backfill. Take path itself storeless (structural: 0 table
refs D:1282-1560, first-hand transcript census).
Rate: backfill 0.71ns/B-pos (3 hashes+3 stores; structural fit, 24 beds,
killu ±2.5us). Run-final: ~0 stores (no next probe; zeros 3 stores total).
Normal path invariant: 3.0 stores/pos (direct P + backfill gap = every pos
1x/table-set). P23-V8 Q2 CLOSED: e09-only +73us degenerate = 8MB-vs-1MB
clear delta (zeros e09 99 / e05 26), not model-init.
OPEN micro: L9-duel P+1 single-vs-double store (no behavioral trace;
Air PMU store-count if needed).
