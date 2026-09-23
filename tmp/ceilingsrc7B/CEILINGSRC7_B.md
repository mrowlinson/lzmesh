# CEILINGSRC7_B — B1 derivation + B0/B2 site confirms

Style: terse fragments. Numbers first.
Wall: clean-room. LZMESH docs: KICKOFF (1-200); 03 full (1-2000);
02 lines 1-1001 (1-600 + 601-1001); 10 ONE window (133-298, single read).
No doc search. Sibling: CEILINGSRC7_A.md only (10 sites + triage as start points,
every addr re-verified in OWN disasm below). Binary: Apple libcompression
iOS27 sim stage0 copy (bytes only) + host macOS27 arm64e (own harness only).
No commits. Scratch: this dir only.

## Target gate (own runs, this session)

- sim: cleanroom/tmp/stage0/libcompression-ios270-sim.dylib
- sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- size 6377472, arm64, nm -a 654, control _compression_decode_buffer 1
- Msh: msh_encode_scratch_size 0x25d2a0ea8 (+0x34), msh_encode_buffer
  0x25d2a0edc (+0x1ee4), MshEncoderFlush 0x25d2a2dc0 (+0x928),
  MshEncoderAppendStream 0x25d2a36e8 (+0xb8). Enc span 0x25d2a0ea8-0x25d2a37a0.
- __text 396484 @0x25d29f640, __const 486961, __cstring 311
- host (lldb, own harness): __text base 0x1963037c0 size 414668 (8/8 sessions
  same boot). msh_encode_buffer load 0x19630eb40 (file +45952),
  MshEncoderFlush load ~+53980. image lookup prints FILE addrs
  (0x19174... family, cf 03 host __TEXT 0x191747000); breakpoints show LOAD
  addrs (0x19630...). Both self-consistent per log; br list shows both.
  Host lldb resolves Msh names (own transcript symlook7b.txt; cf A.md U4).

## (a) B1 derivation — HOW 32768 with no 0x8000 literal

Answer first: single site, w-shift double + min-cap. new = min(2*old, 62448).
B1 = 2*0x4000 via `lsl w9,w9,#1`. No 0x8000 anywhere. Static + decomp +
8/8 dynamic hits agree.

### A1. Static — S10 block, sim addrs + bytes (own enc-dis7b.txt)

MshEncoderFlush tail, sim vaddr (otool -tv concurs, otool-t7b.txt:4078-4082):

```
0x25d2a35b4  529e7e08  mov  w8, #0xf3f0        ; =62448 (S10, THE cap literal)
0x25d2a35b8  b940ca69  ldr  w9, [x19, #0xc8]   ; old budget
0x25d2a35bc  531f7929  lsl  w9, w9, #1         ; 2*old — THE doubling site
0x25d2a35c0  6b08013f  cmp  w9, w8
0x25d2a35c4  1a883128  csel w8, w9, w8, lo     ; new = 2*old < 62448 ? 2*old : 62448
0x25d2a35c8  b900627f  str  wzr, [x19, #0x60]  ; zero 4 counts
0x25d2a35cc  b900527f  str  wzr, [x19, #0x50]
0x25d2a35d0  b900727f  str  wzr, [x19, #0x70]
0x25d2a35d4  b900427f  str  wzr, [x19, #0x40]
0x25d2a35d8  29192268  stp  w8, w8, [x19, #0xc8] ; [0xc8]=new budget, [0xcc]=new remaining
0x25d2a35dc  0b140108  add  w8, w8, w20        ; new+pos
0x25d2a35e0  b900d274  str  w20, [x19, #0xd0]  ; [0xd0]=pos block-start
0x25d2a35e4  291ad268  stp  w8, w20, [x19, #0xd4] ; [0xd4]=new+pos stop, [0xd8]=pos litpos
```

Semantics: strict `min` via lo (2*old==62448 takes cap path, same value).
Stores prove slot map: budget/remaining/stop all rebound same site.

### A2. Static — no-0x8000 census, enc span (own greps, files cited)

- exact token `#0x8000` (non-hexdigit boundary): 0 hits. Only substring hit
  0x25d2a0ec0 `orr w11,w9,#0x800000` (scratch size, unrelated).
