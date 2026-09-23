# DIVERGENCE-R9 — FULL 77-seed ENCODE battery on M39 DUT

## Verdict: FAIL (valid campaign) + M39-NARROWING-CENSUS

- Campaign VALID as evidence: selftest green, zero ORACLE_BAD / CRASH /
  TIMEOUT / NONDET / skipped cells. Failure is port behavior, not harness.
- ENC_DIFF = 16782 (R8 pin 16794; strict narrowing -12, G2 HOLDS).
- DEC buckets = 0, ADV = 0 (G1 HOLDS; decode byte-identical post-merge).
- E-split: E1 16020 (-12) / E2a 0 (closure holds) / E2b 654 (exact) /
  E2c 108 (exact). e00 E1 4515 EXACT (LANE-OUT holds).
- COMP byte-match 13758/30432 = 45.21% (R8 13746, +12, no regression).
- Zero contamination triggers (plan §3 list, all negative — see §5).

## Oracle / harness / DUT ids

- oracle_probe sha256 `60080c8a…d228d` (R7/R8 pin, no drift) +
  macOS 27.0/26A428 shared-cache libcompression. Second-Apple-build gate
  untested (single oracle only).
- DUT: post-M39 merged-tree port_cli, frozen
  round9/bin-port-r9-1709-128248 (128248B, sha256 `7dcf41ed…52d21`).
  enc src 262577B/7413L sha256 `0a4122e0…` (M39 B0 pin EXACT, pre+post);
  dec src 70901B/1928L sha256 `549d27ab…` (M38 freeze INTACT, pre+post).
- `make clean && make all` rc=0 zero warnings; `make unit` exit 0,
  934/0/20/6 (M39-B1 EXACT); `make selftest` OK. Probe legs R8-identical.
- Runner: fullrun.py 11x7 slices + --resume, absolute --oracle/--port.
  11/11 rc=1 CHAIN-DONE, 4621.7s sliced wall. Corpus + oraclecache
  READ-ONLY (zips untouched, R7 regen set, mtimes 13:36).

## Counts

| bucket | rows | selectors |
|---|---|---|
| ENC_DIFF (check ENC) | 16782 | e00 4515 / e01 4391 / e05 3930 / e09 3946 |
| DEC_ZERO_ASYM + all other DEC | 0 | — |
| ADV findings | 0 (180/180 cells) | — |
| NONDET / CRASH / TIMEOUT / ORACLE_BAD / CROSS / ROUNDTRIP | 0 | — |

- Cells: 59752/59752, 0 skipped. Per-slice cum: 1586/3130/4640/6171/
  7704/9268/10714/12173/13751/15265/16782 (R8 deltas: 0/0/0/0/0/-6/-6/
  -9/-9/-9/-12). Narrowed seeds: s35 217, s41 218, s55 195, s75 214
  (-3 each); other 73 seeds R8-identical counts.
- Per-selector deltas vs R8: e00 4515 EXACT; e01/e05/e09 -4 each.

## E-class census (new post-M39 baseline)

| class | R9 | R8 | delta |
|---|---|---|---|
| E1 (RAW-vs-COMP) | 16020 (4515/3875/3807/3823) | 16032 | -12, e00 exact |
| E2a (e00 multi-block) | 0 | 0 | CLOSED holds |
| E2b (both-COMP packing) | 654 (458/98/98) | 654 | EXACT |
| E2c (COMP-vs-RAW) | 108 (58/25/25) | 108 | EXACT |

- plen: p>o 16032 (-12, the closures) / p<o 723 EXACT / p==o 27 EXACT.
- E1 range n=25..262145; E2b n=26..257; E2c n=25..35 (ranges R8-identical).
- E2b firstdiff@5 627 + @14 27; port bo/fo 15/15+16/16 = 543/654;
  oracle spread 14..47. E2c firstdiff@0 108/108. All R8-exact.
