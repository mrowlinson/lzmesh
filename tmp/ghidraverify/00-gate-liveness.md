# GHIDRAVERIFY checkpoint 1 — liveness gate: LIVE

- analyzeHeadless: /opt/homebrew/Cellar/ghidra/12.0.4/libexec/support/analyzeHeadless
- no-args probe: RC=1, usage printed, no hang, no license prompt
- trivial analyze: `analyzeHeadless <projdir> trivial -import /usr/bin/true -overwrite -analysisTimeoutPerFile 120` RC=0
  - IMPORTING file:///usr/bin/true, Loader Mac OS X Mach-O, lang x86:LE:64:default:gcc
  - ANALYZING all memory and code, Analysis succeeded, Save succeeded, Import succeeded
- note: project_location dir must pre-exist (else FileNotFoundException Directory not found)
- note: macOS has no `timeout(1)`; using python3 subprocess timeout wrapper (60-280s per call)
- java: openjdk 25.0.2 Temurin LTS; python3 3.14.6
- verdict step 1: NOT BLOCKED. Proceeding to step 2.

## Next
- read 03 full (windows), 02 lines 1-1001 (windows), 10 ONE window 133+166
- acquire symbolized libcompression per 03, re-derive Msh TEXT bounds via nm
- headless-analyze, dump funcs via postScript, SIMD census, diff vs baseline
