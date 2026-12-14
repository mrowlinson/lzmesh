# tuplecov — R5-4 tuple-suppression coverage/mechanism (retry-leg+streaming footer scan, Apple-decode changed cells, env-read audit)

Base `0b8511dd7` (lanes/tuplecov off `0b8511dd7`). Scratch/TMPDIR (only):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/tuplecov/tmp-api-tmp/`
(harness `work/src/scan.c`, libs `work/bin/lib_{on,off}.a`, evidence `work/ev/`).

Status: SKELETON — runs in progress. Per-item tables below fill as measured.

## Item 1 — scan population (retry tight-cap + streaming + census-subset + fresh viol cells)

| population | cells/outputs scanned | banned 0002 | banned 0100 | banned 2201 | walk fail | rt fail |
|---|---|---|---|---|---|---|
| census-subset bound+tight+stream | TBD | TBD | TBD | TBD | TBD | TBD |
| fresh viol cells bound+tight+stream | TBD | TBD | TBD | TBD | TBD | TBD |
| synthetic shape hunt (trivial legs) | TBD | TBD | TBD | TBD | TBD | TBD |

Emission-site audit (static): 21 `lzmesh_u4_modes_pack` sites; ban present at
3 (`lzmesh_huf_select_core`, h3_probe leg, `lzmesh_u37_build`). Reachability of
banned tuples at unpatched sites: TBD (see final).

Fix (if any emission): TBD. Gates: TBD.

## Item 2 — changed-cell Apple decode + 2201 remap validity

| cell | level | plen delta (ban vs off) | own rt | Apple dec == src |
|---|---|---|---|---|
| dragnet_HTML.tar-013 | e01 | +3 B per parity2 | TBD | TBD |
| rules-shot1-048 | e01 | +1 B per parity2 | TBD | TBD |
| ctest-019 | e01 | 0 B per parity2 | TBD | TBD |

2201-remap cells in scan population: TBD (count); Apple-decode each: TBD.

## Item 3 — env mechanism

Finding: TBD (`LZMESH_BAN_OURS_ONLY_TUPLES` read path; header setenv clause
coverage; `env | grep LZMESH` cleanliness for census runs).

## Item 4 — oldest-OS wording

Grep result + diffs: TBD.

## Gates

- census2 viols: TBD
- beds viols not worse: TBD
- `make test`: TBD

## Commits

- Skeleton (this).
