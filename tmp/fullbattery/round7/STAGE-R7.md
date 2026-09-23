# STAGE-R7 — battery stage report (GRIND-R7-STAGE, stage only)

## Verdict: STAGED, NOT-READY for campaign

Rig cloned + verified, oracle re-pinned, provisional DUT frozen, one-shard
dry-run DONE (rc=1, smoke PASS — see § Dry-run). Campaign itself BLOCKED on DUT
currency: current tree is M35-CHECKPOINT (gates pending, u6x zero bytes)
and FUZZDEC-R10 mandates R7 RUNS ONLY on post-u6x clean dec (P0: M33 u6w
over-refusal, 47 VALID newly refused). Re-stage required after M35-close +
u6x merge — see § Re-stage.

## Base + pools/seeds (SAME as R6)

- Base: round6/ rig (DIVERGENCE-R6.md + FLUSH.md read).
- Pools: full-batterycorpus tier, 77 seeds x 776 cells = 59752 cells,
  selectors 0xe00/0xe01/0xe05/0xe09, + adv tier 180 cells. Verified from
  R6 run/summary_fulltier.json (59752/59752, 0 skipped) + 77 checkpoints
  seed-00..seed-76 + run.log slice transcripts. R7 uses the identical
  harness invocation => identical pools/seeds by construction.
- R6 reference: verdict FAIL-valid, ONLY ENC_DIFF 17731, wall 4065.1s
  sliced sum. R6 DUT: M28-close, sha 1712c060, 75768B.
- Conformance rule (SPECFINAL-v2 S5.2): byte-compare vs Apple per cell,
  never formula-alone.

## Oracle pin (freshness check)

- Live `tmp/fullbattery/oracle_probe` sha256:
  `60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d`
- Status: NEW PIN RECORDED. R6 recorded no oracle sha ("stable", no
  hash), so same-pin confirmation is impossible — this is the first
  recorded fullbattery oracle pin. Reason it is "new": absence of prior
  pin, NOT observed drift.
- Cross-lane note: differs from FUZZDEC-R10's frozen oracle pin
  5bd4fef5 (different artifact, dec-lane frozen copy; compare only).
- Cache method (unchanged): slice-1 live 112/112 audit + full
  supplemental live re-encode of all failing vectors + per-cell
  input/output sha validation (R6 scripts audit_supplement.py etc.).

## DUT (provisional — NOT campaign DUT)

- Build: `make -B port_cli` in tmp/portrepo, rc=0, zero warnings
  (-O2 -std=c11 -Wall -Wextra). No clean (results/ was empty; nothing
  destroyed, no backup needed). Build via make ONLY; zero port-source
  reads (CLI + ls/sha metadata only). Wall intact.
- Identity: 109720B, sha256
  `d02535f38d8a68c6938c6515a6279ae1034ce944ff936914005b9b9b3ad32fa1`
- Merge-state: M35-CHECKPOINT. enc 206343B + dec 63544B, mtime 12:10 =
  M35-T1 wholesale sizes exactly (enc-u32 SHAPE-R-TC2 + dec-c19
  B2-accept leg). Per DECISIONS T2: M23 comment re-apply + gates NEXT
  (pending at stage time). u6x: ZERO bytes in tree (log reads-only).
- Frozen: round7/bin-port-r7-1213-109720 (cmp-verified vs live build).
- Smoke: enc e05 "test" -> 10B oracle==port byte-IDENTICAL
  (0004 0000 0074 6573 74ff, matches fuzzdec smoke hex).
- Currency gap: dec still carries M33 u6w (P0 over-refusal). Campaign
  DUT MUST be post-M35-close + post-u6x. This snapshot is dry-run-only.

## Rig clone

