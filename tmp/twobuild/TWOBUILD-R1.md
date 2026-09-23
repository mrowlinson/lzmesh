# TWOBUILD-R1 — two-build rig (G5-RIG), dry-run on M36

Lane: cleanroom-re / R1. M36 freeze: sha 8fcc95b8 (per record; portrepo has no
.git so sha taken as given), unit 933/0 (per record). R7-full DONE (per
RUN-R7.md head) — satisfies G5-half already.

## Stage 1 — TOOLCHAINS (done)

Host: macOS arm64. Probes:

- `cc --version` → Apple clang 21.0.0 (clang-2100.3.34.2), arm64-apple-darwin27.0.0
- `gcc --version` → SAME Apple clang 21.0.0 (shim)
- `clang --version` → SAME Apple clang 21.0.0 (shim)
- `/opt/homebrew/bin`, `/usr/local/bin`: no gcc-*/clang-* real compilers
- `-std=c11` probe: OK on all three names (same backend)

SHORTFALL (recorded): only ONE distinct C compiler exists on host. Per brief,
rig uses opt-level variant as second toolchain:

- TC-A: `cc -O2 -std=c11 -Wall -Wextra -Iinclude` (repo Makefile default)
- TC-B: `cc -O0 -std=c11 -Wall -Wextra -Iinclude` (same vendor, -O0)
- Genuine two-vendor coverage (e.g. real GCC vs clang) NOT possible on this
  host; G5 verdict grade must carry this caveat.

## Stage 2 — RIG (done)

Files (all under `tmp/twobuild/`, only writes this lane makes):

- `rig.sh` — usage `rig.sh [SRC]` (default `../portrepo`; M38 re-run
  points SRC at M38 tree). Per toolchain: fresh copy of
  `src include tests Makefile` (artifacts excluded) → `build-A`/`build-B`,
  `make port_cli` + `make unit` with TC flags, logs to `build-A.log` /
  `build-B.log`. Never writes into SRC.
- `pin.py` — CLI-bytes compare, reuses battery seeded corpus
  (`corpus_for_seed`/`gen_input` import; no corpus fork).
- `hashes.txt`, `pins.log` — rig outputs (record).

Comparisons:

- (a) unit: `make` exit 0 both, `pass=N`/`fail=M` sums parsed from logs;
  gate = fail 0 both AND pass_A == pass_B. Warnings counted, recorded,
  not gated.
- (b) CLI bytes: pin set = P1 e05+bytes(0..9) [10B], P2 e05+22B run
  [run22], P3 smoke corpus seeds 0..2 x selectors e05,e09,e00,e01
  (194 cells); per cell enc status+bytes A==B, dec status+bytes A==B
  (each build decodes its own enc), SELF dec(enc(x))==x on both.
  Any diff/crash-asymmetry/SELF-fail → gate FAIL.
- (c) sha256 of port_cli + liblzmesh.a + unit bins → `hashes.txt`,
  recorded, never gated.

Pin-set note: brief's "smoke e05-10B + run22 + SELF" parsed as
10-byte e05 pin + 22-byte run pin + smoke matrix + SELF; rig covers
all readings explicitly (P1/P2/P3/SELF).

## Stage 3 — DRY-RUN on M36 (done, 2026-09-17)

`sh rig.sh` (default SRC `../portrepo`), exit 0, ~12s:

- build-A (-O2): exit 0; build-B (-O0): exit 0; warnings 0 both
- unit TC-A: pass=933 fail=0 (xfail=21 xpass=6, informational)
- unit TC-B: pass=933 fail=0 — identical
- gate (a) unit: PASS (933/0 matches M36-freeze record exactly)
- pins: cells=194 enc_match=194 dec_match=194 self_ok=194 fails=0
- gate (b) cli-bytes: PASS
- hashes: 141 lines in `hashes.txt`, recorded only
- VERDICT: a=PASS b=PASS

Rig bug found + fixed during dry-run: first run parsed `xfail=` tails as
`fail=` (reported fail=21). Parser now space-anchored (`(^| )fail=` /
`(^| )pass=`); re-run gives true 933/0. `pin.py` runs with
PYTHONDONTWRITEBYTECODE=1 so SRC never gains .pyc (verified: SRC
`__pycache__` mtime predates run; zero writes outside `tmp/twobuild/`).

(Cell count 194 = 48 smoke inputs x 4 selectors + P1 + P2; all enc
succeeded so all 194 decoded + SELF-checked.)

## Stage 4 — G5-note (done)

G5 = two-build gate on M38. Remains:

1. M38 re-run: `sh rig.sh <M38-tree>` (rig takes SRC as $1; no edits
   needed). Expect unit counts at M38-freeze values + CLI bytes
   identical; any A/B divergence = toolchain-UB smell, blocks G5.
2. R7-full: ALREADY DONE (RUN-R7.md head: R7-full DONE — G5-half
   satisfied). No action.
3. Verdict grade: PASS/FAIL from (1), CARRYING the Stage-1 caveat —
   single-vendor host (Apple clang only; TC-B is -O0 variant, not a
   second compiler). Grade ceiling: PASS-with-caveat, never
   full two-vendor PASS, unless a real GCC/alt-clang appears on host.

Gaps: (i) single-vendor toolchain (host limit, recorded); (ii) pin
selectors e00,e01,e05,e09 only — wider selector sweep possible if M38
adds levels; (iii) `make full` (77-seed oracle battery) not part of
rig — deliberate (oracle cost; unit+pins suffice for toolchain-diff).
