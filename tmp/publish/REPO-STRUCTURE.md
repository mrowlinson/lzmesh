# REPO-STRUCTURE.md — GitHub publish repo layout (DRAFT)

Date: 2026-09-17. Lane: STAGE-6 publish preparer (docs only).
Sources: portrepo DECISIONS.md (D1–D14 + MERGE-M1..M17 + IOS-1..4) +
README.md + BUILD.md + Makefile + DERIVATION.md + PROMOTE-CHECKLIST.md
(G1–G21) + VERDICT-DRAFT.md (refresh2) + IOS-BUILD.md + IOS-RESMOKE2.md
+ SPECFINAL-v2.md (scope reference). No .c contact. No commits.

Status: DRAFT for coordinator review. Not the published tree.

## 1. Root

```
lzmesh-port/
  README.md            <- README-DRAFT.md, finalized at publish (G21)
  BUILD.md             <- portrepo BUILD.md, re-pinned to final tree
  LICENSE              <- per license decision (G20, currently OPEN/D10/O1)
  NOTICE               <- provenance + 27-only scope + no-Apple-code statement
  Makefile             <- portrepo Makefile (all/selftest/unit/smoke/full/clean)
  DECISIONS.md         <- portrepo DECISIONS.md incl MERGE-M1..M17 + IOS-1..4
  PROMOTE-CHECKLIST.md <- ships from tmp/derivation at publish (all GREEN or waived)
  .gitignore           <- research/ + tmp/ (first-commit rule, P10.10) +
                          build artifacts + results/ + battery selftest droppings (D8)
  include/lzmesh.h     <- public API, full-form-only (M14; D5 superseded, O4 resolved)
  src/                 <- port sources + port_cli.c (D9)
  tests/               <- battery (vendored) + unit
  bench/               <- bench scope once O5 settles (currently OPEN)
  docs/                <- BUILD / TESTING / API / PERF + CLEANROOM-LOG + DERIVATION
  ios/                 <- iOS target recipe + notes + build outputs (gitignored)
  spec-queries/        <- one-way channel to spec side (P10.9); archive or keep
```

What does NOT ship: research/, tmp/, port/, vendor/, vectors/ (D3 —
clean side has no path into research/); results/ (gitignored);
oracle_probe binary or Apple libs (D13 — oracle builds only in the
battery lane; port repo must build with Apple libs absent); .a/binaries
(G21 cleanup: root free of build artifacts or .gitignore-verified).

## 2. src/ + include/ (D1/D4/D5/D6/D9/D14/M14/M17)

- `include/lzmesh.h`: 5 public functions only — encode (full-form level),
  decode (no selector), encode/decode_scratch_size, decoded_size framing
  walker. Declarations + one-line docs, no bodies, no constants (D6).
  Prefix `lzmesh_`; no upstream `mesh_*`/`MESH_*`, no Apple `Msh*`/`msh_*`
  (P10.7, D4). Full-form-only boundary {0xE00,0xE01,0xE05,0xE09} (M14).
- `src/lzmesh_enc.c`, `src/lzmesh_dec.c`: lane code, merged byte-identical
  (M16/M17 state; M1 dual-accept reverted M14).
- `src/port_cli.c`: battery CLI, `enc|dec <selector-hex>`, stdio byte pipe,
  exit 0/10, DECODE_SIZE, deterministic, no chatter (D14). Full-int
  selector forward + INT_MAX guard (M14); decode cap min(walk,env)
  (M17 P0 caller fix). Lives in src/, built by `make port_cli` (D9).
- `src/README.md`: port_cli contract by reference to tests/battery/README.md.

## 3. Build (D2)

- Single Makefile + direct `cc`. No CMake (rejected as unrequested, D2).
- Flags: `-O2 -std=c11 -Wall -Wextra`, zero warnings required (G1).
- Targets: `all` (liblzmesh.a + port_cli), `selftest`, `unit`, `smoke`,
  `full` (ORACLE_LIB selects Apple build), `clean`.
- `make clean` removes objects + lib + binaries + unit binaries + results/
  (standard behavior; M14 note: wipes probe dirs under results/).

