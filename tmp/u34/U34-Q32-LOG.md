# U34-Q32-LOG — RIGTRACE: Q28+Q29 rig-locating trace hunt (query-probe lane, wall intact)

Q32 question: (1) hunt Q28+Q29 logs for ANY rig-locating detail;
(2) verdict RIG-TRACE-FOUND (cite + attempt exact invocation) vs
RIG-TRACE-ABSENT (confirm Q31 + precise coordinator-ask); (3) log all.

Wall: read_file ONLY Q31-log + Q28-log + Q29-log + MAILBOX tail
(L5140-5197 window, true end L5197 REFRESH136 row). NO base search,
NO main LZMESH, NO evidence, NO .c. Writes: this file ONLY. NO commits.

## 1. Trace hunt — every rig-locating candidate, with line cites

### Q28 log (186L, full re-read)

- L3-5 (wall): "oq black-box (docstrings + signatures + trial runs,
  source never read)" — module name only, no path/install/import line.
- L37-38: "Framing/footer via oq.parse_comp + own shape checks" —
  module name only.
- L63: "Total 1580 fresh e01 encodes" — emission claimed, tool unnamed.
- L75: "1580/1580 rt-ok" — same, no tool/invocation.
- L180-184 (S8 Files): "q28/: decode28.py ... + this log" — bare
  relative dir name only, no anchor (no cwd, no repo root, no $PWD).
- Exhaustive negative: NO absolute path, NO binary name at all (not
  even `lzmesh_oracle` — Q28 never names the emitter), NO command
  line, NO wrapper script name, NO cwd note, NO env var (PATH/
  PYTHONPATH/LD_LIBRARY_PATH all unmentioned), NO oq version string,
  NO sibling-repo pointer, NO relative-path anchor beyond "q28/".

Q28 trace yield: EMPTY (confirms Q31 S1 exactly).

### Q29 log (155L, full read — new coverage vs Q31)

- L47-50: "Rig: lzmesh_oracle prebuilt binary black-box (emit/decode,
  --help surface only; source never read) + oq.parse_comp for framing
  (dict keys: ...)" — binary NAME + subcommand verbs (emit/decode) +
  one flag (--help) + parse_comp key list. NO binary path, NO full
  command line, NO argv spelling (e.g. `emit E01` vs `emit --alg e01`
  unrecorded), NO version string.
- L51-54: "No new tooling ... no new files (in-memory driver, /tmp
  transient rig I/O, cleaned after)" — driver was in-memory (no
  script to re-read); transient I/O under /tmp, explicitly cleaned.
- L76-79: "oracle emit E01 -> blob; oq.parse_comp ...; oracle decode
  E01 ...; oracle decode E00/E05/E09" — leg verbs only, no argv.
- L88: "200/200 emits rc=0" + L135-137 "trial cell ... emit rc=0" —
  rc=0 implies subprocess, but no command line recorded.
- L143-145: "oq.encode dead in this env (None for alg 0..31) — encodes
  routed via lzmesh_oracle emit (the sibling-repo rig); oq used for
  parse_comp only" — STRONGEST locator in-wall: "sibling-repo rig"
  says the binary lives in a SIBLING REPO of the cleanroom. Still
  not a path: no sibling dir name, no relative anchor, no $PWD.
- L149-150: "in-memory driver, /tmp/q29 transient rig I/O removed
  after sweep" — concrete dirname (/tmp/q29) but REMOVED; and /tmp
  reads are outside write-allow anyway (read-forbid: everything else).
- Exhaustive negative: NO absolute path, NO cwd note, NO env var,
  NO wrapper script name, NO oq/lzmesh_oracle version string, NO
  import path / install step, NO smoke command recorded verbatim.

Q29 trace yield: two NEAR-TRACES, both non-actionable in-wall:
(T1) "sibling-repo rig" (L144) = direction, not path — resolving it
needs a Projects-root/sibling listing = base search = wall-barred.
(T2) "/tmp/q29" (L149) = cleaned + outside read-allow.

### MAILBOX tail (L5140-5197)

REFRESH122-136 triage-verify rows + #109 staging (P82/R38/v6-scope/
Q29-hunt-OPEN docket). Zero rig mentions of any kind — no binary
name, no path, no invocation. #109 adopts Q28 RESULTS only.

## 2. Verdict: RIG-TRACE-ABSENT (Q31 CONFIRMED, extended to Q29)

- NOT RIG-TRACE-FOUND: no traced invocation exists to attempt. The
  nearest candidates (Q29 L144 "sibling-repo rig", L149 "/tmp/q29")
  are not invocations — attempting them would require base search
  (sibling listing) or out-of-allow reads (/tmp), both wall-barred.
  0 probes executed (same as Q30/Q31; no fabrication).
- Q31's RIG-PATH-UNRECORDED verdict STANDS and now covers Q29 too:
  Q28 ran 1580 encodes + Q29 ran 200 emits / 800 decodes (existence
  proven at Q28/Q29 time), but NO in-wall record locates the rig.
- NO wall-breach flag: Q28/Q29 wall statements taken at face value;
  this is a RECORD failure. Recommend (as Q31): future probe rounds
  must file `command -v` + verbatim invocation + version string.

## 3. Coordinator-ask (single, precise, outside-wall)

ONE grant unblocks Q30 Legs A+B + Q31 bonus + all future probe rounds:

RIG-PATH-GRANT — parent supplies, from OUTSIDE the wall:
(a) absolute path of the `lzmesh_oracle` prebuilt binary Q28/Q29 used
    (the "sibling-repo rig", Q29 L144 — parent resolves the sibling);
(b) absolute path (or importable placement: PATH/PYTHONPATH) of the
    `oq` module exposing `parse_comp` (+ `encode`, alive or dead);
(c) ONE smoke command, verbatim (expected rc + first bytes), e.g. the
    exact `emit`/`decode` argv spelling Q29 used per cell.

Zero evidence intake (black-box binary + parse_comp framing only,
Q28/Q29 precedent). Lane-confirmation lift (decoder/B-TAB) NOT
requested — premature before framing-level nff exists.

## Reads/writes

Reads: Q31-log full (75L) + Q28-log full (186L) + Q29-log full
(155L) + MAILBOX L5140-5197 (true end L5197). Writes: this file
ONLY. 0 probes. No commits. No LZMESH contact. No .c. Storm-safe:
single flush.
