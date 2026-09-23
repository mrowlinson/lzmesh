# XBLD3 ROW PLAN — committed BEFORE runs (GAP-03 rows 1-4)

Style: terse fragments. Depth max. Wall: reads = KICKOFF + 03 + 02§1-1001 + 10§10.2-one-window + GAPTABLE + own files. No other reads. Writes = tmp/xbld3/ only. No commits.

## Legs (3)
- L0 host27: native /usr/lib/libcompression.dylib, arm64e, PAC. Selector 0xE05 primary; 0xE00/01/09 spot. Ground truth w/ L1.
- L1 sim27-B270: iOS27 sim RuntimeRoot usr/lib/libcompression.dylib, arm64, no PAC, Msh* names. Path TBD via find-L. Ground truth w/ L0.
- L2 Pal26.5-sim: iOS26.5 sim RuntimeRoot, arm64, Pal* names. Structure-only per R3.6; bitstream verdicts single-leg-with-reason when differ. Still replayed every cell.
- Route: own dlopen harness w/ absolute dylib path per leg. Fallback DYLD_ROOT_PATH exec if sim deps fail. Record route/leg in every log.
- Symbols: never grep mesh/lzmesh (R3.4). Needles Msh/msh_/Pal/pal_ only. Positive control _compression_decode_buffer per leg (R3.5/R3.17).

## Harness (own, no reuse — prior runners unreadable per wall)
- `enc_probe.c`: dlopen(path)+dlsym encode/decode/scratch; args: dylib in-file out-enc out-dec algo scratchmode; prints enc_len dec_len mok enc_sha dec importación? no: enc_sha256, dec_match, enc_scratch, dec_scratch. Exit nonzero on dlopen/dlsym fail.
- `walk.py`: S2.8 block walk (tag 00→5+u32, 01→u16@7+10, FF end). Reports tags, decoded_sizes, sum==input, FF-final, trailing. Rejects 02-FE.
- `gen.py`: deterministic input generators (seeds fixed): runs, periods, L-at-D crafts, noisy alpha, text-frag, prefix+tail multi-block-forcers, 16M-run.
- `run_cell.sh`: one cell × 3 legs: encode per leg → sha256 → cmp leg-vs-leg → decode same-leg + cross-leg (L0enc→L1dec, L1enc→L0dec, either→L2dec) → MOK matrix → append XBLD3-LOG.
- Every claim: leg + bytes + transcript path. Byte-compare = sha256 + cmp. Decode+MOK every cell, no exceptions.

## Row1 — Q1F5E hash consts (CR-948-U11 TERMINAL-OPEN; byte-identity foundation)
Basis: S5.7.d hb formula + GAP-10 steps (16383/32767/65535, sizes 2^18/2^21, clamp 21) + GAPTABLE row1 note. CR text unreadable; cells reconstructed from spec labels. TERMINAL-OPEN stays open regardless.
- R1C1 hb-step ladder: totals {16383,16384,16385, 32767,32768,32769, 65535,65536,65537} × levels {L5(0xE05),L9(0xE09)} × carriers {textlike-seed7, noisy-alpha64-seed3}. Per leg enc+walk+MOK. Byte-compare L0/L1/L2. Verdict/CR-948-U11: holds-host/sim/Pal or single-leg+reason.
- R1C2 sub-16K hb steps: totals {2047,2048,2049, 4095,4096,4097, 8191,8192,8193} w/ multi-block-forcer (incompressible-prefix 8K + compressible-tail per GAP-10 W1) × L5/L9. Same matrix.
- R1C3 clamp-21: L9 totals {2M,4M,8M} noisy-alpha32-seed11. Expect flat (no step 21→22). L0/L1 byte-compare; L2 attempt (may OOM → record, single-leg reason).
- R1C4 determinism: 1M textlike-seed1 ×10 encodes same leg → 10 identical sha256. Per leg (L0,L1,L2). S5.1.a.
- R1C5 NULL-vs-explicit scratch: same 256K input, scratch NULL vs malloc(enc_scratch) → byte-identical enc. Per leg.
- Tags: per CR-948-U11 subcell: holds-host/sim/Pal or single-leg+reason. TERMINAL-OPEN carried to unresolved list w/ owner-lane note.