- p<=o both-legs decode proof: 750/750 exact both sides, 0 bad.
- Tag census join: fail+01 16674 / fail+00 108 / pass+01 13758 /
  pass+00 28596 / pass+lone-ff 616. Oracle COMP 30432 / RAW 29320
  == R8 EXACT (oracle unchanged). RAW/empty accepts hold.
- Smallest repros (live-verified 4/4 EXACT): e00 n43 s01-n000043-zeros
  o44[01]/p49[00]; e01 n25 s00-n000025-zeros-v1 o31[00]/p26[01]; e05+e09
  n25 s12-n000025-zeros-v1 o31[00]/p26[01].
- Closed-12 characterization (proven): E1-class RAW->COMP-identical
  flips, one per non-e00 selector in each of s35/s41/s55/75. Exact
  input identities need an R8-failset diff (R8 findings outside this
  lane's read-allow; owed to a granted lane, never assumed here).

## Cache audit (campaign VALID)

- Slice-1: 112/112 live==cache (cache_audit.json).
- Supplemental: live oracle re-encode of ALL 16782 failing vectors,
  16782/16782 byte-identical (cache_audit_supplement.json).
- Per-cell input/output sha validation inline on all 59752 cells;
  0 cache-miss rows. No regen (pins held throughout).

## Contamination check (plan §3 triggers — ALL negative)

DEC>0? no. ENC>=16794? no (16782). E2a>0? no. e00 ENC moves? no (4515
EXACT). COMP-match drops? no (+12). oracle/cache pin mismatch? no. DUT
sha != B0? no. resume/checkpoint mismatch? no (10 resumes, 0 mismatch).
Bar grades: G1 PASS (DEC 0 + ADV 0). G2 PASS (16782 < 16794). G3 PASS
(E2a 0, E1 down, e00 exact, E2b/E2c exact-held). G4 PASS (13758 >= 13746;
tag census re-joined; RAW/empty holds). G5 PASS (NONDET 0; unit+selftest
re-green on campaign DUT pre-grind; smoke leg carried from M39 same-sha).

## Artifacts (round9/)

- run/: findings.jsonl (16782) + summary.json + summary_fulltier.json
  (recomputed: 59752/0/agree/180/0/77) + vectors/ + checkpoints/seed-*.json
  (77) + cache_audit.json + cache_audit_supplement.json + counts.json +
  run.log + adv_done.json + adv_findings.jsonl (empty).
- slices.log + probe.log + triage_pre.log + triage_deep_full.log +
  census.log + plo_census.log + shapes.log + audit_supplement.log +
  dec_triage.log + floor_check.log + smallest_live.log + closed_cells.log.
- DUT binary bin-port-r9-1709-128248 + FREEZE-HHMM.txt (1709) + unit.log +
  selftest.log + build.log + triage scripts (10 cloned + closed_cells.py).
- portrepo-results-backup/ (empty, as found) + portrepo-results-after/.

## Gaps / non-claims

- Closed-12 exact vectors: inference-only here (E1-class proven, inputs
  owed to R8-failset-diff lane). Never cite vector identities from R9.
- No ENC==0 claim (pre-u34; u34-generalization ZERO; remainder owed
  elsewhere). No u34-closed / P0-closed-by-battery claim.
- No two-build leg (single oracle; G5 hard-blocker stands).
- No second-vendor oracle; no goldens (wall-lift B6).
- s313-style out-of-wall legs stay out (adv tier in-campaign: 180/0).
- r7r1_confirm not re-run (round7 outside allow; P0-close owned by
  supplement; decode-0 confirmatory here is vacuous-by-zero-rows).
- u34-bar gate rides AFTER (never inside this battery).

READS: ENCODE-BATTERY-PLAN + FULLBATTERY + M39-LOG + RUN-R8 + MAILBOX tail
+ round8/*.py + round8/*.log (method clone/compare) + harness/corpus/
oraclecache (exec). Zero port-source reads. Zero LZMESH/ contact.
Writes: round9/ ONLY. No commits.
