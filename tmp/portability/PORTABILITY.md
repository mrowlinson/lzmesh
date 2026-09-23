# PORTABILITY.md — Stage-6 portability scan (lane-only)

Scope: header + 2 lane TUs. No Apple/port-source contact. No evidence.
Files: `tmp/portrepo/include/lzmesh.h`, `tmp/impldec/lzmesh_dec.c`,
`tmp/implenc/lzmesh_enc.c`, plus `tmp/portrepo/Makefile` + `DECISIONS.md`.
Toolchain here: Apple clang 21.0.0, arm64-darwin. `gcc` = clang shim (no real GCC).
Target goal: old-iOS (32+64-bit ARM) + Linux (32+64-bit).

## (a) strict compile matrix — PASS

Flags base: `-std=c11 -pedantic -Wall -Wextra -Werror`.
Include: `-I tmp/portrepo/include`. Objects kept in this dir.

| # | TU | flags | result |
|---|---|-------|--------|
| C1 | dec | base | PASS (`dec_c1.o`) |
| C2 | enc | base | PASS (`enc_c1.o`) |
| P1 | dec | base + `-D_POSIX_C_SOURCE=200809L` | PASS |
| P2 | enc | base + `-D_POSIX_C_SOURCE=200809L` | PASS |
| F1 | dec | base + `-fno-common` | PASS |
| F2 | enc | base + `-fno-common` | PASS |
| A1/A2 | both | base + POSIX + `-fno-common` | PASS |
| L1 | both | `ar rcs` single archive | PASS, no symbol clash |
| V1/V2 | both | `-Wconversion -Wsign-conversion` (probe, info) | CLEAN, zero warnings |
| T-armv7 | both | base + `--target=armv7-apple-ios` (32-bit old-iOS codegen) | PASS (both `.o` emitted; only warning = env sysroot mismatch, downgraded, not source) |
| T-i386 | dec | `--target=i386-unknown-linux-gnu` freestanding | PASS |
| T-x86_64 | dec | `--target=x86_64-unknown-linux-gnu` freestanding | PASS |
| T-linux | enc | linux targets | BLOCKED-env: no Linux sysroot here, `string.h` not found freestanding. Not source defect (`<string.h>` = C11 hosted, guaranteed on Linux). Needs Linux-box rerun. |

No real-GCC run available here. No Linux-hosted run available here.

## (b) forbidden-API scan — PASS (zero hits)

Includes in lane: `lzmesh.h` = `<stddef.h>` + `<stdint.h>` only.
dec = `"lzmesh.h"` only (own bytewise `lz_u1_move`, zero libc calls).
enc = `"lzmesh.h"` + `<string.h>` (`memmove` once, enc:1083; C11 standard).
None found in lane code: `<Compression>`, Apple-only headers, `mach/`,
`sys/`, `unistd.h`, x86/ARM intrinsics, `__builtin_*`, `alignas`/`_Alignas`,
`_Static_assert`, threads/atomics, VLAs, `alloca`/`malloc`, `#pragma`, `asm`.
`ULL` constants (enc:49-50), `uint64_t`/`int64_t` math: ISO C11, fine.
Manual read of all 3 files; no grep outside lane.

## (c) endianness audit — PASS (explicit LE, no hidden assumptions)

- dec:22-25 `lz_u1_rd32le`, dec:27-29 `lz_u1_rd16le`: bytewise LE loads.
- dec:317-324 footer parse via `rd16le`. No wide casts, no unions, no unaligned loads.
- enc:113-119 `lz_u2_load_n`: bytewise LE loop (comment-marked).
- enc:1000-1015 `lzmesh_u4_footer_emit`, enc:1079-1082 header emit: bytewise LE stores.
- Hash math (enc:121-131) runs on post-load integer values: endian-neutral.
- ARM-safe: zero unaligned multi-byte accesses (old-iOS ARMv7 strict-alignment OK).
- DECISIONS.md vector: silent on endianness (language/build/layout/API only) —
  nothing to check against; code self-documents LE at each site.
- Behavioral LE proof (BE-machine run): unverifiable from lane. See unresolved.

## (d) word-size audit (32-vs-64-bit) — PASS + 1 hardening item

Principle used: `size_t` values bounded by live-object sizes (pos/written/wblk/
room/cap/size) cannot overflow; only unbounded `uint32_t` (run/mlen from
untrusted decode) mixed into `size_t` arithmetic can wrap on 32-bit.
`-Wconversion -Wsign-conversion` clean on both TUs supports this.

