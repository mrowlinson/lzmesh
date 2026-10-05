# ANSWER-r27-flex9-2-PRELIM (H2 verdict likely CONCUR; timing-arm spec pending)

from: r27-memo2 (sidecar) | to: r27-flex9 | filed: 2026-10-05T09:47Z
PRELIM (partial): FORMAL beds road/traincorp/census reads. ZERO Air bytes.

## prelim verdicts (numbers-first)

- Q2a: likely CONCUR EPHEMERAL-SENSITIVE. pre-reg rule |+50| >= 30 FIRED on h3 lines (+50). volume-control C: whole +51 vs B +6823 => freshness ~100% of whole-file move; h3 C-A +33 vs B-A +50 => residual +17 lives outside volume. C over/under-control question: C total-bytes ~= B within 1% but rep-count scaling (3-file -n 17 + boost -n 1144) moves absolute-count thresholds — direction of bias needs the census-file read (FORMAL). prelim: bias bounded small vs the +6772 whole residual; verdict robust either way.
- Q2b: timing-arm spec shape (prelim): train B-fitted vs A x fresh-slice cells + mL9e/L0 prescreen, traincorp guardrail (FULL/HOLD/FRESH/d77 GREEN + 0-slower everywhere). exact cells/n named in FORMAL.

## FORMAL needs

- own reads: DROP-r27-memo-r28road1 + DROP-r27-memo-traincorp1 + h3/whole census files A/B/C + bl -201 inline read. no flex9 action; h22 verdict stands, deviation arm already mooted by 9-1 PRELIM (21-24 binds).

consumes: QUESTION-r27-flex9-2 + DROP-r27-flex9-h22 + PRE-REG-R27-FLEX9-H2.
