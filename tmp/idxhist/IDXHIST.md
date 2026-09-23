# IDXHIST.md — table-index histogram logging (TBL D1–D3)

Target host: macOS 27.0 26A428, dyld cache arm64e, slide 0x4bbc000 [MEASURED].
Target sim (orientation): iOS 27.0 24A434 sim cache, extracted 6377472 B sha256 010fdddf…75ae3, 654 syms [MEASURED: own extraction, matches TBL.md].
Method: own harness in-process, lldb log-only auto-continue breakpoints (Python counters, no per-hit I/O) + read watchpoints (4B, stop-log-continue in handler). No DTrace/Frida. Corpora: 244 cases (degenerate, runs, periodic 3/4/8/16/64, alpha 2/4/16/256, planted D×L 17×13, bigD 256K/1M/4M/16M, sel 0/1/5/9) + 4×1M per-selector. All round-trip ok=1, fail=0 [MEASURED].

## 1. Host sites (file VMAs, unslid) [SYMBOL+MEASURED]

Decode msh_decode_buffer file 0x191751be0 (rt 0x19630dbe0):
- A-T3 0x191752698 (+2744) w23; A-T1 0x1917526a4 (+2756) w23; A-T2 0x1917526c8 (+2792) w23.
- B-T3 0x1917527e4 (+3076) w23; B-T1 0x1917527f0 (+3088) w23; B-T2 0x191752814 (+3124) w23.
- Guards: cmp #15 above triple, cmp #7 gates T2, cmp #3 bytewise path [MEASURED immediates]. Order T3,T1,T2 both sites.
Encode msh_encode_buffer file 0x191752b40:
- T4-1 0x19175306c (+1324) w9; T4-2 0x191753328 (+2024) w9; T4-3 0x191753e00 (+4800) w9;
  T4-4 0x1917540bc (+5500) w9; T4-5 0x1917542e8 (+6056) w12; T4-6 0x1917543dc (+6300) w11.
- Clamp min(w,6): cmp #6 + mov #6 + csel lo at all 6 [MEASURED].
Tables file: T1 0x1917acbbc, T2 0x1917acbcc, T3 0x1917acbdc, T4 0x1917acc24 [SYMBOL+MEASURED].
Dead trio file: D3a 0x1917acbb8 (T1-4), D3b 0x1917acbec (T3+16), D3c 0x1917acc20 (T4-4) [MEASURED addrs].
Sim cross-check (TBL.md §3, allowed): A-T3 0x25d2a0a14, A-T1 0x25d2a0a20, A-T2 0x25d2a0a40; B-T3 0x25d2a0b80, B-T1 0x25d2a0b8c, B-T2 0x25d2a0bac; T4 0x25d2a18b8/1b58/2638/28d8/2afc/2bdc. Structure identical (order, guards, clamp) [SYMBOL+MEASURED].

## 2. Table bytes (host runtime reads) [MEASURED]

- T1 16B: 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e (0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30). All <32.
- T2 16B: 00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f. Low-8 [0,5,6,6,8,5,6,7]; high-8 identity 8..15.
- T3 head 16B: 00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f. T3[8]=0x10=16 (anomaly CONFIRM).
- T4 7×u32: 0,0,0,4096,65536,1048576,2147483648. No 2^24.
- D3a 4B: u32 1 (9th one). Head 32B @T1-36: 8×u32 1.
- D3b 4B: u32 0. Flush 16B @T3+20: u32 [0,1,2,3]. Encode 32B @T3+36: 8×u32 1.
- D3c 4B: u32 1 (9th one).

## 3. D1 histograms (244-case full run) [MEASURED]

Decode (w23):
- A-T3 n=1033: 1:74 2:20 3:32 4:21 5:46 6:54 7:58 8:72 9:84 10:93 11:85 12:109 13:67 14:112 15:106. Missing 0.
- A-T1 n=1033: identical to A-T3 (same x23, same counts).
- A-T2 n=305: 1:74 2:20 3:32 4:21 5:46 6:54 7:58. Equals A-T3 1..7 exactly. Missing 0, ≥8 zero.
- B-T3 n=6: 1:3 3:1 4:1 8:1.
- B-T1 n=6: identical to B-T3.
- B-T2 n=5: 1:3 3:1 4:1. Equals B-T3 ≤7 (excludes 8:1). ≥8 zero.
- Combined T3/T1 n=1039: 1..15 all present, 0 zero. Combined T2 n=310: 1..7 all present, 0 zero, ≥8 zero.
Encode T4 (index reg per site):
- T4-1 n=20575: 3:19370 4:1202 5:3. (Reruns: 20532, 20522; ranges stable, counts ±0.3% — logger artifact, outputs deterministic; see §6.)
- T4-2 n=5426: 5:3911 6:1515.
- T4-3 n=690: 3:682 4:8.
- T4-4 n=0 (full run; fires at sel9-1M, see §4).
- T4-5 n=10: 3:10.
- T4-6 n=0 (full run; fires at sel9-1M, see §4).
- Full-run T4 combined n=26701: 3,4,5,6 only. 0,1,2 zero.

