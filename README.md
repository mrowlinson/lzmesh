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
single-thread speed vs Apple overall: measured — see
## Performance (current standings, 2026-12-14).

### Historical: 1.0.5-era byte-exact battery (pre-pivot)

The following counts are the 1.0.5 record as of 2026-11-15 at
`b72313bad` (cell counts and residuals identical to 1.0.4 at
`631635446`), from the era when encode byte-identity was the gate.
They are not a claim about the current encoder, which has since
diverged deliberately where smaller. At that cut: `make unit`
58/58 test binaries exit 0, fail=0 (XFAIL/XPASS lines never fail
the gate); vector fixtures 25 .bin + manifest (26 files).

That battery's headline was 15792/15792 cells byte-identical to the
Apple oracle (0 ENC_DIFF on the gated tiers), broken down as:

- Full corpus: 12784/12784, 0 fail, verdict PASS. Seeds 0–16,
  selectors e00/e01/e05/e09, tier full.
- Holdout: 3008/3008, 0 fail, verdict PASS. Seeds 17–20
  (disjoint from full).
- Fresh slice: 3008 cells, 5 pre-existing ENC_DIFFs, 0 new.
  Seeds 21–24 (disjoint from full+holdout); findings.jsonl is
  byte-identical to the 1.0.3 baseline.
- Large tier: 320 cells, 274 IDENT, 46 ENC_DIFF
  (all small take/split micro-gaps, <=329 B, 0 STORED). Seeds 0–7,
  256 KiB–2 MiB x 13 shapes. Unchanged from 1.0.3 (same 46).
- Webarchive tier: 192 cells, 0 size-bound fails (143 byte
  diffs allowed under the consumer size rule; e00 48/48
  IDENT). Seeds 0–7, 200k–1.5m binary-plist webarchives
  x 6 shapes. Unchanged from 1.0.3 (same 143).
- Webarchive-raw tier: 672 cells, 0 size-bound fails (224 old
  + 448 new: 9 interleaved bplists + 4 TRW shapes + a 10 MB
  HTML guard). Seeds 0–7, e00/e01/e05/e09. Per-level worsts:
  e00 +0 (0 bigger), e01 +1360 B (+0.20%), e05 +1606 B
  (+0.24%), e09 +5660 B (+0.85%, same old-shape cell as
  1.0.3's worst). Window-sum invariant (whole vs own 64 KiB
  windows +1%): 672/672 strict PASS, 0 violations.

Method (historical battery): black-box byte-identity battery, port vs Apple oracle:

```
tests/battery/battery.py --oracle ./oracle_probe --port ./port_cli \
  --out <dir> --seeds <n> --seed-offset <off> \
  --selectors e00,e01,e05,e09 --tier full
```

Runs: full `--seeds 17 --seed-offset 0`;
holdout `--seeds 4 --seed-offset 17`;
fresh `--seeds 4 --seed-offset 21`;
large `--tier large --seeds 8 --seed-offset 0`;
webarchive `--tier webarchive --seeds 8 --seed-offset 0`;
webarchive-raw `tests/battery/gate_waraw.py --seeds 8
--selectors e00,e01,e05,e09` (size gate + `--invariant`;
672 cells over 21 shapes).

NOT covered by that battery — the 5 fresh-slice diffs (pre-existing
since before 1.0.0; historical residuals of the byte-exact era):

- s21-n262144-alphabet e05 + e09 (lengths differ: 234023 vs 234032)
- s22-n255-alphabet e01 (same length 131, bytes differ)
- s24-n49-alphabet e09 (lengths differ: 55 vs 49)
- s24-n65536-alphabet e09 (lengths differ: 58594 vs 58587)

The 5 are byte-identical before and after 1.0.0, 1.0.1, 1.0.2,
1.0.3, 1.0.4 and 1.0.5 (pre-existing, merge-inert); 0 new diffs
introduced.
Plus the 46 large-tier micro-gaps (mixedseg 21, repnoise 15,
json 5, alphabet 3, html 1, prose 1; finder long-tail,
documented in RELEASE-NOTES.md), the 143 webarchive-tier byte
diffs (allowed under the consumer size rule; 0 size-bound
fails), and one sanctioned smaller-than-Apple waraw-old byte
move (s05-wrraw1 e01, still passing; see RELEASE-NOTES.md).

## Performance

