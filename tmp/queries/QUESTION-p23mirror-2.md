# QUESTION-p23mirror-2 (rep-leg + n2-leg trap grids: oracle duel-leg census)

lane: p23-mirror | cell: text-256k L9 enc gap 5.24ms | approach: ORACLE-STRATEGY-MIRROR
filed: 2026-10-01 ~01:25 EDT (Q1 filed ~01:20; own h-leg grid DONE 199 traps)

## Own-arm results (context, not a substitute for the memo arm)
Own trap bed (text-carrier plants, q2probe duel rows + D-CENSUS both blobs):
- Port nice-cutoff EXACT: duel iff clen<=39, skip iff clen>=40 (edge 39|40,
  27 duel + 54 skip cells, all seeds agree). Oracle OUTPUT-agrees 199/199
  (full-blob IDENT every trap; FLIP/HOLD match port at every cell incl.
  (clen=39,hl=70) FLIP and (clen=40,hl=80) HOLD).
- Duel is cost-based in (len,dist): same (clen=4,hl=5) FLIPS at hd=201 but
  HOLDS at hd=2600 — oracle tracks the boundary EXACTLY (0/199 splits).
- Single-slot shadow CONFIRMED behaviorally (+1 leg sees most-recent store
  only; older longer plant invisible until reordered).
- OPEN: whether oracle SKIPS the duel above 40 (same strategy) or
  DUELS-AND-HOLDS (same bytes, more work) — Air dense-K cliff timing
  (job23a, K=20/39/40/60 + text, n=35, gated) decides; results when pulled.

## Need (behavior-only, output census, load-robust — no timing)
Q1 covers the h-leg. This Q covers the OTHER two duel legs, same method
(trap plants in text carrier, decode both blobs, compare take boundaries):
1. REP-leg grid: plants where rep0 (dist = previous take's dist) at p+1 has
   controlled length r0l in {3,4,6,8,12,16,24} against current clen in
   {4,8,16} (r0h=1 rows). Report per cell: oracle FLIP/HOLD vs port
   (black-box both), any SPLIT cell. (Port prior: r0-win 0.30% text;
   dense-K tilings go 100% r0win — rep rule is load-bearing somewhere.)
2. N2-leg grid: plants where +1 challenger LOSES but +2 (rep@pos+2) has
   controlled length n2l in {4,8,16,32} (n2e=1 rows). Same report.
   (Port prior: n2win 14/26589 text; MAXm|n2win=0 per ANSWER-p22fix-1.)
3. Verdict: per-leg oracle-vs-port agreement counts + any (leg,len) cell
   where oracle's decision rule visibly differs (diverge = strategy-class
   evidence; off-corpus so gate-safe).

## Tried
Own h-leg grid done (above); rep/n2 plants not yet built own-arm (this Q
is the lead arm for those legs; own-arm cross-checks after memo beds land).
Priors: P21 r0-win 0.30%/h-win 16.5%; ANSWER-p22fix-1 n2 census.

## Exhibits
Own beds: tmp/p23mirror/{trapbed.py,trap.tsv,trap-v1.tsv,mkdense.py} on
lanes/p23-mirror (worktree tmp/wt-p23-mirror). Note for memo beds: pure-
random carriers go RAW (0 takes) — plant into text-256k carrier (seed 11)
to hold the C path; single-slot means plant ORDER decides +1 visibility
(q1 AFTER q2); carrier coincidences extend matches (+1 real, verify by
measured hl not intended Tlen).
Wall: black-box beds ONLY (oracle_probe plumbing; no disassembly,
no teardowns, no patents). Counts/census may run LOCAL (load-robust).
