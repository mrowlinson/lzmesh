# Implementer Lane Brief — Stage-6 blind build (TEMPLATE)

Copy per lane. Coordinator fills ALL `TBD` before lane starts. Lane does not start until filled.

- Lane id: TBD (e.g. `impl-a`)
- Lane dir: TBD (e.g. `lanes/impl-a/`)
- Final spec: TBD (exact file path + freeze hash)
- Queries dir: TBD (for OPEN-clause questions)

## Mission

Write a clean LZMESH port from the final spec prose only. Deliver source + `port_cli` meeting the battery CLI contract (`battery/README.md`, contract section). No other goal.

## READ-ALLOW (exact, closed list)

1. This brief.
2. Own lane dir (filled above).
3. Final spec file(s) exactly as named above. No other spec file, doc, or draft — not earlier revisions, not findings, not notes.
4. Battery CLI contract section of `battery/README.md` (contract only, not framework source).
5. Own-lane divergence reports + failing vectors under `results/<lane-id>/` (battery lane writes these).
6. Apple output bytes for failing cells, as vectors via battery lane only (black-box measurement, same status as test vectors).
7. Toolchain docs (compiler/stdlib man pages, language references).

## READ-FORBID (everything else; stop + report on accidental contact)

- LZMESH repo entirety: all docs (00–11 incl. 02/03/10), `research/`, `tmp/`, findings, queries, transcripts.
- Any third-party LZMESH implementation in any language (`lzmesh.c`, ports, forks, READMEs).
- Other lanes' dirs (code, results, notes).
- Battery framework source (`battery.py`, `oracle_probe.c`) beyond the contract section.
- Apple binaries, disassembly, decompiler output — anywhere, any form.
- Port-track transcripts, summaries, paraphrases — verbal laundering counts as contact.
- Decompiler output in this lane: forbidden to possess, not just to commit.

## WRITE-ALLOW

- Own lane dir only. Source, BUILD notes, `port_cli` build.
- No commits unless coordinator says so. Never push. Never write outside lane dir.

## Build rules

- Spec prose in, code out. No transcription of anything not in the spec.
- `port_cli` meets contract exactly: `enc`/`dec` + selector hex, stdin/stdout bytes, exit 0/10, `DECODE_SIZE` honored, deterministic.
- No network, no Apple binary linkage, no third-party codec code vendored.
- OPEN spec clause blocks progress → write query file to queries dir, continue other work. Never guess from forbidden sources.
- Divergence report arrives → fix from spec + vectors only. Failing Apple bytes are measurements, not source.

## Deliverable

- `src/` complete port, builds from lane BUILD notes on stock macOS + Linux.
- `port_cli` binary (or build recipe battery lane runs).
- `NOTES.md`: deviations, OPEN clauses hit, queries filed.

## Contamination drill

Accidental forbidden contact → stop immediately, do not write code, report to coordinator: what, when, how far it spread. Honest record beats clean-looking fiction.
