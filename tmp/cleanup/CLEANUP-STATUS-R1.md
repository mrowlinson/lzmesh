# CLEANUP-STATUS-R1 — cleanup-exec lane status (report-only, 2026-09-17)

Basis: tmp/CLEANUP-AUDIT-R1.md (24.55 GiB baseline) + EXEC-LOG.md + live du/ls.
NOTHING deleted/moved by this auditor.

## 1. Exec progress: 0 bytes by exec lane; ~10.5 GiB freed by lanes themselves

- EXEC-LOG.md: **0 bytes freed, NOTHING deleted** — correctly held (no
  per-path delete approval; fullbattery live at exec time).
- tmp/ total: 24.55 GiB (audit) → **14G now** = **~10.5 GiB freed OUTSIDE exec lane**.
- Biggest drops (audit MB → now MB): fullbattery 5620→1196; decbattery
  751→13; gapf4l9 496→1; xbld3 443→3; xbld4 432→39; hashmiss 366→10;
  freshfrac4B 364→1; fuzzdec 247→139; encperf 226→2; gapf3 180→1;
  gap10 162→20; gapf4 151→3; sanitizer 125→8; s34exact 106→6;
  suffixlane 99→1; gaph34 99→18; grammar 98→1; idxhist2 93→1;
  stage6battery 92→1; symwidth 87→1; budget 76→1; ceilingsrc5 75→1;
  gapfollowup ~466→3 (ipsw-rd/ dup gone — matches audit candidate #5);
  s54d/streamcensus/portrepo each → ≤5.
- Caveat: freed-by-whom unattributed (lane self-clean vs other actor);
  exec lane claims none of it. Mailbox #95 still says "cleanup HELD
  (0 freed)" — STALE vs observed 14G; next mailbox refresh should correct.

## 2. Safely-deletable classes REMAINING (~1.8 GiB excl. conditional IPSW)

Remaining tmp/ = 14G, of which arm64e = 12.2G. Non-IPSW bulk ≈ 1.8G:

| candidate | now | note |
|---|---|---|
| fullbattery/ (round2-6 bulk, vectors/) | 1196M | round7 572M + round8 NEW (live?); re-triage liveness before any touch; round summaries must stay |
| oraclecache/e0*.zip | ~215M of 225M | regen ~46s per README; keep manifest.json + scripts |
| fuzzdec/ rounds/shards | 139M | keep FUZZDEC.md, campaign/crash logs, repro_artifact/ |
| xbld4/work + vec residue | 39M | keep .md + sha256sums |
| gap10 cells residue | 20M | keep .md |
| gaph34/out residue | 18M | keep .md |
| CONDITIONAL: arm64e IPSW file | 11745M | ONLY after `curl -I` HEAD-200 re-verify (build 24A437 superseded by 24A9437); URL+sha in ACQUISITION.txt |
| long-tail sweeps/logs (pattern-based) | small | R2 confirm gen scripts before bulk delete |

Firm reclaimable remaining (excl. IPSW): **~1.6–1.8 GiB**. Incl. conditional IPSW: **~13 GiB**.

## 3. MUST-KEEP set (all verified present)

1. stage0/ whole (14M) — CR-001..012 anchors; TARGETS.md, nm-*.txt, dylibs present.
2. arm64e/ipsw/rd/ (465M) + dylib + ACQUISITION.txt — one extraction copy + record.
3. gapfollowup/ minus ipsw-rd/ (3M) — TARGETS.md, CROSSCHECK-ARM64E.md, dylibs, inventories present; dup correctly gone.
4. fullbattery/round7/ + round8/ + smoke/ + all rounds' *.md/findings.jsonl/summary.json/run.log.
5. Every lane's *.md, *.py, *.c, *.sh, *.csv summaries, small *.log, sha256sums.
6. verdict/, triage/ round reports; oraclecache/manifest.json + scripts; portrepo minus ios/build/.

## 4. Gaps / next

- Exec lane still blocked on explicit per-path approval (tmp/cleanup/APPROVED-DELETE.md owed by coordinator/owner).
- Re-check fullbattery liveness at next exec (round8 new since audit; round7 grew 61M→572M).
- IPSW HEAD-200 check still unrun — do not delete before.
- Attribute the 10.5G (git status / lane logs?) so next audit doesn't double-count.
- Mailbox "0 freed" line stale — correct at next refresh.
