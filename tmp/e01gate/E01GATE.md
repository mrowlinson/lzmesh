# E01GATE — two-gate chooser validation (prediction-first, 55 cells)
Verdict: TWO-GATE-CONFIRMED (55/55 gate decisions; 61/61 flushes; 43/43 T2-present + 12 correctly-absent).
Deck-exact (every byte/reg/hit): 36/55. All 19 non-exact cells miss ONLY on auxiliary details
(split thresholds, fo values, pre-S0 reject, n=0 path) — zero misses in gate scope. Miss catalog §6.

Model (from E01SRC.md, under test): level dispatch plain cmp w5 (no score); TIER-1 per-block
COMP iff D>fo (Flush+2180 b.le); TIER-2 whole-input keep iff outpos<=n pre-ff (Enc+7828 b.ls).

## 1. method (own tools only)
- harness: gate_probe.c (own, dlopen /usr/lib/libcompression.dylib, dlsym encode/decode). no -lcompression link.
- corpora (own, deck-defined): Z(n)=0x41*n; R(n)=xorshift64* seed 9E3779B97F4A7C15 low bytes.
- lldb TEXT-only: pattern-find 5 sites from E01SRC bytes in __text (414668 B const, ASLR slid);
  11 auto-continue bps w/ reg logging; landing-pad hits observed (never computed). no image lookup cmds,
  no nm/otool/xxd, no const/data reads. (lldb self-annotated msh_encode_buffer/MshEncoderFlush+offsets.)
- deck: PREDICTIONS.md sealed BEFORE probes (55 cells). transcripts: sweep_all.log (black-box),
  lldb_cell_<id>.log x55, lldb_hitsum.log, gate_score.log.

## 2. gate rules — all confirmed
- T1: outcome == COMP iff D>fo in ALL 61 flushes (T1COMP/T1RAW pads). boundary D==fo->RAW (A05 12v12).
- T2: veto (T2RAW hit) iff outpos>n in ALL 43 T2-cells; T2RAW==0 in all 25 keep-cells; T2 absent (x0)
  exactly in 12 invalid-level cells. outpos exact pre-ff (22; 26; 39..43; 48; 105; 1005; 50015; 200025; 6; 0).
- dispatch: valid {0,1,5,9} route L0/L1/L5/L9 (w5 logged, L0/L1 heads hit); invalid {2,3,4,6,7,8,10..15}
  enc=0. no score anywhere: E00-vs-E01 same gates, same fo/outpos on Z (parse-path only: E00 li==D tok C0
  vs E01 li==1 tok 07 at same (D,12)/(22,n)).
- invariants: Fpre w10=0x2156c in 61/61 flushes (pre-check dead); Fneg1 x0 everywhere (55/55);
  MOK 43/43 decodable (12 fail N/A); walkok+termok 55/55 succ; sumD==n 43/43.

## 3. refinements (new, measured)
- R1 T2keep (+7932) = common ff-append tail: hits on BOTH keep path AND veto path (after fallback
  memcpy). veto ⟺ T2RAW>=1 (not T2keep==0). E01SRC "->keep" rows = T2RAW==0 cases. recheck: all 18 veto
  cells T2RAW>=1+T2keep>=1; all 25 keep cells T2RAW==0+T2keep>=1.
- R2 DISP/L0 at per-block loop top: DISP x k blocks (A x2, C05/06 x3, C07/08 x5), not x1/encode.
  T2cmp x1 always (whole-input). Fpre/T1cmp x k.
- R3 invalid levels rejected BEFORE S0: DISP x0 on all 12 fail cells (deck said DISP-hit-then-fail).
  S0 +600/+624 fail branches not exercised; real gate upstream (site unmapped, §7).
- R4 n=0 path: DISP x0, T1 x0, but T2cmp (0,0)->keep HIT (deck said no T2). size-0 = outpos0<=0 keep + ff,
  shares T2 tail. n=1: DISP/L0/L1 x0 (parse skipped) yet Fpre+T1 (1,10)RAW + T2 (6,1) veto HIT.
- R5 L0 split rule: single iff n<=16393 (pos+9>n, pos=litpos+budget=16385); D1=budget+1=16385 (pre-seeded
  +1), Dk=budget exactly after (32768, 62448=cap 0xF3F0). first-block +1 only. inference from A01/A02 +
  C05/C07 Ds (labeled INFERRED).