## 4. tests/ (D7/D12/D14)

- `tests/battery/`: VENDORED copy of the divergence-battery framework +
  `VENDORED.md` pin (file shas, date, resync rule). Copies-not-edits;
  resync wholesale + re-pin only (D7). Holds CLI contract
  (enc|dec, stdio pipe, exit 0/10, DECODE_SIZE), smoke/full tiers,
  two-build verdict rule. `oracle_probe` builds only in the battery
  lane, never here (D13).
- `tests/unit/`: fast C unit tests over the public API. Every
  `test_*.c` builds to a same-dir binary; each exits nonzero on any FAIL
  (XFAIL/XPASS never fail the gate). Run from repo root (e00-vector
  fixtures under `tests/unit/vectors/`). Baseline at M17: 318 PASS / 0
  FAIL (boundary 64, comp-roundtrip 82/0/10, e00 4/0/0/6, framing 18,
  huff-suffix 18, mtf 5/0/2, roundtrip 127/0/4). XFAIL sets shrink-only
  (G2). Suggested addition: 64K-run unit case (M12 blind spot).
- `results/`: battery output (smoke/full/probe dirs). Gitignored (D8).

## 5. ios/ (IOS-1..4 + RESMOKE2)

- `ios/Makefile.ios`: IOS_MIN=7.0 default, host-mirror flags, device +
  sim-arm64 + sim-x86_64 slices, all outputs under `ios/build/`, zero
  src/ edits (IOS-3). Targets `all` + `verify` (minos + libc-only
  undefined symbols + libSystem-only link + forbidden-Apple-API grep).
- `ios/NOTES.md`: sim-smoke run recipe (booted sim, ad-hoc-signed copy,
  explicit UDID, shell stdio redirect — this simctl has no --stdin/
  --stdout spawn flags).
- `ios/build/`: `{device,sim-arm64,sim-x86_64}/{liblzmesh.a,port_cli}`
  + `host-smoke/` cross-check + `resmoke2/` runner. Gitignored build
  output; device slice verified statically (minos 7.0 + libc-only +
  libSystem-only), sim slices executed for real (RESMOKE2 41/41 PASS).
- Floor: device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced
  IOSSIMULATOR floor, IOS-2). Code is pure C11 + libc (stdio/stdlib/
  string/signal only; 16–17 libc syms + stack/dyld), so nothing raises
  the floor above the toolchain minimum (IOS-1).
- Publish note: static libs also export ~110 non-static lane helpers
  next to the 5 public syms — harmless in a .a; a framework pack step
  may add an export list (lane-owned, IOS-3). Physical-device run still
  owed (none attached; install steps in IOS-BUILD.md §5). Re-green owed
  on the final tree (RESMOKE2 was M16; M17 landed after).

## 6. docs/ (D3/G21)

- `docs/BUILD.md`, `docs/TESTING.md`, `docs/API.md`, `docs/PERF.md`:
  filled at publish (currently shells / OPEN bench scope O5).
- `docs/CLEANROOM-LOG.md`: per-session input log (spec version pinned
  per session; implementers read spec Part A only + battery CLI contract
  + own lane's divergence reports).
- `docs/DERIVATION.md`: promote DERIVATION.md from tmp/derivation/
  (round3 refresh done, still in tmp/).
- `docs/LICENSE-CHOICE.md` or root NOTICE: license memo disposition
  once O1 decided (G20).

## 7. spec-queries/ (D3)

- One-way unblock channel to the spec side (P10.9). Ship as-is (with
  filed queries) or as an archived directory; do not ship spec-side
  transcripts or answers beyond the implementer-facing rulings already
  folded into SPECFINAL-v2/AMENDLOG.

## 8. Publish-tree hygiene (G21)

- Root free of .a/binaries/results, or .gitignore-verified.
- `ios/build/` + `results/` + `tmp-selftest-*` absent or ignored.
- No LICENSE/NOTICE/headers until the license decision (D10 — do not
  invent); then LICENSE + NOTICE + per-file headers applied together.
- README skeleton-status line corrected post-merge (current portrepo
  README still says "Zero codec code" — stale since M1..M4).
