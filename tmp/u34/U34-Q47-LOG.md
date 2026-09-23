# U34-Q47-LOG — Q47-BOUND (block-boundary anatomy + seed-stability)

## Inputs (READ-ALLOW only)
- Q46 log: READ. Verdicts ADOPTED WHOLESALE (Q45-REPRO 7/7;
  DIST-CLUST CONFIRM runs 8-13, 142/287 in-block, gaps 5-9;
  DIST-UNIF REFUTE; H-OFF0-EDGE REFUTE sb9/sb10 8184/85
  transparent). Q46 block map = boundary source.
- oq.py: READ + RAN (encode + parse_comp only, alg 0xE05).
- SPECFINAL-v12 §§S3.9-S3.11: READ (S3.11 d=(8<<sb)+low3+
  8*suffix-7; sb inverse v=d+7, sb=floor(log2 v)-3). Rest NOT used.
- Q45 log: NOT read (WALL). pre/TAIL content+lengths UNKNOWN at
  start -> closed by oracle grid (see FORGE-CLOSE). Nothing else read.
- No commits.

## Candidates (Q47 scope)
- FORGE-PRE-CLOSE: pre content/len reproducing Q46 PRE sav/dc.
- FORGE-TAIL-CLOSE: TAIL content/len reproducing Q46 TAIL sav/dc.
- B-EDGE-SHARP: BAND block edges transition within +-1 (no feather).
- B-EDGE-SEEDSTABLE: edge d-positions identical across seeds.
- B-POS-STABLE vs B-POS-DRIFT: block positions at 2 new seeds.
- H-OFF0-EDGE: sustained REFUTE (sb-edge transparency re-test).
- B-STRIPES (new): blocks are suffix-stripe-seated (edges at 7|0).
- Q46-RESID: every Q46-overlapping cell reproduces under closed forge.

## Method (0xE05, L=16, fire = dc_t>dc_c OR sav>=2)
- Forge: random.Random(seed*1000033+d*1013+7), A=d rand bytes,
  B=A[:16], Bc=B^0x5A; PRE=pre+A+B vs pre+A+Bc;
  TAILCOMP=A+B+TAIL vs A+Bc+TAIL. sav=len_c-len_t.
- R1: pre{0,4,16,64}x tail{0,16,64,256,1024,4096}x fills
  {zeros,a41,dkey} grid (72 combos, 7 targets) + full anatomy
  (VOID: scorer picked dead forge on dc technicality).
- R2: decoupled grids: zeros-pre{64..2048} (PRE sav-exact,
  dc-off-by-one); tail-patterns{Z,AB,INC,BREP,ACOPY,FRAND,MIX}
  (AB256 dc-exact/sav-off) + full anatomy, near-closed forge.
- R3: lower-ext 6970-88, upper-ext 8188-8200, singletons,
  AB-pre probes (PRE CLOSE), tail length/pattern (AABB256 CLOSE).
- R4: CLOSED forge (pre=AB64-pattern, tail=AABB256-pattern):
  centers/CAL + 11 boundaries x3 seeds + 4 new-seed sweeps + resid.

## Batches (1967 probes x2 = 3934 encodes; quota >=400 MET 9.8x)
- R1: 1832 (cal-grid 1008 directional; 824 under void (0,0,zeros)
  forge = negative control: empty/short/random tails -> all-RAW
  tag0 all-dead; zeros/a41 identical; dkey-random -> RAW sav0).
- R2: 1006. PRE-grid: ALL pl savs 13/9/9/0 EXACT, dc
  systematically -1/-1 (2/1,1/0,0/0 vs 3/2,2/1,1/1); pl-insens.
  TAIL-grid: Z*=29/23 dc1/0 saturating (len>=64); AB256
  76/3/2 + 52/2/1-blind (dc EXACT); INC huge (269/741);
  BREP dc-equal; FRAND tag0 RAW. Anatomy (near-closed) in log.
