# tmp/r21memo — R21 memo bed evidence (bed-only lane, port/ zero-diff)

base: lanes/lane-4 @5947e2456 (H9 tip enc 3fec8aa3). worktree wt-r21-memo.
NVME scratch: waves/r21memo/septu/ (v0/v1/v2/v3 trees, .s files, recon/, bins).

## rigs

- patch/mk_septu.py — V2 generator: separate-TU T2 (decls+defines in enc.c
  at R20 anchor + lzmesh_t2.c bodies). usage: mk_septu.py <portdir>.
  V1 = t2-noinline.diff (NVME; b1998617f..8b3748b19 enc.c, md5 e4940491
  reproduced EXACT). V3 = V2 + malloc,alloc_size attrs (inline edit, see
  LANE). all builds rc0 warn0 (port_cli).
- patch/funcdiff.py — per-function .s differ: chunks by ^_label:, reports
  differ/blonly/cascade. usage: funcdiff.py a.s b.s. MUST run on
  normalized .s (strip comments + LBB/Lloh numbers) or label churn
  pollutes counts (self-correction c1, septu1).
- patch/lzmesh_t2d.c — interpose-T2 DYLIB (LIVE vehicle, septu2):
  cc -O2 -std=c11 -Wall -Wextra -dynamiclib -o libt2d.dylib lzmesh_t2d.c;
  run tip bins under DYLD_INSERT_LIBRARIES=libt2d.dylib (+T2STAT=1 stats).
- patch/lzmesh_t2i.c — SCRAPPED static-link interpose (dlsym+emerg design):
  dead by dyld rule (own-image calls un-intercepted, probed O0/O2). kept
  as record of the killed path. do not use.

## recon

- enc IDENTICAL 12/12 every pair (V0/V1/V2/V3/VD x 3 corpus x e00/e01/e05/e09).
- dec bare-CLI clean-refusal rc10 identical all variants (battery owns roundtrip).

## census recipe (-S)

cc -O2 -std=c11 -Wall -Wextra -Iinclude -S -o enc.s src/lzmesh_enc.c.
file lines reproduce R20 (V0 76994/V1 77452/u37_parse 19230/19238 EXACT).
normalize before diff: sed -E 's/LBB[0-9]+_[0-9]+/LBB/g; s/Lloh[0-9]+/Lloh/g;
s/;.*$//; s/[ \t]+$//' + drop empties.