- R6 E01-random splits IDENTICAL to E00 (C06==C05, C08==C07 Ds/fos/outpos). L1 counts: Z x1; R n100 x91,
  n1000 x526, n50000 x3043, n200000 x6804 (record only).

## 4. evidence — group D dispatch (16/16 mapping; regs exact on 4 succ)
| id | pred | meas | hits |
|---|---|---|---|
| D00 | C23 [C100 bo12 fo12] | SAME (fl0049 li100 tokC0) | DISP w5=0 L0x1 Fpre2156c T1(100,12)COMP T2(22,100)keep T2RAW0 MOK |
| D01 | C23 | SAME (li1 tok07) | DISP w5=1 L1x1 T1(100,12)COMP T2(22,100)keep MOK |
| D05 | succ single-COMP | C23 (li1 tok07, same as D01) | DISP w5=5 T1(100,12)COMP T2(22,100)keep MOK |
| D09 | succ single-COMP | C23 (li1 tok07) | DISP w5=9 T1(100,12)COMP T2(22,100)keep MOK |
| D02/03/04/06/07/08/10..15 (12) | enc0 no-T1/T2 | enc0 no-T1/T2 ✓ | DISP x0 (pred-hit ✗ R3; mapping ✓) |
transcripts: sweep_all.log:1-36; lldb_cell_D*.log.

## 5a. evidence — group B TIER-2 boundary (18/18 exact, regs+hits)
all: Fpre 2156c, Fneg1 0, T1 (D,12)->COMP, T2 outpos 22. veto n<=21 (T2RAW1): R totals n+6.
keep n>=22 (T2RAW0): C23 [C bo12 fo12]. flip ±1: B04(R27,T2(22,21)veto)/B05(C23,T2(22,22)keep);
B13/B14 same at E01. L0x1 (E00) / L1x1 (E01) all. MOK 18/18.
rows: B01 R24 T2(22,18)v; B02 R25 (22,19)v; B03 R26 (22,20)v; B04 R27 (22,21)v; B05 C23 (22,22)k;
B06 C23 (22,23)k; B07 (22,24)k; B08 (22,25)k; B09 (22,26)k; B10-B13 mirror R24-27 veto; B14-B18 mirror C23 keep.
transcripts: sweep_all.log:37-90; lldb_cell_B*.log.
conflict proof (T1-COMP overruled by T2-RAW -> whole RAW): B01-04, B10-13 (8 cells).

## 5b. evidence — group A TIER-1 tails (8/9 exact; A01 framing miss, gates held)
flush1 all: (16385,16)COMP 26B bo16. DISP x2 L0 x2. T2 keep all (T2RAW0).
| id | pred | meas |
|---|---|---|
| A01 | 2blk [C16385][R8] t40, T1x2, T2(39,16393) | MISS framing: single [C D16393 bo16 fo16] t27; T1x1 (16393,16)COMP; T2(26,16393)keep. gates ✓ (R5). |
| A02 | [C][R9] t41 T2(40,16394) | EXACT. T1 (16385,16)C,(9,12)R. |
| A03 | [C][R10] t42 T2(41,16395) | EXACT. (10,12)R. |
| A04 | [C][R11] t43 T2(42,16396) | EXACT. (11,12)R. |
| A05 | [C][R12] t44 T2(43,16397) | EXACT. (12,12)R boundary D==fo. |
| A06 | [C][C13] t49 T2(48,16398) | EXACT. (13,12)C flip ±1 vs A05. tail-COMP-22B kept over 18B RAW (never compared). |
| A07/08/09 | [C][C14/15/16] t49 | EXACT. (14/15/16,12)C, T2(48,n). |
transcripts: sweep_all.log:91-117; lldb_cell_A*.log.

