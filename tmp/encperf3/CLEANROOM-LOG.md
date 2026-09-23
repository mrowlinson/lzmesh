# CLEANROOM-LOG (encperf3 probe track)

## Session 2026-09-16 · side: SPEC-cleanroom-re (probe)
- agent: Muse Code, fresh subagent, no prior transcript
- task: trigger-formalizer probe encperf3 (exact T1/T2 forms + port decision)
- INPUTS CONSULTED (exhaustive):
  - /Users/mrowlinson/Projects/LZMESH/KICKOFF-CLEANROOM.md (offset 1 limit 500, read_file)
  - /Users/mrowlinson/Projects/LZMESH/docs/03-clean-room-re.md (full, 2 windows offset 1/601, read_file)
  - /Users/mrowlinson/Projects/LZMESH/docs/02-format-spec.md lines 1-1001 ONLY (2 windows offset 1/501, read_file)
  - /Users/mrowlinson/Projects/LZMESH/docs/10-provenance-and-licensing.md ONE WINDOW offset 133 limit 166 ONLY (read_file, never reopened)
  - /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encperf2/ENCPERF2.md (full, 1 window, read_file)
  - files created this session under tmp/encperf3/ (own harness/decoder/logs)
  - Apple /usr/lib/libcompression.dylib via dlopen + compression_encode_buffer (black-box oracle; no code read)
- INPUTS EXPLICITLY NOT CONSULTED: every other LZMESH doc/chapter (00,01,04-09,11, Part B of 02), any third-party reimplementation, any porting-track transcript/note/summary, any sibling tool/input/output (encperf2 ep2.c/walk2/hdec/inputs/out), any disassembly/symbols/decompiler, any system header read by hand (compiler only).
- WALL CONTACT: none. No search/grep/rg over LZMESH docs (zero muse.search calls). No second window on docs/10. No reads outside allow-list. No forbidden contact -> no STOP triggered.
- OUTPUTS: tmp/encperf3/ENCPERF3.md + matrices/*.csv + logs/*.log + tools (ep3.c, walk3.py, hdec3.py, diff_tok3.py, run3.py) + inputs/out. No commits.
- CODE EMITTED: probe harness + decoder (own clean-room implementations from allowed spec windows; not wall-crossing spec prose; stays in tmp/).
