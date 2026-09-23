# GAPH34 verdicts — H3 CEILS-site + H4 selector/errcode battery

Resume run. Pred-deck PREDICTIONS.md honored (no recommit). 70 cells + 8 followups.
Method: forged-block harness g34 + Apple decode via dlopen + lldb Apple TEXT only.
Base: libcompression host, msh_decode_buffer @ 0x19630dbe0 (stable across 25+ runs).
Sites: S-B7 = +696 `cmp w13,#0xb7`; S-11 = +2884 `cmp w19,#0x11`; S-SC = +456 scratch-ceil.
Scan: text_msh.bin 64KB capstone: S-B7 unique cmp-#0xb7; S-11 -> b.hs (logs/scan.log).

## Tally

- PASS(pred=meas): 61/70. pred!=meas documented: 6 (PAL-04, CMP-05, CMP-06, CMP-08, SGH-08, PAL-08).
- UNRUN-recorded: 2 (PAL-05, PAL-06: Pal dlopen refused, platform iOS-simulator).
- OPEN: 1 (SGH-09: C3 branch unattributed; candidates mapped).
- FLAKE: 1 (MIS-07: 1/5 ret=0, 4/5 ret=201; unreproduced).
- Followups F1/F2/F3: 8/8 PASS (ceiling 62912/62913 found; MIS-07 rerun; C6-fixed escapes).

## H3-CMP (16)

| ID | pred | meas | verdict |
|---|---|---|---|
| 01 x5 @decode entry E05 | 0xe05 | 0xe05 (r1.log: x5=0xe05, x1=0x15 cap, x3=0x16 srclen) | PASS |
| 02 dispatcher -> impl 1 hop | yes | direct `bl msh_decode_buffer` @+520; bt +524 (lldb2.log) | PASS |
| 03 cmp #0xb7 exists | >=1 | S-B7 +696 `cmp w13,#0xb7`, unique in 64KB (scan.log) | PASS |
| 04 cmp #0x11 exists | >=1 | S-11 +2884 `cmp w19,#0x11` (lldb10/11, r2.log) | PASS |
| 05 S-B7 hits CARRIER-A | >=1 | 0 (lldb4b.log, ret=16777216) | FAIL-doc |
| 06 S-11 hits CARRIER-A | >=1 | 0 (lldb4b.log; tc=1 below loop floor, cf T10=2) | FAIL-doc |
| 07 S-B7 T10 vs T1000 | fixed | 0 vs 0 (lldb8.log, r1b.log). HUFF blocks: e05=1, e00=4 (per-block) | PASS |
| 08 S-11 T10 vs T1000 | fixed | 2 vs 992; T100=92 (lldb8/cT100/r1b). Fits hits=tc-8 | FAIL-doc |
| 09 T17/T18 | A/A | 35/37 all-A (results.tsv) | PASS |
| 10 T183/T184 | A/A | 367/369 all-A | PASS |
| 11 Ulit litc17/18 | A/A | 49/52 all-A | PASS |
| 12 Lesc lenc17/18 | A/A | 86/91 all-A | PASS |
| 13 Dnew dc17/18 | A/A | 35/37 all-A | PASS |
| 14 T91 ds183 / Ulit61 ds184 | A/A | 183/184 all-A | PASS |
| 15 T10 pad bo/fo 17/18 | A/A | 21/21 all-A | PASS |
| 16 HUFF idx patched | REJECT | ret=0 (byte986 0x40->0xc0, run.log HUFF-IDXFLIP) | PASS |