## 5c. evidence — group C conflict/incompressible (8/8 gates+shapes; C05/C07 exact-Ds miss R5)
all: Fpre 2156c xk, Fneg1 0, all-T1-RAW (fos>D logged), T2 veto exact outpos=n+5k, final single-RAW n+6, MOK.
| id | pred | meas |
|---|---|---|
| C01 | k1 T1(100<=fo)RAW T2(105,100)v R106 | EXACT +fo=111(0x6F). L0x1. |
| C02 | same E01 | EXACT +fo=111. L1x91. |
| C03 | k1 T2(1005,1000)v R1006 | EXACT +fo=1015. L0x1. |
| C04 | same E01 | EXACT +fo=1015. L1x526. |
| C05 | k3 (16385,32769,846) T2(50015,50000)v R50006 | k3 ✓ outpos50015 ✓ R50006 ✓ all-RAW ✓; Ds MISS: actual (16385,32768,847) fos (16400,32783,862). (R5: Dk=budget.) |
| C06 | k3? T2(n+5k)v R50006 (low-conf k) | CONFIRMED: identical to C05 (k3, Ds/fos/outpos same). L1x3043. |
| C07 | k5 (16385,32769,62449,62449,25948) T2(200025,200000)v R200006 | k5 ✓ outpos200025 ✓ R200006 ✓; Ds MISS: actual (16385,32768,62448,62448,25951) fos (16400,32783,62463,62463,25966). |
| C08 | k5? T2(n+5k)v R200006 (low-conf) | CONFIRMED: identical to C07. L1x6804. |
conflict proof (multi-T1-RAW discarded -> single-RAW): C05 (3blk->1, outpos 50015>50000), C07 (5blk->1,
200025>200000). T2RAW+T2keep both hit (R1). transcripts: sweep_all.log:118-133; lldb_cell_C*.log.

## 5d. evidence — group Z degenerate (4/4 black-box; 2 lldb-detail misses)
| id | pred | meas |
|---|---|---|
| Z01/Z02 | t1 `ff`, no T1, no T2, dec0 | t1 `ff` ✓ no-T1 ✓ dec0 ✓; T2 MISS: T2cmp (0,0)->keep HIT (R4). DISP x0. |
| Z03/Z04 | R7 `00 01 00 00 00 41 ff`, T1(1,12)RAW, T2(6,1)v | bytes ✓ T2(6,1)v ✓ RAW ✓; fo MISS: actual 10 (0x0A), 1<=10. DISP/L0/L1 x0 (R4). |
transcripts: sweep_all.log:134-145; lldb_cell_Z*.log.

## 6. miss catalog (all outside gate scope; gates 55/55 incl. these cells)
- M1 A01 framing: pred 2blk/t40, meas single/t27. cause: L0 single-threshold n<=16393 (R5), deck assumed
  split whenever n>16385. gate regs T1(16393,16)C T2(26,16393)k held.
- M2 C05/C07 exact-D tuples: non-first L0 blocks D=budget (32768/62448), deck guessed budget+1. counts k,
  outpos=n+5k, all-RAW, veto, finals all held.
- M3 Z03/Z04 fo: actual 10, deck guessed 12. inequality + RAW + veto held.
- M4 Z01/Z02 T2-presence: T2 (0,0)keep hit, deck said none. ff + dec0 held.
- M5 D-fail DISP x0 (12 cells): reject pre-S0 (R3), deck said DISP-hit-then-fail. mapping + no-T1/T2 held.
- R0 (not a miss): T2keep hits on veto path (R1 common tail). deck veto reads ("T2-RAW") all held as
  T2RAW>=1 ⟺ veto.

## 7. unresolved / follow-ups
- pre-S0 invalid-level gate site (which insns reject 2,3,4,6,7,8,10-15; wrapper vs prologue).
- invalid-level + n=0: ff or fail-0? (DISP skipped at n=0 valid; untested combo, 2 cells, needs new deck).
- L0 single-threshold exact form (pos+9>n INFERRED from 2 pts A01/A02; sweep n 16385..16393 to pin).
- n=1 fo=10 shape (which modes give 1-byte region); fo-value model generally (Huffman-attempt output).
- L5/L9 parse bodies (entries confirmed via w5=5/9 routing + C23 shapes; bodies unmapped).
- 2nd Apple build; inputs>1M; S5.5-test-4/rollback internals (carried from E01SRC, untouched here).

## 8. files (this dir)
PREDICTIONS.md (sealed deck, pre-probe) CHECKPOINT-0[0-4].md E01GATE.md (this) gate_probe(.c) build.log
cells.list sweep_all.log sweep_one.cmds disc.cmds disc.log findbps.py lldb_cell_*.log (55)
lldb_hitsum.log gate_score.log sweep_lldb_progress.log
score: TWO-GATE-CONFIRMED (55/55); deck-exact 36/55 (§6 all non-gate).
