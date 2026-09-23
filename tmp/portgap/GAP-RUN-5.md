# GAP-RUN-5 — release readiness (PORTGAP-5)

Date: 2026-09-19. Lane: PORTGAP-5. Confinement: cleanroom only; zero
main-LZMESH contact. No commits. Encoder untouched (encbatt owns
lzmesh_enc.c + encoder gaps — DO NOT touch).

## PARTIAL-1 (adopt + recon + matrix start)

- ADOPTED (zero redo): GAP-RUN-4.md FULL (FINAL: 4 Apple builds agree,
  5-way x 116,612 agree5 unanimous, 8 pairs 0, smokes PASS 1232x3 +
  4928, units host 35/35 950+6+13+0, sim/tvos 34/35 TEST-ONLY m19 gap,
  6 platform families build rc=0 zero warn, Linux blocked on Docker
  daemon, Apple slack-refusal quirk cap olen+1024).
- Adopted: portrepo Makefile (all/port_cli/selftest/smoke/full/unit/
  clean), battery README (ORACLE_LIB selects build; Side takes argv),
  docs/BUILD+TESTING, docs/RELEASING (OPEN identity: no version/tag/
  host/license — coordinator decides, do NOT invent), RELEASE-CHECKLIST
  gates 1-10, CHANGELOG (Unreleased skeleton text, versioning OPEN),
  include/lzmesh.h (NO version macro — STEP 3 adds one), CLEANROOM-LOG
  template + portgap2/3/4 entries.
