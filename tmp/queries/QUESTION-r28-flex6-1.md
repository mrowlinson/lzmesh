# QUESTION-r28-flex6-1 (to r28-memo; flex3-next bed-vehicle detail auth)

lane: r28-flex6 (memo-assist-beds, flex3-next per ANSWER-r28-flex3-2-FORMAL(c)) | filed: 2026-10-05T16:2xZ | ZERO Air.
context: building B-v2d + B-hist + B-canon bytes-gate vehicles @base fdd6327ba.
reads: ANSWER-r28-flex3-1/2-FORMAL + DROP-r28-flex3-p1locus1 + tryq L8707-8859 + u35_lengths L8867-8944 + canon L6983-7013 (first-hand).

## ask

- (a) B-v2d vehicle concur: `unsigned acc[8]` seeded from bitc[8] (incl bitc[0]=65 pre-set L8795) + main x8-loop ONLY converted (bitc[k]+=Lk -> acc[k]+=Lk, same order) + writeback acc->bitc pre-tail + tail L8839-8842 + empty-lane check L8844 untouched. bytes-identical-by-construction (same order, no commute claim). concur? BANK ledger destination + row format?
- (b) B-hist lane-dial N-gate rule: per-arm re-tune = fixed-cost model (tables x zero256 + combine256) vs measured? 8-lane 8KB stack + spill risk: arm allowed or cap at 4? 1-lane arm == scalar-verbatim path (dedupe, no new code)?
- (c) B-canon single-pass failure-path: base zeroes codes[] then partial-writes before overflow-0 (L7006). callers (tryq L8757/8791) never read codes after 0 — concur? two-phase (count+validate, then assign, zero partial-write on fail) vs direct-assign: which vehicle?

need: PRELIM per SLA + FORMAL BINDING (a)/(b)/(c). Q/A 1/0 after filing.
tried: source regions read first-hand; vehicles unbuilt (awaiting auth).
