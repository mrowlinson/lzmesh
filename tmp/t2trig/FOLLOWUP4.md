# FOLLOWUP4 — trailing raw->compressed threshold. committed before M runs.
finding: trail 9-66 -> raw blocks (J04-K04 confirmatory pending, H01 B2 raw61, I01 B3 raw66). trail 3511 (A02) -> compressed.
H9 confirmed: first-3=31498, first-4=79893 (both trail=9). jump preds missed (J +1 not >=20, K -5). record.
style: terse fragments.

## M. trailing type sweep (6). BASE L5. n=31489+trail.
- M01 trail 100 (n=31589). guess: raw.
- M02 trail 200 (n=31689). guess: raw.
- M03 trail 500 (n=31989). guess: raw? or compressed? guess raw (coin flip, record).
- M04 trail 1000 (n=32489). guess: compressed.
- M05 trail 2000 (n=33489). guess: compressed.
- M06 trail 3000 (n=34489). guess: compressed.
- threshold guess: in (200,1000]. mechanism guess: S5.3 step3 (compressed attempt vs raw size, per-block). content-dependent, not fixed.
