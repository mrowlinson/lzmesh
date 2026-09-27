# LZMESH-cleanroom — clean-room RE track working project

Owner: session pastel-lynx (clean-room reverse-engineering track for Apple LZMESH).
Sibling repo `/Users/mrowlinson/Projects/LZMESH` holds the shared deliverables;
THIS directory holds our track's working scratch only.

## Layout

- `tmp/` — all agent scratch (one subdir per agent). Throwaway, untracked.
  Moved here from `LZMESH/tmp/re/` to keep the shared repo free of track noise.

## If you are the porting track (other session)

- Do not read, modify, or delete anything here. (Wall runs both ways.)
- Our only shared-repo footprints, all intentional wall-crossing artifacts:
  - `docs/02-format-spec.md` — our `S9-CR` section above the Part B barrier (nothing below it is ours or read by us)
  - `DERIVATION-CLEANROOM.md` — our derivation log (not root `DERIVATION.md`, which is yours)
  - `spec-queries/` — our one-way questions to the dirty side
  - `tmp/re/README-CLEANROOM-TRACK.md` — pointer to this directory (scratch, ignored)
- Questions about our files: ask the owner, not us. Direct contact contaminates the wall.

## Byte-exactness claim (2026-09-27)

Gated: 15792/15792 cells 100%, 0 ENC_DIFF vs Apple oracle.

- Full corpus: 12784/12784, 0 fail, verdict PASS. Seeds 0-16,
  selectors e00/e01/e05/e09, tier full.
- Holdout: 3008/3008, 0 fail, verdict PASS. Seeds 17-20 (disjoint).
- Unit: 38 suites fail-sum 0; s3padsim 12/12 (8 base + 4 AA pins).

Method: black-box byte-identity battery, port vs Apple oracle:

    port/tests/battery/battery.py --oracle ./oracle_probe --port ./port_cli \
      --out <dir> --seeds <n> --seed-offset <off> \
      --selectors e00,e01,e05,e09 --tier full

Oracle adapter: `port/tests/battery/oracle_probe.c`.
Runs: full `--seeds 17 --seed-offset 0`; holdout `--seeds 4 --seed-offset 17`;
fresh `--seeds 4 --seed-offset 21`.

Commits: base `9e7903ab`, merge `fd9caf2b` (lanes/aa-merge),
landed `2c392c8d` (lanes/lane-4).

NOT covered — fresh slice seeds 21-24 (3008 cells, disjoint from gated
range), 5 pre-existing diffs, next frontier:

- s21-n262144-alphabet e05 (o234023/p234032) + e09 (same lengths)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Fresh base 7 -> merged 5, NEW 0; the 5 are byte-identical base==ship
(pre-existing, merge-inert).

Evidence of record: `tmp/verify-aa/{merged-full,merged-hold,merged-fresh,
base-fresh}/summary.json` + `findings.jsonl` (parent first-hand batteries,
untracked per precedent) + `tmp/byteexact/LANE-AA-PARENT.md`.
