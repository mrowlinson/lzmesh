# LZMESH-cleanroom — clean-room RE track working project

Owner: session pastel-lynx (clean-room reverse-engineering track for Apple LZMESH).
Sibling repo `/Users/mrowlinson/Projects/LZMESH` holds the shared deliverables;
THIS directory holds our track's working scratch only.

## Layout

- `tmp/` — all agent scratch (one subdir per agent). Throwaway, untracked.
  Moved here from `LZMESH/tmp/re/` to keep the shared repo free of track noise.
- Live lane state: `/Volumes/NVME/lzmesh-cleanroom-ws/tmp/orch/RESUME.md` (repo `RESUME.md` removed 2026-12-11, CCHYG1; archived copy in evidence repo). Historical `FINDINGS.md`/`MAILBOX.md` are pointer stubs to the evidence repo.

## If you are the porting track (other session)

- Do not read, modify, or delete anything here. (Wall runs both ways.)
- Our only shared-repo footprints, all intentional wall-crossing artifacts:
  - `docs/02-format-spec.md` — our `S9-CR` section above the Part B barrier (nothing below it is ours or read by us)
  - `DERIVATION-CLEANROOM.md` — our derivation log (not root `DERIVATION.md`, which is yours)
  - `spec-queries/` — our one-way questions to the dirty side
  - `tmp/re/README-CLEANROOM-TRACK.md` — pointer to this directory (scratch, ignored)
- Questions about our files: ask the owner, not us. Direct contact contaminates the wall.

## Byte-exactness claim (2026-11-15, 1.0.5 robustness patch)

Gated: 15792/15792 cells 100%, 0 ENC_DIFF vs Apple oracle.

- Full corpus: 12784/12784, 0 fail, verdict PASS. Seeds 0-16,
  selectors e00/e01/e05/e09, tier full.
- Holdout: 3008/3008, 0 fail, verdict PASS. Seeds 17-20 (disjoint).
- Fresh slice: 3008 cells, 5 pre-existing diffs, 0 new.
  Seeds 21-24 (disjoint); findings byte-identical to 1.0.4 baseline.
- Large tier: 320 cells, 274 IDENT, 46 small ENC_DIFFs
  (<=329 B, 0 STORED). Seeds 0-7, 256 KiB-2 MiB x 13 shapes.
  Unchanged from 1.0.4 (same 46).
- Webarchive tier: 192 cells, 0 size-bound fails
  (143 byte diffs allowed under the consumer size rule;
  e00 48/48 IDENT). Seeds 0-7, 200k-1.5m x 6 shapes.
  Unchanged from 1.0.4 (same 143).
- Webarchive-raw tier: 672 cells over 21 shapes, 0 size-bound
  fails (worst e09 +0.85%). Seeds 0-7. Window-sum
  invariant 672/672 strict PASS, 0 violations. Rows
  byte-identical to 1.0.4.
- Unit: 58/58 binaries exit 0, fail=0 (57 + test_r105_fable).

Method: black-box byte-identity battery, port vs Apple oracle:

    port/tests/battery/battery.py --oracle ./oracle_probe --port ./port_cli \
      --out <dir> --seeds <n> --seed-offset <off> \
      --selectors e00,e01,e05,e09 --tier full

Oracle adapter: `port/tests/battery/oracle_probe.c`.
Runs: full `--seeds 17 --seed-offset 0`; holdout `--seeds 4 --seed-offset 17`;
fresh `--seeds 4 --seed-offset 21`; large `--tier large --seeds 8`;
webarchive `--tier webarchive --seeds 8`;
webarchive-raw `gate_waraw.py --seeds 8` (size + `--invariant`).

Commits: 1.0.4 baseline `76ebb9049`; 1.0.5 gated `b72313bad`
(decoder valid-stream fix, two undecodable L1 encoder streams,
encode-0 on valid input, 1-byte source over-read; 0 NEW bytes
anywhere previously green). See `RELEASE-NOTES.md` (findings,
symbols, sizes, residuals) and `port/README.md` (shipped gate
claim).

NOT covered — fresh slice seeds 21-24 (3008 cells, disjoint from gated
range), 5 pre-existing diffs, next frontier:

- s21-n262144-alphabet e05 (o234023/p234032) + e09 (same lengths)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

The 5 are byte-identical 1.0.0==1.0.1==1.0.2==1.0.3
(pre-existing, merge-inert). Plus 46 large-tier micro-gaps
(finder long-tail, see release notes) and 143 webarchive-tier
byte diffs (allowed under the consumer size rule; 0 size-bound
fails).

Evidence of record: battery `summary.json` + `findings.jsonl` per run
(scratch, `$TMPDIR`), export tree-sha256 (see RELEASE-NOTES.md).