Record note: current standings below are from the December
performance campaign (tip `92bd1b1e6`, landed duet21
`8a100b982`): same-window interleaved port-vs-Apple medians on a
loaded shared machine (loadavg ~5-15; absolute ms drift with
load, ratios are the comparable quantity). The R28 tables further
down are pre-pivot records, kept as history.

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

The only current-tip speed trade stated above the tables is
the pool e05/e09 whole-route cost under
## Correctness gates (current).

Throughput in MiB/s, medians over n=70 (10 gated runs × 7 reps,
interleaved port-vs-Apple, same box back-to-back), MacBookAir M1,
Apple clang 21 `-O2 -std=c11`. Tables read the R28 matrix on the
R27 ship tip (`port/src/lzmesh_enc.c` md5 3fec8aa3,
`port/src/lzmesh_dec.c` md5 5a147a81; R27 SHIPPED tL5d-d1,
text+mixed L0 dec rel +20.1/+17.9, gap-share +31.8/+21.4pp
gate-primary; R28 re-measured +22.0/+19.3 on the ship tip (window
note: different nulls — gate null + R27 anchors vs R28 ship-tip null;
R28 null is the R28 primary; gap-share stays gate-primary per memo
FORMAL, no R28-anchor recompute); ship numbers now in tables below).
R28 HELD (no ship: H1N1 micro banked bytes-only, SFX/stack/v2d
CLOSED, canon/hist/layenc staged for R29; detail in history). Both
sides in-process: port `bench/bench.c` vs Apple
`bench/abench` (same harness, no fork+exec+pipe floor).

Encode, port / Apple:

| corpus | L0 | L1 | L5 | L9 |
|--------|----|----|----|----|
| text-256k | 481.70 / 1018.44 | 137.36 / 323.21 | 105.78 / 245.82 | 87.90 / 226.86 |
| mixed-128k | 401.29 / 862.07 | 186.71 / 461.25 | 140.21 / 350.14 | 112.31 / 296.21 |
| zeros-64k | 1524.39 / 1953.12 | 2976.19 / 5208.33 | 2976.19 / 5208.33 | 2976.19 / 919.12 |

Decode, port / Apple (each side decodes its own bytes):

| corpus | L0 | L1 | L5 | L9 |
|--------|----|----|----|----|
| text-256k | 1552.80 / 2304.20 | 875.66 / 1404.49 | 865.05 / 1506.02 | 865.05 / 1543.21 |
| mixed-128k | 1506.02 / 2314.81 | 1269.07 / 2450.98 | 1666.67 / 2659.57 | 1533.80 / 2403.85 |
| zeros-64k | 62500.00 / 31250.00 | 31250.00 / 5681.82 | 31250.00 / 5681.82 | 31250.00 / 5681.82 |

Standings (R28 gaps, port vs Apple): the worst six cells are all
encode — mixed L9 −62.1%, text L9 −61.3%, mixed L5 −60.0%,
mixed L1 −59.5%, text L1 −57.5%, text L5 −57.0% (all SEPARATED).
Decode trails worst on mixed L1 −48.2% and text L9 −43.9%.

Ships to date (per-wave detail in [WAVES.md](WAVES.md)):

| wave | ship | cells moved |
|------|------|-------------|
| R4 | decres + enc5-C3 | text dec L1/L5/L9, text enc L5 |
| R6 | T9+QBR | L9 enc text+mixed |
| R8 | l9new + mix1neutral | all 6 text/mixed enc |
| R9 | mix1 + text1 | mixed L1, text L1 enc |
| R10 | textdec | all 6 text/mixed dec |
| R11 | lastblock | exact-shape text dec L1/L5/L9 |
| R12 | l0 + h123 | L0 enc, mixed L1/L5 enc |
| R13 | l0res | mixed L0 enc |
| R15 | tl1 stack+T2+S4 | text L1/L5/L9 enc |
| R17 | D20 | text L9 enc |
| R18 | H9-sink | mixed L9/L1/L5 enc |
| R23 | tL9d D1P4+PGO | text L9 dec |
| R24 | tL5d pure-T0-PGO | text L5 dec (build-only, zero src delta) |
| R27 | tL5d-d1 L0-ship | text+mixed L0 dec (rel +20.1/+17.9, gap-share +31.8/+21.4pp) |

