# API.md (DRAFT, round 2)

> DRAFT — lives in `tmp/publish/round2/`, not in the port repo.
> Faithful transcription of `tmp/portrepo/include/lzmesh.h` (M36 state,
> re-verified byte-identical to R1: header sha `c5f46459…` == M21–M35
> per IOS-R3 identity log) + the normative values it points at in
> SPECFINAL-v2 (S1.2/S1.3/S1.5/S1.7, App C). SPECAPPEND R5–R12 record
> normative NONE throughout, so the value tables stand. Nothing
> invented; conflicts resolve toward the header, flagged inline.

Header: `include/lzmesh.h`. Requires `<stddef.h>`, `<stdint.h>`.
Naming: `lzmesh_` prefix. `LZMESH`/`COMPRESSION_LZMESH` is Apple's
public name; upstream `mesh_*`/`MESH_*` and Apple-private `Msh*`/`msh_*`
identifiers are forbidden here (spec-source naming rule). Buffer API
only — no streaming path exists in the format (S1.1: streaming init
returns -1 for all four levels both directions; the port ships no
lane/cursor/flush/reinit code).

There is no checksum anywhere in the format. Decoding never validates
integrity; applications needing integrity layer their own digest above.

## Functions

### `lzmesh_encode`

```c
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);
```

Encode `src[0..src_size]` into `dst[0..dst_capacity]`.
`level` selects parse effort only — it changes no grammar.

- `level` MUST be full-form only: `0xE00`, `0xE01`, `0xE05`, `0xE09`.
  Bare `0/1/5/9` and every other value (incl. wide ids `0x10000`,
  `0x1E05`, `0x100E05`, `0x80000E05`, negatives) are rejected:
  encode returns 0, scratch returns 0. Full-integer match, no masking
  (S1.2/S1.3; interior dispatches on the bare value below the strip
  point, but the boundary matches full-form).
- `scratch` may be `NULL` (library allocates) or point to at least
  `lzmesh_encode_scratch_size(level)` bytes.
- Returns bytes written, or 0 on failure.
- Deterministic: same input + level yields identical bytes on every
  run (S1.6, S5.1); NULL scratch is byte-identical to canonical
  caller-supplied scratch.

### `lzmesh_decode`

```c
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch);
```

Decode `src[0..src_size]` into `dst[0..dst_capacity]`.
Takes no level input — one shared decoder decodes all four levels
(S1.4); algorithm id travels out-of-band (S1.8, S4.7: no magic sniff).

- `scratch` may be `NULL` or point to at least
  `lzmesh_decode_scratch_size()` bytes.
- Returns bytes written. Returns 0 on truncated/invalid input.
- If `dst_capacity` is smaller than the decoded size, returns
  `dst_capacity` with a correct prefix and NO error signal — size the
  destination with `lzmesh_decoded_size()` first (S4.5: short dst
  returns cap with correct prefix = silent truncation; big dst returns
  ds, never cap).

### `lzmesh_encode_scratch_size` / `lzmesh_decode_scratch_size`

```c
size_t lzmesh_encode_scratch_size(int level);
size_t lzmesh_decode_scratch_size(void);
```

Decode scratch is level-independent. Normative sizes (S1.5):

- Decode: 65536 for all selectors.
- Encode: E00 323468, E01 1372044, E05 1388428, E09 8728460
  (`0x4ef8c/0x14ef8c/0x152f8c/0x852f8c`); invalid level → 0/0.
- Scratch MUST be exact-or-larger (App C). Undersize encode scratch
  is fatal; undersize decode scratch is a silent heap overflow with
  correct output — harnesses MUST fail undersize configs.

### `lzmesh_decoded_size`

```c
size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size);
```

Walk the block framing of `src[0..src_size]`; return the total decoded
size (sum over blocks to the end marker). Returns 0 if framing invalid.
Reads framing only; decodes no entropy data. Framing-only per S1.8:
tags + C1–C7 + truncation + END-exact + zero trailing; payload-invalid
shapes are decoder-only (walk-ok + decode-0 forges exist). Callers MUST
size decode output this way and MUST NEVER trust `rc==cap` (silent
partials). No magic sniff exists.

## Errors (0-only) and edge vectors

- Errors return 0-only: no -1, no partial codes, no errno, ever
  (S4.5, App C).
- `enc(empty)` = 1 byte `ff` (valid selector only); `dec(empty)` = 0;
  `enc(1B 'A')` = 7B `00 01 00 00 00 41 ff`; truncation returns 0;
  tiny dst returns a silent correct prefix (S1.7).
- NULL rules (App C as amended Q11): `dst==NULL` legal ONLY at cap 0
  (else fail closed); `src==NULL` legal iff len 0; `scratch==NULL`
  always legal. Ports MUST fail closed (return 0) and MUST NOT
  deliberately crash (Apple's SIGSEGV-on-Nonnull-violation is measured
  UB, not a port MUST); harness expects 0, no crash. No size-query
  function; no errno ever.
- `ret0-dst` = garbage: up to 16B speculative match bytes + streaming
  prefixes + replay partials; NEVER assume untouched (only
  header-pre-replay rejects leave dst untouched: C2/C3/C8/reserved/C7).
- NEVER alias encode src/dst (raw-fallback SILENT-corrupts
  framing-valid streams); decode overlap is copy-safe but framing may
  fail → always check ret; exact-cap safe both directions. Encode
  clobbers `dst[ret..cap)` on raw-fallback (deterministic,
  cap-respecting; no exact residue-byte model — harness MUST NOT assert
  past-ret bytes, Q24); decode leaves past-ret bytes intact. Threads
  safe + deterministic. `src` bytes immutable across ALL calls.
