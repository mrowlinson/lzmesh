# lzmesh — clean-room C port of Apple LZMESH

Independent C11 implementation of Apple's LZMESH codec
(`COMPRESSION_LZMESH`), written from specification prose only.
Correctness is gated on two rules, measured black-box against Apple's
shipping codec: (1) on the census2 bed the port's encoded size never
exceeds Apple's for the same input and level — on disjoint real-file
holdouts the size rule is statistical, not absolute (rates below) —
and (2) extraction is identical under both decoders — port bytes
decoded by Apple and Apple bytes decoded by the port both reproduce
the input (dual-decode failures 0 on every bed measured). The
current encoder deliberately diverges from Apple's bytes where it
finds a smaller encoding, so encode byte-identity with Apple is not
claimed for this release.
Version 1.0.6 (`LZMESH_VERSION_*` in `include/lzmesh.h`).

Stock `cc`, macOS-tested (Linux build unrun, expected-trivial).
Zero dependencies, zero Apple libraries
linked. Buffer API only — no streaming API provided.

## Correctness gates (current)

Release gates, per input and level, against the Apple oracle:

1. Size: port encoded size <= Apple encoded size (absolute on
   census2; statistical on disjoint real-file holdouts, see below).
2. Dual-decode: the extracted bytes are identical under the port
   decoder and the Apple decoder, in both directions (port-encoded
   decoded by Apple; Apple-encoded decoded by the port).

Current evidence (dual `--full` vs live Apple, tip `ccf08c78d`):
census2 564 cells, violations 0, dual-decode failures 0,
full-decode failures 0. On disjoint real-file holdouts the port
exceeds Apple's encoded size on a small percentage of cells —
per-cell rate (file x level cells) and per-file rate (distinct
files with >=1 violating cell), with the worst absolute excess in
bytes and the worst relative excess as a percentage of Apple's
size:

| bed | cells viol | per-cell | files w/ viol | per-file | worst abs | worst rel |
|---|---|---|---|---|---|---|
| census2 (141 files) | 0/564 | 0% | 0/141 | 0% | — | — |
| holdout2 (312 files) | 30/1248 | 2.40% | 28/312 | 9.0% | +9,512 B | +0.284% |
| freshhold fresh (315 files) | 43/1260 | 3.41% | 43/315 | 13.7% | +15,571 B | +0.478% |

Holdout2 violations by level: e09 27/312, e05 1/312, e00 2/312,
e01 0/312. Freshhold by level: e09 37/315, e05 5/315, e00 1/315,
e01 0/315. The pinned heldout residual bed (22 files selected
because they violated at an earlier tip; not a population sample)
stands at 14/88 cells and 14/22 files, worst +240 B (+0.253%
relative, on an 8 B cell). Holdout2 is reserved as a validation
set: no encoder tuning is gated against it. (At their own lane
tips freshhold stood at 44/1260 cells and the heldout bed at
15/88; one cell on each bed has since been fixed, hence 43 and
14 above. The table is the current-tip re-measurement.) Census
harness (`run_census2.py` +
`batch_driver`) is kept with the lane evidence and is not shipped in
this tree; the battery framework below remains the in-tree
black-box comparator. `make unit` / `make test` green at this tip
(see `CHANGELOG.md` [1.0.6]).

Mode tuples: the encoder suppresses the three mode tuples absent
from Apple bed streams (0002/0100/2201, lit/tok/len/dist order) on
its Huffman-selection paths, so it emits no ours-only mode tuple
there (footer-scan evidence in the tuplecov REPORT). Trivial-mode
legs can still emit 0100, which Apple's own encoder also emits on
the same host (u21 rep-chain shapes), so residual tuple risk there
equals Apple's own encoder's on the same host. No oldest-OS safety
claim is made; suppression is compile-time
(`LZMESH_BAN_OURS_ONLY_TUPLES`, default on), not an environment knob.

