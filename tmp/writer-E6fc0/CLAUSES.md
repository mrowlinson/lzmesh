# writer-E6fc0 — tmpaudit evidence commit (TMPAUE)

Sole-writer lease: subagent_status not_found => no peer writers. Holds until done.
Reads used (allow-list only): KICKOFF full; 03 full (1200L); 02 L1-1001; 10 ONE window L133-298;
TMPAUDIT.md full (435L); FINDINGS tail L4969-5028 (tail max CR-1247 pre-written). Zero other contact.
New CRs: CR-1248..CR-1251 (strict continue).

## CR-1248 (a) inventory verdict
CR-1248 [MEASURED] inventory verdict TMP-AUDIT-COMPLETE. 318 top entries = 317 dirs + .DS_Store. du -sh 17G. files 62707->62718 drift. dirs 2931. symlinks 0 all depths. tmp/re absent => R3.51 re/-delete N/A here. artifact tmp/tmpaudit/TMPAUDIT.md:6-19.
- snapshot 2026-09-17 track ACTIVE: top entries 315->317 (+wallaudit +writer-E6fba U2-DONE), u11closer 1428->1592KB between scans; values floor not ceiling; re-snapshot du + magic scan before any delete (U3).
- scope cleanroom tmp/ only; tmpaudit/ excluded from all counts; audit only, coordinator deletes, zero deletes done here.

## CR-1249 (b) keep/delete table summary
CR-1249 [MEASURED] keep/delete table summary 318 rows. evidence KEEP ~4.4GB; binaries DELETE/strip ~12.32GB; decomp-zone DELETE ~66MB; pyc sweep 1.8MB. artifact tmp/tmpaudit/TMPAUDIT.md:21-44,114-435.
- ev_src 8251 files 140MB (md/txt/log/csv/json/c/h/py/sh). ev_data 38644 files 3.50GB (bin/dat/out/enc/dec/lzmesh probe vectors). other-evidence 14045 files ~747MB (.lz 261MB, .in/.e05/.e09, corpus fixtures, logs).
- binary 1219 files 12.32GB: Mach-O 690 = 429 non-dSYM (41 Apple/own dylibs ~157MB + ~384 harness binaries + .o) + 261 dSYM DWARF files (261 dirs 783 files ~3MB); IPSW 11.46GB arm64e; 3 DMG 232MB each; rdsk.bin 232MB gapfollowup carve-out; files >10MB 96 (IPSW 11744MB, 232MB x4, symwidth 68MB, freshfrac4B 64/64/32/32 + 16MB x6, rest 16MB probe vectors).
- decomp-zone 406 files 66MB pseudo-C + Ghidra DBs + co-located (DELETE whole dirs); archive 0. pyc/__pycache__ 153 files 1.8MB regenerable global sweep.
- rollup: DELETE whole 6 dirs + 12 empty + .DS_Store = 19 entries ~12.0GB. STRIP-BIN in place 206 dirs ~390MB + rdsk 232MB (evidence stays). KEEP pure 93 dirs (+pyc sweep). post-cleanup ~4.4GB retained, ~12.6GB freed.

## CR-1250 (c) deletion plan record-only
CR-1250 [MEASURED+INFERRED] deletion plan record-only coordinator-executes in-order. artifact tmp/tmpaudit/TMPAUDIT.md:45-96.
- preconditions: track ended; findings transcribed (dylib sha256 + provenance R3.10, table hex R3.20); re-run symlink check; tmpaudit/ last per coordinator (U6); wallaudit/ + agent-active dirs confirm idle (U1).
- step1 whole-dir DELETE (big redist + decomp-zone), test -L guard each: arm64e decompcov decompcov2 decompcov3 ghidradec ghidraprep. record IPSW/dylib sha256 BEFORE (arm64e 12.2GB gone = re-download); decomp-zone only after clauses transcribed R3.51.
- step2 rmdir 12 empties (refuses if non-empty): ceilingsrc7 ceilingsrc9 changedgeA compraw12 consistency consistencyB1 freshfrac4 gapf4l9 lazypen specinv suffixlane2 term; rm -f .DS_Store.
- step3 strip Apple redist in kept dirs: find -name '*.dylib|*.dmg|*.rdsk.bin' -delete (41 dylibs + 1 dmg + 1 rdsk.bin).
- step4 strip built binaries + debug: delete *.dSYM dirs, *.o/*.a, stage6build/build/; magic-scan delete non-dSYM Mach-O by magic bytes NOT name (names collide with sources); rebuildable from kept sources R3.34.
- step5 regenerable junk: __pycache__ + *.pyc sweep.
- post-checks: symlinks 0; Mach-O 0; *.dylib|*.dmg|*.dSYM 0; evidence MD count unchanged; du ~4.4GB. safety: no rm -rf without test -L; never touch evidence exts (md/txt/log/csv/json/c/h/py/sh + probe data bin/lz/in/e0*/out/dec).

## CR-1251 (d) port-harness/provenance MUSTs
CR-1251 [INFERRED from CR-1248..CR-1250 + R3.34/R3.45/R3.50/R3.51] port-harness/provenance MUSTs evidence-retention rule.
- port MUST rebuild harnesses from kept sources in-repo, never carry binaries between sessions (R3.34) => steps 3-4 strip lawful, sources retained.
- harness MUST re-run symlink + magic scans at exec (drift U3), record sha256 before delete, run post-checks; tmp/ evidence MDs/logs/vectors/fixtures MUST survive (~4.4GB); disasm TEXT logs kept tmp-only never committed (huffsrc/decomp_*.txt, pal-enc-disasm, full-dis, t1src, otool/objdump/lldb dumps) pending coordinator U4-confirm.
- provenance MUSTs: no decomp output committed R3.45; Apple binaries never committed/published, sha256 + provenance metadata only R3.50; scratch cleaned at track end with test -L per entry R3.51; tmp/re absent => re/-cleanup N/A.
- unresolved carried: U1 wallaudit owner/idle-confirm; U3 re-snapshot at exec; U4 scattered-disasm-logs keep-vs-delete coordinator call; U5 4.4GB full-retain flag if disk pressure; U6 tmpaudit/ keep-or-delete coordinator call; U2 DONE writer-E6fba KEEP.
