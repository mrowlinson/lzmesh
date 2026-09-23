# GAPLOG-u4 — VERIFY (sibling u4 section present, no TODO-u4 marker)

Owner: enc-u4-RACER (verify path). Marker TODO-u4 ABSENT on read;
no code edited per RACE RULE. Scope: u4 section lines 559-1019 only.
Sources read: SPECFINAL.md (S2/S3/S5/CONST/PERF/API-SAFETY),
`lzmesh.h`, DECISIONS.md, GAPLOG-u1/u2/u3.

## Verdict: PARTIAL — helpers verified, Huffman build + COMP seam NOT conforming

## Verified (spec-pinned, review-clean)
- Footer/modes: `modes_pack` m1|m2<<3|m3<<6|m4<<9 (S2.5);
  `mode_ok` 3-7 reject (S3.2/S7.2); `empty_mode_ok` count0-RAW (S2.6);
  `footer_emit` five u16 (S2.5; LE assumed, G-FOOTEND).
- Token/len/dist codecs: `sel`/`token` (S3.9), `rep_emittable` no-sel3
  (S3.9); `len_is_long` v>=0xff -> 5B incl 255 itself (S3.10);
  `lit_run` lit-1 (S3.10); `dist_split` u32, base 0 for sb>=29
  (S3.11/S6.3); `dist_has_suffix` d>=9 (S3.6/S3.11).
- Recents init/update/save (S3.12; MTF-dedup assumed, G-MTF).
- Mode/rollback: `mode_trivial` 0->RAW, all-equal->REPEAT,
  8n<=n+73 (n<=10)->RAW (S5.5); `huff_rollback` bits>=8n (S5.5);
  `huff_bits` 73+sum (S5.5 const73).
- Pads: `pad0_one` (distc>=8)||(lane<distc) (RULE-PAD1); `btab`
  all six entries exact (RULE-PADHI); k<=7; `lane_final`
  data|(P<<m) (S5.6; unlisted B-TAB->0, G-PADTAB).
- Terminator escape/clamp (S2.8/S5.3.a); `comp_gates_ok`
  C2/C4/C5/C6 exact (S2.3).
- `w23` = min(34-clz(n),maxlen) (S3.7); `kraft16`/`kraft_ok`
  ==0x10000 (S3.7); `rbit` (S3.7).
- `canon`: functionally correct canonical ascending + rbit
  LSB-first (traced; precompute loop dead but overwritten
  correctly per level incl zero-count lengths). Dead-cruft only.

## Discrepancies
- D-PM MAJOR: `pm_pass` is NOT package-merge. Length assignment is
  rank-proportional filler (`lens=(i*L)/n+1`, self-marked G-PM
  "approximate"); S3.7 mandates package-merge at quantum w23 and
  FORBIDS plain-Huffman+clamp. Dead no-op KMT loop inside.
  `build` never checks Kraft, so the S3.7 doubling-rebuild-on-
  overflow path is unreachable (pass fails only on bad input).
  Huffman table-build NON-CONFORMING; needs real PM + back-pointer
  pass + Kraft gate at merge.
- D-THREAD MAJOR: `pm_pass` uses `static` scratch buffers
  (`lzmesh_u4_pm_w/o`) in the live path despite caller-owned
  idx/dep/cnt params. Breaks API-SAFETY M9 thread-safety
  (3600-op threadsafe mandate). Deterministic single-threaded,
  racy multi-threaded. Must move to caller scratch.
- D-COMP MAJOR: `want_comp` hard-returns 0; no S3 writer, lane
  framing, bitstream emit, header emit, or rollback wiring exists;
  `lzmesh_encode` untouched (u1 RAW-only). Role items "block
  writer + mode-select/rollback + wire lzmesh_encode" NOT DONE.
  Output stays valid single-RAW (u1 G10); S5.9.b labeling for
  non-parity encoders also absent.
- D-DEGEN MINOR: single-symbol build emits one len-1 code. S3.8
  two-1-bit-codes rule is stated for meta headers; symbol-level
  degenerate shape unstated. Recorded, not asserted.
- D-CRUFT MINOR: `canon` first `next[]` block computes nonsense
  then unused; `pm_pass` cnt/dep partially unused. Harmless,
  -Wall clean, but merge should delete.

## Gaps (carried from code comments, no prior GAPLOG-u4 existed)
- G-MAP [NEEDS-RULING]: S2.5 gives pack slots m1..m4 but NOT the
  slot->substream map. Code assumes (tok,len,lit,dist); S3.1 fetch
  order is lits/toks/lens/dists. Mapping unconfirmed.
- G-FOOTEND: footer u16 byte order unstated; LE assumed (S1.7
  vector analogue, u1 G7). Flip with G7 if decode lane reads BE.
- G-LENENC: 3/7|0x1f inline escape map not implemented (only the
  ff+u32 long form). S3.10 short-inline site open.
- G-MTF: S3.12 "16B atomic move-to-front shift"; dedup-vs-shift
  on re-hit assumed dedup. Byte-identity needs ruling/probe.
- G-SB: inherits u3 G-SB (suffix width = sb bits assumption).
- G-PADTAB: unlisted B-TAB(lastL,k)->0 per "all other pad bits
  zero" (S5.6). L00-path gate per OPEN U3/GATE.
- G-BOFO/G-HDRBIT/G-TERM: header-field (bo/fo) model + escape
  payload emission unbuilt (blocked on D-COMP + R-100 fo model).
- R-002/R-100 inherited: no byte-identity claim (u2 F5 stub,
  open fo model); S5.9 non-parity labeling applies.

## Compile
- `cc -std=c11 -Wall -Wextra -fsyntax-only lzmesh_enc.c
  -I../portrepo/include`: PASS, exit 0, zero warnings, 2026-09-17.

## PERF notes (App. B)
- Helpers O(1)/O(n) table-driven, no alloc: fine. `pm_pass` as
  written is O(n log n)-ish sort + O(L*n) but produces wrong
  lengths; real PM must keep one-shot-per-substream + caller
  scratch (no statics) to meet PERF MUSTs.
