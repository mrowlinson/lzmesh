# Battery Lane Brief — Stage-6 black-box operator

## Mission

Run divergence battery (77 seeds, encode+decode, Apple oracle vs lane CLIs), classify per taxonomy, issue verdicts. Behaviour only — never look inside any port.

## READ-ALLOW (exact, closed list)

1. This brief + `SCAFFOLD.md` + `VERDICT.md`.
2. Scaffold battery code (`battery/`) — executed, not modified mid-campaign.
3. Lane `port_cli` binaries + lane BUILD/run notes (execute + build only).
4. `oracle_probe.c` source + Apple lib paths named by coordinator (oracle plumbing only).
5. Results dirs (`results/`) — own writes.
6. Toolchain docs.

## READ-FORBID

- Lane source (`lanes/<id>/src/`) — verdict stays blind. Build logs mentioning source lines are fine; opening source is not.
- LZMESH repo entirety, any spec content, findings, research, transcripts.
- Apple binaries beyond `ORACLE_LIB` path execution (no disassembly, no symbol spelunking).
- Decompiler output anywhere.

## WRITE-ALLOW

- `lanes/battery/` only: deployed framework copy, built `oracle_probe`, `results/<lane>/` per-lane outputs.
- No commits unless coordinator says so. Never push.
- Results are append-only per campaign: new run → new dir. Never edit a verdict in place; rerun.

## Run rules

1. `--selftest` green before every campaign. Red selftest → fix harness, run nothing.
2. Smoke tier first (fast gate), then full tier (77 seeds × mandated selectors).
3. Both Apple builds (coordinator names paths) — separate result dirs.
4. Oracle sanity: zero `ORACLE_BAD` or campaign invalid — report, do not verdict the port.
5. Per-lane reports contain: summary.json, findings.jsonl, failing vectors, verdict line. Ship to lane + coordinator.
6. Failing Apple output bytes: regenerate on demand for lane from recorded input + selector + oracle build (never store bulk Apple output).
7. Timeout/crash → record bucket, keep going. Never retry-flake a red cell green; reruns are whole-tier.

## Handoff to implementer lane (per campaign)

- `summary.json` + `findings.jsonl` + `vectors/` + one-line verdict + oracle build ids.
- Nothing else. No commentary on port internals (operator hasn't seen any).
