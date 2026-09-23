# WALLAUDIT — GAP-02 wall audit (self-report, clean-room track)

Date: 2026-09-17. Role: wallaudit. Scope: OUR OWN records only (tmp/ + FINDINGS.md).
Method: grep tmp/ MDs/logs (case-insens) for wall/forbidden/breach/contaminat/2nd-window/
search admissions; read_file windows on FINDINGS.md only (no grep); zero contact with
LZMESH docs beyond briefed allow-list (see §5).

## 1. Counts

- tmp/ top-level dirs: 315. MD files (all depths): 687. .log files: 3960.
- Dirs with wall/read attestation (broad -i: wall|forbidden|no search|no other
  reads|ONE WINDOW|no second|READ-ALLOW|allow-list|zero muse): 205.
- Silent dirs (no attestation keywords): 110 = 19 log/bin-only (no top-level MD)
  + 91 early/convention-less MDs (incl 11 writer-*). Silent != admitted contact.
- Files with explicit 0-forbidden-contact claim (-i): 93.
- Logs with wall mention: 1 (writer-E6fb0/WRITER.log:4, clean claim).

## 2. Forbidden-contact sweep (all tmp MDs, case-insens)

| Probe | Hits |
|---|---|
| docs/00,01,04-09,11 opens; KICKOFF-IMPLEMENTATION; lzmesh.c; retrowave; apple-compressions; research/disasm,probes,notes,upstream | 0 |
| Affirmative 2nd-window-on-10 admission (all mentions = denials: "no 2nd", "never again", "ONCE") | 0 |
| muse.search / grep-on-LZMESH-docs admission (all mentions = denials, incl "zero muse.search calls" encperf2/encperf3) | 0 |
| 02-beyond-1001 read (a64everify VERDICT5B, gapf4 BOUND, gapf5 GAPF5 explicitly fence at 1001) | 0 |
| Session-log / transcript reads | 0 |
| "admit*" affirmatives | 0 |
| "breach" | 1, benign: s54d/S54D.md:142 "no breach" (measurement, not wall) |

## 3. Exception table (all self-reported; severity per brief)

| # | File:line | Admission | Class | Severity |
|---|---|---|---|---|
| E1 | tmp/apisweep/CKPT-01-plan.md:5 | docs/10 window tool over-returned past L298; lines beyond 298 disregarded, unused; no 2nd window | tool-over-return | benign |
| E2 | tmp/opensweep/OPENSWEEP.md:11-12 | docs/10 output compacted before review; no re-read (no 2nd window); 10-content NOT used, no verdict depends on it | compaction-handled-compliant | none (no contact) |
| E3 | tmp/repmtfB/REPMTF_B.md:84 | accidental write /tmp/x.log, immediately deleted (rm -f, verified absent) | outside-write, remediated | benign (not a read breach) |
| E4 | tmp/gapf4/GAPF4.md:7 | one /tmp lldb-test-out file, created+deleted immediately, noted not repeated | outside-write, remediated | benign (not a read breach) |
| E5 | tmp/writer-E6fa5/REPORT.md:8 | HUFFSRC.md sibling line-143 tool-truncated, non-material tail | sibling truncation, not LZMESH docs | none |

Fatal/breach: 0. Benign over-read-disregarded: 1 (E1). Tool-over-return: 1 (E1).
Compliant-handling/no-contact: E2, E5. Outside-write remediated: E3, E4.

## 4. FINDINGS.md attestation sampling (read_file windows only; 4686 lines)

- CR-001..013 (L1-120): exactly one tag each (SYMBOL/MEASURED/INFERRED+chain),
  stage + artifact named. Consistent.
- CR-341 (L852): blind-build 0-forbidden-contacts ("0-LZMESH-reads 0-log-reads
  0-internals"). Consistent with tmp/stage6build/BUILD.md:4.
- CR-440..471 (L1140-1219), CR-345..383 (L860-979): tags present, verdicts shaped.
- Tail CR-1194..1200 (L4627-4686): terser format but tagged; L4676 claims
  "zero-LZMESH-doc-contact (allowed-but-unneeded) + zero-forbidden-contact".
- Non-wall note: duplicate CR IDs directly observed (CR-347..364 doubles:
  ADJUDICATION vs DROPE/HUFFM; CR-463/464 doubles: COPYE vs HUF2).
  tmp/opensweep/OPENSWEEP.md catalogs 39 colliding IDs / 83 rows. Numbering
  hygiene, not wall. No attestation contradiction found in sampled CRs.

## 5. This audit's own wall log

- Reads: KICKOFF o1/l500 (full 151); 03 o1/l2000 (full 1200, one window);
  10 o133/l166 ONCE (L133-298, never again). 02 NOT read (unneeded).
- FINDINGS via read_file only: o1/l120, o100000/l60 (total probe), o1140/l80,
  o4627/l60, o830/l32. No bash/grep on FINDINGS or any LZMESH doc.
- Bash/grep confined to LZMESH-cleanroom/tmp (+ transient /tmp lists, deleted,
  verified absent — outside-write, remediated, same class as E3).
- Writes: tmp/wallaudit/ only. No commits. No 2nd window on docs/10.

## Verdict: WALL-AUDIT PASS

0 fatal/breach contacts admitted across 687 MDs + 3960 logs. 5 benign exceptions
(E1-E5), all self-reported with disregard/remediation. 205/315 dirs carry
attestation; 110 silent (early-track, no admissions).
Caveat: self-report only. Undisclosed contact (verbal laundering) leaves no
artifact and is undetectable by this audit (KICKOFF §wall).
Unresolved: none for wall status. Silent-dir backfill (attestation lines for the
110) is owner-lane cosmetic, not a wall finding.
