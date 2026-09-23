# Stage 6 blind-port BUILD — cleanroom-re

## 0. Rails
- 0 forbidden contacts. No LZMESH content opened. No build log read. No binary internals.
- Logs write-only: configure.log, build.log (exit codes only).
- Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6build/

## 1. Tool versions
- cmake: 4.2.3 (/opt/homebrew/bin/cmake)
- make: GNU Make 3.81 (/usr/bin/make)
- ninja: MISSING (which exit 1)
- xcodebuild: Xcode 27.0 Build 27A266a (/usr/bin/xcodebuild)
- cc: Apple clang 21.0.0 (clang-2100.3.34.2), arm64-apple-darwin27.0.0
- python3: /opt/homebrew/bin/python3 (5s-timeout wrapper; no system timeout/gtimeout)

## 2. Entry point (names only)
- ls /Users/mrowlinson/Projects/LZMESH/core/: CMakeLists.txt, CORE-MANIFEST.sha256, EXPORTS.*.txt, HOOKS.md, UPSTREAM.md, include, src, tests, tools
- Configure source: .../LZMESH/core (CMakeLists.txt name only, never opened)

## 3. Exit codes
- CONFIGURE_EXIT: 0 (cmake -S .../LZMESH/core -B <scratch>/build >configure.log 2>&1)
- BUILD_EXIT: 0 (cmake --build <scratch>/build >build.log 2>&1)
- FIND_EXIT: 0; FILE_EXIT: 0
- CLI_DASHDASHHELP_EXIT: 2; CLI_H_EXIT: 2; ORACLE_DDH_EXIT: 1; ORACLE_H_EXIT: 1

## 4. Binaries
- /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6build/build/lzmesh_cli — Mach-O 64-bit executable arm64
- /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6build/build/lzmesh_oracle — Mach-O 64-bit executable arm64
- Excluded toolchain probes (not product): build/CMakeFiles/4.2.3/CMakeDetermineCompilerABI_C.bin, build/CMakeFiles/4.2.3/CompilerIdC/a.out

## 5. Help texts (behavioral, 5s timeout each)
### lzmesh_cli --help (exit 2) == lzmesh_cli -h (exit 2)
```
usage: <lzmesh_cli> encode --level {0|1|5|9} <in> <out>
       <lzmesh_cli> decode <in> <out>
       <lzmesh_cli> bound <n>
       <lzmesh_cli> size <in>
       <lzmesh_cli> walk <in>
       <lzmesh_cli> selftest
```

### lzmesh_oracle --help (exit 1) == lzmesh_oracle -h (exit 1)
```
usage: <lzmesh_oracle> check <input-file> <selector>
       <lzmesh_oracle> emit <input-file> <selector> <out-file>
       <lzmesh_oracle> decode <encoded-file> <selector> <expected-size> <out-file>
       <lzmesh_oracle> probe <selector>
       <lzmesh_oracle> genvectors <corpus-dir> <vectors-dir>
selector: E00 | E01 | E05 | E09 (0x prefix allowed)
```

## 6. CLI verdict
- Encode/decode CLI: lzmesh_cli (encode --level {0|1|5|9} + decode subcommands).
- Oracle: lzmesh_oracle (check/emit/decode/probe/genvectors harness, not primary codec CLI).
