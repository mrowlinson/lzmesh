# ENCODE-BATTERY-PLAN — 77-seed ENCODE battery plan post-M39 (PLAN ONLY, zero execs)

Date: 2026-09-17. Lane: battery-plan. Reads: FULLBATTERY.md +
DIVERGENCE-R8.md + M39-PLAN.md + M39-RECONCILE.md + MAILBOX tail (#95
L4365-4410). FORBID honored: no main LZMESH, no evidence, no .c. No
commits. 1 write (this file). PLAN ONLY — nothing executed HERE.

Status: this plan stages WHAT the post-M39 ENCODE battery must run +
bar + refuse + sequence WHEN parent sanctions it (after M39 lands).
Grind runner executes; audit grades next-audit.

## 0. Precondition tension (resolve before any grind)

- DIVERGENCE-R8.md (read-allow) shows 11/11 slices CHAIN-DONE,
  59752/59752 cells, ENC==16794 EXACT, DEC 0, ADV 0.
- MAILBOX #95 carries R8 as 6/11-partial "#87-stated, not re-verified"
  (R8-grade rides next-audit; R8 11/11 GREEN still the sole P0 closer).
- PRE-BAR-0: parent/coordinator confirms R8-GREEN (11/11 + bar §3
  baselines re-confirmed) BEFORE M39 (M39 T5) and before this battery.
  If the DIVERGENCE-R8 11/11 file is the GREEN record, cite it
  explicitly at grind time; if 6/11 is current, slices 42-76 run first
  under M38 freeze 549d27ab. Never grind this battery on ambiguity.

## 1. Scope (77 seeds x 4 selectors; cells; adv)

- Core: FULL tier ENCODE axis — 77 seeds x 14938 batterycorpus inputs
  x 4 selectors (e00,e01,e05,e09) = 59752 cells, zero skipped.
  DUT = post-M39 merged-tree port_cli (M39 B0-pinned). Same corpus,
  same harness (fullrun.py), same oracle pin as R8 (§2).
- Per-class census (R8 pins to beat, §3): E1 (RAW-vs-COMP),
  E2a (e00 multi-block, CLOSED at 0), E2b (both-COMP packing),
  E2c (COMP-vs-RAW). Per-selector + per-slice-cum + tag-census
  + COMP-match re-measured, never assumed.
- Decode legs confirmatory: DEC_ZERO_ASYM / DEC_DIFF / CROSS /
  ROUNDTRIP / NONDET must stay 0 (M39 B5: merge touches enc ONLY;
  decode byte-identical). Any DEC row = contamination (§3 T-tier).
- Adv tier: 45 forged vectors x 4 selectors = 180 cells, confirmatory
  (R8: 0 findings, holds CLEAR). Run in-campaign; s313-style legs
  out-of-wall stay out (R8 probe.py precedent).
- OUT of scope: u34-generalization census (u34-bar rides AFTER M39
  per M39-PLAN §1, never inside this battery); two-build leg (G5
  hard-blocker, separate); goldens at wall-lift (B6).

## 2. Oracle dependency (oraclecache zips MUST-KEEP — flag vs cleanup)

- Pins: oracle_probe sha256 `60080c8a…` (R7/R8 pin, no drift) +
  macOS 27.0/26A428 shared-cache libcompression; port DUT frozen
  post-M39 (sha + size recorded at grind).
- MUST-KEEP (flag vs cleanup, cleanup HELD 0-freed stands): all 4
  oraclecache zips + manifest (R7 regen set). Needed for (a) cache
  audit 112/112 live==cache, (b) oracle-tag census join over all
  59752 cells (R8: fail+tag01 16686 / fail+tag00 108 / pass+tag01
  13746 / pass+tag00 28596 / pass+lone-ff 616), (c) supplemental
  live re-encode of ALL failing vectors (R8: 16794/16794).
- Cache admissibility bar (R8 method, re-run fresh): slice-1 audit
  112/112 + supplemental live re-encode of every failing vector
  100% + harness per-cell input/output sha validation on all cells.
  ANY cache miss/mismatch = campaign INVALID, regen + re-run.
- Second-Apple-build gate still untested (FULLBATTERY Gate 2);
  record oracle id in campaign record, never claim two-build.

## 3. Pass bar (NOT ENC==0; per-class budget + contamination triggers)

ENC==0 is NOT the bar: pack9-state enc is pre-u34 (u34-generalization
ZERO per M39-PLAN §1; u33-SHAPE-E5 + u35-SHAPE-H1 arms only). The bar
is strict-narrowing + zero-contamination:

- G1 decode-clean: DEC rows == 0 (all buckets), ADV == 0. ANY >0 =
  contamination, campaign FAIL + flag (M39 B5 tripwire).
- G2 strict ENC narrowing: total ENC_DIFF < 16794 (R8 pin). No
  fixed target count — pack9 arms narrow e5/h1-shaped classes;
  record per-class + per-selector census as the new baseline.
