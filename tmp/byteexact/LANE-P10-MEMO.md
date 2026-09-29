# LANE-P10-MEMO (p10-memo, research-only; base ed9443a8; ZERO port/src)

STYLE: caveman. wall: black-box + own-source + literature only. No Air compute.
NO port/ delta (verified: staged port list empty at commit).

## 0. verdict

- Mailbox: 0 OPEN at open-poll, mid-poll, and pre-commit poll (Q/A diff 0
  throughout; no p10-Q filed yet — code lanes not yet asking). 0 answers
  filed, nothing to answer.
- Memos: 3 HINT-P10 filed (MF-L9, SYMDEC, TABINIT), each BUILDING ON (not
  repeating) the HINT-P9 memo on the same problem. All P9 beds still open
  (no census numbers reported by any lane yet) — P10 memos add concrete
  designs/numbers so code lanes bed less blind.
- Web: 8 searches + 3 fetches (inffast.c, slotmap README, double_fast.c).

## 1. new findings (own-source @ed9443a8)

- F1 load-fusion: w7 > w5 > w3 are LE prefixes; ONE ld64 under the proven
  pos+7 guard feeds all 3 hash tiers (slot_best :10921, insert :299).
  Zero takes-risk. Asm-gated (compiler may have CSE'd already).
- S3 meta loop used=8*popcount => x8 unroll with ZERO tail (do first).
- Q1 qlink calloc+memset double-touch (:12520/:12535) => malloc+memset
  halves qlink traffic, byte-risk 0.
- Q0 ceilings: post-T2 init is 0.1-0.3% on MF levels (analytic, qlink
counted x2 for calloc+memset) =>
  TABINIT lane carries an explicit CLOSE criterion.
- Q3 in-tree precedent: prev[] needs no clear (S4 stored-bitmap) — the
  valid-bit pattern already ships; big/head are the only open candidates.

## 2. memos (tmp/hints/, literature + own-source shapes)

- HINT-P10-MF-L9: F1 load-fusion + zstd double-fast same-pointer-dual-hash
  precedent; F2 zlib config_table numbers (L1 {4,4,8,4}..L9 {32,258,258,
  4096}) as cap ladder; F3 LZ4 skip formula (trigger 6); F4 row+overflow
  byte-ident-preserving design. Order: asm -> census -> fuse -> caps.
- HINT-P10-SYMDEC: S1 u32-peek design (overread-0 zone split) + Apple
  unaligned-cost note; S2 inflate_fast margins (avail>=6/258, last=in+
  (avail-5), 48-bit proof) + port 10-bit/lane arithmetic; S3 x8 exact
  shape + ryg_rans interleave precedent (~1.8x); S4 build
  ceiling. FAIL-parity gates every step.
- HINT-P10-TABINIT: Q0 inventory + ceiling table (L9/256K ~11.3MB ~=0.3%);
  Q1 qlink fix; Q2 occupancy bounds (touched-list LIVE big[]-L9-mid +
  L1-head only; DEAD small/qlink); Q3 slotmap generation precedent.
  Pivot: B2 <1% => CLOSE lane.

## 3. files

- tmp/hints/HINT-P10-{MF-L9,SYMDEC,TABINIT}.md
- this file: tmp/byteexact/LANE-P10-MEMO.md
- all force-added (tmp/ ignored). port/ untouched.

## 4. APPLIED-HINTS

- none consumed (memo lane produces; literature + own source).
- HINT-P9-{MF-L9,SYMDEC,TABINIT} extended (build-on, no overlap).
- HINT-P8-T2-ASM-FIRST applied as method (asm-first gates in every memo).