- `#0xf3f0`: exactly 1 (S10). `#0xf40`: exactly 1 (0x25d2a2ed4 bonus, S5.4.d).
- `lsl w*,w*,#1` (w-reg, imm 1): exactly 2 in span. 0x25d2a35bc (budget,
  above). 0x25d2a3050 `531f794c lsl w12,w10,#1` = NEON table math
  (neighbors dup.4s/mul.4s/shl.4s @0x3034-0x3068, counts/huffman path,
  no x19-struct contact). Verdict: single budget doubler.
- `add wN,wN,wN` self-double: 0. Only self-form 0x25d2a2ec8
  `0b090929 add w9,w9,w9,lsl#2` = 5x for (tok+lenc+lit+5*dist)>>4 reject.
- `movn`: 0. `tbz/tbnz w*,#14/#15`: 0. `#0x3fff`/`#0x7fff` imm: 0
  (only MAX clamp `mov w8,#0x7fffffff` @0x25d2a0f14, unrelated).
- `#0x4,lsl#12` / `#0x4000` census: exactly 9 lines = S01-S09 (list §A4).
  S10 makes 10/10 A.md sites, all re-verified addr+bytes in own disasm.
- AppendStream 0x25d2a36e8-0x25d2a37a0: 0 const hits (neg, own awk scan).

### A3. Static — r2 decomp idiom (own r2-flush-pdg7b-clean.txt:201-213)

Short value-idioms only (full pdg kept in workdir, not transcribed):
`uVar20 = *(arg1 + 200) << 1` (200 = 0xc8, the double);
`if (0xf3ef < uVar20) uVar20 = 0xf3f0` (the cap);
then zero 0x40/0x50/0x60/0x70, `[200]=[0xcc]=uVar20`,
`[0xd0]=pos, [0xd4]=uVar20+pos, [0xd8]=pos`. Matches disasm 1:1.
P-TERM: `if (0x3fff < uVar27) iVar30 = 0; [0xd4]=[0xd8]+iVar30`.
S5.4.d: `(… + [0x70]*5) >> 4 < 0xf41` (own lines 122-131).
Enc (own r2-enc-pdg7b.txt, 1604 lines): init `uStack_80=0x4000,
iStack_7c=0x4000` (111-112); `bzero(s,0x4000)` (140);
P-EXIT `if (iStack_7c < 0x28 || 0x3fff < uVar18)` (383);
P-EMIT x3 `if (0x3fff < uVar..)` (779/1247/1592).

### A4. Static — all 10 sites re-verified (own enc-dis7b.txt line: addr bytes)

S01 0x25d2a0ea8 52880008 mov w8,#0x4000 scratch-size (NON-SPLIT, level-gated).
S02 0x25d2a1004 52880009 mov w9,#0x4000 stop-init (SPLIT).
S03 0x25d2a1044 91401149 add x9,x10,#0x4,lsl#12 arena bump (NON-SPLIT, ctx
  0x103c-0x105c: align+level csels, pre-parse allocator).
S04 0x25d2a1084 52880001 mov w1,#0x4000 bzero len (NON-SPLIT, bl follows).
S05 0x25d2a15c8 7140115f cmp w10,#0x4,lsl#12 P-EMIT 1/3 (SPLIT).
S06 0x25d2a1aa0 7140115f cmp (same) P-EMIT 2/3 (SPLIT, byte-identical ctx).
S07 0x25d2a2820 7140115f cmp (same) P-EMIT 3/3 (SPLIT, byte-identical ctx).
S08 0x25d2a2c9c 5288000b mov w11,#0x4000 P-EXIT via ccmp (SPLIT).
S09 0x25d2a2e9c 7140117f cmp w11,#0x4,lsl#12 P-TERM (SPLIT).
S10 0x25d2a35b4 529e7e08 mov w8,#0xf3f0 P-BUDGET (SPLIT, §A1).
P-EMIT shape (S05 ctx 0x15a0-0x15d8): tok++ → strb → ldr remaining/litpos →
sub remaining-1 → max(tok,lenc) via csel hi → cmp #0x4000 → csel lo →
add stop → str/str. S06/S07 identical save branch targets.
P-EXIT (0x2c84-0x2cac): max via csel → ldr remaining → cmp #0x27 (39 →
remaining>=40) → mov w11,#0x4000 → ccmp gt → csel lo → add w1.
P-TERM (0x2e88-0x2ea8): same max/cmp/csel/add on [x19] struct slots.

### A5. Host site identity (own pattern search, all 8 sessions identical)