No-ship waves (holds/kills, detail in history): R7 (matrix fold
only), R14, R16, R19, R20, R21, R22, R25, R26, R28.

Full per-wave history (R28–R4, newest first): [WAVES.md](WAVES.md).
Future land folds append new waves there; this section keeps only
current standings.

Reading the gap (both sides in-process, no pipe floor):

- Apple ahead on all 16 text/mixed codec cells (all SEPARATED,
  gaps −32.6% to −62.1%): real port deficits, the optimization
  frontier. Text L0 enc carries wide bands (median 481.70,
  band 396.07–489.24, Apple wide too 871.08–1082.25 — sprawl, not
  signal; holds cross-run (485.44→481.70 R27→R28, bands
  overlap)).
- Zeros cells are timer-floor artifacts (NO-CLAIM): enc medians
  flip between 2976/3125 quanta run to run; zeros L0 dec reads
  n=61/70 (ns==0 samples dropped by the cmp filter) OVERLAP;
  L1/L5/L9 dec +450.0% x3 SEPARATED-port is pure
  quantum artifact, not a speed claim (median flip back
  62500→31250 inside the same band).

Byte note (R27/R28 tip record, not a 1.0.6 claim): port enc == Apple enc on 9/12 cells; mixed-128k
L1/L5/L9 differ (e01 34181@1152, same length; e05 32799v32796@2;
e09 32708v32707@8; every output self-roundtrips and cross-decodes
OK, 12/12 both directions; not ship-introduced). Every wave
re-verifies the same 9/12 IDENT + 3 mixed DIVs on its ship and
HOLD stacks (FULL/HOLD/FRESH 0 NEW base-vs-ship direct,
lane-gated + land-verified); DIV lines byte-identical every
round, md5 5d68b09c R12–R28. Sizes within 3 B,
so dec-timing inputs are size-matched.

PGO is opt-in and build-only (`make pgo`; the default build tree
is untouched, no source change). Re-measured on this tree (Air,
interleaved --ab, n=70, 6SEP/18OVER, composition flipped): the
0-slower streak ENDS at 18 — text L0 enc −2.3% SEPARATED-slower is
a PRIMARY-veto-class lean (FORMAL BINDING, deepening R24 −1.0 →
R28 −2.3; no PGO-stack variant with tL0e SEP-slower ships).
Text-256k enc L1/L5/L9 +10.2/+4.7/+3.8% SEPARATED; mixed-enc L1/L5
+5.1/+5.3% SEPARATED (L1 OV→SEP reprice, L5 STANDS T3-clean gap
2.61 — run5/run7 both in-pack, no recurrence; see
`tmp/matrix-r28/pgo/cmp-pgo.txt`) with L9 +4.4% OVERLAP;
text-dec L1/L5/L9 +1.8/+5.9/+6.2%
OVERLAP (L5/L9 SEP→OV ship-explained); mixed-dec L1/L5/L9
−1.0/+7.1/+4.5% OVERLAP (NO-CLAIM).
Caveats: mixed L0 enc −3.4% OVERLAP carries a rule-1 flagged
limitation (drop-1-only −3.3 SEP-slower, pack-level; watch R29);
text/mixed dec L0 −0.6/−1.2% OVERLAP (NO-CLAIM); zeros all OVERLAP
(timer floor); drop-1 secondary 9/15 (tL5d SEP +5.9 + mL9e SEP +4.5
+ mL0e SEP-slower −3.3).
Byte-identity under PGO held on the R28 record: PGO-binary enc == normal enc 12/12.

Sources: every cell traces to
`tmp/matrix-r28/matrix-ev/cmp-matrix.txt`
(bands + n + verdicts), reproducible byte-identically from
`tmp/matrix-r28/matrix-ev/matrix/` run TSVs; PGO from
`tmp/matrix-r28/pgo/cmp-pgo.txt` +
`tmp/matrix-r28/pgo/gated-pgoab/`; exact-cap from
`tmp/matrix-r12/exactcap/cmp-exactcap.txt` (not re-run R28; R12 cite
retained).
Gate: load1 < 16, 0 refusals on all runs (matrix 1.12–2.03,
pgoab 1.44–1.48), pin `taskpolicy-t0l0`.
Method: `docs/PERF.md` + `bench/GATED-PROTOCOL.md`; Apple
harness: in-process `bench/abench`.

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
