# LANE-R3-GATE (Round-3 combined Air session: local byte-gate + n=70 matrices)

lane: r3-gate | branch: lanes/r3-gate | base: lanes/lane-4 @969b3e5cf (verified, no drift)
box: MacBookAir M1/8-core, macOS 27.0.1, clang 21.0.0 (serial slot held)
job: port/bench/air/r3gate/r3gate.sh via easy-ssh submit (pid 22759, exit 0)
style: terse, numbers-first.

## 0. VERDICTS (SHIP = >=1 top-5 cell SEP-faster >=5pp + 0 SEP-slower anywhere)

Top-5: text L9/L5/L1 dec, mixed L9 enc, mixed L5 dec.

| variant | bytes NEW | units def/sca | top-5 SEP-faster (pp) | SEP-slower | verdict |
|---|---|---|---|---|---|
| textdec-only (V1 force-inline) | 0 | 1076/0, 1076/0 | text L9/L5/L1 dec +47.1/+48.0/+47.5, mixed L5 dec +35.4 | 4 (zeros L0/L1/L5/L9 enc) | KILL (rule) |
| mixdec-only (replay fast paths) | 0 | 1076/0, 1076/0 | text L9/L5/L1 dec +43.9/+44.3/+44.4, mixed L5 dec +35.4 | 0 | SHIP (subsumed: union contains it) |
| union-dec (mixdec + 9/10 V1 hunks) | 0 | 1076/0, 1076/0 | text L9/L5/L1 dec +43.0/+43.0/+43.4, mixed L5 dec +37.2 | 0 | SHIP (land this) |
| enc9-only (F1 flood-guard) | 0 | 1076/0, 1076/0 | none (0/24 SEP; mixed L9 enc -2.1 OV) | 0 | KILL (no effect) |
| all-union (uniondec + enc9) | 0 | 1076/0, 1076/0 | text L9/L5/L1 dec +43.0/+43.2/+43.4, mixed L5 dec +37.2 | 0 | SHIP (redundant: enc9 half dead, land uniondec) |

Land recommendation: uniondec ONLY. textdec-solo's decode wins live on inside it;
mixdec-solo is contained in it; enc9 is dead weight (0/24 SEP solo, allunion=uniondec).

## 1. Attribution (solo vs union, top-5 cells, uplift vs base; all SEP unless noted)

| cell | textdec | mixdec | uniondec | enc9 | allunion |
|---|---|---|---|---|---|
| text L9 dec | +47.1 | +43.9 | +43.0 | +0.1 OV | +43.0 |
| text L5 dec | +48.0 | +44.3 | +43.0 | -0.1 OV | +43.2 |
| text L1 dec | +47.5 | +44.4 | +43.4 | +0.1 OV | +43.4 |
| mixed L9 enc | -0.2 OV | -0.5 OV | -0.0 OV | -2.1 OV | -2.2 OV |
| mixed L5 dec | +35.4 | +35.4 | +37.2 | +0.0 OV | +37.2 |

Head-to-head (cross-window): uniondec-vs-mixdec ALL 24 OVERLAP (|u|<=2.1) =
identical; allunion-vs-uniondec ALL enc OVERLAP = enc9 adds nothing;
uniondec-vs-textdec: text dec -2.7/-3.4/-2.8 SEP (union marginally under V1 solo),
zeros enc +49/+95/+95/+105 SEP (union restores base level).

Reading: force-inline IS the decode win (textdec-solo >= mixdec-solo on all 6
decode cells); mixdec's replay surgery adds ~nothing on top (union ~= solos).
enc9 F1's local prescreen (+41/-5) did NOT reproduce on Air (0/24 SEP).

## 2. textdec zeros-enc anomaly (the rule-kill)

textdec-solo zeros enc: L0 -32.8%, L1/L5 -48.8%, L9 -50.0%, all SEP, n=70/70.
Consistent across all 10 runs (per-run medians L0 1008/1025, L1/L5/L9 1524 —
no excursion runs). Apple-side control (base-apple vs textdec-window-apple,
abench links -ldl only, no port code): zeros enc ALL OVERLAP +0.0% -> box
stable, effect is specific to the textdec port binary. Decode-only change
slowing encode = code-layout artifact (bigger __text realigns hot enc loops;
41us->61us L0, 21us->41us L1/L5). uniondec/allunion binaries carrying the
SAME 9 inline hunks show zeros +0.0% OVERLAP -> artifact of that one binary's
layout, not inherent to the change. Rule says SEP-slower anywhere = kill ->
KILL stands; the wins ship via uniondec instead.