Known trade: pool-fragment inputs (many repeated fragments in random
order) at e05/e09 are routed to whole-stream encoding, because the
chunked path cannot reach cross-fragment matches and would exceed
Apple's size. The size gate wins and single-thread encode pays:
measured 71.5 ms vs 15.7 ms (e05) and 71.8 ms vs 20.8 ms (e09) at
16 MiB against the chunked route, about 4.4x and 3.5x (readj12,
`57cbbdf6e`); e01 stays on the chunked route. Current-tip
single-thread speed vs Apple overall: measured — see the
Performance section below (current standings, 2026-12-14).

## Performance

Record note: current standings below are from the December
performance campaign (tip `92bd1b1e6`, landed duet21
`8a100b982`): same-window interleaved port-vs-Apple medians on a
loaded shared machine (loadavg ~5-15; absolute ms drift with
load, ratios are the comparable quantity).

### Current standings (2026-12-14)

Ratios are port / Apple time (< 1.00x = port faster). Default
build unless noted (plain `-O2`; PGO is opt-in, see below).

Encode, single-thread (ST), 16 MiB-class shapes:

| shape | e05 | e09 | note |
|-------|-----|-----|------|
| tm (text/mixed) | 0.78-0.83x | 0.78-0.83x | |
| fib | ~1.0x | ~1.0x | |
| chunked16 | 0.77x | 0.87x | median, 4 rounds 0.86-0.88x (e09) |
| rand16 | — | 0.486x | median over 6 rounds (0.44-0.57x) |
| words16 (default stock route) | 2.35x | 4.25x | remaining gap, see below |
| words16 (experimental fused route, knob-gated `LZMESH_MT_APPLEPARSE=1`, lean) | 1.55x | 1.55x | default build; 1.50x with opt-in canon-PGO walk build |

Encode, multi-thread: every shape <= 1.94x Apple, most cells
< 1.00x. Eight-thread scaling vs own single-thread at 64 MiB:
e01 5.48x, e05 5.13x, e09 4.70x (256 KiB chunks, primed).

Decode (identical Apple-encoded bytes, both levels):

| shape | ratio |
|-------|-------|
| fib | 0.93x |
| tm | 0.85x |
| rand | 1.00x |
| zeros | 0.07x |
| chunked16 | 0.89-0.92x |
| words16 | 0.93x |

Correctness gates at this tip: census 564 cells, 0 size
violations and 0 dual-decode failures; unit suite 2659 PASS;
smoke battery PASS. Memory bounds (API scratch): encode
1,388,428 B (e05) / 8,728,460 B (e09), decode 65,536 B; whole
64 MiB text encode footprint 106.0 MiB by `/usr/bin/time -l`
(requested-allocation HWM runs ~10x higher — untouched pages
stay non-resident; do not equate the two measures).

Known remaining gap: words-class single-thread encode. The
default stock route measures 2.35x-4.25x; the experimental
fused route (knob-gated, not default) measures 1.55x. Every
ranked avenue (parser implementation cuts, insert policies,
token exactness, candidate budgets, conversion/inline emit,
hash dedup, tag entries, probe interleave, lazy forms,
anchor/stride policies, redesign deletion sweep) has been
measured; the token-identical floor is ~1.25-1.30x per the
consulted analysis. Opt-in PGO (`make pgo`; canon-class
training via `PGO_TRAIN_CANON=1`) wins on the stock route
(-5 to -10 ms paired on words16 spot cells; -30..-93 ms class
on 96 MiB corpora) and on the walk fused route (1.50x best
realized), but regresses the inline fused route on canon
corpus under every training variant tested — PGO stays
opt-in, default builds are plain `-O2`.

## Clean-room methodology

No decompiler output, no Apple source, and no third-party LZMESH code
was read or used at any point. The derivation chain:

- Hint-firewall. Implementers read the final spec Part A only, plus
  the battery CLI contract and their own lane's divergence reports —
  never the Apple binary, never other lanes, never spec-side
  transcripts. A hard read barrier splits what each side may open;
  blocked on a clause, a lane files a one-way spec query instead of
  guessing.
- Black-box oracle batteries. Every behavior claim is measured by
  executing the port CLI and the Apple oracle CLI and comparing bytes
  — operators never read implementation source. The battery framework
  is a vendored, pinned copy; any resync invalidates prior campaigns.
