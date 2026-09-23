# U34-Q31-LOG — RIGRECOVER: Q28 rig path extraction + health verdict (query-probe lane, wall intact)

Q31 question: (1) extract Q28's exact rig path + invocation; (2) test that EXACT
path; (3) verdict RIG-HEALTHY vs RIG-GONE vs RIG-NEVER-IN-WALL; (4) bonus Q30
7-cell classification if healthy; (5) log all.

Wall: read_file ONLY Q28-log + Q30-log + MAILBOX tail (L5149-5197 window, true
end L5197 REFRESH136 row). NO base search, NO main LZMESH, NO evidence, NO .c
(GAPLOG text OK). Writes: this file ONLY. NO commits.

## 1. Extraction result: Q28 records NO rig path, NO invocation

Q28-log full read (186 lines). Rig mentions found:
- S1: "Framing/footer via oq.parse_comp + own shape checks" (module name only)
- S8 Files: "q28/: decode28.py (decoder + selftest), calib28.py, sweep28.py
  (chunks A/C/D/B), sweep28-*.jsonl + probe28.jsonl (1580 rows), pick28.py,
  show28.py, showcase28.txt, band28.json + this log"
- "1580 fresh e01 encodes", "1580/1580 rt-ok" (emission claimed, tool unnamed)
- NO absolute path, NO relative path to any oracle binary, NO `oq` import
  path / install step, NO command line, NO PATH/PYTHONPATH note, NO sibling-
  repo pointer. The q28/ dir itself is referenced by bare relative name only.

So step (1) yields the EMPTY SET. There is no "EXACT path" to test in step (2)
without base search, which is wall-barred. Q28's probes (1580 encodes) prove a
rig existed *for Q28 at Q28 time*, but its location/invocation is unrecorded
in-wall.

## 2. Path test: NOT RUNNABLE (no path extracted)

Per wall, no base search / no Projects-root listing / no shell-rc reads to hunt
a path Q28 never wrote down. Q30's 6 names/env-only discovery checks
(`command -v lzmesh_oracle` absent, `import oq` ModuleNotFoundError, empty
PYTHONPATH, PATH compgen nil, pip nil, tmp/ names-only inventory with NO oq /
NO lzmesh_oracle) stand uncontradicted — Q28-log contains nothing that says
Q30 looked in the wrong place. Re-running the same discovery would add zero
information, so 0 probes executed this round (same as Q30; no fabrication).

## 3. Verdict: RIG-PATH-UNRECORDED (forced-choice mapping: RIG-NEVER-IN-WALL)

- NOT RIG-HEALTHY: no in-wall path to reach health; Q30 did not look in the
  wrong place — the place was never written down.
- NOT RIG-GONE (unprovable): "gone" needs a before-path to re-test; none
  exists in-wall, so no delta can be enumerated. (Q28's 1580 rt-ok rows show
  the rig lived at Q28 time, but that is existence, not a path.)
- RIG-NEVER-IN-WALL (nearest of the three): no rig path has ever been filed
  inside the wall (Q28/Q30 logs + mailbox tail all path-silent). This is a
  RECORD failure, notfirm evidence of out-of-wall execution — Q28's wall
  statement ("zero port/evidence/main-LZMESH contact") is taken at face value,
  so NO wall-breach flag is raised; the owed item is a RIG-PATH-GRANT, exactly
  as Q30 staged.

Mailbox tail corroborates: #109 staging Q29-hunt-OPEN docket + R38-NEW-BASIS
adopt Q28's *results* (556/556 (10,k), 289/289 band) without ever citing a rig
path; no subsequent row files one either (through REFRESH136, L5197).

## 4. Bonus Q30 7-cell classification: NOT RUN (blocked on same grant)

No rig path → no oracle emits → no block bytes → no nff. Q30 Legs A+B stay
STAGED. Nothing claimed.

## 5. Gaps / single wall-lift (unchanged from Q30, sharpened)

ONE lift unblocks Q30+Q31: RIG-PATH-GRANT — parent supplies absolute paths (or
PATH/PYTHONPATH placement) for the lzmesh_oracle prebuilt binary + oq module
used by Q28/Q29. Recommend parent ALSO require future probe rounds to file
`command -v` + invocation line in-log (this round's root cause). Zero evidence
intake (black-box binary + parse_comp framing only, Q28/Q29 precedent).
Lane-confirmation lift (decoder/B-TAB) NOT requested — premature before
framing-level nff exists.

## Reads/writes

Reads: Q28-log full (186L) + Q30-log full (79L) + MAILBOX tail L5149-5197
(true end L5197). Writes: this file ONLY. 0 probes. No commits. No LZMESH
contact. No .c. Storm-safe: single flush.
