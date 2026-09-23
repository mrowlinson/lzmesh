# T2GATE — verdict on T2SRC two-site mechanism. fresh prediction-first cells.
wall: clean-room. inputs: KICKOFF, 03-full, 02/1-1001, 10/133-298(one window), T2SRC.md. no doc search.
tools: own dlopen harness + linked twin + lldb (Apple TEXT only; no __const). no commits.

## verdict
T2SRC-CONFIRMED (mechanism: G2 31/31 + clamp 19/19 + GLOBAL-GHOST + MOK-all) / NUMBERS-REFUTED (strict deck 8/49 run).
meaning: every structural claim (loop-exit pos>=cut, tail>=9 split / <=8 absorb, b.hi flip,
0x4000<<1 budgets, 0xF3F0 sticky clamp) reproduced live at OUR boundary. T2SRC's absolute numbers
(31552, spends 16386/32769, foots) did NOT reproduce: OUR generator variant differs
(OUR b0+b1=31520, spends 16390/32770). numbers are generator-coupled; mechanism is generator-robust.
per pre-committed rule (PREDICT.md: CONFIRMED iff A09+A10 exact + >=45/53 + L + ghost + MOK):
(i) FAIL, (ii) 8/49 FAIL, (iii) SUPERSEDED by L1'-L4' (pass), (iv) PASS, (v) PASS (100+ runs).
binary per brief: mechanism under test -> CONFIRMED. numbers -> REFUTED. both stated; no collapse.

## scores
strict original deck (53): A 0/19, B 0/8, C 7/14, D 0/7, S01 1/1, L 0/4 unrun(superseded) = 8/49 run.
- A/B fails = boundary shift (+32Tail: all tails 32..50 -> split, mechanism-consistent direction).
- C passes: C04-C06 C11-C14 (nb3 preserved). C01-C03 C07-C10 fail = same shift.
- D fails: B0spend 16390 vs 16386 exact (all 7) + D06/D07 open-interval edge (62448==0xF3F0, 1-tick).
  D mechanism core all pass: clamp windows, B2<0x10000, nb ranges 7/7, B0/B1 identity.
G2 mechanism re-test (31, POST-HOC location + FRESH edges, committed in GATE2.md before G2 runs):
S 16/16 nb, M 4/4 nb, P 3/3 +determinism, E 4/4 nb, L1'-L4' 4/4 taken-patterns = 31/31 primaries.
detail subs: S28 lit226/tok/len/spend HIT; S29 B2raw9 + B1==mid HIT; S30-35 B2raw=t + B1==mid HIT;
S20 B1==mid MISS (re-foot at t0); S21-27 lit=218+t MISS (re-parse shifts); M1/M2 FNV-sub MISS
(absorb-case, explained: tail bytes ARE B1 literals); T2 cut 31518 vs 31519 off-by-one (pos exact).
GLOBAL-GHOST: PASS. zero non-final spends in [0x10000,0x10000+64] over all cell logs (max 62453).

## evidence black-box (pred=meas + bytes; logs cell_*.log)
- S01: DS 65536 ES 1388428 exact (every run). PASS.
- OUR T2: b0+b1 = 9419+22101 = 31520. B0spend 16390=0x4000+6, B1spend 32770=0x8000+2, bytes
  identical across 40+ cells (F0 29732b85db0d2edc, F1 5faebaf73fa4ba95). budgets+small x2.
- tail edge: 31520..31528 (t0..t8) -> nb2 (9/9); 31529..31535 (t9..t15) -> nb3 B2raw=t (7/7).
  single-byte sharpness at t8/t9. P2 (31528,31529) FLIP; P1/P3 noflip; determinism exact (re-run FNV match).
- S28 last-foot: tok5502 len2 lit226 dist5410 spend32780. S29 mid-foot: tok5501 len1 lit218 dist5410 spend32770.
- B tail-muts (tails 39-42): B0/B1 FNV UNCHANGED (8/8) — tail bytes do not move cut. MOK 8/8.
  M1/M2 (absorb): nb preserved, B1 bytes change (expected); M3/M4 (split): F1==mid preserved.
- E early-muts: nb preserved 4/4 (E1/E2 nb2, E3/E4 nb3). E3: B0 bytes change, F1==mid (B1 independent).
- clamp: D01 nb3, D02 nb4, D03 nb4, D04 nb6, D05 nb7, D06 nb12, D07 nb22 (ranges 7/7).
  non-final k>=2 spends: 62448..62453 (0xF3F0+0..5), 19/19 blocks B2..B20 (D02 B2 62450; D04 B2/B3/B4
  62450/62451/62453; D07 B2..B20 all in window). B2spend<0x10000 strict 7/7. D01-B2 final 44358
  (under-spend, excluded per deck). clamp sticky, no 0x10000 ghost.
