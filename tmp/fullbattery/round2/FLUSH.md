# ROUND2 — progress flushes

## Flush 1 — prior + harness read (done)
- Prior: FULLBATTERY.md verdict FAIL at smoke gate. cells=4928, ENC_DIFF=924, DEC_ZERO_ASYM=924, all other buckets 0. Zero skipped/ORACLE_BAD/CRASH/TIMEOUT → campaign valid, port behavior.
- Failing set: every single-byte run input n>=22 (n22+n64 all seeds, n256/n4096 alternating; 3/seed x77 x4sel = 924 cells); ENC set == DEC_A set exactly.
- Observed rule: port stored/raw-only (enc always tag 00 len n+6; dec refuses tag-01 Apple streams exit 10). Threshold n<=21 IDENT / n>=22 DIFF (e05 probe, all selectors identical).
- Harness: fullrun.py — batterycorpus 14,938 inputs x4 sel = 59,752 cells + 45 adv x4 = 180 cells. Oracle enc from oraclecache zips (per-cell sha-validated + live spot re-encode audit per seed/sel); all dec/cross/roundtrip/determ live via CLI. Checkpoint per seed, resume supported. Outputs: findings.jsonl, summary.json, vectors/, adv_findings.jsonl, checkpoints/, cache_audit.json, run.log.
- Oraclecache: oraclecache-v1, 59,752 cells, 0 enc/dec/mismatch failures, roundtrip 59,752/59,752 exact. MOK census: Apple emits comp blocks for ~9.6-10.7k inputs/level.

## Flush 2 — rebuild (done)
- `make` in tmp/portrepo: nothing to do (prebuilt current, port_cli + liblzmesh.a Sep 17 04:28).
- oracle_probe present (tmp/fullbattery/oracle_probe, Sep 17 04:04).
- No port source read. Wall intact.

## Flush 3 — full run launched (in progress)
- Pre-probe (current port, black-box): 22xA e05 → Apple 23B vs port 28B DIFF; port dec Apple → exit 10; oracle roundtrip OK. Same stored-only behavior as round 1; no fixes landed yet.
- fullrun.py launched 04:44 (managed session; macOS has no setsid — note for parent).
- Cache audit: 1232/1232 live==cache PASS → oracle-enc cache valid, campaign admissible.
- SPECFINAL-v2.md read fully (1145 lines) for triage clause refs.

## Flush 4 — attempt1 KILLED by mid-run fix (contaminated, archived)
- Attempt1 died after seed 13 (exit 1, no summary): seeds 0-8 port refused ALL enc (even empty), seed 9 mixed, seeds 10-13 stored-only. port_cli replaced twice mid-run; final rebuild 04:49 (57000B vs 56360B).
- Cause: fix lane rebuilt port_cli during run (likely `make clean` deleted binary mid-seed-14 → harness exception). Attempt1 partials archived in round2/attempt1/ (14 checkpoints, 7736 ENC_ZERO_ASYM + 1597 ENC_DIFF + 1597 DEC_ZERO_ASYM — MIXED-BUILD, not evidence).
- New build (04:49) black-box probe: empty→ff IDENT; r22 28B RAW vs oracle 23B DIFF; port dec Apple COMP exit 10; own roundtrip OK; oracle-on-port CROSS-OK. Still stored-only on probes.
- Relaunching fresh full run (attempt2) against 04:49 build.

## Flush 5 — attempt2 killed by 2nd rebuild; snapshotting (attempt3 vs frozen binary)
- Attempt2 (fresh, 04:49 build): cache audit 1232/1232; seeds 0-5 clean single-build (ENC_DIFF==DEC_ZERO_ASYM, 2367/2367, zero other buckets) then killed after seed 5 — port_cli rebuilt again 04:54 (57000B). Archived in round2/attempt2/ (valid single-build data, seeds 0-5 @04:49 build only).
- Fix-lane rebuild cycle (~5 min) deletes port_cli mid-run (`make clean` window → harness FileNotFound → exit 1). Chasing live binary yields only mixed garbage.
- New build 04:54 probe: empty→ff IDENT, r22 28B RAW DIFF, dec Apple exit 10 — same observable behavior. oracle_probe stable (04:04).
- Decision: snapshot port_cli → round2/bin-port-0454-57000, run attempt3 vs snapshot (immune to rebuilds). If a newer build lands before triage closes, probe it and rerun per task 5.

