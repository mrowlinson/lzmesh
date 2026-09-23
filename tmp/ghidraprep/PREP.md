# Ghidra headless prep — 03 §3.4 scaffolding (target dylib arrives later)

Dir: `/Users/mrowlinson/Projects/LZMESH/tmp/re/ghidraprep/`. Everything project +
output stays here. Decompiler output NEVER leaves this dir (03 R3.45).

## Files

| File | Role |
|---|---|
| `import_analyze.sh` | Driver: `$TARGET_DYLIB` → project + auto-analyze + map exports |
| `ListCodeSymbols.java` | Wired post-script: Ghidra symbol map sorted by addr |
| `DumpConst.java` | Wired post-script: `__const` bytes by block + layout |
| `list_code_symbols.py` | PyGhidra stub (equiv. of ListCodeSymbols), syntax-checked, NOT wired |
| `dump_const.py` | PyGhidra stub (equiv. of DumpConst), syntax-checked, NOT wired |
| `hello.c` / `libhello-smoke.dylib` | Self-built smoke target (xcrun clang, arm64). No Apple bytes |
| `projects/` | Ghidra project store (created by runs) |
| `out-<target>/` | Per-target outputs (created by runs) |

## Usage

```bash
cd /Users/mrowlinson/Projects/LZMESH/tmp/re/ghidraprep
./import_analyze.sh <TARGET_DYLIB> [OUT_DIR] [PROJECT_NAME]
# OUT_DIR default: ./out-<target-basename>; MUST be under this dir (enforced)
# PROJECT_NAME default: ghidraprep (in ./projects)
# Env: GHIDRA_ANALYZE_HEADLESS (tool path), MAX_CPU (default 8)
```

Pass 1: import Mach-O + full auto-analysis + `ListCodeSymbols.java`.
Pass 2 (`-process`, `-noanalysis`): `DumpConst.java`. Native-tool exports
(`nm`/`size`/`otool`/python3 section parse) run first, so OUT has ground truth
even if a Ghidra script fails. Exit 0 = import ok + both Ghidra maps present.

OUT inventory (15 files on smoke): `provenance.txt` (sha256/file/lipo/date),
`symbols-nm.txt`, `symbols-ghidra.txt`, `sections-size.txt`,
`sections-otool.txt`, `const-layout-native.txt`, `const-layout-ghidra.txt`,
`const-*.bin`, `analyzeHeadless-import.log`, `analyzeHeadless-const.log`,
`script-list.log`, `script-const.log`, `inventory.txt` (wall time + sha256).

## Smoke numbers (self-built `libhello-smoke.dylib`, 2 code + 2 data syms)

- Result: PASS, exit 0. 3 runs: cold 99s / warm 16s / warm 44s (JVM startup
  dominates; analysis proper 2s on smoke binary).
- Ghidra: import ok, arm64 Mach-O loader, 1 chained fixup applied,
  17 symbols (5 code: `_hello_add`, `_hello_print` flagged T, sorted by addr),
  3 const blocks / 16460 bytes (`__const` 76, `__cstring` 8, `__DATA_CONST` 16376).
- Real-target time will be higher (485 KB `__const`, ~621 syms); JVM + analysis
  scale with binary, budget ~5–15 min, `-analysisTimeoutPerFile 900` set.

## Stage-1 invocation on target arrival

```bash
cd /Users/mrowlinson/Projects/LZMESH/tmp/re/ghidraprep
./import_analyze.sh /Users/mrowlinson/Projects/LZMESH/tmp/re/libcompression-ios270-sim.dylib
# then: out-libcompression-ios270-sim.dylib/symbols-ghidra.txt → table attribution (03 §5)
#       out-libcompression-ios270-sim.dylib/const-*.bin → §6 signature sweeps
```

Pre-flight per 03 §4 before trusting output: `nm -a | wc -l` ~621 (not ~54),
`__const` ~485 KB, PAC insn count 0 on sim build. Re-run is idempotent
(`-overwrite` re-imports); wipe with `rm -rf projects out-<target>`.

## Known limits

1. `.py` post-scripts do NOT run headless here: Ghidra 12 needs PyGhidra +
   cp314 jpype wheel; bundled wheels stop at cp313, `import pyghidra` fails.
   Java scripts are the wired path; `.py` stubs kept for interactive/PyGhidra use.
2. `MACH_HEADER` label flags T (label in exec block). Cosmetic; filter downstream.
3. `__DATA_CONST` matches the CONST block filter (16 KB, mostly zeros on smoke).
   Keep: real target's fixups/dispatch live nearby (03 §4.2).
4. `script-*.log` files are empty (script stdout goes to analyzeHeadless logs).