- R3: 262. LX: block=6981-88 (8-run, all 3 seeds) + s15-6976
  DEEP(13/2/1); dead 6970-80 else. UX: s8/s15 end 8189, s22 to
  8191 (sav31 ext), dead 8192+. AB-pre pl64=pl256: 13/3/2 +
  9/2/1 x2 + 0/1/1 = PRE CLOSED (length-degenerate). TV:
  AABB256 -> 8165s8 127/3/2 + 8150 49/2/1-blind = TAIL CLOSED.
  AB-len saturates 256=512=1024; AB64 breaks framing (dc None).
- R4 (closed): 834. Centers/CAL 12/12 EXACT (sav+dc_t+dc_c):
  13/3/2 x3 PRE; 127,71,75,73 /3/2 TAIL; CAL 3,10,10,14 dc2/1;
  7000 0/1/1.
- R4 boundaries (closed-forge fire maps, +-3 around Q46 edges):
  B1 6981-87: s9 FFFFF.F (6986 HOLE, repl. in B2), s15/s22 FFFFFFF
  (all sav9 dc2/1). B2 6985-91: edge 6988/89 all seeds.
  B3 6991-97: s9/s22 dead; s15 6997 13/4/3 (exotic dc EXACT).
  B4 7006-12: edge 7008/09 all seeds. B5 7013-19: edge 7016/17.
  B6 8142-48: s8 8142-DEEP(109/3/2)+8145-48 BAND(56); s15/s22
  edge 8144/45 (s22-8148 variant 75). B7/B8: edge 8157/58 all;
  8159-s8 48/2/1 EXACT; 8158/60 dead all; s22-8161 75/2/1.
  B9 8162-68: s8 8165 127 + 8167 73 (dc3/2); s15 8165 71;
  s22 all-dead; 8166 dead ALL seeds. B10 8174-80: edge 8176/77
  all (BAND 156); s22-8175 DEEP 110/3/2. B11 8184-90:
  s8/s15 8184-89 sav149 continuous across sb9/sb10, 8190 dead;
  s22 +8190 sav28.
- R4 newsweeps (closed): 7004-s22: 6984-88 + 7009-16, no
  singletons. 7004-s33: 6984-DEEP(13/3/2)+6985-88 + 7010-16
  (7009 HOLE). 8165-s22: 8145-57 (8148-var75) + 8161 + 8175-DEEP
  + 8177-85. 8165-s33: 8145-57 + 8178-85 (8177 HOLE; 8180-var157,
  8185-var110). All 7 Q46 centers dead at s22 AND s33.
- R4 residuals (closed): 8156-s41 70/3/2 EXACT; 8181-s15 71/2/1
  EXACT-sav; 6976-s15 13/3/2; 6989-s33 DEAD (R2 zeros-pre fire
  = artifact, resolved); 7009-s33 HOLE confirmed (dc2/2);
  8177-s33 HOLE confirmed; 8190/91-s22 fire (28/54, dc2/1);
  6994-s9/s15 DEAD (ANOMALY vs Q46 s9-fire); 6986-s9 HOLE
  (ANOMALY vs Q46 6984-88 full block).

## Findings
- FORGE CLOSED (oracle-only, no Q45 read): pre = AB-period
  pattern (64=256 behavior-identical; zeros ruled out via dc-1);
  tail = AABB-period x256 (len 256+ saturates; AB64 breaks).
  12/12 center/CAL + 8159(48) + 8156s41(70) + 8181s15(71) +
  6997s15(13/4/3) + BAND sets (9; 56/49/156/149) EXACT.
- Block census (closed): 6981-88 (8), 7009-16 (8), 8145-57
  (13), 8177-89 (13). Q46's 6984 lower was sweep-truncation;
  true edge 6980/81. Q46's 8185/87 uppers truncated; true BAND
  edge 8189/90 (+s22 DEEP ext to 8191). Lengths pair 8,8,13,13.
- Edge coords (sb,low3,suf): 6980/81 (9,3|4,361) M; 6988/89
  (9,3|4,362) M; 7008/09 (9,7|0,364/365) S; 7016/17 S;
  8144/45 (9,7|0,506/507) S; 8157/58 (9,4|5,508) M; 8176/77
  (9,7|0,510/511) S; 8189/90 (10,4|5,0) M. 4S/4M, no rule.
