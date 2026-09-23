# encperf2 CLEANROOM LOG (trigger-isolation probe, L9-vs-L5)

Side: SPEC-side black-box (own measurements only).
Session: 2026-09-16 encperf2 probe.

INPUTS CONSULTED (exhaustive):
- /Users/mrowlinson/Projects/LZMESH/KICKOFF-CLEANROOM.md (offset1 limit200, read_file)
- /Users/mrowlinson/Projects/LZMESH/docs/03-clean-room-re.md (offset1/501/1001 windows, read_file)
- /Users/mrowlinson/Projects/LZMESH/docs/02-format-spec.md (offset1 limit500 + offset501 limit501 = lines 1-1001, read_file)
- /Users/mrowlinson/Projects/LZMESH/docs/10-provenance-and-licensing.md (ONE window offset133 limit166 ONLY, read_file)
- /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encperf/ENCPERF.md (offset1 limit500 + offset501 limit500, read_file)
- Files created by this probe under tmp/encperf2/ (own work)
- Apple system dylib at runtime via dlopen(/usr/lib/libcompression.dylib) (black-box oracle, no code read)

INPUTS EXPLICITLY NOT CONSULTED:
- No other LZMESH docs (00,01,04-09,11, Part B of 02 beyond line 1001, any other 10 window)
- No search/grep/rg over LZMESH docs (zero search calls this session)
- No sibling files under tmp/encperf/ except ENCPERF.md (no .c, no .py, no .csv, no logs, no inputs, no outputs)
- No third-party reimplementation, no porting-track transcript, no research/ tree
- No disassembly, no decompiler, no nm/otool/objdump/strings on Apple binary
- No Apple docs beyond what is quoted inside the allowed windows

METHOD: black-box compression_encode_buffer via own dlopen CLI harness built here.
Dylib: /usr/lib/libcompression.dylib (from ENCPERF.md line 11).
Selectors: 0xE05 (L5), 0xE09 (L9) only. Timing: clock_gettime min/med/mean/max.
Container walk: own walk2.py written from S2 grammar in allowed 02 window (tag 00/01/FF, u32le ds, u16le offs, 10B footer).
Token forensics: own tchan.py written from S3 grammar in allowed 02 window (no other source).

OUTPUTS: tmp/encperf2/ only. No commits.

CHECKPOINTS: cp0 (this file + wall-reads done) -> cp1 (harness built) -> cp2 (anchors repro) -> cp3 (size sweep) -> cp4 (content sweep) -> cp5 (bisect) -> cp6 (forensics) -> cp7 (ENCPERF2.md final).
