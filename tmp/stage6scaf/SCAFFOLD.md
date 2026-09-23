# Stage-6 Scaffold — blind-build lanes + divergence battery framework

Status: scaffold only. No codec code. No spec content. Coordinator names final spec before any implementer starts.

Source notes (reads actually done):
- KICKOFF-CLEANROOM.md full (151 lines): contains NO Stage-6 clause. Stage 6 defined by 03 §9 + coordinator task scope below.
- 03-clean-room-re.md full (1200 lines): wall rules R3.1/R3.43 (behaviour-only comparison), R3.45–R3.51 (no decompiler output, prose/tables/measurements only), R3.41 (validate vs ≥2 Apple builds), §9 Stage 6 (divergence list + discriminating case per item + verdict vs Apple).
- 02-format-spec.md lines 1–350 only (S1+S2 container scaffold, S3 head): used ONLY for battery-input sizing rationale. Zero spec clauses copied into this scaffold.
- 10-provenance §10.2: deliberately NOT read (minimal contact; 03 §10 + KICKOFF wall suffice for scaffold).

## (a) Scope (coordinator tasking)

- Blind-build GitHub port: implementers write codec from final spec prose only, never seeing Apple binary, port-track source, or findings evidence.
- 77-seed divergence battery, black-box: seeded corpus × selectors × encode+decode, Apple oracle vs port.
- Byte-identity vs Apple, both directions: port encode bytes == Apple encode bytes; port decode(Apple bytes) == Apple decode == input; Apple decode(port bytes) == input.
- Verdict gates ship (see VERDICT.md).

## (b) Lane layout

```
LZMESH-cleanroom/
  lanes/
    impl-a/            implementer lane A (blind)
      src/ BUILD* CLI  port source + byte-pipe CLI (contract: battery/README.md)
    impl-b/            implementer lane B (blind, independent; optional per coordinator)
      src/ BUILD* CLI
    battery/           battery lane (black-box operator)
      battery.py       deployed copy of framework (or run in place from tmp/stage6scaf)
      oracle_probe     Apple-oracle CLI (built from oracle_probe.c against chosen lib)
      results/<lane>/  per-lane JSONL + summaries + verdicts
  tmp/stage6scaf/      THIS scaffold (frozen at kickoff; lanes get copies, not edits)
```

Roles:
- Implementer lane: reads final spec + own brief + own divergence reports. Writes own lane dir only. Never reads other lanes, battery source, Apple binary, findings.
- Battery lane: executes framework, both oracles, classifies, verdicts. Reads scaffold + lane CLIs (execute only) + results. Never reads lane source (keeps verdict blind).
- Oracle harness: two byte-pipe CLIs behind one contract — `oracle_probe` (dlopen libcompression, build-selectable path) vs lane `port_cli`. Comparator only sees bytes + exit codes + sizes.

```
seeded corpus → ┌─ oracle_probe enc/dec ─┐
                │                        ├→ compare → classify → report + verdict
                └─ port_cli     enc/dec ─┘
```

## (c) Battery framework (battery/)

- `battery.py`: stdlib only. Seeded corpus gen (77 seeds), cell matrix (encode / decode-Apple-bytes / decode-port-bytes / round-trip / determinism), byte-compare, taxonomy buckets, JSONL + summary + verdict line. Format-agnostic: treats both sides as opaque byte functions. NO tag parsing, NO container constants, NO codec logic.
- `oracle_probe.c`: Apple side of CLI contract. dlopen + stdin/stdout byte pipe. API usage only, not codec logic.
- `README.md`: CLI contract both sides MUST implement + run instructions.
- Self-test: `battery.py --selftest` runs full 77-seed matrix against loopback adapters (proves framework runs, zero codec involved).

## (d) Implementer-lane briefs (briefs/)

- `IMPLEMENTER-LANE.md`: per-lane brief template (copy per lane, fill lane id + spec path). Exact READ/WRITE-ALLOW lists, blind-build rules, CLI deliverable contract, OPEN-clause query path.
- `BATTERY-LANE.md`: battery operator brief. Exact READ/WRITE-ALLOW lists, oracle handling, results discipline.

Briefs name spec path as TBD — coordinator fills at handoff. No implementer reads ANY spec file until coordinator names it.

## (e) Verdict procedure

See VERDICT.md: pass/fail criteria, per-bucket thresholds (all FAIL buckets threshold 0), two-Apple-build gate, coverage gates, oracle-sanity gate, sign-off checklist. What blocks ship: any FAIL-bucket cell, any crash/timeout, any skipped cell, single-build-only validation, red oracle sanity.

## Open questions for coordinator (spec handoff must contain)

1. MOK definition — tasking cites "byte-compare + MOK + divergence classifier". Scaffold defines MOK as metadata-OK gate (exit codes, sizes, sanity). Confirm or correct.
2. Final spec file path(s) + freeze hash implementers are allowed to read. Nothing starts without this.
3. Lane count: one implementer lane or two (A+B diversity)?
4. Blind-build repo: new GitHub repo name/remote, or lanes live in LZMESH-cleanroom? Who commits, when?
5. Selector set for battery: {0xE00,0xE01,0xE05,0xE09}? 0xE05-only primary + extended tier?
6. Oracle Apple builds (two required per R3.41): exact builds + lib paths for oracle_probe.
7. Corpus ceilings: max input size, per-cell timeout, full-battery time budget. 16 MiB window probe in or out?
8. Degenerate vectors: does handoff include mandated vectors (empty/1-byte/small), or is scaffold corpus sufficient?
9. Verdict thresholds: confirm zero-tolerance on all FAIL buckets, or name warn-only buckets.
10. Query path for OPEN spec clauses: directory + who answers without breaking wall.