Patterns = own sim bytes. Host __text 414668B @0x1963037c0.
- P-B2 `08 7e 9e 52`: UNIQUE @0x196311388 = MshEncoderFlush+2284.
- P-B2FULL 12B (+ldr+lsl): UNIQUE same addr. 48 raw bytes M..M+47
  byte-identical to sim 0x35b4-0x35e3 (recon7b.txt DRIVE7B raw16 x3).
  Host dis: mov/ldr/lsl/cmp/csel/str/str/str/str/stp/add/str/stp +2284-2332.
- P-B0 `09 00 88 52 e9 0f 01 b9`: UNIQUE @0x19630ec6c = msh_encode_buffer+300.
  (First pattern rev had 0x80 typo → 0 hits; movi-ctx disasm exposed the
  real bytes; corrected pattern unique. Positive control: P-MOVI
  `00 24 02 0f` UNIQUE @0x19630ec74 = mov+8, same block.)
  16 raw bytes @B0: `09 00 88 52 e9 0f 01 b9 00 24 02 0f e0 83 00 fd` =
  mov w9,#0x4000; str [sp,#0x10c]; movi.2s; str d0,[sp,#0x100] —
  identical to sim S02 block 0x1004-0x1010.
- bps: bpB2 = M+20 (Flush+2304, first str: w8=new done, w9=2*old,
  [x19+0xc8]=old not yet stored); bpB0 = mov+4 (enc+304: w9=0x4000).

### A6. Thresholds first (own harness7b E00 zeros; needed to define cells)

Sweep logs: sweep7b.txt + bisect runs. Walk = own S2.8 tag walk, all ok=1.
- T1 = 16394. n<=16393: 1 block ds=n. n=16394: 16385 + raw:9.
- T2 = 49162. n<=49161: 2 blocks (16385 + n-16385). n=49162: 16385+32768+raw:9.
- T3 = 111610. n<=111609: 3 blocks. n=111610: +62448+raw:9.
- Rule: Tn = cum_budget + 9 (16385+9, 49153+9, 111601+9). Overshoot +8
  absorbed (16393/32776/62456 last-partial ds). Trailing 9-12 → RAW block;
  >=13 → comp mini (bo=12,fo=12). Full-block ds: 16385/32768/62448…
  (+1 first block = pre-emitted byte, litpos=1).
- Cells: T2-last2 = {49160,49161}; T2-first3 = {49162,49163,49164};
  T1-cell = {16394}; T3-cell = {111610}; big = {250000}.

### A7. Dynamic — T2 last2/first3 reg captures (own lldb, M+20 bp)

x19 const 0x16fdfe788 all hits all sessions. mem = [x19+0xc8]=old budget,
+4 = [x19+0xcc]=remaining. new=w8, 2x=w9. Caller enc+7744 = budget-end
call site (0x2cbc sim), enc+7808 = input-exhausted site (0x2ce4 sim).

n=49160 (16385+32775): H1 old=0x4000 w9=0x8000 new=0x8000 NO-CAP 7744, rem -6.
  H2 old=0x8000 w9=0x10000 new=0xF3F0 CAP 7808, rem -13. bp2x2 bp3x1.
n=49161 (16385+32776): H1 same dbl. H2 old=0x8000→CAP, rem -14. bp2x2 bp3x1.
n=49162 (16385+32768+raw:9): H1 dbl (rem -6). H2 old=0x8000→CAP 7744
  (rem -6, full B1). H3 old=0xF3F0 w9=0x1E7E0 new=0xF3F0 STEADY 7808,
  rem 0xF3E5=62437. bp2x3 bp3x1.
n=49163 (+raw:10): H1/H2 same. H3 rem 0xF3E4=62436. bp2x3 bp3x1.
n=49164 (+raw:11): H1/H2 same. H3 rem 0xF3E3=62435. bp2x3 bp3x1.
Logs: cell-49160-7b.txt … cell-49164-7b.txt. Full tables via parse7b.py.

B1 verdict: hit1 in ALL 5 cells: old=0x4000 → lsl → w9=0x8000 → new=0x8000,
cap not taken. B1=32768 EXISTS ONLY as w9 post-lsl + stored new. No
0x8000 literal on either build (sim census §A2; host: mov-only pattern
search was for f3f0; 0x8000-host census: NOT run — U-item, but host S10
block byte-identical incl. no room for further literals in path).
Cap binds first at hit2 in all 5 (2*0x8000=0x10000 ≥ 0xF3F0).
Last2 vs first3 differ ONLY in hit2 caller (7808 absorbed-overshoot vs
7744 full-B1) + presence of steady hit3. Derivation identical across T2.