## Flush 6 — attempt3 COMPLETE + triaged (DIVERGENCE-R2.md)
- Attempt3 vs 0454 snapshot: 59752/59752 cells, 180/180 adv, 0 skipped, 3475s. FAIL: ENC_DIFF 30432, DEC_A DEC_ZERO_ASYM 30432, ADV DEC_ZERO_ASYM 12. All other buckets 0. Cache audit 1232/1232.
- Verified: failing ⟺ oracle tag 01 over all 59752 cells (30432/0/0/28704 + 616 empty-END pass); RAW-form exact 24/24; ENC set == DEC_A set; DEC_A all oracle-ok/port-refused.
- Triaged vs v2: E1 → S5.3/S5.2/S3.13/S2.3/S5.9/P-E; D1 → S1.4/S2.1/S4.3/P-D; A1 (s313-control/flip09/flip16) → S2.7/S3.13/S4.6.
- Live 05:42/57624 build: DECODE FIXED on 40-cell probe (decA IDENT all; enc IDENT except text1000 still RAW). Snapshotted → bin-port-0542-57624. Launching attempt4 in round2/attempt4/.

## Flush 7 — attempt4 COMPLETE + triaged (§6)
- Attempt4 vs 0542 snapshot: 59752/59752 + 180/180 adv, 0 skipped, 2704s. FAIL: ENC_DIFF 21040, DEC_DIFF 3272 (+CROSS same cells), DEC_ASYM 1713. ADV CLEAN (s313 family fixed). Audit 1232/1232.
- Classes: E2a RAW-vs-COMP 20806 (finder gap); E2b COMP-vs-COMP 234 all-e00 n22K-64K single-27B-vs-multi-53/79B (split gap); D2 silent-wrong-bytes e05/e09-only 3272 + selector-dependence flag (S1.4); D3 small-COMP refused 1713 (e01/e05/e09).
- Live moved 06:35/58120 (fixed smallest D2+D3 repros on probe; never snapshotted — superseded) then 06:48/74856 (big jump). Snapshotted → bin-port-0648-74856. Probe: r22 IDENT; s43-n47 decA IDENT (D2 fixed here), enc now 53B-vs-46B (emits COMP, differs); s17-n23 IDENT/IDENT (D3 fixed here); E2b persists (27-vs-53); text1000 still RAW.
- Launching attempt5 in round2/attempt5/ vs 0648 snapshot.

## Flush 8 — attempt5 COMPLETE + triaged (§7)
- Attempt5 vs 0648 snapshot: 59752/59752 + 180/180, 0 skipped, 2785s. FAIL: ENC_DIFF 20607, ADV DEC_ZERO_ASYM 8 (reversed: oracle-refused/port-ok). Full-tier decode ZERO. Audit 1232/1232.
- Classes: E3a RAW-vs-COMP 20372; E3b COMP-vs-COMP 235 = 234 e00 splits (unchanged) + 1st e01 near-miss s21-n37-mixed 30-vs-32B; A2 over-accept trunc26/flip26 (missing/flipped END → port 1024B exit 0 vs oracle 10).
- Live 07:30/75256: A2 fixed (exit 10 both), E3a/E3b persist, D2/D3 still fixed. Snapshotted → bin-port-0730-75256. Launching attempt6 in round2/attempt6/.

## Flush 9 — attempt6 COMPLETE + triaged (§8)
- Attempt6 vs 0730 snapshot: 59752/59752 + 180/180, 0 skipped, 2750s. Sole bucket ENC_DIFF 20473 (e00 4749 / e01 5260 / e05 5224 / e09 5240). Decode FULLY clean incl adv. Audit 1232/1232.
- Classes: E4a RAW-vs-COMP 20238; E4b COMP-vs-COMP 235 (234 e00 splits + s21-n37 e01 near-miss, both unchanged).
- Live 08:24/75448: E4b-e00 FIXED (IDENT), 3/12 sample enc differ (new COMP emission), e01 near-miss + text1000-RAW persist, adv refuses hold. Snapshotted → bin-port-0824-75448. Launching attempt7 (LAST scheduled) in round2/attempt7/.

## Flush 10 — attempt7 COMPLETE + triaged (§9+§10). DISPATCH DONE.
- Attempt7 vs 0824 snapshot: 59752/59752 + 180/180, 0 skipped, 3297s. Sole bucket ENC_DIFF 18768 (e00 4515 / e01 4771 / e05 4733 / e09 4749). Decode fully clean. Audit 1232/1232.
- Classes: E5a RAW-vs-COMP 18189 (-683 e01/e05/e09 each, e00 flat); E5b COMP-vs-COMP 579 e01/e05/e09 (e00 splits GONE; new small-COMP near-miss, port 2-8B short; smallest s19-n26-runs 25-vs-32B; s21-n37 persists).
- Live 09:31/75768: snapshotted + probed (3/12 differ vs 0824; s00-n39 e01 27→45B still DIFF; text RAW). NOT full-run per bound — needs attempt8 on re-dispatch.
- Deliverables in round2/: DIVERGENCE-R2.md (§1-§10), FLUSH.md, bin-port-{0454,0542,0648,0730,0824,0931}, attempt{1..7}/ results. No commits. Wall intact (CLI black-box only; no port-source/spec-side reads beyond SPECFINAL-v2 triage refs).