## 3. Session gates (HALT-class, all green)

- SLOT-OK; TREE-PIN-OK (enc 1cdcc2a9, dec dcfcb883 = R2 ship); CORPUS-PIN-OK 3/3;
  VAR-PIN-OK 4/4 (textdec 1b2498d3, mixdec e9fa0b68, uniondec 1b83ad31, enc9 2358776d).
- BUILD-*: base + 5 labels rc=0 warnings=0 (6/6, per-label air_matrix builds).
- ORACLE-GATE-24/24-PASS x7 (1 session + 1 per label; vecs=24 sha=1e627ce5 = R2).
- RESTORE-OK (sources re-pinned to base after variant runs).
- 6/6 labels air_matrix rc=0, base first. No LABEL-FAIL.

## 4. Local byte-gate (pre-Air; FULL NEW=0 + units green for all 5 = 0 kills)

- FULL 12784 cells: base/textdec/mixdec/uniondec/enc9/allunion all PASS 0 fails.
- NEW/FIXED vs base: 0/0 on all 5 (findings 0 rows each side).
- Units 1076/0 + 1076/0 (default + LZMESH_SCALAR=1) on all 6; warnings 0.
- Union merge: mechanical (mixdec file + 9 V1 inlines; dist_resolve hunk dropped
  per rule — mixdec deletes that function; 11/11 MIXDEC + 9/9 V1 markers verified).

## 5. Matrix (6 sequential FULL air_matrix.sh, n=70 RUNS=10 REPS=7, cooldown 60s)

Quiet: every label try-0 load1 1.03-1.67 pass + 60s cooldown; pins uniform
taskpolicy-t0l0; 60/60 sides rows=168/168; 0 EGATED, 0 VOID, 0 PIN-MIXED.
Bytes: IDENT 90/90 per label + the same 3 standing mixed-L1/L5/L9 ENC DIVs
(same offsets+hashes) in base AND all 5 variants -> 0 byte regressions.
Local recompute of all 5 cmps from pulled TSVs: EXACT (byte-identical).
Per-variant tables: 6 SEP-faster decode cells each for textdec/mixdec/uniondec/
allunion (text L1/L5/L9 + mixed L1/L5/L9 dec); enc9 0/24. L0 enc/dec + all
non-prize controls OVERLAP everywhere except textdec zeros (see §2).

## 6. Evidence (this branch; local-only, never push)

- tmp/r3gate/ev/: job-r3gate.log, air_matrix.*.sh (pin-repointed copies),
  cmp-{textdec,mixdec,uniondec,enc9,allunion}.txt (Air),
  cmp-h2h-*.txt + cmp-applecontrol-textdec-window.txt (local),
  {base,textdec,mixdec,uniondec,enc9,allunion}/ (job-air-matrix.log,
  build-matrix.log, cmp-matrix.txt, matrix/{port,apple,bytes,raw}/run*.tsv +
  MATRIX.log). Bins + oracle_probe + basesrc excluded (rebuildable/redundant).
- tmp/r3gate-local/: localgate.sh, UNITS.txt, newfixed.txt, BUILT.txt,
  build-*.log, units-*.log, bat/*/ (summary.json + findings.jsonl + driver log).
  bins/ excluded.
- port/bench/air/r3gate/: staged var-*.c + r3gate.sh (committed pre-submit).
- Air job dirs removed after pull (r3gate-ev/, matrix-ev/).

## 7. Ship list for parent land

LAND: union-dec (var-uniondec-dec.c) only.
DO NOT LAND separately: mixdec (contained in union), textdec-solo (rule-KILLed;
its inlines live in union), enc9 (0/24, dead), allunion (union + dead enc9).
All: 0 warnings, FULL NEW=0, units 1076/0 x2 modes.
