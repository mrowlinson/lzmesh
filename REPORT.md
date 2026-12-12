# DOCSFIX — stale public docs corrected to current gates (1.0.6)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/docsfix/wt/r`,
  branch `lanes/docsfix` off `7afc21cf3`. Docs commit `49b621eda`.
- Current gates stated everywhere: (1) encoded size <= Apple per
  file/level, (2) extraction identical under both decoders.
  Evidence: census-v2 at `7afc21cf3` — 564 cells, viols 0,
  dualfail 0, fullfail 0 (`summary-v2-final.json`; harness
  `run_census2.py` + `batch_driver` in lane evidence at
  `/Volumes/NVME/lzmesh-cleanroom-ws/evidence/lane-reports/`,
  not shipped in tree — noted in docs).
- Gates run: grep sweep clean (remaining byte-identity hits are
  historical/R28-scoped or corpus self-checks); `make test`
  ROOT-TEST-GREEN (BUILDDIR scratch); `export.sh 49b621eda`
  exit 0, 142 files, tree-sha256
  `4525fa6036572be87688b9f63d93a55f9bdf0fc505c33c17fff87e77d5591631`.

## Per-file claim fixes (23 stale claims, 11 files)

1. `port/README.md` (8): title "bit-exact" claim; intro "proven by
   encode byte-identity … 15792 … no cross-decoder battery";
   "Byte-exactness claim 15792/15792" present-tense section; tier
   list (full/holdout/fresh/large/WA/waraw) present tense;
   fresh-slice NOT-covered framing; perf tables reading as current
   standings (now framed R28/R27-tip records, current-tip vs Apple
   TBD); byte note 9/12 present tense (now R27/R28-scoped); PGO
   byte-identity present tense (now R28 past record). New current
   section states both gates, census-v2 564/0/0/0 + harness note,
   pool e05/e09 whole-route trade (71.5 vs 15.7 ms e05, 71.8 vs
   20.8 ms e09 @16MiB ≈4.4x/3.5x, readj12 `57cbbdf6e`), ST-vs-Apple
   TBD; 15792 battery moved under "Historical: 1.0.5-era (pre-pivot)".
2. `port/CHANGELOG.md` (3): "versioning OPEN, no version claimed"
   framing → header-macro truth (1.0.6); [Unreleased] Tier-A
   byte-exact framing → pivot note (history, not tip claim); added
   [1.0.6] 2026-12-11 entry (gates pivot, census-v2, RAM merges
   perfRAM1–11/perfS4/prevdisp, MT stitch perfRAM10/11 + perfST1,
   cleanliness ccimpldead/ccimplsafety/ccdupdec/ccdupenc/
   ccimplineff/cchyg1/cchyg2/cctests/ccfix1–3, readj3–12 census
   fixes; pool + sparse trades sourced, ST-vs-Apple TBD) with
   commit refs. Older dated entries left as history.
3. `port/BUILD.md` (2): 2026-09-19 baselines framed historical +
   current gates pointer; `make full` FAIL-on-ENC_DIFF present
   framing superseded (ENC_DIFF passes when <=Apple + dual-decode).
4. `port/RELEASE-CHECKLIST.md` (2): gate 4 zero-divergence /
   findings-empty → size+dual-decode gates (ENC_DIFF rows may pass);
   gate 5 zero-tolerance/findings-empty → same gates + census-v2.
5. `port/docs/API.md` (1): `LZMESH_VERSION_*` block 1.0.5 → 1.0.6.
6. `port/docs/BUILD.md` (2): "until lanes land make fails" →
   sources present, version 1.0.6; `make unit` "(35 tests)" count
   dropped (unverified at tip).
7. `port/docs/TESTING.md` (1): verdict "any divergence row blocks"
   → size-violation/dual-decode blockers + census-v2 evidence;
   old rule marked superseded pre-pivot.
8. `port/docs/PERF.md` (1): record note — tables are dated
   pre-pivot records, current-tip ST-vs-Apple TBD, pool trade cited.
9. `port/docs/RELEASING.md` (1): current version 1.0.6 (header)
   stated; publication identity items remain OPEN as before.
10. `port/docs/README.md` (1): "(stub until lanes land)" → header
    is live API at 1.0.6.
11. `port/docs/SPEC-S9CR.md` (1): framing note — 2026-09-22
    pre-pivot spec record; byte-identity clauses describe that
    program, current gates per README. Clauses themselves untouched.

Checked, no change needed: `port/bench/README.md` (`--check`
byte-identity is corpus self-consistency, still true);
`port/docs/CLEANROOM-LOG.md` (append-only history, no present-tense
claim); `port/docs/DERIVATION.md` (no byte/version claims found).

## Out of scope, flagged (not edited)

- `port/include/lzmesh.h` comment block (lines 33–42) still narrates
  "Release version 1.0.5 … every previously-gated cell is
  byte-identical" while macros read 1.0.6. Code file — docs-only
  brief; parent may want a comment-only follow-up.
- WT-root `README.md` / `RELEASE-NOTES.md` carry the same 1.0.5
  byte-exact headline; outside `port/` scope of this lane.
- `port/DECISIONS.md`, `port/WAVES.md`: historical logs, not in
  brief file list; left intact.

DOCSFIXDONE files=11 stale_claims_fixed=23 export_ok=yes
