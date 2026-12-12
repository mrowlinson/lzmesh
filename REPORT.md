# RAMBOUND2 — recalibrate scratch bounds after EscFuse/IncSnap/StageRing shrinks

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramBound2/wt/r`, branch
  `lanes/ramBound2` off `c39d67129`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramBound2/tmp-api-tmp/`
  (meas harness in `work/`: `meas.c` copied from
  `evidence/lane-reports/ramScratchBound-meas.c`, query probe, grid TSVs).
- Scope: bound functions only in `port/src/lzmesh_enc.c`
  (`lzm_build_bound` / `lzm_chunked_bound` / `lzmesh_encode_scratch_size_ex`
  margins). Bound-only change: encoded bytes must stay identical. No API
  signature changes.
- Prior calibration: ramScratchBound (`9dae4c00f`, merged `20f02a2bb`) set the
  current bounds from measured envelopes pre-EscFuse/IncSnap/StageRing.
  Those merges lowered true peaks (e09 bits −43%, inc caps −13..26%, esc
  fuse −11..15% e05, staging slots halved), so bounds now overcover.
  This lane re-measures the envelope on the current tip and recalibrates
  terms DOWN to measured envelope + ≤5% margin where safe; per-term NO-GO
  (keep term, document) if envelope variance eats the shrink.

## Status (skeleton, early commit)

- [x] OLD queries recorded (ST + MT-default, lv0/1/5/9, 9 sizes + spots;
  `work/q_old_st.tsv` / `q_old_mt.tsv`).
- [ ] Envelope grid measured on tip `c39d67129` (ST + MT, multi-seed).
- [ ] New coefficients derived; bound-only edit applied.
- [ ] Gates: fb=0 ST+MT multi-seed, ident=1, census2 plen identical +
  viols=0, `make test` green, ASan spot.
- [ ] Query-size reduction % per level/path tabulated.

## Seed0 measurements on tip (preliminary; multi-seed pending)

ST seed0 (396 cells, fb=0, ident=1 on OLD bound) envelope query/peak:
e01 1.045–1.198 (16M 1.288); e05 1.344–2.248; e09 1.099–1.757.
MT-default seed0 (396 cells): fb>0 in 4 cells on OLD bound —
pool/periodic e09 @2M (ratio 0.893) and @4M (0.694). Cause: bound's
pool term mirrors the retired POOLSTITCH cls=4 geometry and is gated
`n >= threshold` (8MiB), while dispatch (poolfragXL, landed after the
ramScratchBound base) routes pool-signature e09 to cls=9
double-keep-best {whole, chunked(chunk 1MiB below threshold / 2MiB
above, prime_all=min(n,16MiB))} from 2MiB. Fix in this lane: replace
cls=4 term with cls=9-geometry term (e09, n≥2MiB, chunk∈{1,2}MiB,
prime_all), fit Ap/margin to MT pool peaks.

Structural findings:
- e01 prev alloc (ramPrevCap + RAMCHAIN adaptive ring): 4·span up to
  span 8MiB, then adaptive ring ≤2^23 entries = 32MiB. Bound switch
  `span > 16MiB` is stale → overcharges 16MiB@12M / 32MiB@16M span.
  Fix switch to 8MiB. Slope 7.15 → ~7.0 pending multi-seed.
- e09 capacity curve (most shapes): slope ~2.79/MiB + ~8.3MiB
  intercept (hb=21 big[] 8MiB cap constant ≥64KiB). mixedNR envelope
  ~1.45× capacity slope; pool whole-leg spike @4–8M (e05-leg peak,
  byte-identical values). Envelope is concave/kinked → PL or
  max-of-terms fit needed (single affine would raise small queries).
- e05 envelope: mixedNR@16M spike 176MiB (non-monotone curve
  31.6@8M → 176@16M → 118@32M); mixed smooth to 539MiB@64M (8.43 B/B).
  Seed variance check mandatory before adopting any slope <13.6.
- Chunked staging `n+n/64+4096·nch` (sumcaps) is the retained-mode
  worst; StageRing halved streaming slot reserve but retained mode
  still reserves sumcaps → staging term expected NO-GO (verify with
  retained spots on final fit).

## Results (fill in)

TBD.

RAMBOUND2DONE query_d=TBD fb_grid=TBD identical=TBD
