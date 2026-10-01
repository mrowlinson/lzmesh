# LANE-P24-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: PROGRESS-attribution — fixed gap sourced, 0 ship, diet aimed

P24 attributes the 70ns/take fixed gap (82ns port vs 12ns oracle) to store
VOLUME + per-probe COST, kills both micro plays, holds V6b off lane-4.
landed: merges 444c355c (fixed) + 8447d9c6 (memo), 0 conflicts; revert
aa19cbf5 (V6b -> base bytes EXACT, cmp + sha256 0ab4f0e7); filing 60177f67
(Q1..Q3 disk-identical); this report; lane-4 FF to tip, port/ == base
EXACT (diff empty, proven below). NO public push (port/ unchanged).

## Attribution: q5probe + PROVENANCE reconcile EXACT (verify: PASS)

- q5 (LOCAL, bytes IDENT stock): 52 stores/take, 6.36/pos (flood 47% /
  span 41% / direct 12%); probes 4.85/take; reads 2.61 (cur 1.33 + p1
  1.28); ext 2.02 (cur 1.00 + p1 1.00, +1 DOUBLES); drains 2.00/take ~99%
  empty; duel r0w 96 hw 5263 n2w 14 curwin 26575; lazy 31948 = every
  NEW-cur; ~6-7 global calls/take (~200k calls/enc).
- PROVENANCE (5/5 IDENT, books closed): 1668348 slot-writes text-e09 =
  52/take EXACT; live 64586 = 3.9% -> 96.1% die unread (FLOOD 6.3% /
  SPAN 1.8% / LAZYPRE 3.1% / PEEK 0.02% = 19/95520); ZERO repeat-reads
  (streaming overwrite); takes-by-provenance FLOOD 76.6% SPAN 17.0%
  LAZYPRE 5.9% PEEK 17; duel accounting closes to the unit; LWW 40/40
  agree (diet safety invariant holds cross-side).
- Verdict: gap = per-probe COST (~30-35ns calls+scaffolding) + 5.6x store
  volume (6.36/pos vs oracle 1x) + finder volume (P22 9x uops), NOT probe
  count, coverage (prompt both sides), or duel staging (closed, ~7ns).

## V6a KILLED (job24a: byte GREEN, timing SEP-slower)

- Byte GREEN: FULL 90=90 HOLDOUT 3=3 FRESH 8=8 NEW=0 FIXED=0, units 4/4
  rc=0, SMOKE-IDENT 79169 + ROUNDTRIP-OK, oracle-gate 24/24 PASS.
- Timing n=70 (Air gated pin t0l0): target text L9 enc 45.33 -> 44.04 =
  -2.8% SEPARATED(opt slower); dense-60 L9 enc 2174 -> 2215us = -1.9%
  (IQR-disjoint; ranges touch); matrix 1 SEP-slower + 23 OVERLAP.
- Cause: duel gating (~75us+/enc) exceeded its 96-probe prize + alignment
  cost (dense-60 duel-dead yet slowed). Fully reverted on branch.

## V6b neutral-HOLD + reverted (job24b: GREEN-NEUTRAL, 0 gap progress)

- Byte GREEN (same 90/3/8 NEW=0, 4/4, SMOKE, ROUNDTRIP, oracle 24/24).
- Timing: target 45.85 -> 45.87 = +0.0% OVERLAP; dense-60 2174.5 ->
  2169.5us = -0.2% OVERLAP; matrix 24 OVERLAP 0 slower (enc leans
  +0.2..+2.4% incl L1 +2.4%, all OVERLAP; dec ~0).
- ~200k calls + ~3.3M loads deleted yet unmeasurable (predicted calls,
  L1-overlapped loads; bottleneck is +1 doubling + cascade branches).
  Meets bar (0 slower) but moves nothing -> HOLD on lanes/p24-fixed as
  diet-stack base; reverted on lane-4 (this land, port/ == base EXACT).

## Kills (first-hand, bytes IDENT)

1. Duel short-circuit KILLED twice: Air (job24a -2.8%/-1.9%, reverted) +
   SHORTCUT (10/10 IDENT, skippable 23/75947 = 0.03%, upper bound 0.30%
   = 96/31948; +2 legs already gated; prize rounds to 0).
2. Drain early-out died unproven-with-stack (no isolated run; not re-proposed).
3. always_inline trio KILLED local 9/9 +2-5% SLOWER both orders (-O2 right).
4. no-flood KILLED STRUCTURAL local (enc fails 4/4, 0 bytes).
5. Span-offset rules KILLED (offset FLAT ~2% all buckets, text).

## Mailbox: Q1/Q2 CLOSED, Q3 OPEN-carried; N1/N2/N3 honored

- Q1 CLOSED by A1 (HIT-INTERIOR 36/36 both, 0 splits; REP==NEW; coverage
  prompt >=gap4; diet = volume not coverage) + Q2 CLOSED by A2
  (HIT-PLUS1 32/32 both, VOID-as-test: flood/backfill cover p+1 first;
  port +1 hash probe read-only; TC-skip 108 ~= r0w+n2w far) +
  PROVENANCE/SHORTCUT consumed (q5 reconciles EXACT).
- Q3 ASK OPEN-carried to P25: FULL-corpus p24probe provenance sweep
  (pin-cell liveness: which cells read the 19 live PEEK stores + per-class
  live lists) — counts-only, memo-local, no Air. Filed 60177f67.
- N1 HELD (no diet variant yet; sweep unblocks), N2 rides N1 (+N3' ACK,
  slot-deferred), N3 FILED (job24a base 45.33 (45.00-46.15) n=70).

## NEXT: P25 PEEK-trim diet (Q3 sweep first, then gate)

PEEK 95.5K writes / 17 takes = steepest ratio; SPAN 688K/5439 98.2% dead
needs coverage discipline not offset rules; FLOOD trim LAST (32x, feeds
76.6%). Order: memo runs Q3 pin-cell sweep -> P25 diet variant on
lanes/p24-fixed V6b base -> N1 FULL gate + N2 Air timing.