- Zero Apple code. This repo never links an Apple binary: the oracle
  adapter source ships pinned (`tests/battery/oracle_probe.c`, see
  `tests/battery/VENDORED.md`), no default target builds or links it,
  and the library never touches Apple code. No Apple code or Apple
  library bytes are
  committed: the fixtures under `tests/unit/vectors/` are black-box
  functional data (test inputs plus recorded oracle output bytes,
  traced per-file in `vectors/manifest.txt`), and the tree contains
  no Mach-O.
- Neutral identifiers. Public prefix is `lzmesh_`; upstream
  `mesh_*`/`MESH_*` and Apple-private `Msh*`/`msh_*` identifiers are
  forbidden. No spec prose or constants tables are reproduced in the
  repo — per-file provenance lives in `docs/DERIVATION.md`, and every
  session logs its exhaustive inputs (including the sha256 of the
  exact spec version read) in `docs/CLEANROOM-LOG.md`.

## Build

```
make            # liblzmesh.a + port_cli
make selftest   # battery framework sanity — python3 only, no codec
make unit       # fast C unit tests over the public API
make smoke      # fast battery tier (needs port_cli + oracle_probe)
make full       # full battery tier (needs port_cli + ORACLE_LIB)
```

Flags: `-O2 -std=c11 -Wall -Wextra`, zero warnings required.
Details, variables, and platform notes: `docs/BUILD.md`.

## Use

```c
#include "lzmesh.h"

/* level selects the encoding level (0xE00/0xE01/0xE05/0xE09). */
size_t n = lzmesh_encode(dst, dst_cap, src, src_len, NULL, 0xE09);

/* one decoder handles all levels; size the destination first — an
   undersized buffer truncates with no error signal. */
size_t m = lzmesh_decode(out, lzmesh_decoded_size(dst, n), dst, n, NULL);
```

`scratch` may be `NULL` (the library allocates) or point to at least
`lzmesh_encode_scratch_size(level)` / `lzmesh_decode_scratch_size()`
bytes. Encode returns bytes written, or 0 on failure. Deterministic:
same input + level yields identical bytes on every run.

Destination sizing: encode may need working room beyond the bytes it
returns; size `dst` at `src_len + src_len/8 + 4096`. With at least
`src_len + 6` a valid call never returns 0 (1.0.5).

Untrusted input: decode is bounds-checked (ASan/UBSan mutation-fuzzed)
and rejects damaged streams best-effort; a stream's declared size is
attacker-controlled, so cap `lzmesh_decoded_size()` before allocating.

Integrity warning: the format carries no checksum; decoding never
validates. Applications needing integrity layer their own digest above
the codec.

## Layout

```
README.md            this file
WAVES.md             per-wave performance history (newest first)
BUILD.md             build + test gates, pinned to this tree
CHANGELOG.md         release history (Keep a Changelog)
LICENSE              license text (0BSD; injected at export)
LICENSE-CHOICE.md    decided license + pre-decision memo history
RELEASE-CHECKLIST.md ordered gates before publish
.gitignore           ignores (injected at export)
Makefile             all / selftest / unit / smoke / full / bench / pgo / clean
DECISIONS.md         every skeleton choice + its source directive
include/lzmesh.h     public API: encode, decode, scratch sizes,
                     decoded-size framing walker
src/                 port sources + port_cli.c (battery CLI:
                     enc|dec <selector-hex>, stdio byte pipe)
tests/battery/       vendored divergence-battery framework (pinned)
tests/unit/          fast unit tests + vector fixtures
bench/               benchmarks + pinned corpus + generator
release/             deterministic public-tree exporter (export.sh)
docs/                BUILD / TESTING / API / PERF / RELEASING /
                     SPEC-S9CR + CLEANROOM-LOG + DERIVATION + README
```

What does NOT ship: research notes, agent scratch, battery result
dirs, build artifacts, the oracle adapter binary, or any Apple library
— the tree builds with Apple libraries absent.

## License

License: 0BSD — see LICENSE.
