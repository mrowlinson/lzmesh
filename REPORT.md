# tuplecov — R5-4 tuple-suppression coverage/mechanism (retry-leg+streaming footer scan, Apple-decode changed cells, env-read audit)

Base `0b8511dd7` (lanes/tuplecov). Scratch/TMPDIR (only):
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/tuplecov/tmp-api-tmp/`
(harness `work/src/scan.c`, driver `work/src/driver.py`, libs
`work/bin/lib_{on,off}.a`, evidence `work/ev/` + `work/ev1/`
pre-revert-fix run, identical rows except one live-mutated file below).

Method: parity2 footer pattern (framing walk, modes u16 at `fo`,
count 0002/0100/2201). Two builds from the same tree:
ban-on (stock, `LZMESH_BAN_OURS_ONLY_TUPLES=1`) and ban-off
(`-DLZMESH_BAN_OURS_ONLY_TUPLES=0`). Bound-retry forcing: tight caps
{Apple_len (viol cells), plen−1, plen−1024, plen/2} — successes are
candidate-leg wins (sha differs from bound). Streaming: public
stream API at W ∈ {256KiB, 1MiB, 4MiB, 32MiB}, 64KiB feeds.
Apple encode/decode in-process via dlopen `libcompression`
(oracle_probe pattern). Every emitted row also own-decode checked.

## Item 1 — scan population: ban-on emitted 0 banned tuples; no bypass

| population | outputs/build | bound | tight wins | stream | banned on (0002/0100/2201 blocks) | banned off | walk fail | own-rt fail |
|---|---|---|---|---|---|---|---|---|
| census-subset (17 files ×4 lv) | 348 | 68 | 8 | 272 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 |
| census2 (finalcensus2 inputs ×4 lv) | 606 | 564 | 42 | — | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 |
| fresh bed bound (315 files ×4 lv) | 1260 | 1260 | — | — | 0 / 0 / 0 | 1 / 3 / 1 | 0 | 0 |
| fresh viol cells (43 cells) | 217 | 43 | 2 | 172 | 0 / 0 / 0 | 2 / 0 / 0 | 0 | 0 |
| synth hunt (84 shapes ×4 lv) | 1763 | 336 | 83 | 1344 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 |
| **total** | **4194** | | | | **0 emitted** | **7 blocks** | **0** | **0** |

Ban-off emissions are exactly the parity2 core-site blocks plus two
new streaming ones, all suppressed ban-on:

| cell | kind | 0002 | 0100 | 2201 |
|---|---|---|---|---|
| dragnet_HTML.tar-013 e01 | bound | 1 | 2 | 0 |
| rules-shot1-048 e01 | bound | 0 | 1 | 0 |
| ctest-019 e01 | bound | 0 | 0 | 1 |
| dragnet_HTML.tar.gz e05 | stream W=262144 | 1 | 0 | 0 |
| dragnet_HTML.tar.gz e05 | stream W=1048576 | 1 | 0 | 0 |

Fresh viol cells re-derived at this tip (port plen > Apple len,
ban-on bound): **43 cells / 43 files**, worst command-r-006 e09
+15,571 B — identical count and worst cell to parity2's table.
Fresh manifest: 315 `fresh`-set sources all present; 54 generated
augmentation rows (sa-bitmap/dna/hex/b64) are outside the bed.

Emission-site audit (static): 21 `lzmesh_u4_modes_pack` sites.
Ban present (parity2): `lzmesh_huf_select_core` (covers its two
callers' pack at 27483/31568), h3_probe leg (31419), `lzmesh_u37_build`
(40580). In-domain analysis for the 18 unpatched sites: 0002 needs
dist=HUFFMAN (only core sites reach it); 2201 needs lit=HUFFMAN +
tok=HUFFMAN + dist=REPEAT (only core); 0100 needs lit=RAW +
tok=REPEAT + len=RAW + dist=RAW, which is in-domain at seven
trivial legs (u21 9263, u23 9783, u27 10197, u29_trail 10634,
tc_layout 11129, u25_term 12029, u33 13087). All other sites have a
fixed lane that excludes every banned tuple (e.g. tok fixed RAW,
lit fixed REPEAT/HUFFMAN, dist fixed REPEAT).

Fix tried and reverted (evidence below in Item 2 note): the
seven-site downgrade (`7d476a17d`) was byte-identical on this whole
population (8372/8380 rows identical v1→v2; 8 diffs are one live
sqlite file (`~/.codex/turn_metadata_1.sqlite`, mtime during runs)
changed between runs in both builds equally) but failed two unit
pins. Reverted (`1663692d2`); final codec diff vs base is
comment-only. **No suppression bypass emitted in the population;
no codec fix shipped.**

## Item 2 — changed-cell Apple decode: all suppressed outputs == source

Regenerated from `FRESHHOLD-MANIFEST.tsv` source paths (full size).
Apple decoder = dlopen `compression_decode_buffer`, algo = level.

| cell | level | plen off | plen on (suppressed) | delta | banned off | own rt | Apple dec == src |
|---|---|---|---|---|---|---|---|
| dragnet_HTML.tar-013 | e01 | 21,801,844 | 21,801,847 | +3 B | 0002×1, 0100×2 | 1 | 1 |
| rules-shot1-048 | e01 | 4,642,946 | 4,642,947 | +1 B | 0100×1 | 1 | 1 |
| ctest-019 | e01 | 4,367,744 | 4,367,744 | 0 B | 2201×1 | 1 | 1 |

Deltas reproduce parity2 exactly. 2201→2200 remap in scan
population: **1 block in 1 cell** (ctest-019 e01 bound); its
suppressed output Apple-decodes == source (context-valid). All
remap cells (5 cells, 7 blocks incl. streaming above) Apple-decoded
from suppressed outputs: streaming dragnet e05 W=262144
(slen 21,773,997 on==off) and W=1048576 (21,784,475) both
`apple=1`, own rt=1.

Note on 0100 ours-only scope (why the seven-site fix was reverted):
0100 is suppression-targeted only where Apple's *bed* streams never
show it (Huffman-core paths). Apple's encoder itself emits 0100
(modes 0x08) on u21 rep-chain shapes: `test_m25_shaper12` EXP pins
are recorded oracle-identical bytes (X1+A20+B12 modes 0x08,
X1+A300+B12 modes 0x08), and live Apple length equals the
unsuppressed plen (26 = 26; suppressed 27 > Apple; 30 vs 31).
Suppressing at u21 therefore exceeds Apple size on Apple-emitted
forms and breaks the pins (+1 B each). The other six trivial legs
share the same `mode_trivial` logic and never emitted a banned
tuple anywhere in this population, the synth hunt, or the unit
corpus; their residual 0100 risk equals Apple's own encoder's on
the same host (Item 4 wording). Encoded in the `lzmesh_enc.c`
ban-function comment.

## Item 3 — env mechanism: compile-time macro, no getenv read exists

| knob | mechanism | evidence |
|---|---|---|
| `LZMESH_BAN_OURS_ONLY_TUPLES` | **compile-time only**, default 1 (`#ifndef` in `lzmesh_enc.c:1298`); guarded call sites at core/h3/u37 | zero `getenv` reads for this name anywhere in `port/src`, `port/include`, `port/tests`; A/B requires rebuild (`-D...=0`), as done here |

