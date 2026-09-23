# T5-RIDER-SCOUT — which riders runnable pre-wall-lift (replay lane)

Date: 2026-09-17. Lane: replay (rider scout). PLAN ONLY, zero executions.
Reads (4): T5-EXTENDED-PLAN full + T5-EXTENDED-R1 full + T5-REPLAY-R1 full
+ MAILBOX tail (#104 L4784-4828 + #105 L4830-4874, file ends L4874).
FORBID honored: no main LZMESH, no evidence, no .c. No commits.

Authority: core NOT-GREEN sealed-legs (R1 §6); riders ALL untouched to
date (R1 §6: explicitly NOT run). Oracle-live synthetic path PROVEN
pre-lift (R1 §4: 2/2 IDENTICAL support-only) but NEVER a rider leg
(#105 framing: never cite live-2/2-as-T5-legs). #53/#58 STANDS (zero
wrap probes anywhere; credit ONLY M23 T6 7/7). Q15-ROUND still owed,
NOW-SATISFIABLE-post-GREEN (#105 item 8).

## 1. Per-rider disposition

| Rider | Inputs sealed? | Disposition |
|---|---|---|
| R-T5FULL (T5-full remainder) | SPLIT: filed-text rebuild unsealed; oracle remainder sealed (triage list + queryprobe/testlane vectors) | SPLIT — port-only rebuild runnable NOW; oracle legs GATED |
| R-WRAP (first wrap probes) | NO — fresh probes, no corpus; oracle cross-legs need live oracle only (proven R1 §4) | RUNNABLE NOW (probe-complete + record; verdict-grade gated) |
| R-S52 (sweep-132+126) | YES — sweep vectors + filed expectations via sealed lanes; oracle legs | GATED (wall-lift) |
| R-COMP (COMP-R10 direct) | YES — COMP-R10 direct debts (triage) + compverify vectors; direct legs | GATED (wall-lift) |
| R-Q15R (Q15 remainder fallback) | YES — Q15 p/q/r/s/t goldens sealed (queryprobe); PLUS fallback-only gate | GATED + FALLBACK-ONLY (skip-clean if Q15-ROUND ran standalone) |
| R-U18S (u18 p33..56 skew) | NO — cheap synthetic skew probe, no corpus; oracle live proven | RUNNABLE NOW (probe-complete + record; verdict-grade gated) |

Detail:
- R-T5FULL: runnable-now subset = M36-T5 filed-text rebuilds as
  FROZEN-style port-only redrives (ZERO oracle, per T5-FROZEN recipe;
  unrebuildable = recorded gap, never silent). Oracle remainder needs
  triage remainder list + R22-direct + sealed vectors + W1-W4.
- R-WRAP: bar = legs-run-complete (plan §4); finding opens wrap rows
  only, never T5 rows. Pre-lift run = probe-complete + cross-legs
  recorded; verdict grades outcome at wall-lift.
- R-S52: audit-owed pair leg with core; needs sweep vectors staged (W3)
  + oracle pin + budget-cap + LONG-run. No unsealed subset in allowed
  reads — full HOLD.
- R-COMP: long-owed direct leg; needs debt list + vectors + oracle +
  budget-cap + LONG-run. Full HOLD.
- R-Q15R: standalone Q15-ROUND PREFERRED (plan §1 GREEN-landed update);
  rider is fallback, never first choice. #105 item 8: Q15-ROUND still
  owed → fallback NOT yet moot, but re-check at staging: if Q15-ROUND
  ran, R-Q15R skipped-clean (no legs, recorded skip, never silent).
  If still unrun: needs sealed goldens + oracle + W1-W4.
- R-U18S: cheapest leg; parent decides (plan §1). Pre-lift run =
  probe complete + recorded; verdict grades.

## 2. Runnable set sequencing + bars

Runnable NOW (short-horizon, storm-compatible per R1 precedent —
unit/smoke/synthetic all ran from storm session; no resume needed):
1. R-U18S first (single cheapest probe).
2. R-WRAP second (first probes + oracle cross-legs; still cheap).
3. R-T5FULL port-only rebuild subset third (FROZEN-style, ZERO oracle;
   may share M38 dec-freeze artifact with T5-FROZEN hygiene).

Bars (plan §4, each separate verdict):
- R-U18S: skew probe complete + recorded; verdict grades. 0 asym.
- R-WRAP: probes executed + cross-legs recorded; 0 silent skips.
- R-T5FULL-port-only: rebuilt legs meet port-side expectations;
  unrebuildable = recorded gap. No oracle claim.
Scout bars: rc/len/sha logged per leg; spec v2 pinned per leg (no v3
legs pre-compile); freeze re-verified pre+post (R1 §0 pattern); any
asym = finding (plan §4 P0-vs-P1); rider RED never re-opens core.

## 3. Gated set with unblock conditions

All gated legs need wall-lift gates W1-W4 (plan §3) + budget-cap ruling
(coordinator, BEFORE staging) + oracle pin 60080c8a no-drift (HOLD per
R1 §4 — liveness ≠ pin check) + parent-sanctioned LONG-run (W4;
storm-runners cannot satisfy verdict-grade runs):
- R-T5FULL-oracle: unblock = triage remainder list + R22-direct +
  sealed vectors granted (queryprobe + testlane) + W1-W4 + budget-cap.
- R-S52: unblock = sweep-132+126 vectors + filed expectations staged
  (W3) + W1/W2/W4 + budget-cap.
- R-COMP: unblock = COMP-R10 direct debt list + compverify vectors +
  W1-W4 + budget-cap.
- R-Q15R: unblock = (a) Q15-ROUND status re-check at staging — ran →
  skip-clean, still unrun → proceed; (b) Q15 goldens granted +
  W1-W4 + budget-cap. Golden bytes reproduced byte-exact; any delta =
  finding, never silent.
DUT note: decoder riders run on post-regrind M38 dec freeze
(port_cli 549d27ab, 1928L/70901B); M39 DUT acceptable iff dec tree
verified untouched (R1 §0 EXACT pre+post). If ANY merge touches dec:
re-freeze + FULL re-run. Never splice freezes.

## 4. Gaps + never-cites

- Budget-cap ruling owed (coordinator) — blocks ALL oracle legs at
  verdict grade, runnable set included for grade (probe-complete OK).
- Pin 60080c8a vector sealed — no-drift check owed at wall-lift.
- W4 LONG-run sanction owed — pre-lift runs are probe-complete /
  hygiene only, never verdict-grade GREEN claims.
- R-Q15R status check owed at staging (Q15-ROUND ran? → skip-clean).
- T5FULL remainder list + R22-direct + COMP-R10 debts: fold-or-carry
  at staging (triage), never silent.
- Never-cites: live-2/2-as-rider-legs; riders-run (ALL untouched);
  wrap-proven (M23 T6 7/7 only); Q15R-first-choice (fallback only);
  FROZEN-as-rider-grade; v2/v3-spliced claims; #96-P0-formal /
  R8-6/11-as-current (supplement governs).

READS: 4/4 hit (plan, extended-R1, replay-R1, mailbox tail #104+#105).
1 write (this file). No LZMESH/ contact. No commits.
