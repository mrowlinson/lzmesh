# GAPLOG-u16 — M12 run62881 closer (L0 multi-block + general-62881 proof)

Owner: enc-u16. Scope: `lzmesh_enc.c` run-length/extra region ONLY
(u16 section append + u16 fwd decls + want_comp L0 arm + encode seam
L0 arm) + this log. No other files. No commits.
Sources read: SPECFINAL-v2.md (S1-S7 + App A-E), AMENDLOG.md,
`portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md` (MERGE-M1..M16),
`implenc/lzmesh_enc.c` (full, 1781 lines), GAPLOG-u9/u10/u11/u12/u14,
COMP-VERIFY-R3.md. No search. No port src. No evidence.
Prior u16 attempt died pre-flush (no file found); fresh start.
u9/u10/u11/u12/u14 landed work kept byte-frozen. u15 sibling live in
OTHER regions — re-read before each edit, small unique-match edits.

## Task 1 — reads + v2 rules (FLUSHED)

- Target: R3 M12 = run62881-e00, fail-closed BOTH sides (port
  self-rejects exit-10 AND oracle rejects exit-10, zero bytes).
  Bisect 62880 accept / 62881 reject both sides. R3 §3 single COMP
  miss; §4 block-split style note (port single 27B vs oracle
  multi 79B); G8 L0-62881 open.
- Root (MERGE-M12): S4.2 REPEAT-lit ceiling round32(R)+64+2576 <=
  65536 i.e. R<=62880 exact (62880 ACCEPT / 62881 REJECT) vs u10
  U10-CNT cap 65535. L0 shape litc=n REPEAT breaches ceiling for
  n>62880 -> both decoders reject. Oracle block-splits L0 runs
  (multi-block COMP from n=32768; ~26B/block + END: 53B=2blk,
  79B=3blk -> same single-token per-block shape).
- v2 rules used: S3.10/Q5 escape (rest<=254 1B else ff+u32LE 5B;
  L0 rest=n-4, general rest=n-10); S3.9/Q6/Q17 tokens (L0 0xC0
  lit3-esc/rep0/ml2, run 0x07 lit0/rep0/esc); S4.1/Q18 first-byte
  pre-emit per block entry + first-block litc!=0; S2.8 walk
  (sum ds==n, END exact); S5.3 TIER-1 D>fo per block + TIER-2
  pre-ff outpos<=n whole-input, no size compare; S2.5/Q2 footer;
  S2.6 count0-RAW; S4.2 62880 ceiling; S5.9.a non-parity posture.
- Fix shape: L0 runs n in (62880,65535] -> multi-block COMP, k =
  ceil(n/62880) blocks even-split (62881 -> 31441+31440), each
  block u10-identical L0 shape (litc=ds_i<=62880, tok 0xC0,
  extra=ds_i-4, footer 1/lenB/ds_i/0) + single END. TIER-1 per
  block D=ds_i>fo (U9-R3 extended = U16-R3); TIER-2 total
  outpos<=n; Q18 first litc!=0. n<=62880 single path BYTE-FROZEN
  (62880 accepted both sides per R3 — do not touch). n>65535
  stays RAW (U10-CNT stands; valid non-parity, frozen).
- General (u9) runs at 62881: litc=1, no ceiling issue; single
  block rest=62871 -> 5B len already handled. NO code change;
  probe proves COMP + E1 coherence.
- Assumptions: per-block first-byte pre-emit on later blocks
  (S4.1 block-entry rule; self-contained blocks; oracle 26B
  blocks same shape + port decodes oracle multiblock per R3
  §4); U16-R3 D=ds per block; split point halves (oracle
  schedule unknown -> byte-identity open G8, COMP-roundtrip
  only). Decoder legs decided by compverify binaries, not me.
- Byte-freeze: u9/u10/u11/u12 code paths untouched; new branch
  fires ONLY where old bytes were doomed (L0 62881..65535
  single-COMP rejected both sides) or keeps RAW (>65535).

## Task 2 — implement L0 multi-block (FLUSHED)