## Row2 — T1SRCE/C9SBE (CR-990/982: TEST2/+9/INIT/RECOMP/CUTHEAD/end-gate)
Basis: S5.4.a-e budget + S5.3.a term-token + S2.8 walk + S2.5 footers. Labels from GAPTABLE only.
- R2C1 TEST2/INIT budget progression: random-alpha16 1M-seed5 + alpha256 1M-seed6, L5. Per leg: block count, per-block decoded_size list, tag seq, enc sha. Expect warmup ≈9500/22000/48500 → ≈53K steady (S5.4.e). Byte-compare.
- R2C2 +9 spend rule: crafted mixes: (a) pure literals 100K textlike; (b) match-heavy period-64 100K; (c) mixed half/half. Record split positions (block decoded_sizes) per leg. Byte-compare.
- R2C3 RECOMP caps: noisy-alpha128 2M-seed9 L5 + L9. Footer walk per block: tok/len/lit/dist counts; flag max(tok,len) vs 0x4000; split-point compare leg-vs-leg. Byte-compare.
- R2C4 CUTHEAD scratch-mirror: same 2M inputs; verdict COMP-vs-RAW per block per leg (tag seq compare). If all-COMP, push 4M noisy (cap forcing). Record.
- R2C5 end-gate: every R2 cell: S2.8 walk exact (sum ds==input, FF final byte, zero trailing) + decode+MOK same-leg + cross-leg. Term-token presence inferred via successful MOK on multi-block streams (direct tokdump out of scope; note as residual).
- Tags: CR-990 + CR-982 per subcell holds-host/sim/Pal or single-leg+reason.

## Row3 — MINLENE gates (CR-929..934) + SW3QE-C13 (CR-949..953)
Basis: S3.9.b FORMAT-min2 vs S3.9.c ENCODER-min9 + S3.13 27B vector + S4.3 C13 + S4.5 err table + S4.2 cross-block.
- R3C1 MINLENE L-sweep: carriers: zeros 8K + single match L∈{1..12} at D∈{100,1024,16384}. L5 per leg. Record enc_len(L), Δ/byte. Expect no gain L≤8, −3B step at L=9 (S3.9.c). Levels spot: L1/L9 at D=1024. Byte-compare per (L,D).
- R3C2 FORMAT-min2 ACCEPT: S3.13 vector 27B `01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff` → decode per leg → expect 16777216 'A's MOK. Proves len-2 rep0 ACCEPT (S3.9.b). Holds-host/sim/Pal.
- R3C3 C13 + err forges: (a) invalid tags 0x02/0x7F/0xFE single-byte streams → expect ret 0 all legs; (b) truncated S3.13 (cut at 8 points) → expect 0; (c) S3.13 token 0x07→0x27 (new_dist w/ dc=0 → C14) → expect 0; (d) undersized dst (cap 100 on S3.13) → expect ret==cap w/ correct prefix (S4.5). Per leg. Holds tags.
- R3C4 SW3QE cross-block/window: 900K: head 4K pattern + 800K filler + tail 4K = head (G1.CROSS-BLOCK shape). L5 per leg: enc sha byte-compare, decode+MOK, walk exact. Proves matches cross blocks, window=output, recents persist (S4.2).
- Tags: CR-929..934 + CR-949..953 per subcell.

## Row4 — COPYB-U6 (CR-469 caveat)
Basis: S4.4 overlap copy + S3.13 + MshCopyFirst16 symbol family (03§2.1, name only — no code transcription).
- R4C1 overlap: 'A'×{64,1K,64K,1M} + dist1-len100 craft (pattern + backref). L5 per leg. Decode+MOK + enc byte-compare. Verdict: forward byte-by-byte (run expansion) per S4.4.a.
- R4C2 periods: periods {1,2,3,4,8,16} × len {1K,64K} L5 per leg. Enc-size + MOK + byte-compare. Covers first-16/copy boundary shapes black-box.
- R4C3 S3.13 re-encode: 'A'×16M too big for quick legs? Try 1M-run + 16M-run (L2 may skip w/ reason). Record enc bytes + sha per leg; L0 known-good 27B shape at 16M. Decode+MOK all.
- R4C4 cross-leg MOK matrix: every R4 enc decoded on all 3 legs → 3×3 MOK per cell. Catches leg-specific decoder divergence.
- Tags: CR-469 per subcell holds-host/sim/Pal or single-leg+reason. U6 caveat carried explicitly.

## Outputs (all under tmp/xbld3/)
- ROWPLAN.md (this file — committed before runs).
- XBLD3.md (final: per-CR verdict table + evidence lines w/ all values + unresolved list).
- logs/<cell>-<leg>.log (transcripts) + sha256sums.txt + bytecmp.txt + mok-matrix.txt.
- Harnesses: enc_probe.c + walk.py + gen.py + run_cell.sh (own, wall-clean).

## Stop rules
- Any forbidden contact (accidental read of non-allowlisted repo file, grep of LZMESH docs, 2nd window on docs/10) = STOP + report, no writes after.
- Sim leg missing/unacquirable → record + single-leg verdicts w/ reason, continue host leg. Do not slide to shared-cache route silently (03 R3.9).
- 3 consecutive sessions no-new-fact → report theory (03 Stage-3 stop). 7 edit-run cycles max per issue.
