# GAPLOG-u1 — enc-u1 (scratch/dispatch/RAW-fallback/API-glue)

Owner: u1. Scope: TODO-u1 sections of `lzmesh_enc.c` only.
Sources read: SPECFINAL.md (S1/S5/dispatch/CONST-TABLE/PERF), `lzmesh.h`, DECISIONS.md, skeleton.
Every ambiguity below was resolved with a documented choice; coordinator rulings marked NEEDS-RULING.

## G1 — Level representation: bare 0/1/5/9 vs full 0xE00/0xE01/0xE05/0xE09 [NEEDS-RULING]
- S1.2 rule text accepts exactly {0xE00,0xE01,0xE05,0xE09} with full-integer match (S1.3).
- Header contract, DECISIONS D5, S5.3 dispatch, CONST-TABLE #23, and mask 0x223 as
  (1<<0)|(1<<1)|(1<<5)|(1<<9) all use bare 0/1/5/9 (DECISIONS O4 defers the enum question).
- CHOICE: bare-only. `lzmesh_encode`/`lzmesh_encode_scratch_size` accept exactly 0/1/5/9;
  0xE00-form values (incl. 0xE05=3589) reject with 0. One-line change if ruling goes the other way
  (or accept both sets — currently NOT accepted).

## G2 — Dispatch mechanism: plain cmp vs mask bit-test
- S5.3 + CONST #23 mandate plain cmp w5; S1.2 cites mask 0x223. Equivalent over the valid set;
  bit-test would need shift-overflow guards for wide/negative ids.
- CHOICE: plain `switch` (cmp). No behavior difference for any in-spec input.

## G3 — Rejected-level set
- S1.2: E02-E04, E06-E08, E0A-E0F reject; S1.3: wide ids (0x10000, 0x1E05, 0x100E05,
  0x80000E05, negatives) reject. Port analogue under G1: any int outside {0,1,5,9}.
- CHOICE: `default: return 0` covers all; encode returns 0 and scratch returns 0 ("0/0").
  No separate E0A-E0F handling needed — same default arm.

## G4 — n=0 with invalid level: ff vs 0 (spec OPEN R-102)
- S1.2 "MUST encode to 0" vs S2.7 "empty MUST encode to ff"; R-102 explicitly open.
- CHOICE: dispatch runs pre-S0 (S1.2 "invalid levels reject pre-S0"), so invalid level + n=0
  returns 0, never ff. Flip order if R-102 rules ff-wins.

## G5 — NULL dst with cap>0: Apple SIGSEGV vs port return [NEEDS-RULING]
- S1.7/API-SAFETY M1: NULL dst legal only at cap 0; otherwise SIGSEGV iff cap suffices
  (enc boundary 6->7). A port that deliberately segfaults is a hostile API.
- CHOICE: return 0 for all NULL dst (cap 0 and cap>0 alike). NULL src with len>0 also 0;
  NULL src with len 0 proceeds (legal per spec). No errno anywhere. Documented deviation: crash
  behavior intentionally not reproduced.

## G6 — Scratch-size values
- S1.5: E00 323468, E01 1372044, E05 1388428, E09 8728460 (0x4ef8c/0x14ef8c/0x152f8c/0x852f8c);
  CONST-TABLE #15 confirms the hex tuple. No ambiguity; encoded verbatim as one switch shared by
  `lzmesh_encode_scratch_size` and the validity predicate (nonzero == valid).

## G7 — u32 decoded_size endianness (derived, not stated)
- S2.2 says "u32 decoded_size" with no byte order in allowed reads; S1.7 enc1 vector
  `00 01 00 00 00 41 ff` implies tag + LE(1) + payload + END.
- CHOICE: little-endian encode. Re-verify against decode-lane vectors at merge; if the decode
  lane reads BE, this is the one line to flip (currently 4 shift stores).

## G8 — S6.5 entry-gate scope (decode-only or encode too?)
- S6.5: bit31 of (src_len|dst_cap) rejects; cap>=0x80000000 REJECT, cap MAX ACCEPT. Context is
  decoder/entry-gate; encode-side applicability unstated. Gating encode on dst_capacity bit31 would
  reject legitimate huge output buffers.
- CHOICE: encode gates src_size only (src_size > 0x7FFFFFFF -> 0, per-block C3 analogue); no gate
  on dst_capacity. No total-decoded cap logic on the encode side.