- round6/*.py -> round7/*.py, cmp 7/7 SAME: probe.py, triage_pre.py,
  triage_deep.py, census_all.py, plo_census.py, shapes.py,
  audit_supplement.py.
- probe.py has hardcoded R6 PORT path — runner MUST re-point PORT at
  the campaign-frozen binary before use (or copy pattern, not path).
- Harness flags confirmed live (`fullrun.py --help`): --oracle --port
  --out [--seeds] [--resume] [--selectors] [--timeout].

## Dry-run (ONE shard only — full run out of scope)

DONE 12:19 — slice seeds 0-6 vs frozen provisional DUT, fresh out dir:

- rc=1 (expected verdict-FAIL), 5432/5432 cells, 0 skipped, adv 180/180.
- Buckets: ENC_DIFF 1586 (R6 same slice: 1664 — enc SHRINK visible from
  u27/u29/u30/u32), DEC_ZERO_ASYM 153 (M33 u6w over-refusal on pre-u6x
  DUT — expected staging signal, confirms campaign block, NOT triaged).
- Wall 300.8s (R6 same slice 454.5s — faster box/phase, do NOT
  re-budget the campaign on one slice; keep R6 ~68min + margin).
- Cache-audit 112/112 live==cache held. Harness smoke: PASS (clean run,
  checkpoints, summary, adv, expected rc). Log: dryrun-slice0-6.log.
- STOPPED after one shard per brief. Full run explicitly out of scope.

## Run-book for the R7 runner

Pre-conditions (do NOT run until ALL hold):

1. DECISIONS.md shows M35 CLOSED (gates green) AND a u6x dec merge
   landed (post-u6x clean dec per FUZZDEC-R10 P0).
2. Re-stage: rebuild + re-freeze (this snapshot is pre-u6x and MUST
   NOT be the campaign DUT).

Re-freeze (mirror R6 Flush-2):

```sh
FB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery
PR=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo
cd $PR
ls results/  # if non-empty: cp -r results/ $FB/round7/portrepo-results-backup/
make clean && make all        # expect rc=0, zero warnings
make unit                     # record PASS/FAIL per binary
make selftest                  # expect OK
cp port_cli $FB/round7/bin-port-r7-<HHMM>-<BYTES>
cmp port_cli $FB/round7/bin-port-r7-<HHMM>-<BYTES>  # FREEZE-OK
# if results/ were backed up: restore them
```

Freshness re-check (cheap, do it):

```sh
sha256sum $FB/oracle_probe  # expect 60080c8a... else record new pin + reason
printf 'test' | $FB/oracle_probe enc e05 | cmp - <(printf 'test' | $FB/round7/bin-port-r7-<HHMM>-<BYTES> enc e05) && echo SMOKE-IDENT
```

Campaign (11 slices x 7 seeds + --resume; absolute paths; per-slice
rc=1 verdict-FAIL expected, chain continues; break ONLY on rc>=2):

```sh
cd $FB
PORT=$FB/round7/bin-port-r7-<HHMM>-<BYTES>  # campaign-frozen binary
for a in 0 7 14 21 28 35 42 49 56 63 70; do
  b=$((a+6))
  echo "=== SLICE $a-$b START $(date +%T)"
  python3 fullrun.py --oracle $FB/oracle_probe --port $PORT \
    --out $FB/round7/run --seeds $a-$b --resume 2>&1 | tee -a $FB/round7/slices.log
  rc=${PIPESTATUS[0]}
  echo "=== SLICE $a-$b rc=$rc $(date +%T)" | tee -a $FB/round7/slices.log
  [ $rc -ge 2 ] && break
done
```

Expected wall-time (from R6 run.log slice seconds):

| slice | R6 sec |
| 0-6   | 455 (incl cache-audit + adv) |
| 7-13  | 281 | 14-20 | 192 | 21-27 | 225 | 28-34 | 241 |
| 35-41 | 280 | 42-48 | 377 | 49-55 | 281 | 56-62 | 368 |
| 63-69 | 388 | 70-76 | 977 (slow tail: big-n seeds) |
| TOTAL | ~4065s (~68 min) sliced sum |

Budget ~75-90 min wall (storm may kill long turns: run slice-by-slice,
each slice its own command; --resume makes every slice restart-safe).
Storm rule: flush (append slices.log + checkpoint ls) after EACH slice.

Post-campaign (mirror R6):

1. Recompute full-tier summary from 77 checkpoints + counts.json +
   findings line count (per-slice summary expected/skipped are
   slice-relative — see R6 note).
2. Cache audit: slice-1 112/112 live==cache must hold; supplemental
   live re-encode of ALL failing vectors (audit_supplement.py).
3. Triage: triage_pre.py -> triage_deep.py -> census_all.py ->
   plo_census.py -> shapes.py; write DIVERGENCE-R7.md with SPECFINAL-v2
   clause refs; delta table vs R6 (expect E1 SHRINK via u27/u29/u30/u32
   + E2b SHRINK via u28; DEC rows MUST be 0 on clean dec — any DEC row
   is P0-grade).

## Re-stage checklist (what the next stager/runner must redo)

- [ ] Confirm M35 CLOSED + u6x merged in DECISIONS.md (record merge IDs).
- [ ] Rebuild + re-freeze campaign DUT (commands above); record sha/size.
- [ ] Re-pin oracle (sha256 compare vs 60080c8a...).
- [ ] Re-smoke (enc "test" IDENT) + one-shard dry-run (seeds 0-6).
- [ ] Clear or --resume past round7/run dry-run shards (dry-run wrote
  checkpoints there; campaign runner decides: keep for timing only,
  must NOT mix pre-u6x dry-run cells into campaign results — safest:
  `rm -rf round7/run` before campaign, keep dryrun-slice0-6.log).
- [ ] Re-point probe.py PORT at campaign binary.

## Gaps / risks

- Dry-run DUT is pre-u6x: DEC_ZERO_ASYM rows WILL appear (already 17
  on seed 00) — staging signal only, not campaign signal.
- Oracle pin is first-recorded: no drift baseline exists before R7.
- probe.py hardcoded R6 paths (PORT + R5 adv vector) — needs edit per run.
- R6 last-slice tail (seeds 70-76, 977s) is the storm-risk slice;
  runner may split 70-76 into 70-73 + 74-76 if turns die.
- Merge lane was mid-M35 at stage time (T2 checkpoint 12:10, build
  12:13): tree may move; re-verify mtimes at re-stage.
