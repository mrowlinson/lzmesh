# IDXHIST3.md — U3 remainder: full B-site sweep + 32-selector B-zero + A/B symmetry

Target host: macOS 27.0 26A428 arm64, dyld cache arm64e, slide 0x4bbc000 [MEASURED].
Cache image: /usr/lib/libcompression.dylib UUID C25CA2C2-8DE6-3DBB-A03F-B81A9A0DAF50
base 0x196303000 [MEASURED]. On-disk dylib absent (cache-only); dlopen resolves via dyld [MEASURED].
Harness addrs: enc 0x1963549d8 dec 0x1963095a4, dec_scratch 65536 enc_scratch 1388428 [MEASURED].
Decoder impl: msh_decode_buffer rt 0x19630dbe0 file 0x191751be0 size 0xe48 [MEASURED].
Dispatcher: 0xE00/01/05/09 all map to msh_decode_buffer (mask 0x223 = bits 0,1,5,9) [MEASURED].
Method: own dlopen CLI harness (idx3_probe.c, batch mode) + embedded-lldb sync API driver
(hist_mod.py: 10 address breakpoints, Python counters, no per-hit I/O) + read watchpoints via
same API for discovery/controls. No DTrace/Frida. No sibling source read. No disassembly pasted.
Triple PCs rediscovered independently via x23-load search (U1 clue): two identical blocks each
with cmp #15 + 2 ldrb + cmp #7 + ldrb + cmp #3, index in x23 [MEASURED].
Corpora (own, deterministic): FamA 71 + FamB 66 (degenerate, runs, periodic, alpha, planted DxL,
bigD) + sweep 17 (periods 1..17 @4096) + sel1M random A/B (4 each) + sel1M C (period64+noise+plants,
4) + sel1M D (alpha32+plants, 4) + tiny2 (3). All round-trip ok, all walks clean (see §1).
Reps: FamA/B hist x3 (identical), sweep per-file x1, sel C/D per-sel hist x4 (identical).
Ret codes: batch ok/fail + round enc_ret/dec_ret/match=1 throughout (ACCEPT); no stream REJECTS.

## 1. Controls + baselines [MEASURED]

- Slide: base 0x196303000 - file 0x191747000 (03 §4.2) = 0x4bbc000, matches IDXHIST2 [MEASURED].
- Rebuild: harness clean-rebuilt from source before sel retest (rm + clang); scratch + addrs
  identical after rebuild (65536/1388428, enc/dec addrs match) [MEASURED].
- Baselines: batch A ok=71 fail=0, B ok=66 fail=0, sweep ok=17 fail=0 [MEASURED].
- Walks: A clean=71/71, B 66/66, tiny 3/3, sweep 17/17, sel C/D per-sel 32/32 clean [MEASURED].
- Determinism: FamA x3 / FamB x3 / sel x4 bit-identical hist totals; 3-sample hashes match
  (per16_4096 7c271e74...x3, C0 34362bba...x3) [MEASURED].
- Sel rounds (ret+bytes, all match=1): C E00 ~795K E01 ~1500 E05/E09 ~1300; D E00 ~656K
  E01 ~656K E05 ~682K E09 ~685K [MEASURED]. D shows E00 best (input-specific, cf IDXHIST2 note).
- WP positive control: API watch on encode input hits 1000 (cap) over 9 PCs [MEASURED].
  Named Msh tables (rep_distance 0x196368bbc etc.) read-zero during t1/t3 rounds [MEASURED].
- Triple validation (tiny2, own 3 files): A_T3=13 (2,3,4,5,6,8,10,13), A_T2=10 (excl 8,10,13),
  B_c15=1 (16:1, blocked) [MEASURED]. Structure matches IDXHIST2 (A common, B rare n=1,
  T2 excludes >=8). PCs CONFIRMED.

Triple PCs (rt/file): A_c15 0x19630e688/0x191752688, A_T3 0x19630e698/0x191752698,
A_T1 0x19630e6a4/0x1917526a4, A_c7 0x19630e6b8/0x1917526b8, A_T2 0x19630e6c8/0x1917526c8,
B_c15 0x19630e7d4/0x1917527d4, B_T3 0x19630e7e4/0x1917527e4, B_T1 0x19630e7f0/0x1917527f0,
B_c7 0x19630e804/0x191752804, B_T2 0x19630e814/0x191752814 [MEASURED].

## 2. (a) Full 1..15 sweep AT B (n=19 family) [MEASURED]

FamA x3: B_c15=28 B_T3=19 B_T1=19 B_c7=19 B_T2=16 each, identical reps.
FamB x3: B_c15=25 B_T3=19 B_T1=19 B_c7=19 B_T2=16 each, identical reps.
FamA B_c15: 1:7 2:3 3:3 4:3 8:3 16:3 64:3 60000:3. B_T3: 1:7 2:3 3:3 4:3 8:3.
FamB B_c15: 1:7 2:3 3:3 4:3 8:3 16:3 64:3. B_T3 same 1,2,3,4,8.
B_T2 both: 1:7 2:3 3:3 4:3 (excludes 8). 8-live-T3 / <=7-T2 HOLDS in n=19 family.
Trigger found (black-box correlation): B index = content period. Runs give 1:7, per2/3/4/8
give 2:3/3:3/4:3/8:3, per16/64 give blocked 16:3/64:3, bigD dist-60000 gives blocked 60000:3.

