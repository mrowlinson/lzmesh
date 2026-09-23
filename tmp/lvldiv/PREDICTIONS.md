# LVLDIV predictions deck (FROZEN PRE-PROBE)
date: 2026-09-17T01:50Z. track: cleanroom lvldiv. style: terse fragments.
wall: KICKOFF + docs/03 full + docs/02 1-1001 + docs/10 w133/166 + sibling LVLPARITY.md only. no search on LZMESH docs. read_file offset+limit only there.
replication caveat: sibling cell byte-inputs NOT in wall-crossing set (only geometries + inlens + fnv). exact-fnv replication IMPOSSIBLE. RD-* reconstruct geometries from LVLPARITY prose, predict same CLUSTER pattern, not same fnv. pred=meas scored on clusters + token decisions + first-diff sites, fnv recorded as meas.
tool plan: own dlopen harness divprobe.c on /usr/lib/libcompression.dylib + own block parser divparse.py (S2/S3.9 only) + lldb dispatch/cursor only. black-box. no disasm transcript in repo.
levels: E00 E01 E05 E09 only (LVLPARITY accepted set). decode every cell with E05. MOK = declen==inlen && memcmp==0.

## global predictions
- P-G1: accepted {E00,E01,E05,E09} all 43 cells enc>0. E02-04/E06-08 spot-check enc=0 (not run per-cell; sibling settled).
- P-G2: dss 65536 all accepted; ess pairwise distinct (4 encoder paths).
- P-G3: MOK 1 on all 43x4=172 decodes (E05 decoder). EMPTY: enc=ff len1, dec len0 MOK 1 (cap>0 harness; sibling cap-0 artifact avoided).
- P-G4: every E00 CMP block has dc=0 (never codes new distance). E00 tc==1 on single-block CMP cells.
- P-G5: first-diff E01-vs-E05 always at/after off5 (never tag; both CMP whenever diverge). E00-vs-rest first-diff off0 iff RAW-vs-CMP else off5+.

## RD* replication reconstructions (7) — cluster preds from LVLPARITY §1/§5
- RD-R02 alt-D16/32 in672: dict64 LCG + 19x alt 32B copies D16/D32. pred {E00}vs{E01}vs{E05=E09}. token: E01 t_k new-dist recode, E05 rep1 reuse from t2. E05 enc<E01 by 1-6B.
- RD-R03 4-cycle D16/32/48/64 in576: dict64 + 16x 32B cycle. pred 3-way. token: L1 fresh, L5 rep-chain. sizes within ±4B (lazy-may-lose possible).
- RD-R05 D32-gap in~600: dict128 + 8x (16 lit + 32B D32). pred 3-way. token: extra short new-dist token on E05 (t8 analog).
- RD-R10 mixed in1568: dict256 + D16/D64/D256 mix + gaps. pred 3-way. token: L1 dc high, E05 rep1 chain, E05 smaller.
- RD-T03 fork p39-D256 vs p+1-45-D100 in622 p=400: planted. pred 3-way. token: E01 keeps p (t lit+39, next mlen7), E05 switches p+1 (merged 45). E05 smaller by 1-4B.
- RD-C06 reseg in~620: dict256 + planted early m6-D100 at 511 + m11-D200 at 518. pred 3-way. token: t0 reseg (E01 longer lit + m11; E05 shorter lit + m6 + extras).
- RD-LIT08 alpha4-1024 LCG(seed7): pred 4-WAY all differ. counts: E00 tc1 dc0; E01 tc~80-120; E05 tc>E09 tc or vice versa; E00 smallest, L0<Huffman-only wins.

## FD* finder-depth ladder (8)
- FD-REP0 single-D32 8x32 in~320: pred {E00}vs{E01=E05=E09} (rep0 fine on L1).
- FD-REP1 alt-D16/48 8x32 in~320: pred 3-way (L1 recode vs L5 rep1). first rep-diverge at 2nd reuse (t2 analog).
- FD-REP2 cycle3 D16/32/48 6x32 in~256: pred 3-way.
- FD-REP3 cycle4 D16/32/48/64 4x32 in~192: pred 3-way.
- FD-REP1-MIN minimal: dict32 + m32-D16 + m32-D32 + m16-D16 reuse in~112: pred 3-way (smallest finder case; if identical, floor above this).
- FD-REP0-LONG rep0 16x with 8B gaps in~700: pred 2-cluster (rep0-only never diverges).
- FD-NEWONLY 8x fresh D64..D512 32B in~512: pred 2-cluster (no reuse, nothing for L5 to save).
- FD-MIX2 D16x3 D32x3 D16-reuse in~400: pred 3-way.