### A8. Dynamic — big chain (n=250000, cell-big7b.txt)

16385/32768/62448/62448/62448/13503. bp2x6 bp3x1.
H1 dbl→0x8000 (rem -6, 7744). H2 0x8000→CAP (rem -6, 7744).
H3/H4/H5 0xF3F0→0x1E7E0→0xF3F0 (rem -6, 7744). H6 same, rem 0xBF2B=48939
(7808). old(N+1)==new(N) chain holds all 6. w8==0xF3F0 at every bpB2
hit except H1 (cap literal live in reg each Flush).

## (b) B0/B2 site confirms @T1/T3 (one cell each)

### B1. T1-cell n=16394 (cell-16394-7b.txt): 16385 + raw:9

- bpB0 (host 0x19630ec70 = enc+304, sim S02-equiv): FIRED x1.
  w9 = 0x00004000, sp = 0x16fdfe750. B0=16384 materialized at init.
- bpB2 H1: old=0x4000 → new=0x8000 (proves init value reached [0xc8];
  only writers of [0xc8] are init-str + S10-stp, and S10-new ≥ 2*0x4000
  capped can never be 0x4000 — so old==0x4000 ⟹ init wrote it).
- bpB2 H2: old=0x8000 → CAP (7808, rem 0x7FF5=32757).
- Block0 ds=16385 = B0+1 (first-byte rule). B0 chain: literal → slot →
  budget → ds. Closed.

### B2. T3-cell n=111610 (cell-111610-7b.txt): 16385/32768/62448 + raw:9

- bpB0 fired x1 w9=0x4000 (same).
- bpB2 x4: H1 dbl; H2 0x8000→CAP (7744); H3 0xF3F0→0x1E7E0→0xF3F0 STEADY
  (7744, non-last! cap binds mid-stream); H4 same steady (7808,
  rem 0xF3E5). Block2 ds=62448 exact = B2. B2 chain: literal → csel-cap →
  slot → ds. Closed.

### B3. Counts (all cells): bpB2 hits == block count, always

big 6=6; last2 2=2; first3 3=3; T1 2=2; T3 4=4. Every block incl. raw
tails runs P-BUDGET. Non-last → enc+7744; last → enc+7808. No exceptions
in 8 runs / 24 B2-hits / 8 B0-hits.

## Bonus corroboration (measured, zeros-E00 spend accounting)

Spend = budget − remaining_at_S10. Fits S5.4.b spend=lit+lenc+1 exactly:
- full comp blocks (non-first): spend = ds+6 (lenc=5: ff+u32 escape for
  huge runs; e.g. 32768→spend 32774; 62448→62454; 13503→13509). 10+ samples.
- first blocks: spend = ds+5 = (ds−1)+5+1 (first byte pre-emitted, lit=ds−1;
  16385→16390). All 8 runs rem −6.
- raw tails: spend = tail+2 (lit=tail,lenc=1,+1; 9→11, 10→12, 11→13;
  T1/T2/T3 cells + big? big last is comp). Mechanism INFERRED, numbers MEASURED.
- remaining>=40 gate (P-EXIT): taken/not-taken NOT observed (zeros never
  near 40 at exits; splits governed by +9 lookahead + raw fallback here).
  Carried as U2. Thresholds do NOT involve 40 at E00-zeros.

## (c) Verdict — split-predicate implementation + port MUSTs