Sweep (periods 1..17 @4096, per-file x1, batch ok=1 fail=0 each, walks 17/17 clean):
- p=1..15: B_c15=1 (p:1), B_T3=1 (p:1), B_T1=1, B_c7=1. B_T2=1 for p=1..7, =0 for p=8..15.
- p=16,17: B_c15=1 (16:1/17:1), B_T3=0 B_T1=0 B_c7=0 B_T2=0 (guard blocks).
- A-site all zero on all 17 sweep files (A_c15=0).
- Index 0: zero everywhere (never emitted at B; sweep + FamA/B combined).

Verdict: CLOSE (full 1..15 live at B-T3/B-T1; T2 live 1..7 dead 8..15; 15 ACCEPT / 16 REJECT
sharp at B; 8-live-T3/<=7-T2 holds). Ret ACCEPT (17/17 ok, match=1). Bytes: B_T3 15 reads
(1/file), B_T2 7 reads; FamA/B B_T3 19+19.

## 3. (b) 32-selector B-zero retest (walk-clean rebuilds) [MEASURED]

Rebuild + walks 32/32 clean before retest (see §1). 32 hist runs (C/D x E00/01/05/09 x4),
all reps identical within cell.

Sel C (period64 base): E00 all-zero (A_c15=0 B_c15=0). E01 A_c15=2421 A_T3=0, B_c15=4 (64:4)
B_T3=0. E05/E09 A_c15=2294 A_T3=0 (min 36), B_c15=4 (64:4) B_T3=0.
Sel D (alpha32): E00 all-zero. E01 A_c15=234 A_T3=93 (1:93) A_T2=93, B_c15=0 B_T3=0.
E05/E09 B-only x4: B_c15=0 B_T3=0 B_T1=0 B_c7=0 B_T2=0 each, identical reps (B never reached).
Note: D E05/E09 run B-only (5 PCs) — full-10 too slow under hot A_c15 (8+ min/run, killed);
B-zero needs no A data. A_c7=A_T3 everywhere observed (c7 reached iff #15 passes), so c7
counts are redundant by construction.

Verdict: CONFIRM (B READS zero in all 32 runs: B_T3=B_T1=B_T2=0; B guard reached only on C
E01/05/09 as blocked 64:4; D never reaches B at any sel). E00 no triple activity at either
site. Ret ACCEPT (4/4 ok each run, match=1). Bytes §1 + sel_rounds.log.

## 4. (c) A-vs-B symmetry (same sweep at A) [MEASURED]

Sweep files at A: A_c15=0 on all 17 (pure-periodic streams take B path exclusively).
FamA x3: A_T3=359 = 1:20 2:7 3:23 4:16 5:23 6:36 7:28 8:26 9:23 10:24 11:29 12:28 13:33
14:22 15:21 (1..15 ALL live, 0:0). A_T1 identical. A_T2=153 = 1..7 (excludes 8..15).
FamB x3: A_T3=348 = 1..15 all live (1:3 ... 15:20). A_T2=116 = 1..7.
A_c15 FamA=9932 FamB=7734 (mostly >15 blocked; T3 = <=15 subset). T3=T1=c7 identical
everywhere (both sites); T2 = <=7 subset everywhere (both sites).

Verdict: SAME RULE (8-live-T3/<=7-T2 + 15/16 edge holds at A and B; T3=T1 always).
Different trigger: A common multi-index path (zero on pure-periodic), B rare single-index
path (period-locked on pure-periodic, 1 hit/file). Ret ACCEPT. Bytes above.

## 5. Verdict matrix (cell: verdict + ret + bytes)

| Cell | Verdict | Ret | Bytes |
|---|---|---|---|
| (a) B 1..15 sweep | CLOSE (T3 1..15 live, T2 1..7) | ACCEPT | sweep 15x1 + Fam 19+19 |
| (a) B 8-rule | HOLDS (8:3 Fam, 8:1 sweep; T2 excl) | ACCEPT | T2 0 for >=8 |
| (a) B 15/16 edge | CONFIRM (15 live, 16/17 blocked) | ACCEPT | B_c15 16:1/17:1, T3 0 |
| (b) sel B-zero | CONFIRM (reads 0 in 32/32) | ACCEPT | B_T3=0 x32; C c15 64:4 blocked |
| (c) A/B symmetry | SAME RULE, different trigger | ACCEPT | A_T3 1..15 x2 fam |

## 6. Unresolved

- D E05/E09 A-site dists: not collected (B-only runs; full-10 too slow under hot A_c15).
  Not needed for B-zero or symmetry (FamA/B cover A); open if A-on-D needed later.
- B trigger mechanism (why pure-periodic takes B, mixed takes A): observed + correlated,
  internal branch condition not derived (out of probe scope; needs static).
- Index derivation (why index=period): black-box correlation only, not proven causal.

## Evidence files (this dir only)

idx3_probe.c, idx3_probe (rebuilt), hist_mod.py, wp_mod.py, wp_api.py, gen3.py, gen_sweep.py,
walk.py, walk_sel.py, run_baseline.py, run_sweep.py, manifest*.txt, corpA/B/, sweep/,
sel1M_*/ tiny2/, enc*/, hist_*.txt (Fam x6, sweep x17, sel Cx16 + Dx16), *_run.log
(raw lldb), CHECKPOINT-00.md, env/scratch/baseline/sel_rounds/walk logs. No disassembly pasted
above; raw lldb disasm stays in lldb_*_dis.log scratch here.