Neither branch of the brief's hazard split applies: there is no
per-call `getenv` (no race with `setenv`) and no once-cached read
(no setenv-before-first-encode ordering hazard). The header's
existing setenv clause (scaling lane) covers the `getenv` hooks
(`LZMESH_MT_*` re-read per encode; `LZMESH_INCSNAP_*`, `SNAPSTAT`,
`P27_FORCE` once at first use) and does not cover this knob because
it is not an environment hook. Header now pins that explicitly
(`port/include/lzmesh.h` Environment paragraph): setting the var in
the environment has no effect. Test-side `setenv(LZMESH_MT_*)` in
`test_ramstagediv.c` is process-local to that test binary.

Cleanliness: `env | grep LZMESH` → empty in the run shell; the
scan driver asserts no `LZMESH_*` in its environment and the
harness aborts (rc=3) if any leaks in, so all census/fresh/synth
runs above executed with knobs unset. No harness leak found; no
harness fix needed.

## Item 4 — oldest-OS wording: no stronger claims found; scoped text added

Grep for `oldest-OS|oldest os|older os|old os|backward compat|
safe on` plus `tuple|0002|0100|2201` over README / RELEASE-CHECKLIST
/ CHANGELOG / header / API docs: no oldest-OS safety claim existed
and tuples were unmentioned (the only "oldest" hits are unrelated:
BUILD.md device floor, FIXFIB identifiers). Added the scoped
statement — no ours-only tuples on Huffman-selection paths;
residual risk equals Apple's own encoder's on the same host; no
oldest-OS safety claim — to all four named docs:

| doc | change |
|---|---|
| `port/README.md` | "Mode tuples:" paragraph in Correctness gates (+10) |
| `port/RELEASE-CHECKLIST.md` | Mode-tuples sentence in gate 4 (+7/−1) |
| `port/CHANGELOG.md` | Mode-tuple note under [Unreleased] (+8) |
| `port/include/lzmesh.h` | suppression/mechanism sentences in Environment paragraph (+8/−1) |

## Gates

- census2: **564 bound cells, viols 0** (per-row plen vs live Apple
  len, ban-on; ban-off also 0). Tight-cap wins 42, rt/walk clean.
- Beds not worse: fresh viols **43 = 43** (same worst cell);
  census-subset viols 2 (mixed-1m e09 +264 B, text-1k e09 +1 B) —
  pre-existing at base, byte-identical post-change (codec diff is
  comment-only, so all bed bytes are unchanged by construction;
  rescans confirm identical plen/sha on 8372/8380 rows, remainder
  the live sqlite file above). Holdout2/heldout not rerun: no codec
  byte changed vs base.
- `make test` (scratch tree copy, final tree): **ROOT-TEST-GREEN**
  rc=0 (XFAIL lines are expected-fail pins only). The reverted
  seven-site variant failed exactly the two u21 pins above; final
  tree passes.

## Commits

- `15815ee03` skeleton REPORT.
- `7d476a17d` seven-trivial-leg ban (tried; see Item 2 note).
- `1663692d2` revert trivial-leg ban, Apple-emitted evidence; comment-only codec diff.
- `9bb465011` docs wording (4 files).
- This REPORT.md. No merge/push.

Reproduction (scratch `.../tuplecov/tmp-api-tmp/work/`): `src/scan.c`,
`src/driver.py` (phases subset/census2/fresh1/fresh2/synth),
`ev/*.tsv` (final-code runs; code == base + comment), `ev1/*.tsv`
(seven-site-variant runs for the byte-identity comparison),
`corpus/subset/` (gen_subset.py output), `ev/fresh-viols.tsv`.

TUPLECOVDONE scan=4194-outputs-ban-on-0-banned appledec=5-remap-cells-all-eq env=compile-time-only-not-getenv wording=scoped-4docs maketest=GREEN census2-viols=0
