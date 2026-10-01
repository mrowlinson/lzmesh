# QUESTION-p24fixed-1 (hit-provenance: which take-interior stores feed later takes)

lane: p24-fixed | cell: text-256k L9 enc fixed-cost gap 82ns vs 12ns/take (slope shipped V5, fixed 70ns remains)
filed: 2026-10-01 ~03:05 UTC (lane open ~02:55; first Q <=30min rule)

## Need (behavior-only, output census, load-robust — no timing)
Port pays ~6 stores/pos eager (direct+span+flood x h3/h2/h1); oracle ~1x/pos
lazy-backfill (HINT-P23-DIRTY-LAZY V4). Fixed gap needs hit-provenance: which
take-interior positions' stores are actually READ by later takes vs pure
overwrites? A position never read is dead-store volume, not search.

Bed: text-carrier plants. Take at m (controlled len L in {8,16,32}, NEW and
REP variants), then downstream query at q = m+L+gap (gap in {4,64}) whose
best match could come from interior pos i in {m(first), m+L/2(mid),
m+L-1(last)} vs an older writer at same key. For each (L, i, NEW/REP):
encode e09 via oracle_probe + port_cli (black-box both), D-CENSUS token
stream, report downstream take dist: HIT-INTERIOR (dist == q-i) vs
HOLD-OLDER (dist == q-old). Per side.

## Verdict wanted
1. Per-side table: (L, i, NEW/REP) -> HIT-INTERIOR / HOLD-OLDER / VOID.
2. Any (L,i,type) cell where sides differ (diverge = store-discipline evidence).
3. NEW-vs-REP split: does REP-take interior stay queued/invisible longer?

## Tried
Lane just opened; own q5probe store census runs in parallel locally (counts
stores/probes/visits per take on text-256k). Memo grid is the independent
behavioral arm. Priors: V5 unconditional stores (FULL NEW=0 FIXED=2);
P22 PMU compute-volume 9x uops; dirty-search MSH 1-candidate/table.

## Exhibits
None yet (this Q precedes own census by design — memo arm starts blind).
Constraints: black-box beds ONLY (oracle_probe plumbing; no disassembly,
no teardowns, no patents). Counts/census may run LOCAL (load-robust).