## 4. Per-selector T4 split (1M planted input) [MEASURED]

- sel0 (level 0): all T4 zero, all decode zero. (No matches.)
- sel1 (level 1): all T4 zero. Decode A n=5 (1:5), B zero.
- sel5: T4-1 3:12470 4:181 (n=12651); T4-2 5:77 (n=77); T4-3/4/5/6 zero. Decode A n=47 (1..15 all, 8:5), A-T2 n=24 (1..7), B zero.
- sel9: T4-3 3:12655 4:189 (n=12844); T4-4 5:261 6:2 (n=263); T4-5 3:202 4:4 (n=206); T4-6 5:3 (n=3); T4-1/2 zero. Decode A n=48 (1..15 all, 8:5), A-T2 n=24 (1..7), B zero.
- Verdict: T4-1/2 = level-5 path; T4-3/4/5/6 = level-9 path; level 0/1 never touch T4 (on tested inputs) [INFERRED-strong]. Chain: site sets disjoint by selector across 1M runs + full-run majority-sel5 matches T4-1/2 dominance.
- All 6 T4 sites proven live (T4-6 n=3 minimal but fires) [MEASURED].
- T4 global across all runs (52k+ hits): 3,4,5,6 only. 0,1,2 zero everywhere.

## 5. D2/D3 verdicts

- D2a T3 index 8: HITS. A-T3 8:72 + B-T3 8:1 + sel5 8:5 + sel9 8:5 = 83 total [MEASURED]. T3[8]=16 [MEASURED]. Value 16 live [INFERRED-strong]. Chain: x23=8 passes #15 guard + 1B ldrb at 4 sites (A-T3,B-T3 host + 2 sim per TBL) + table byte 16. WHY-16 semantic stays OPEN (TBL D4).
- D2b T2 ≥8: NEVER. 310 + 5 + 24 + 24 = 363 T2 hits across all runs, max 7, zero ≥8 [MEASURED]. T2[8..15] dead CONFIRM [INFERRED-strong]. Chain: #7 guard at 4 sites (2 host + 2 sim) + zero dynamic ≥8 in 363 hits + high-8 identity tail + no other T2 refs (TBL). Refines VERDICT1 (low-8 live, high-8 dead).
- D1 T1/T3 0..15: OBSERVED 1..15 (1039+95 hits, all of 1..15, 0 zero) [MEASURED]. Static allows 0 (b.hi #15). 0 never emitted — OPEN (see §6). T2 ≤7 CONFIRM (363 hits, max 7) [MEASURED+INFERRED-strong]. T4 0..6: OBSERVED 3..6 (52k hits), 0,1,2 zero [MEASURED]. Static allows 0..6 (clamp). 0,1,2 never emitted — OPEN (see §6); values all 0 so behaviorally moot.
- D3 dead trio: ZERO HITS. wpstops=0 across 244-case full + 4×1M sel (all with 3 dead WPs armed) [MEASURED]. Positive control CTRL-T1 (T1[0..3]) fires 130 times in full run, exactly matching T1 index 0..3 reads (A-T1 1..3: 126 + B-T1 1,3: 4 = 130) [MEASURED]. Smoke: dead 0, ctrl 1 (pc decode+3092, after B-T1 ldrb) [MEASURED]. Dead CONFIRM all three [INFERRED-strong]. Chain: zero reads in 248+ inputs incl 16M + control proves mechanism + no adrp covers gaps (TBL static + host mirrors).

## 6. Unresolved / OPEN

- U1 x23=0: zero hits in 1134 T3/T1 reads. Guard allows. Encoder never emits? Needs parser analysis (out of scope). No behavioral impact identified.
- U2 T4 0,1,2: zero hits in 52k+ reads (levels 5/9). Clamp allows. Formula (rbit/clz/lsr/add-8) may floor at 3; all three entries value 0 so liveness has no observable effect. Note as spec caveat.
- U3 B-site sample n=6 (full run only; sel 1M runs B zero). Range 1,3,4,8 demonstrates ≤7 for T2 and 8-live for T3 but not full 1..15 at B. A-site (n=1033+) covers full range with identical guards/tables. Trigger for B vs A unknown (rare path, 0.6%).
- U4 T4-1 count ±0.3% across runs (20575/20532/20522); ranges stable; outputs byte-deterministic (hash match ×3). Cause OPEN (likely logger sampling under 20k-hit burst). Does not affect range verdicts.
- U5 level-1 T4 zero (1M test): single input; not proven for all inputs. Level-0 zero expected (no matches).

## Evidence files (this dir only)

probe_idx.c (244 cases), probe_sel.c, probe_host.c, det.c, idxhist_lldb.py, run_idx.lldb, run_ctrl.lldb, run_sel.lldb, full.log, full2.log, ctrl_full.log, sel_0xE0*.log, decode/encode/flush.host.txt (transient disasm, delete at track end per R3.45). IDXHIST.md is orientation (addrs/targets/widths/values/histograms) — no disassembly pasted, no control flow transcribed, per 03 §8/R3.47.