- G3 per-class budget (vs R8 pins):
  - E2a stays 0 (R5 closure holds; ANY E2a row = contamination).
  - E1 drops (expect e05/e01 movement from u33/u35 arms; e00 RAW
    LANE-OUT per R37-ERRATUM — e00 E1 4515 EXACT expected, any e00
    move = contamination flag for review).
  - E2b/E2c re-census recorded (E2b 654 / E2c 108 baselines);
    moves allowed only downward-or-explained; any UP move in a
    class the merge diff cannot touch = contamination.
- G4 COMP-match non-regression: COMP byte-match >= 13746/30432
  (45.2% R8 pin); tag census re-joined; RAW/empty accepts hold
  (R8: 29212/29320 + 616 lone-ff accounting).
- G5 determinism: NONDET == 0 all cells; unit suite + selftest +
  M39 B1-B4 legs re-green on campaign DUT before grind.
- Contamination triggers (ANY fires = STOP + flag, no baseline
  adoption): DEC>0; ENC total >= 16794; E2a>0; e00 ENC moves;
  COMP-match drops; oracle/cache pin mismatch; DUT sha != B0 pin;
  any slice checkpoint vs re-baseline mismatch after resume.

## 4. Slice/chain recipe (11x7 + resume; R8 method)

1. Freeze DUT: post-M39 `make clean && make all` snapshot, exit 0,
   zero warnings; record sha + size; `make unit` EXACT vs M39-B1
   baseline + `make selftest` OK. Back up + restore `results/`.
2. Verify oracle pin (`60080c8a…`) + all 4 zips + manifest present;
   record mtimes. NO regen unless audit fails.
3. Run 11x 7-seed slices via fullrun.py `--resume` (absolute
   --oracle/--port paths). Per-slice rc=1 verdict-FAIL expected,
   chain continues; break only rc>=2. Last slice rc=1 + CHAIN-DONE.
4. Cache audit slice-1 (112/112) + supplemental live re-encode of
   ALL failing vectors (100%) + per-cell sha validation all cells.
5. Per-slice ENC cum recorded at all 11 slices (R8 pins for shape
   reference only — 1586/3130/4640/6171/7704/9274/10720/12182/
   13760/15274/16794 — post-M39 cum is a NEW baseline, never
   compared EXACT; compared per §3 G2/G3).
6. Triage: per-selector + E1/E2a/E2b/E2c split + smallest repros
   live-verified + bo/fo census + both-legs decode proof on all
   p<=o cells + tag census join + COMP-match re-measure.
7. Artifacts (round dir): findings.jsonl + summary.json +
   summary_fulltier.json (recomputed from 77 checkpoints) +
   vectors/ + checkpoints/seed-*.json + cache_audit.json +
   cache_audit_supplement.json + counts.json + run.log +
   adv_findings.jsonl + slices.log + DUT binary + triage scripts.

## 5. Sequencing vs M39-merge + R31-supplement + T5

Order (strict; parent sanctions each step):
1. R8-GREEN FIRST (§0 PRE-BAR-0; sole P0 closer; M38 freeze).
2. R31-supplement post-GREEN (P0-close → G6/G5/dec98→99; full
   OWNS-docket per #95-item-2; enc-merge NO-CLAIM adopted until M39).
3. M39 enc-merge (M39-PLAN §5 sketch; B0 pins BOTH hashes:
   sha1-29b69ff9… + sha256-0a4122e0… + 262577B/7413L; merge input
   staged from FROZEN pack9-state bytes — lane has moved to
   c728224f per M39-RECONCILE §3, never from current lane;
   B1-B6 re-green on merged tree).
4. THIS battery on the M39 merged tree (fresh grind, never cited).
5. u34-bar gate AFTER (13/13 + 7/7-corrected + 18/18 + fresh
   battery vs post-u34 tree; gate-event per R51-F5).
6. T5-EXTENDED wall-lift replay INDEPENDENT (T5-PLAN staged;
   never gates supplement or this battery; FROZEN-hygiene pre-lift).
7. v3-adopt INDEPENDENT (never battery blocker; M39-PLAN §4).

## 6. Gaps / non-claims

- R8 11/11-vs-6/11 tension (§0) — coordinator confirms first.
- No ENC==0 claim possible pre-u34 (G8 remainder owed elsewhere).
- No two-build leg (G5 hard-blocker stands); single-oracle only.
- No merged tree exists at plan time; DUT pins recorded at grind.
- Never cite: ENC-closed / u34-closed / P0-closed-by-battery /
  two-build-passed / pre-GREEN-grind / contamination-waived.

READS: 5/5 hit (FULLBATTERY, DIVERGENCE-R8, M39-PLAN, M39-RECONCILE,
MAILBOX tail #95). 1 write (this file). No LZMESH/ contact. No commits.