## G9 — Inputs larger than MAX (0x7FFFFFFF)
- Single RAW block cannot represent ds > MAX (C3 rejects MAX+1; >2G inputs unprobed per S6.5 U4).
  Alternatives: reject 0, or multi-RAW-block split (S2.8 allows multiblock; S6.5 2x1G decode exists).
- CHOICE: return 0. Apple >MAX encode behavior unknown in allowed reads; multi-RAW split deferred
  to coordinator (one-line policy change + loop if wanted).

## G10 — Single-RAW-for-all is valid but not byte-identical to Apple
- S2.2/S2.8 framing (tag + ds + bytes + END, sum(ds)==n, END exact, zero trailing) holds for the
  u1 single-RAW layout, so output is decoder-valid per spec. But Apple emits COMP/multiblock for
  compressible inputs (S5.3/S5.4), so byte-identity vs Apple is NOT claimed until u2-u4 land
  (S5.9 non-parity labeling applies meanwhile).
- CHOICE: documented fallback; TIER-1 (D>fo) / TIER-2 (outpos<=n) gates and fo model (R-100 open)
  intentionally not applied — no COMP candidate exists yet to gate.

## G11 — M2 residue clobber dst[ret..cap) not reproduced
- API-SAFETY: encode clobbers dst[ret..cap) on raw-fallback (3B/9B deterministic, cap-respecting).
  Values/positions not derivable from allowed reads; writing past `ret` also violates normal caller
  expectations (only [0,ret) is defined output).
- CHOICE: leave past-ret untouched. Harness MUST NOT assert residue bytes for the port unless the
  coordinator supplies the residue model.

## G12 — Aliased src/dst (M8): Apple corrupts, port stays safe
- API-SAFETY M8: NEVER alias encode src/dst (raw-fallback SILENT-corrupts framing-valid streams).
- CHOICE: `memmove` (not `memcpy`) for the RAW payload copy, so accidental overlap still yields
  correct bytes instead of UB. Deliberate deviation toward safety; callers must still not alias.

## G13 — Scratch ignored by RAW path
- S1.5 undersize-encode-scratch-is-fatal (SIGSEGV) and S1.6 NULL==explicit both predate COMP paths.
  A scratch-free RAW path satisfies NULL==explicit trivially for every input.
- CHOICE: `(void)scratch`. Undersize-fatal behavior not reproduced (port cannot know caller buffer
  size). COMP paths (u2-u4) will define real scratch use; NULL-malloc path (if any) is merge work.

## G14 — Recents save/restore on RAW fallback (S3.12)
- "RAW path MUST save/restore recents; encoder restores on RAW fallback" applies when a COMP parse
  is attempted then abandoned. u1 attempts no COMP parse, so no recents state exists.
- CHOICE: N/A until u2-u4; merge must add restore-on-fallback when COMP lands.

## G15 — S5.3.a terminator accounting
- Terminator token/lc rules govern COMP block emission. Single-RAW output has no terminator.
- CHOICE: N/A for u1; u4 owns terminator emission.

## G16 — Tiny-dst behavior (S4.5)
- "Encode has no trunc-cap (caps 1..10 all ret0)". Consistent with framing math: n=0 needs 1B,
  n>=1 needs n+6, else 0. n=1 ('A') needs 7B: cap 6 -> 0 (the M1 enc boundary 6->7).
- CHOICE: exact `dst_capacity < need -> 0`. Matches both S4.5 and the M1 NULL-dst boundary shape.

## G17 — `n+6` arithmetic safety
- size_t width (32- vs 64-bit) unstated. MAX check runs BEFORE the +6, so max sum is
  0x7FFFFFFF+6 = 0x80000005: no wrap on either width. No ambiguity after ordering; noted for review.

## G18 — `#include <string.h>` placement
- File-top is outside u1 ownership (wall: TODO-u1 sections only), so the include sits inside the u1
  section comment block. Legal C (still precedes all definitions), but merge SHOULD hoist it to the
  top with `lzmesh.h`. No behavior impact.

## G19 — Determinism / PERF
- RAW path is a straight-line header + one memmove: deterministic by construction (S5.1), O(n),
  no scratch traffic, no per-match work. No E09-vs-E05 cost split exists yet (single shared path);
  PERF byte-compare/speed gates apply at merge when COMP paths land.

## Verification
- `xcrun clang -std=c11 -Wall -Wextra -c tmp/implenc/lzmesh_enc.c -I tmp/portrepo/include`
  (object to throwaway path, removed after): PASS, exit 0, zero warnings, 2026-09-17.