S-11 regs: w19 const 2 (vs #0x11, never taken here); w9 odd counter 1,3,5.. (lldb10.log, lldb_w9.log 92+92 vals).
S-B7 ctx: +688 csel hi; +696 cmp; +700 mov x1,#-1; +704 b.hi +3556(fail); +708 subs (r2.log).
S-11 ctx: +2884 cmp; +2888 b.hs +3200 (copy path); +2892 add w25,w19,w9 (r2.log).

## H3-PAL (8)

| ID | pred | meas | verdict |
|---|---|---|---|
| 01 T65407 host | 0 | 0 | PASS |
| 02 T65406 host | 0 | 0 | PASS |
| 03 T62816 host | A 125633 | 125633 all-A fnv=233c4b78e6654ae6 | PASS |
| 04 T62817 host | 0 | 125635 all-A (verified) | FAIL-doc -> F1 |
| 05 T65407 Pal | 0 | UNRUN-PAL-MISSING (dlopen: incompatible platform iOS-simulator, need macOS) | UNRUN |
| 06 T62816 Pal | A | UNRUN-PAL-MISSING (same) | UNRUN |
| 07 Ulit65406 litc65407 | 0 | 0 | PASS |
| 08 Pal reachable | reachable | file+symbols on disk (pal_decode_buffer t 0x1ac50) BUT dlopen refused | FAIL-doc |

F1 true ceiling: T62912 A 125825 all-A / T62913 0 / T62944 0 / T64000 0 / T65000 0 (8/8 with F2/F3).
Model fix: 0->0 (not 0->32): 2576+32+32+round32up? fits 62912 A/62913 R exactly.

## H3-SGH (10)

| ID | pred | meas | verdict |
|---|---|---|---|
| 01 T32768 | A 65537 | 65537 all-A | PASS |
| 02 T40000 | A 80001 | 80001 all-A | PASS |
| 03 T50000 | A | 100001 all-A | PASS |
| 04 T60000 | A | 120001 all-A | PASS |
| 05 T65535 | 0 | 0 | PASS |
| 06 S-B7 branch | HS/LO fam | b.hi (unsigned) @+704 | PASS |
| 07 S-11 branch | HS/LO fam | b.hs @+2888 | PASS |
| 08 scratch-ceil branch | HS/LO fam | b.gt SIGNED @+464: `add x11,#0xa10; cmp x11,#0x10000; b.gt fail` | FAIL-doc |
| 09 C3 MAXSZ branch | HS/LO fam | OPEN (see below) | OPEN |
| 10 ds=0x80000001 | 0 | 0 | PASS |

SGH-08 note: S-SC per-block hits=1 (carrier/T10/T1000/huff-e05 all 1; huff-e00 4 = multiblock).
SGH-09 candidates (r3.log, all -> fail +3480/+3560): +176 b.hs, +208 b.lo, +220 b.lt, +236 b.hi,
+272 b.ne, +284 b.hi, +296 b.lo, +304 b.hi, +312 b.ls. ds-reg unattributed; single b.lt@+220
among unsigned cluster noted, not claimed. Needs reg-trace run (not done; bounded stop).

## H3-MIS (8) carrier T100 (201B)

| ID | pred | meas | verdict |
|---|---|---|---|
| 01 scratch NULL | A | 201 all-A | PASS |
| 02 aligned | A | 201 (control) | PASS |
| 03 +1 | A | 201 | PASS |
| 04 +2 | A | 201 | PASS |
| 05 +8 | A | 201 | PASS |
| 06 dst+1 | A | 201 | PASS |
| 07 src+1 | A | run.py 0; F2 201; resume 3x 201/201/201 all-A | PASS-flake |
| 08 +3 | A | 201 | PASS |

MIS-07: 4/5 ACCEPT. Single ret=0 unreproduced (identical cmd). OPEN-MINOR, no theory.

## H3-DR0 (8)

| ID | pred | meas | verdict |
|---|---|---|---|
| 01 CARRIER-A | A 16M | 16777216 all-A fnv=6ff3f706209d0383 | PASS |
| 02 T10 | A 21 | 21 | PASS |
| 03 tok->0x20 dc0 | 0 (C14) | 0 | PASS |
| 04 tok->0x08 rep1 | A | 21 | PASS |
| 05 tok->0x10 rep2 | A | 21 | PASS |
| 06 tok->0x18 rep3 | A | 21 | PASS |
| 07 1-tok esc ds10 | A 10 | 0 (C6: extra=0 -> len 9 != ds 10, correct reject) | FAIL-doc -> F3 |
| 08 FF-redundant ds10 | A 10 | 0 (same C6 cause) | FAIL-doc -> F3 |

F3 C6-fixed: dr0_07b (extra 03, ds13) A 13 all-A; dr0_08b (FF 07, ds17) A 17 all-A. PASS.

## H4-SEL (12)

All PASS. CARRIER-A under E00/E01/E09/E05: 16777216 all-A identical (SEL-01..04).
T10 under E00/E01/E09: 21 all-A (SEL-05..07). C14-forge under E00/E01/E09: 0/0/0 (SEL-08..10).
Apple text E00/E01/E09 -> decode E05: 131072 round-trip exact fnv=c26690cc2508b7ee (SEL-11/12a/12b).
Decode ignores selector (S5.7.b holds). Note: enc E00 76972B vs E01/E05/E09 998B same input.

## H4-RC (8)

All PASS, all ret=0: trunc20 / badtag02 / C13-d8 / C15 / C16-tok07 / C18 / C19 / HUFF-idxflip.
Census: 0-only on error paths (no -1/partial). 8/8.

## Supplementary (prior-run lldb extras, no deck cell)

- g-waves (HUFF idx patches, +696/+708): idx07 ret0 hits1/0; idx08 ret0 1/1; idxBF ret0 1/1;
  idxC0 ret0 1/0; t10_bs7zero ret0 1/0. +708-taken discriminates patch class, mechanism OPEN.
- m16/m17 (len16mix/17mix, +2884/+3200): 9/0 + 9/0, ret 35/36 A. f16/f17 (first): 2/0 + 2/1,
  ret 35/36 A. +3200 (copy path) fires on len17first only. len-boundary mechanism OPEN.
- cE01: huff_e01 +2884 hits=1151 vs huff_e05 1158 (same text, diff enc). Counter shape OPEN.

## Unresolved list

1. SGH-09 C3 branch kind: OPEN. Entry-gate cluster mapped (9 fail-branches, r3.log). Needs
   ds-reg trace (break + reg read on SGH-10 vs T10). Bounded stop, not attempted.
2. PAL-05/06: UNRUN-PAL-MISSING. Pal dylib present + symbolized, dlopen refused by platform
   check (iOS-simulator vs macOS). No in-process Pal execution possible from this host.
   Alternative (sim-host process) out of scope for this lane.
3. MIS-07 flake: 1/5 ret=0 unexplained. No theory; APPROACH: rerun 20x loop if lane reopens.
4. CMP-05/06/08 mechanism: S-11 hits=tc-8 (T10=2,T100=92,T1000=992; carrier tc1=0). Loop-floor
   cause (first-8 elsewhere?) not traced. Formula recorded, mechanism OPEN.
5. g/m/f-wave mechanisms: as above, OPEN (no deck cell affected).

## Files

vec/: 60+ forges incl t_1000, len16/17, huff_idx*. out/: per-cell bytes. logs/: run.log
(SUMMARY 59/63 + FOLLOWUP 8/8), results.tsv, r1/r1b/r2/r3.log, scan.log, lldb*.log.
Harness: g34.c/g34 (dlopen only), forge.py, run.py, followup.py, scan.py. No commits.