- Shifts: dec:23-24 `<<8/16/24` on `uint32_t` safe. dec:299
  `(uint32_t)8 << (sb&31)`: shift 0..31 on unsigned = defined, mod-2^32 wrap
  for sb>=29 per comment. Deterministic C11. enc:630 `8u<<s`, s<=28: safe.
  enc:122/126 `>>(64-hb)`: hb==0 would be UB shift-by-64, but both call sites
  guard hb 1..21 (enc:167-168, enc:197); static fns, no other callers. Note only.
- `(size_t)1<<hb`, hb<=21 (enc:90, enc:105): fits 32-bit. Safe.
- `lzmesh_u2_load_n` shifts `8*i`, i<=6 (enc:113-119) on `uint64_t`: safe.
- enc:144 `(uint32_t)(size-pos)`: truncates if >UINT32_MAX on 64-bit; sole
  caller path guards `size<=0x7FFFFFFF` (enc:197). Note only.
- enc:236 `(int)dist`, enc:539 `(int32_t)n1_len`: values <=0x7FFFFFFF by guards;
  assumes 32-bit `int` (true all targets; C11 minimum is 16-bit). Documented
  assumption, not a fail. Same for 8-bit `char` (`uint8_t` everywhere).
- dec:445 `w_tot+wblk`: both object-bounded, sum<=dst_capacity<=SIZE_MAX.
  Cannot wrap (a >4GB object cannot exist on 32-bit). Safe, no fix.
- dec:41 `src+n` in `lz_u1_move`: theoretical pointer-add overflow only for
  objects at address-space top; standard memmove-contract idiom. Note only.
- H1 (hardening, non-blocking): dec:419 `wblk + (size_t)run` adds untrusted
  u32 `run` before compare; wraps on 32-bit for huge `run`. Downstream u32
  check dec:422 (`run > ss[2].n - lit_used`) catches it before any write, so
  no OOB — but the C18 gate itself should be wrap-free. Same shape dec:425.
  Fix: compare without add (wblk<=ds / wblk<=room invariants already hold).

## (e) verdict: PORTABLE — pass all checks, no blocking fixes

- (a) compile matrix: PASS
- (b) forbidden-API: PASS
- (c) endianness: PASS
- (d) word-size: PASS (1 hardening suggestion)

## Fix list (all optional/hardening — none block portability)

1. `tmp/impldec/lzmesh_dec.c:419` — wrap-free C18 gate:
   `if (run > ds - wblk)` instead of `wblk + (size_t)run` vs `ds`.
   Same at `tmp/impldec/lzmesh_dec.c:425`: `if (run > room - wblk)`.
2. `tmp/impldec/lzmesh_dec.c:32-52` — consider replacing hand `lz_u1_move`
   with `<string.h>` `memmove` (enc already depends on it, enc:11); deletes
   overlap logic + dec:41 pointer-compare note entirely.
3. `tmp/portrepo/Makefile:17` — add `-pedantic -Werror` to default `CFLAGS`
   to lock the strict gate in normal builds (currently `-O2 -std=c11
   -Wall -Wextra` only).
4. Assumptions worth pinning (all true for old-iOS + Linux): 32-bit `int`
   (enc:236, enc:539), 8-bit char (`uint8_t` use sites). Optional:
   `_Static_assert(INT_MAX >= 0x7fffffff, ...)` + `CHAR_BIT==8` at merge.
5. `tmp/portrepo/include/lzmesh.h` — optional `extern "C"` guards for C++
   consumers. Pure C11 unaffected.
6. enc:122/126, enc:144 — optional defensive asserts documenting caller
   contracts (hb 1..64; size-pos fits u32). All current call sites guard.

## Unresolved (needs machines/access outside this lane)

- U1: real-GCC strict build (this box: `gcc` is Apple-clang shim).
- U2: Linux-hosted build + run (no Linux sysroot here; enc freestanding
  Linux probe blocked on `<string.h>` = env gap, not source).
- U3: old-iOS SDK link + device run (armv7 codegen-only passed; full SDK
  link + runtime not done).
- U4: big-endian execution proof (code explicit-LE; no BE host run).
- U5: 32-bit execution run (codegen passed i386/armv7; runtime >4GB paths
  unreachable by construction; no 32-bit run done).
- U6: behavioral test coverage of lane code — outside lane scope; this
  verdict is compile-matrix + source-audit only.
- U7: DECISIONS.md carries no endianness/word-size vector — code
  self-documents; coordinator may pin vectors there.

Wall compliance: read only the 5 allowed paths (header, 2 lane TUs, Makefile,
DECISIONS.md) via read_file; writes only under `tmp/portability/`;
no port-source/evidence contact; no lane edits; no commits.