- Edit 1 (fwd decls): LZMESH_U16_LITMAX 62880 + nblocks/blocksize/
  want/emit decls after u12 decls.
- Edit 2 (want_comp L0 arm): size>LITMAX -> u16_l0_want; else
  frozen u10 path verbatim.
- Edit 3 (encode seam L0 arm): size>LITMAX -> u16_l0_emit; else
  u10_l0_emit verbatim. u9/u12 arms untouched.
- Edit 4 (append u16 section): nblocks (0 invalid/>65535, 1
  single, k=ceil(n/62880) multi), even-split blocksize, want
  (is_run + per-block layout/gates/TIER-1 + total TIER-2 +
  Q18), emit (validate-all pass incl escape-len, cap gate,
  write pass mirroring u10 bytes per block + END, need check).
- u9 general path: NO change (litc=1 unaffected by ceiling).
- Syntax gate: -fsyntax-only + -c both PASS zero warnings
  (-std=c11 -Wall -Wextra).

## Task 3 — verify 62881 COMP (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after; probe build zero warnings. 37 checks, 0 fails.
- L0 62881 e00 -> 53B 2-block COMP (ds 31441+31440, fo16/blk,
  tok 0xC0, extra=ds_i-4 5B, footer 1/5/ds_i/0, END exact);
  E1 walk+replay per block (C2-C6, C8-C12, Q18, 1+lit_run==ds_i
  ml2-truncate, S4.2 per-block ceiling, sum==62881) PASS.
  Determinism + NULL==explicit + cap52->0/cap53->53 PASS.
- General 62881 e01/e05/e09 -> 27B single COMP (tok 0x07, len
  ff 77 f5 00 00 rest 62871, litc=1); E1 replay 1+62880 PASS.
- L0 65535 -> 53B 2blk (32768+32767) E1 PASS. L0 65536 RAW
  65542B frozen (U10-CNT).
- C7 caveat stands: probe = same-reading E1 coherence, not
  oracle/port identity. Real COMP-roundtrip + cross-decode
  decided by compverify binaries (port dec multi-block +
  oracle dec port multiblock); later-block pre-emit (S4.1)
  assumption rides along.

## Task 4 — byte-freeze check (FLUSHED)

- Code: u9/u10/u11/u12 bytes untouched (4 additive edits only;
  new branch fires solely L0 n>62880 where old bytes were
  M12-doomed). u15 sibling regions untouched.
- Bytes (probe, all PASS): e00-run22 23B exact (u10 vector
  incl 0xC0/extra18/litc22); e05-run22 23B exact (u11 0x07);
  N35 altAB35 e05 25B tok 0x7f+0x00 (u12); run21 RAW 27B;
  L0 258 1B / 259 5B / e05-265 5B escape steps; L0 62880
  single 27B (R3 accept-both — frozen, NOT split); enc0 ff;
  enc1 7B; bare-0 + e02 reject 0.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS exit 0 zero
  warnings. `-c -o` PASS exit 0 zero warnings. Probe link
  build zero warnings. Scratch removed (probe + .o files).
  No commits.

## Remaining gaps + merge notes

- M12 CLOSED encoder-side: L0 (62880,65535] now multi-block
  COMP, per-block S4.2-clean. Expects compverify: run62881-e00
  flips fail-closed -> COMP roundtrip both legs (port self +
  oracle cross); enc byte-ident NOT expected (oracle 79B
  3-block vs ours 53B 2-block — split schedule differs, G8).
- U16-R3 (D=ds per block) + later-block pre-emit (S4.1) need
  compverify binary proof (port-dec-port + oracle-dec-port on
  62881/65535 cells). If later-block shape mismatches, fix is
  in u16 emit only (frozen paths unaffected).
- Follow-up (not mine): generalize nblocks past 65535 (k-block
  loop already general; gate lift = 1-line + probe); oracle
  split-schedule match for G8 byte-identity.
- VERDICT: 62881 COMP emission LIVE (L0 multi + general
  single) + E1-proven 37/37. Identity claim awaits compverify.
