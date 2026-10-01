# LANE-R2-GATE (Round-2 combined Air session: byte + unit + n=70 matrix gates)

lane: r2-gate | branch: lanes/r2-gate | base: lanes/lane-4 @401b06b2
box: MacBookAir M1/8-core, macOS 27.0.1, clang 21.0.0 (serial slot held)
job: port/bench/air/r2gate/r2gate.sh via easy-ssh submit (pid 79795, exit 0)
style: terse, numbers-first.

## 0. VERDICTS (ship needs 0 slower + faster cell; zeros excluded throughout)

| variant | bytes NEW/FIXED | units def/sca | faster (SEP, non-zero) | slower | verdict |
|---|---|---|---|---|---|
| store V1-fused-l0try | 0/0 x3 tiers | 1076/0, 1076/0 | text L0 enc +209.3%, mixed L0 enc +231.3% | 0 | SHIP |
| decv1 u32peek | 0/0 x3 tiers | 1076/0, 1076/0 | text L0 dec +9.4%, mixed L0 dec +10.2% | 0 | SHIP (superseded: V2 contains V1) |
| decv2 reguard | 0/0 x3 tiers | 1076/0, 1076/0 | text L0 dec +128.4%, mixed L0 dec +102.0% | 0 | SHIP |
| enc9a4 DRAIN-FUSE | 0/0 x3 tiers | 1076/0, 1076/0* | text L9 enc +6.5% | 0 | SHIP |

*enc9a4 scalar units re-gated by clean rerun (r2gate-ev2/); see §5.
Cross-front: UNION of SEP-slower cells across all 4 variants = 0 (solo + union both clean).

## 1. Admission (gate-queue prescreen audit)

All 4 filed variants carried local FULL prescreen PASS (hashes re-verified on stage):
store V1 FULL 59752 NEW=0 (md5 0fff43ee); decv1 FULL 12784 PASS (7b7ce763);
decv2 FULL 12784 PASS (dcfcb883); enc9a4 FULL/HOLD/FRESH 18800 DIV=0 (f52bc083).
REJECTED ungated: none.

## 2. Session gates (HALT-class, all green)

- SLOT-OK; TREE-PIN-OK (enc ea439a15, dec 84c00b6b = P30 ship); CORPUS-PIN-OK 3/3; VAR-PIN-OK 4/4.
- BUILD-*: base + 4 variants rc=0 warnings=0 (5/5).
- ORACLE-GATE-24/24-PASS (vecs=24 sha=1e627ce5; oracle-now.bin == oracle-air.pinned).
- RESTORE-OK (sources re-pinned to base after variant builds).

## 3. Byte gates (vs Air oracle, full keys e00/e01/e05/e09)

Per tree: FULL 17/0 (12784 cells) + HOLD 4/17 (3008) + FRESH 4/21 (3008) = 18800 cells x5.
Base: FULL PASS 0 fails, HOLD PASS 0 fails, FRESH 5 standing ENC_DIFFs
(s21-n262144-alphabet e05+e09, s22-n255-alphabet e01, +2 — all ENC_DIFF, all in base too).
Per variant x tier NEW/FIXED vs base: 0/0 on all 12; findings.jsonl byte-identical
(cmp) on all 12, incl. the 5 fresh standing diffs reproduced exactly both sides.

## 4. Matrix (ONE interleaved n=70 round-robin, base + 4 variants)

Driver: r2gate_matrix.sh (RUNS=10 REPS=7, per-cell 5-way rotation, run_gated cells).
Quiet: post-battery load1 7.34 -> 120s wait -> 2.58 + 60s cooldown; matrix load1 1.12-1.80.
50/50 sides rows=168/168; pin uniform taskpolicy-t0l0; 0 EGATED, 0 VOID, 0 PIN-MIXED.
Local recompute of all 4 cmps from pulled TSVs: EXACT (byte-identical to Air cmps).

Per-variant tables (non-zeros only; zeros 8/8 OVERLAP everywhere, never quoted):
- store: 2 SEP faster (both L0-enc prize cells), 22 OVERLAP. L1/L5/L9 enc + dec controls all OVERLAP (|u|<=0.5%).
- decv1: 2 SEP faster, both L0 dec (+9.4/+10.2%, non-prize); L1/L5/L9 dec prize cells OVERLAP (+0.5..+3.4%). No slower anywhere.
- decv2: 2 SEP faster, both L0-dec prize cells (+128.4/+102.0%); L1/L5/L9 dec OVERLAP (+1.0..+3.4%). No slower anywhere.
- enc9a4: 1 SEP faster (text L9 enc +6.5% prize); mixed L9 enc +5.2% OVERLAP (bands touch 63.80 vs 63.97); L5/L1 enc + dec controls OVERLAP (|u|<=0.7%). L0 enc layout watch: no slower (OVERLAP both). No slower anywhere.

Notes: decv1's L1/L5/L9 hoped-for win (+1-3%, OVERLAP) matches its PMU (-2.5% loads, below band resolution) — V2's L0 win (+100%+) is the decode prize. enc9a4 mixed-L9 +5.2% OVERLAP is direction-consistent with text-L9 +6.5% SEP. L0-dec cells carry the standard sub-ms floor hazard (matrix_gated.sh note), but V2's effect (+100%+, PMU -77% branches) is far above floor noise.

## 5. Incident: mid-build probe sync (enc9a4 scalar units re-gated)

A status probe via `easy-ssh run` (which pushes worktree->Air before running) landed mid-enc9a4-build and re-synced base lzmesh_enc.c over the applied A4 file.
Forensics (plain ssh, no sync): saved A4 bins genuine (nm outline-sym hits 0 vs base 2; __text +16384B page; sizes +16032B both bins); A4 default units valid (0 recompile lines — A4 objects). A4 scalar units (clean rebuild post-clobber) INVALID -> re-ran clean matched pair via rerun_enc9a4_units.sh: 1076/0 + 1076/0, forensics re-confirmed on Air. Rerun evidence: tmp/r2gate/ev2/. No other tree affected (bins verified per-tree; store/decv1/decv2 builds completed before the probe). Lesson: never `easy-ssh run` mid-job; use plain `ssh` or push-free `status`/`logs`.

## 6. Evidence (this branch; local-only, never push)

- tmp/r2gate/ev/: job-r2gate.log, build-*.log, UNITS.txt, units-*.log,
  bat/{base,store,decv1,decv2,enc9a4}-{full,hold,fresh}/ (summary.json + findings.jsonl + vectors/),
  newfixed.txt, oracle-now.bin, cmp-{store,decv1,decv2,enc9a4}.txt, matrix/{base,store,decv1,decv2,enc9a4}/run{1..10}.tsv + MATRIX.log + GATE.log + raw/ (600 cell TSVs).
- tmp/r2gate/ev2/: rerun job log + clean enc9a4 unit logs.
- tmp/gate-queue/r2-{store,decode,enc9}/: staged filings (this branch).
- Bins excluded (rebuildable from pinned sources); air job dirs removed after pull.
- Lane reports: LANE-R2-STORE / LANE-R2-DECODE / LANE-R2-ENC9 on their branches.

## 7. Ship list for parent land

SHIP: store V1-fused-l0try, decv2 reguard (contains decv1), enc9a4 DRAIN-FUSE.
decv1: gate-SHIP but do not land separately (V2 supersedes; attribution only).
All: 0 warnings, NEW=0 x3 tiers, units 1076/0 x2 modes, 0 slower + prize faster.