Consts: B0=16384 (0x4000, literals S01/S02/S04/S05/S06/S07/S08/S09),
B1=32768 (DERIVED ONLY, lsl #1 @S10+8, zero literals both builds),
B2=62448 (0xF3F0, single literal S10), REJECT=0xF40 (single literal
0x2ed4), LOOK=9 (behavioral +8/+9), GATE=40 (0x28, P-EXIT, semantic open).

Implementation (behavioral prose, no transcription):
- I1 init: budget=remaining=stop=16384 (stop slot; budget+remaining via
  0x4000-splat store), litpos=1, first byte pre-emitted, counts zero.
- I2 per token (AFTER tok++): max=max(tok,lenc); if max<16384
  stop=litpos+remaining−1 (emit paths) else stop=litpos (freeze).
  Three emit sites share one shape.
- I3 block exit: Flush stop-arg = litpos + (remaining≥40 AND max<16384 ?
  remaining : 0). Two Flush call sites: budget-end (+7744) / input-end (+7808).
- I4 Flush terminator: same max<16384 stop update on struct; then reject
  iff (tok+lenc+lit+5*dist)>>4 > 0xF40.
- I5 post-block: new=min(2*budget,62448) via lsl#1+csel-lo; budget=
  remaining=new; zero 4 counts; block-start=pos; stop=new+pos; litpos=pos.
- I6 boundaries: block covers to stop-arg; trailing <9 absorbed (overshoot
  ≤8); trailing 9-12 → raw block; ≥13 → comp block. Tn=(cum budget)+9.
- I7 levels change NOTHING in I1-I6 (no level test on split path in span;
  level affects scratch sizes + hash_bits only — sim 0xea8-0xed8,
  0x1014-0x1038, decomp-confirmed).

Port MUSTs:
- M1 init exactly I1 (stop=16384 not 16385; block0 ds=16385 falls out).
- M2 recompute AFTER tok increment; freeze (stop=litpos) once max≥16384.
- M3 exit arg I3 incl. the 40-gate (implement even though untaken-observed).
- M4 budget update I5; B1 MUST come from doubling (never a 0x8000 const —
  any 0x8000 literal in a port is a provenance red flag, not Apple's shape).
- M5 reject rule I4 with 5x-dist weight + >>4 + >0xF40 (boundary inclusive:
  0xF40 passes, decomp `< 0xf41`).
- M6 lookahead absorb ≤8 + raw band 9-12 (byte-identity at boundaries).
- M7 per-token spend lit+lenc+1 (+5 newdist) for budget sim; lenc from
  escape ladder (ff→+u32, 255→5 bytes total).
- M8 one Flush per block incl. raw tails; call-site identity (budget vs
  input end) affects nothing except which path reaches Flush.

## Unresolved

- U1 caps-taken path: max≥0x4000 (freeze) + term-skip branch never observed
  (A.md max tok 11373; here E00 tok tiny). Needs match-heavy
  high-level corpus driving tok/lenc ≥16384. Probe: E05/E09 repetitive
  multi-KB-period input, bp P-EMIT cmp + stop slot watch. CARRIED from A.md.
- U2 40-gate taken-case: no run showed remaining≈40 at P-EXIT. Same probe
  as U1 with sizes tuned so budget ends near input end. CARRIED.
- U3 first-block [0xd0] pre-first-Flush value flow: static gap carried;
  dynamic unaffected (ds correct all runs). CARRIED.
- U4 host Msh symbols resolve in lldb: re-confirmed (own symlook7b.txt +
  8 br lists). Harmless (site identity by unique bytes + shape, names only
  labels). Mechanism (dSYM? cache policy?) still unexplained. CARRIED.
- U5 match-path spend weights (S5.4.b +5 newdist): zeros confirm lit+lenc+1
  + lenc=5; +5 term unobserved (no newdist at E00). Needs E05+ matches.
  PARTIAL (was A.md U5, narrowed).
- U6 26.5 Pal budget consts: not compared (R3.6 structure-only). CARRIED.
- U7 host 0x8000 census: not run (host search covered f3f0/4000-patterns
  only). Risk LOW (S10 block 48B-identical; doubling path leaves no room),
  but the literal census claim is sim-only. One `memory find` run closes it.
- U8 slide note: file-vs-load addr families (0x19174… vs 0x19630…) both
  appear across lldb commands; all cell logs self-consistent (base + load
  addrs + file addrs in br list). No claim depends on absolute host addr.

## Files (this dir)

CEILINGSRC7_B.md (this). Static: nm7b.txt funcs7b.txt enc-dis7b.txt
(2634 lines, Msh span) otool-t7b.txt r2-flush-pdg7b.txt (+-clean)
r2-enc-pdg7b.txt (1604 lines). Dynamic: harness7b.c harness7b sweep7b.txt
recon7b.txt symlook7b.txt drive7b.py dump7b.py probe7b.py parse7b.py
cell7b.template cell-*.cmds cell-big7b.txt cell-49160/49161/49162/49163/
49164/16394/111610-7b.txt. Decomp kept in workdir only.
Wall log: LZMESH reads = KICKOFF 1-200; 03 1-2000; 02 1-600 + 601-1001;
10 133-298 once. No searches on LZMESH docs. Sibling reads =
CEILINGSRC7_A.md only.