- 6981-88 STRADDLES suf361/362 (4+4); 7009-16 = full suf365;
  8145-57 = suf507(8)+suf508[0-4](5); 8177-89 = suf511(8)+
  sb10suf0[0-4](5). 81xx pair both 8+5 crossing a suffix (one
  crossing the sb boundary).
- Seed-stability: BAND positions identical at s8/s9/s15/s22/s33
  (new-seed sweeps); edges razor-sharp (0 feathered in 300+
  edge-zone probes). Single-cell variability: holes (7009-s33,
  8177-s33, 6986-s9*), overlays (6984-s33 DEEP, s22-8190/91),
  variants (8148-s22 75, 8180-s33 157, 8185-s33 110, 8161-s22).
  *6986-s9 hole contradicts Q46 -> anomaly, not variability.
- DEEP scatters: all 7 centers dead at s22/s33; new-seed DEEPs
  at 6976-s15, 8142-s8, 8161-s22, 8175-s22, 8190/91-s22.
- VARIANT 3rd class: seed-specific + dc2/1 + off-sav (8159-s8
  48, 8181-s15 71, 8148-s22 75, 8161-s22 75, 8190-s22 28).
  BAND=blind+canonical; DEEP=seed+dc3/2+.
- 8166 dead at s8/s15/s22/s33 (5 covering sweeps); 7000-hole
  dead; suf1 (8193+) silent all seeds.
- Mechanism notes: zeros-runs emit as literals (never match);
  AB/AABB-patterns match backward into B (B-sensitive tails ->
  50-150B differentials); random tails -> RAW tag0 framing.

## Verdicts
- Q46-ADOPT: ADOPTED wholesale + independently corroborated
  (40+ overlapping cells reproduce; 2 exceptions -> Q46-RESID).
- FORGE-PRE-CLOSE: CONFIRM — AB-pre, 8/8 PRE sav+dc exact.
- FORGE-TAIL-CLOSE: CONFIRM — AABB256-tail, 10/10 TAIL sav+dc.
- B-EDGE-SHARP: CONFIRM — 8/8 edges +-1 transitions, 0 feather.
- B-EDGE-SEEDSTABLE: CONFIRM + caveats — positions identical
  3-5 seeds; rare single-cell holes/overlays/variants (list up).
- B-POS-STABLE: CONFIRM; B-POS-DRIFT: REFUTE — s22/s33 sweeps
  reproduce all 4 blocks exactly; DEEP scatters (7/7 dead).
- H-OFF0-EDGE: REFUTE sustained — sav149 seamless across
  8184/85 (closed forge, 3 seeds); 5/8... 4/8 edges mid-stripe.
- B-STRIPES: REFUTE (strong) — straddle + partial-span blocks;
  lower-edge 3/4 S stays a Q48 weak-form lead.
- Q46-RESID: 2-cell ANOMALY OPEN — 6986-s9 + 6994-s9 fired in
  Q46, dead under closed forge (zeros/AB/AABB all dead; s15 too).
  Pre-structure micro-residual (length/phase beyond 64=256?).
- d-keyed-RNG confound: OPEN (carried; fixed-A build for Q48).
- SS-SCAT / H-FFC-two-class / S3.11 standing: SUPPORTED+ (see
  VARIANT class refinement). All other Q46 adoptions unchanged.

## Gaps -> Q48 candidates
- 6986/6994-s9: pre-length {16,32,48,96,128,512} x phase sweep
  (AB offset 0/1) + pattern variants (AABB-pre? ABC-pre?).
- Stripe census: stride-8 d census sb9 (2 seeds, closed forge):
  BAND vs VARIANT vs DEEP vs dead per suf stripe; test 8+5
  geometry + lower-edge-S lead against S3.11 suffix isolation.
- Fixed-A sliding-window build (vary d, IDENTICAL A prefix):
  remove d-keyed-RNG confound; re-pin one edge + one DEEP cell.
- 8192+: suf1+ silence extent (sweep 8192-8232); blocks below
  6970 (sweep 6920-6970); 8188..91 CLOSED (in-block).
- 8151-s15 gap (Q46) untested under closed forge (1 probe).
- No commits. Q47 own counts: 1967 probes / 3934 encodes
  (R1 1832 incl 824 void-forge; R2 1006; R3 262; R4 834 closed).