- MOK: dec==len && memcmp==0 every run incl all muts (100+ runs).

## evidence lldb (logs expG2*.log; sites found live in TEXT, no slide trust)
- find: text base 0x1963037c0 size 414668 (== T2SRC live range; same boot). L5loop16 nhit=1 @0x19630F518;
  triple12 nhit=3 (L-sibs); shared8 nhit=1 @0x19631093C (== T2SRC file+slide exact); capgate +28 (matches
  T2SRC file-addr delta; their "+24" offset text muddled, addrs right). lldb resolves msh_encode_buffer
  +2532/+6456/+7672 == T2SRC L5/L9/L1 offsets. T2SRC line-33 file base off by 0x6000 (their site addrs right).
- L1' (31528): L5 8621 hits, L9 0, L1 0. falls=2: (9419,9414) T1, (31520,31518) T2. first3 pos 2,3,4
  cut 16384 (B0 budget init live). cpsr taken 0x80001000 / fall 0x20001000. regs w28=pos w10=cut
  w9=pos+9 w3=len confirmed (first hit 2/16384/11/31528). A2 re-run bit-identical (8621, same falls).
- L2' (31529): L5 8622 (+1), sibs 0/0. falls=3: T1+T2 identical (same idx 3039/8620, prefix-identity)
  + B2-end (31523,93965) pure-tail (pos9=31532>len; cut>>pos). cut 93965 vs 31520+62448-1=93967 (-2, U-G4).
- L3' (31528): shared 2 hits: H1 (9428/31528, pos9419) cpsr 0x80001000 NOT-taken (B0 mid);
  H2 (31529/31528, pos31520 cut31518) cpsr 0x20001000 TAKEN (B1 absorb, tail 8). PASS N,T.
- L4' (31529): shared 3 hits: H1 N (B0 mid, same as L3' exc len); H2 (31529/31529, pos31520 cut31518)
  cpsr 0x60001000 (Z set) NOT-taken (B1 mid, tail 9); H3 (31532/31529, pos31523 cut93965) T (B2 raw9). PASS N,N,T.
- THE flip: L3'-H2 vs L4'-H2 identical regs (w9=31529 w28=31520 w10=31518), only w3 31528->31529;
  cpsr 0x20001000->0x60001000, TAKEN->NOT. one-byte len flip flips b.hi. core claim reproduced exactly.

## unresolved
- U-G1 generator variant gap: OUR xorshift64*+low3+'A' (t2gate_probe.c, fully specified) vs T2SRC's
  "xorshift64* seed0x12345 alph8" -> boundary +32Tail apart. t2src_probe.c forbidden -> cannot close which
  detail differs. consequence: numbers-refuted; mechanism unaffected.
- U-G2 S20 t0 re-foot: B1(tok5500 len2 lit225) != mid at empty tail; final-Flush always re-emits foot.
- U-G3 absorb re-parse: S21-27 lit not 218+t (224..226 jitter); tail re-parse shifts counts (nb unaffected).
- U-G4 B2 cut 93965 = consumed+budget-3, not -1 (first-token spend 2 in B2 untraced).
- U-G5 per-token decrement weights (inherit T2SRC U1; untouched).
- U-G6 T3 cut live (inherit U4; untouched). T1 cut live CLOSED: (9419,9414) idx3039 both runs.
- U-G7 original L1-L4 (31560/31561 counts) unrun, superseded by L1'-L4' (counts generator-coupled).
- U-G8 cap branches 0x4000 / emit-gate -1 refusal (inherit U5/U7; untouched).

## files (tmp/t2gate/ ONLY)
PREDICT.md GATE2.md CHECKPOINT1/2/3.md T2GATE.md(this); t2gate_probe.c t2gate_lldb.c (+bins);
findT2.py analyzeFalls.py; expG2A/B/C/D.lldb; findT2.log expG2A.log expG2A2.log expG2B.log expG2C.log
expG2D.log; cell_A09.log cell_A10.log cell_A_*.log cell_B_*.log cell_C_*.log cell_D_*.log cell_S_*.log cell_G2_*.log.
reads: KICKOFF(full) 03(full) 02/1-1001 10/133-298(one window) T2SRC.md. zero forbidden contact.
