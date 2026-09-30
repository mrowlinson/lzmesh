# HINT-P16-TAIL (p16-memo: T1 probe/emit tail-fusion for pack lane)

BUILDS ON: PARTIAL-p16-finder (probe 10.0 + multi 3.2 post-P0) +
HINT-P14-STRUCT S1 (same proof class: stash + resume) +
LANE-P15-PACK (measure-runs-bitc bed: lastLn = m2n/2). Refs enc.c
@ad7feace (first-hand, this worktree). Wall: own source +
committed beds. No Air, no port/.

## T1a. PROBE-OUTPUT STASH (headline, ~5-6% derived)

MECH (own source): h3_multi runs h3_probe per block TWICE with
IDENTICAL inputs: measure loop :16918 (:16910-16979) + emit loop
:16996 (:16989+). Probe (:16273-16581) is deterministic in
(src,toks,blk): const inputs, locals-only state, no statics /
getenv / globals (grep-audited this worktree), callees pure
helpers (u7/u4/u3/pack1/huf shapes). Probe WRITES the shared
lit/tok/len/dsym bufs fresh (li=ti=eni=di=0 :16283) + scalar
out-params (fo,bo,modes,tokc,lenc,litc,distc,laneb[8],idx[24],
idxsz,sok) + verdict is_comp (+rhsz via f1_rescue :16934, itself
a deterministic huf_block+compare :16868-16890).

Design (S1-analog): measure loop stashes per block the scalars +
verdicts + stream bytes (lit[:litc],tok[:tokc],len[:lenc],
dsym[:distc)); emit loop consumes stash INSTEAD of re-probing.
Stash volume ~= sum over blocks ~= O(takes): tx m2n 139778 B
(P-pack bed) => ~140KB + ~1KB scalars (10 blocks). malloc/encode
(or one reuse buf); malloc-fail falls back to stock re-probe
(fail-safe = current behavior).

Kept in measure loop (NOT stashed): rep_bad validation
(:16944-16972, O(ntok), already measure-only), tier2_keep decline
(:16980). Emit loop unchanged downstream of probe outputs.

BED FIRST (B-PROBEDET, decisive + cheap): per block, memcmp ALL
probe out-params + stream bytes measure-vs-emit across
FULL+holdout+fresh. 100% match (expect: by construction) =>
stash safe. ANY mismatch => audit bug, report to memo, do not
ship. Same 100%-precision bar class as P0.

CEILING (derived, RANGE: probe self is 10.0 finder vs 4.4 close
on the same tree — attribution unstable; B-PROBEDET + a probe-timer
bed split it): probe-half = -2 to -5% enc. Rescue-hsz half
(stashed rhsz skips emit rescue :17033-17059 recompute): +~0.5-1%.
Total T1a ~2.5-6% on text-L9. Scales to all
multi-block cells (mixed too; zeros/single-block path SEPARATE
code :17598+ — audit separately, bench tx h3n=10 multi).

SHIP BAR: B-PROBEDET 100% + 0 NEW x3 + units green => Air A/B
(TIMING v2, pack slot). Any NEW = stash bug, not a bed.

## T1b. HUF MEASURE/WRITE DUALITY (follow, ~1-2%, conditional)

MECH: per COMP block, h3_huf_block runs 2x (hsz measure :17008 +
hw write :17017; rescue path :17034/:17043 same pair). Bitc +
lengths computed twice; only the byte writes are needed.
Built-in safety: code ALREADY asserts hw == hsz (:17026, and
hw != hsz => decline :17053-17054): determinism self-checks at
runtime. Design (ONLY after T1a proves the stash pattern):
stash huf internals (lengths/bitc) at hsz, hw reuses. Ceiling:
huf_block self <1.6% (absent finder top-10) + bitc halves =>
~1-2%. Do NOT lead here.

## PACK-LANE NON-GOALS (this wave)

- Block COUNT lever: NONE. h3_split 2.2% is O(ntok), not O(blocks);
  h3n=10 pinned by bytes; per-block fixed (huffman O(alpha)) small.
  CLOSE (see TRIAGE).
- s3/rank/sorts: P13/P14 kills stand, no re-bed (P-pack precedent).
- g1_emit / single-block / RAW paths: 0 calls bench (P-pack bed).
  Cite, don't touch.