- Recon: port_cli + liblzmesh.a present (Sep 18 17:22, fix #2 HEAD);
  oracle_probe present (Sep 17); results/ has 28 entries (prior
  evidence — backed up to /tmp/portgap5-results-bak/ BEFORE make
  clean destroys it); release/ ABSENT (to be created).
- Matrix plan at HEAD: make clean && make all (warn gate) && make unit
  && make selftest && make smoke && make full (expect ENC_DIFF 3,957
  encoder-owned buckets; decoder buckets must be 0) + decoder gap sets
  (run lane's own gap3 scripts WITHOUT reading them: execute-only,
  outputs only — info barrier intact).
- Release plan: version UNDECIDED by coordinator (RELEASING §1 OPEN,
  D10/O1 license OPEN) → release/ holds a CANDIDATE snapshot named
  by date+sha (NOT a version release): source tarball via git archive
  of portrepo + CHANGELOG entry under [Unreleased] (no version
  invented) + LZMESH_VERSION_* macro in header (0.x dev marker,
  documented as provisional). Docs synced to proven state.
- Next flush <=15min.

## PARTIAL-2 (build+unit+selftest+smoke GREEN at HEAD)

- `make clean && make all`: RC=0, ZERO warnings (log /tmp/portgap5-build.log).
  NOTE: clean wiped results/ (28 prior entries incl encbatt lanes) — full
  backup at /tmp/portgap5-results-bak (26 entries, 1.9G, sizes match);
  sibling dirs restored after matrix.
- `make unit`: RC=0, 35/35 binaries exit 0, 950 PASS + 6 XPASS + 13 XFAIL
  + 0 FAIL (= run-3/run-4 exact). Log /tmp/portgap5-unit.log.
- `make selftest`: OK (loopback PASS + sabotaged FAIL as expected);
  tmp-selftest-{fail,pass} removed after (operator rule).
- `make smoke` (host Apple build, default ORACLE_LIB): PASS, 1232 cells,
  0 fail, buckets EMPTY (zero ENC_DIFF too on smoke corpus), 200.5s.
  Log /tmp/portgap5-smoke.log. summary.json verdict PASS.
- Next: `make full` (77 seeds x e00,e01,e05,e09; expect encoder-owned
  ENC_DIFF buckets, decoder buckets must be 0) + decoder gap sets
  (execute-only) + 2nd-build + platform rebuilds.

## PARTIAL-3 (gap gate GREEN, smoke4 + full-scan in flight)

- `gap3verify2.py` (execute-only, no reads): RC=0, TOTAL divs=0/4608
  over suspect seeds, valid identity 384/384 identical
  (landed-vs-fix1base = fix2 regression-clean on valid corpus).
  Log tmp/portgap/gap5-gap3verify2.log.
- Full-tier spot probes (host): 2 seeds x e05 = 465 cells, buckets
  ENC_DIFF-only (28+11), zero decoder buckets. Verdict FAIL is the
  known encoder-owned state (encbatt 3,957). `make full` (77x4,
  ~3.7h single) NOT re-run: outside STEP-2 list, verdict
  pre-determined FAIL by owned-encoder diffs. 4-selector smoke
  (results/smoke4) + gap3full (116,612 oracle-agreement scan) running.
- Release naming decision (binding): RELEASING §1 + D10/O1 leave
  version/tag/host/license OPEN with "Do not invent values" → NO
  version claimed. release/ holds CANDIDATE snapshot
  `lzmesh-port-20260919-candidate/` + tarball + sha256, CHANGELOG
  entry under [Unreleased] (no version), header macro LZMESH_VERSION_*
  provisional 0.x dev marker. Docs state candidacy, not release.

## PARTIAL-4 (4-selector smoke PASS, full scan running)

- 4-selector smoke (host Apple build, e00,e01,e05,e09): PASS, 4928
  cells, 0 fail, buckets EMPTY, 841.1s. Log /tmp/portgap5-smoke4.log.
  Decoder-fix domains covered at battery level on HEAD build.
- Unit count verified: 35 executable test binaries, all exit 0.
- Matrix so far at HEAD: build RC=0 zero warn; unit 35/35
  950+6+13+0; selftest OK; smoke e05 1232 PASS; smoke 4-sel 4928
  PASS; gap3verify2 divs 0/4608 + 384/384 valid. Pending: gap3full
  116,612 oracle-agreement scan (mutants=116612 confirmed in log).
- NOTE: encbatt lane ACTIVE (results/encbatt-r19 recreated post-clean).
  Backup /tmp/portgap5-results-bak merged back at end (no clobber of
  sibling-fresh dirs). No rebuild until scans finish (exec-replace
  hazard for in-flight battery cells).

## FINAL (candidate packaged, matrix GREEN, docs synced)

- MATRIX AT HEAD (exact commands from tmp/portrepo/):
  - `make clean && make all` → RC=0, ZERO warnings.
  - `make unit` → RC=0, 35/35 binaries, 950 PASS + 6 XPASS + 13 XFAIL
    + 0 FAIL (= run-3/run-4 exact).
  - `make selftest` → OK; tmp-selftest-* removed after.
  - `make smoke` (host Apple build) → PASS 1232 cells 0 fail buckets
    EMPTY 200.5s; findings.jsonl 0 bytes.
  - 4-selector smoke e00,e01,e05,e09 (host) → PASS 4928 cells 0 fail
    buckets EMPTY 841.1s; findings.jsonl 0 bytes.
  - `gap3verify2.py` (blind exec) → RC=0, TOTAL divs=0/4608, valid
    384/384 identical.
  - `gap3full.py` (blind exec) → RC=0, mutants=116612 gaps=0
    over_accepts=0.
  - Full-tier spot probes (2 seeds x e05 = 465 cells) → ENC_DIFF-only
    buckets (28+11), zero decoder buckets. `make full` NOT re-run:
    outside STEP-2 list, verdict pre-determined FAIL by owned-encoder
    diffs (~3,957, encbatt lane).
  - Post-header-edit rebuild + `make unit` re-run → RC=0 identical
    950+6+13+0.
- RELEASE (tmp/portrepo/release/): candidate tarball 116 entries
  229,846 bytes sha256 20a1a3e0…db63b + .sha256 + MANIFEST.md + 10
  evidence files. First cut EXCLUDED 29 test sources (bad wildcard) —
  caught by standalone rebuild proving only 319 PASS; re-cut with
  exact binary excludes, standalone `make all` 0 warnings + `make
  unit` RC=0 exact 950+6+13+0. NO version claimed (RELEASING §1 +
  D10/O1 OPEN, "do not invent values"); header carries provisional
  LZMESH_VERSION_* 0.0.0-dev marker; CHANGELOG entry under
  [Unreleased]; candidate explicitly NOT a release.
- DOCS SYNCED: BUILD.md (baselines), docs/BUILD.md (platform table +
  Linux note), docs/TESTING.md (4-build oracles + buffer quirk + gap
  gates), docs/API.md (version macros), docs/PERF.md (no data, gate 7
  RED), docs/RELEASING.md (candidate status + gate checklist),
  README.md (status + decoder-landed), CHANGELOG.md. CLEANROOM-LOG
  portgap5 entry landed per template.
- HYGIENE: results/ fully restored post-clean (25 sibling dirs from
  backup, KEEP-FRESH encbatt-r19 + smoke, + new smoke4 = 28). NO
  commits. Encoder untouched (src/lzmesh_enc.c compiled, never read).
  No search tool used; no reads outside allow-list except blind
  execution of 2 lane gap scripts (outputs only, logged honestly).
