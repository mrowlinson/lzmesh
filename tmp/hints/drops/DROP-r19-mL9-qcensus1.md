# DROP-r19-mL9-qcensus1 (mixed query census: 84-90% tier range-death; ticket = tier-load prefetch)

lane: r19-mL9 | tip 3fec8aa3 | rig: count-only hooks in u37_best/rep_best_r0/slot_best_r0/extend (NVME bed_q), bytes EXACT both cells, n=1.

## mixed per-rep (22113 best calls; 26% hit / 74% full-miss)
- REP: p0 22112/9w, p1 22103/17w, p2 22086/14w. 66K probes, 40 wins. all-miss cheap (fuse+head, no extend).
- H1: 22072 entries: range-dead 18643 (84%!) / head 292 / filt 0 / win 3137 (14%).
- H2: 18935 entries: range-dead 16997 (90%!) / head 261 / filt 0 / win 1677 (8.9%).
- H3: 17258 entries: range 3517 (20%) / head 12650 (73%!) / filt 122 / yf 0 / win 969 (5.6%).
- EXT: 11398 extends x avg 13.6 = 155K bytes (NEON, minor on mixed).

## text per-rep (32620 best calls; queries WIN 73-76%)
- REP: 134 wins / ~98K probes. H1: range 24% / win 75%. H2: range 26% / win 73%. H3: win 76%.
- EXT: 64703 x avg 7.4 = 479K bytes (3x mixed; text extend-heavy).

## read
- mixed queries pay hash + dependent big[] LOAD (8MB random, L2-ish ~15c) then die at range 84-90%. miss path ~= rep 15c + 3 tiers x ~20c ~= 60-70c x 16K full-miss queries ~= 1M cyc ~= 13% enc. this is the mixed whale inside best-call 27%.
- cause = input repetition (mixed 7-grams mostly unique -> EMPTY slots), not occupancy. text wins because repeats hit.
- TICKET T-prefetch: hoist h2/h3 slot hash + prefetch at h1-entry (loads pure reads; verifies/extends stay ordered; strict winner-fail preserved). overlaps ~2 load latencies on the 86% h1-miss path. cost = 1-2 extra hashes on h1-win paths (14% mixed / 75% text).
- TEXT RISK: h1-win 75% pays wasted hash+prefetch (+ cache pollution on unused lines). Air affected-cells gate decides (0-slower incl text). L5-neutrality: slot_best_r0 shared L5/L9 (level param) — gate L5 cells too.
- alternatives: rep-probe trim (40 wins/66K — micro, skip); extend-NEON (mixed-minor, text-major — sibling territory); YF-gate (0 declines mixed — dead).

## next
- build T-prefetch variants (h2-only / h2+h3 / all3-prefetch) -> FULL bytes -> -S datum -> local PMU pair (loads/L1D, load-robust) -> Air n=35 if priced.
- PMU claim via dispatcher (relay rule) before xctrace.

## consumes
- DROP-r19-mL9-shape1 (best-call 27%) | ANSWER-r18-mL9-1 (R2trail prefetch-gating idiom) | S35 (H9 L5-neutral template).