## LZ* lazy fork ladder same-D (8) p=300 in512, rivals same D100 unless noted
- LZ-TIE 20v20: pred 2-cluster keep-p identical. t1 mlen20 at p both.
- LZ-PLUS1 20v21: pred 2-cluster keep-p identical.
- LZ-PLUS2 20v22: pred 2-cluster keep-p identical (bracket low).
- LZ-PLUS4 20v24: pred 3-WAY switch (L5 takes p+1, L1 keeps p). flip bracket (2,4].
- LZ-PLUS6 20v26: pred 3-way switch.
- LZ-PLUS10 20v30: pred 3-way switch.
- LZ-FAR 20-D100 v 25-D300: pred 2-cluster keep-p (distance cost blocks switch).
- LZ-RULE3 40v60: pred 2-cluster identical take-p (rule3 >39 immediate).

## BE* backward extension (4) D128 m16 in~400
- BE-7 7B pre-match: pred 2-cluster identical absorbed (t mlen23).
- BE-8 8B pre-match: pred 2-cluster identical absorbed (mlen24). cap-7 vs direct-find noted unresolved.
- BE-0 mismatch at p-1: pred 2-cluster identical no-extend (mlen16).
- BE-REP rep0 + 7B pre: pred 2-cluster identical (rule1 take-as-is; extend or not same bytes? if differ then 3-way — minority alt).

## L9* L9-vs-L5 dense short (6)
- L9-A2-1K alpha2 1024 seed11: pred 4-way (E09 worst or E05 worst; sizes invert vs level order).
- L9-A4-1K alpha4 1024 seed12: pred 4-way.
- L9-A4-2K alpha4 2048 seed12: pred 4-way, E05-vs-E09 gap grows vs 1K.
- L9-A8-1K alpha8 1024 seed12: pred 2-cluster E05==E09 (boundary: divergence gone by alpha8). E01==E05 too? pred {E00}vs{rest} single (dense but L1 keeps up) — WEAK, alt 3-way.
- L9-A16-1K alpha16 1024: pred {E00}vs{rest} (Huffman-dom, parse same).
- L9-STRUCT period4 1024: pred {E00}vs{rest} (structured short matches, all finders agree).

## L0* L0-vs-rest (4)
- L0-RUN Ax256: pred {E00}vs{rest}. E00 CMP tc1 dc0 lit-count==dec.
- L0-TEXT 512B sentence-repeat: pred {E00}vs{rest}.
- L0-RAND256 alpha256 512 seed3: pred ALL-4 IDENTICAL raw (incompressible, enc=in+6).
- L0-SINGLE D64 m40 in512: pred {E00}vs{rest} (single long match compresses).

## SH* shrink/gate/degenerate (6)
- SH-EMPTY 0B: pred all-4 enc=ff len1 identical. MOK 1 with cap>0.
- SH-1B 1B: pred all-4 identical raw len7.
- SH-FLIP32 single D512 m32 in~592: pred ALL-4 IDENTICAL raw (below flip).
- SH-FLIP40 single D512 m40 in~600: pred {E00}vs{rest} CMP (above flip).
- SH-REP1MIN tiny 2-dist in~80: dict16 + m16-D16 + m16-D32 + m8-D16: pred 3-way if floor<=this else 2-cluster. PRIMARY SHRINK for finder rule.
- SH-T03MIN tiny fork p8-D32 v p+1-14-D32 in64: pred 3-way if lazy active at this scale else 2-cluster. PRIMARY SHRINK for chooser rule.

## decision-site predictions (lldb, own harness)
- P-LLDB1: dispatch enum->impl mapping distinct targets per level for encode (4 paths), single decode target (dss equal). addrs recorded, no code transcribed.
- P-LLDB2: E01-vs-E05 output-cursor watchpoint shows same copy-loop set (grammar shared, S5.7.b); difference is token CHOICE not loop set.
- P-LLDB3: input-cursor monotonic increase (forward reader) on decode of a diverge cell. consistent Huffman.

## scoring
- cell score: exact-cluster match + first-diff-site match + token-decision match. fnv recorded meas-only (no sibling-fnv equality claim except geometry note).
- verdict needs: E01-vs-E05 rule (finder depth + chooser flip bracket), E05-vs-E09 rule (trigger boundary alpha/len), E00-vs-rest rule (lit-only + Huffman).
