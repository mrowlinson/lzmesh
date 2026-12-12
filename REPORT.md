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

- [ ] OLD queries recorded (ST + MT-default, lv0/1/5/9, 9 sizes + spots).
- [ ] Envelope grid measured on tip `c39d67129` (ST + MT, multi-seed).
- [ ] New coefficients derived; bound-only edit applied.
- [ ] Gates: fb=0 ST+MT multi-seed, ident=1, census2 plen identical +
  viols=0, `make test` green, ASan spot.
- [ ] Query-size reduction % per level/path tabulated.

## Results (fill in)

TBD.

RAMBOUND2DONE query_d=TBD fb_grid=TBD identical=TBD
