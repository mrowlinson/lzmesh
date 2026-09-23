# IDXHIST4.md — trigger formalizer: A-vs-B rule + 16/17-block + T2 table + port rule

Target host: macOS 27.0 26A428 arm64 (own sw_vers). Cache image /usr/lib/libcompression.dylib
base 0x196303000 [MEASURED]. Harness addrs enc 0x1963549d8 dec 0x1963095a4,
dec_scratch 65536 enc_scratch 1388428 [MEASURED, match IDXHIST3].
Slide 0x4bbc000 via module header every run (method=hdr, 100+ runs) [MEASURED].
PCs reused from IDXHIST3 (file): A_c15 0x191752688 A_T3 0x191752698 A_T1 0x1917526a4
A_c7 0x1917526b8 A_T2 0x1917526c8 B_c15 0x1917527d4 B_T3 0x1917527e4 B_T1 0x1917527f0
B_c7 0x191752804 B_T2 0x191752814. All BPs locs=1 each run [MEASURED].
Method: own dlopen CLI (idx4_probe.c) + own SB-API hist driver (hist4.py, x23 counters,
no per-hit I/O) + own corpora (gen4/b/c) + own walker/footer parsers. lldb on own
harness only. 1 hunt session (regs + guard check, disasm in scratch log only, none below).
No sibling source read. No commits. No strays (ps clean at end).

## 1. Controls + baselines [MEASURED]

- Batch E05: sweep 20/20 ok, trig 20/20, bound 32/32, micro 10/10, big 4/4. fail 0.
- Walks: sweep 20/20 clean, trig 20/20 (incl empty/1B/2B degenerate), bound 32/32,
  micro 10/10, big 4/4. Single-block throughout except t_D32_64k (3), b_rand128k (4),
  b_rand64_p4 (3), b_p4_rand64 (3).
- Positive control: first fixed run per4_4k B_c15=1 (4:1) B_T3=1 B_T2=1 A=0 —
  reproduces IDXHIST3 sweep cell exactly. PCs CONFIRMED.
- Determinism: per4 x3 identical, per16 x3 identical, D32 x2 identical (A4355 T3 29
  incl 12:0 both reps). No timeouts, no caps, x23fail 0 in 100 files.
- Invariants 100/100 files: T3=T1=c7 per site; T2<=T3<=c15. 454 T3 reads all 1..15,
  253 T2 reads all 1..7, 0 zero-reads, 0 OOB. Guard soundness holds at scale.
- Footer corr base: A_c15+B_c15 = token_count - k, k small (details §2).

## 2. (a) Trigger rule: A vs B [MEASURED + INFERRED]

Decoder-side (regs at match-start, 3 samples: per4-B, C64-Afirst, C64-B):
x23 = match distance (4/64/56000 = hist indices exactly). x9 = match length
(4092/65/35, all plausible; INFERRED, n=3). x5=x6=x7 = decoded_size (4096/65536).
x2=4 x3=31 x4=7 invariant across sites/inputs (observed, meaning open).
A = main per-match path. B = terminal (last-match) path, fires at last-match start
(C64-B written=65501, 35 left). Some matches fire neither (k, §2d).

Input-level predicates (40+ cells, E05 unless noted):
- B-REACHED iff tail ends periodic/long-match. B=1: all pure periodic (1..20, sizes
  1K-1M), noisy periodic (1B/2B/1pct, C64), 2-period concats, rand-head+p4-tail
  (4K tc43 AND 128K 3-block). B=0: all random-tail (alpha2/4/32, plants, D32,
  p4-head+rand-tail, big randoms), all E00 (no matches), all degenerate/raw.
  Perfect split, no exceptions in 60+ runs.
- A-REACHED iff >=1 main-path match. A=0: pure periodic single-match, degenerate,
  E00. A>0: everything else (1B noise -> A1-2; random -> A100s-1000s).
- B-LIVE (reads tables) iff B-reached AND index<=15. Pure p1..15 live, p16+ blocked.
  Noisy B mostly blocked (300/2048/56000). B index = period exactly iff pure
  periodic (20/20 sweep + 32/32 bound + p4 sizes + 1M). Else structural/large, open.
- A-LIVE: indices = match distances; <=15 read T3/T1, <=7 also T2; >15 skip.
  A_T3 dists: D32 1..15 excl 12 (n29), alpha2 n54, alpha4 n47, C64 n0 (all >=64).

Distinguishing pairs (same bytes, swapped order):
- m_p4p8: A4:1 B8:1. m_p8p4: A8:1 B4:1. B takes SECOND half, A first. [MEASURED]
- m_p4halfrand (p4+rand): A41 (4:1 + 40 blk) B0. m_randhalfp4: A42 (all blk) B4:1.
  Tail decides B; periodic head contributes A4:1 when B absent. [MEASURED]
- E00 vs E01+ same input: E00 zero triple (x3 inputs); E01+ normal. Level gates
  match existence, not B-vs-A routing. [MEASURED]
- pos0/pos4095 1B noise: A0 B1live (tc1 / tc2k1) — edge bytes invisible to triple;
  pos2048 1B noise: A2 B1live. Position matters. [MEASURED]

Footer correlation (token_count tc vs c15 hits):
k=0 (A+B=tc): all B=1 streams (pure, noisy-per, C64, randhalfp4 4K+128K).
k>0: noiseend tc2 B1 k1; plant tc130/376 k1; alpha32 tc165 k2; p4halfrand tc43 k2;
alpha2 tc508 k3; alpha4 tc790 k3; D32 tottc4362 k7; b_p4rand64 tottc4386 k7;
b_rand128k tottc8782 k6; b_rand64p4 tottc4374 B1 k4.
Hypothesis (INFERRED): k = short (len-2 terminator-class) matches firing neither
site; B = last match iff len>=3. Needs token-lens to confirm. OPEN.

## 3. (b) 16/17-block mechanism [MEASURED]

Boundary ±0 (E05, full10, ret ACCEPT all):
- 15 live: sweep p15 (B_T3=1), bound p15 x4 sizes (1024/4096/16384/65536, B_T3=1
  each), reps identical. 6 cells.
- 16 blocked: sweep p16-20 (B_c15=1 p:1, B_T3/T1/c7/T2=0), bound p16-20 x4 sizes
  (20 cells, same), micro p16_1Bnoise (B16:1 blocked, A16:2 blocked), reps x3.
  30+ cells, zero T3 reads at >=16 anywhere (454-read audit §1).
- Size-invariant (1K..64K identical per period), level-invariant shape (E05 base;
  E00 zeroes everything incl 15/16 — no matches, no gate traffic).

Mechanism (behavioral; guard-check disasm stays in hunt_dis.log, not pasted):
- GUARD: unsigned <=15 gate at c15 site. >15 skips all table reads (T3/T1/T2 0
  hits in 30+ blocked cells). Sharp, no hysteresis, no off-by-one.
- CAPACITY: T3/T1 16-valued (reads 1..15 observed; 0 admittable-by-gate but never
  occurs — distance 0 impossible, C13-class; 0 reads in 454). T2 8-valued (1..7).
- POLICY: skip, not clamp/modulo. Blocked emits zero T-reads (no alias traffic at
  15 or 0), decode stays correct (match=1 all blocked cells), later live reads
  exact (1pct: 4 blocked-at-1300 + 71 live-at-4, T3=T1=71 exact). No crash, no
  wrap, no error signal.
- Two sites share one rule (A-blocked behaves identically: C64 A729 all-blocked
  T3=0; p16_1Bnoise A16:2 blocked). Site affects routing, not gating.

## 4. (c) T2 <=7 form: full table at B [MEASURED]

Sweep p1..20 @4K E05 (B_c15=1 p:1, A=0, ret0 all):
p: B_T3 B_T2 | p: B_T3 B_T2 | p: B_T3 B_T2 | p: B_T3 B_T2
1: 1 1 | 6: 1 1 | 11: 1 0 | 16: 0 0
2: 1 1 | 7: 1 1 | 12: 1 0 | 17: 0 0
3: 1 1 | 8: 1 0 | 13: 1 0 | 18: 0 0
4: 1 1 | 9: 1 0 | 14: 1 0 | 19: 0 0
5: 1 1 | 10: 1 0 | 15: 1 0 | 20: 0 0
T2 = 1..7 exactly (7/7 live, 8..15 dead 8/8, 16+ unreachable 5/5). T3 = 1..15
(15/15), dead 16+ (5/5). B_T1=B_c7=B_T3 every cell.
Confirmations beyond sweep: p4 sizes 1K-1M (B4 T2=1, x6 cells); runA (B1 T2=1,
x2); p8p4 B4 T2=1; randhalfp4 B4 T2=1; big rand64p4 B4 T2=1; sel E01/E09 per4 B4
T2=1; p4p8 B8 T2=0; p6p10 B10 T2=0. A-side same form everywhere (D32 A_T2 = 1..7
subset n14; alpha/plant likewise; C64 A_T2=0 with A_T3=0).
Verdict: CLOSE. T2-live = index<=7, exact, both sites, all levels with matches.

## 5. (d) Port-harness rule (index-history update, stated exactly) [MEASURED-derived]

At each match the decoder processes (distance d):
- R1 (gate15): if d > 15: read NONE of T3/T1/T2 for this match. Copy proceeds via
  alternate path; decode unaffected. (30+ blocked cells, 0 T-reads, match=1.)
- R2 (live15): if 1 <= d <= 15: read T3[d] AND T1[d] exactly once each (T3=T1 in
  100/100 files; 454 paired reads, values 1..15, 0 OOB).
- R3 (gate7): within R2, if d <= 7: read T2[d] exactly once (253 reads, 1..7).
  If 8 <= d <= 15: read no T2 (8..15 dead in 15+ cells both sites).
- R4 (two sites, one rule): main-path matches (A) and terminal match (B) apply
  R1-R3 identically (same thresholds, same pairing, same skip). Site selects
  routing only.
- R5 (routing): B fires exactly once per stream with periodic/long-match tail,
  else zero; A fires per remaining match; short/terminator-class matches fire
  neither (k per §2; exact non-fire predicate OPEN — port MUST implement R1-R3
  per match presented, and MUST NOT assume every token presents).
- R6 (state): tables are constant (same reads across reps/levels for same
  stream modulo parse). Contents/sizes beyond gate values need a table-dump
  probe — OPEN, out of scope. Port implements gates + read schedule exactly;
  fills contents from later probe, not from guesses.
Conformance checks for port: (i) 15 live / 16 blocked at B on pure periods;
(ii) T2 1..7 only; (iii) T3=T1 always; (iv) B-once-or-zero by tail class on the
pairs in §2; (v) E00 zero triple; (vi) blocked cells decode byte-correct.

## 6. Verdict matrix (cell: verdict + ret + bytes)

| Cell | Verdict | Ret | Bytes |
|---|---|---|---|
| controls (env/addrs/scratch/slide) | MATCH IDXHIST3 | n/a | base/enc/dec/scratch identical |
| batch+walk (72+10+4 files) | CLEAN | ACCEPT | ok=86 fail=0; walks 86/86 clean |
| (a) B-reached predicate (tail-periodic) | CLOSE (60+ runs, no exceptions) | ACCEPT | B=1 x25+ cells / B=0 x20+ cells |
| (a) order pairs (p4p8/p8p4, halfsplits) | CLOSE (B=2nd/tail) | ACCEPT | 4 cells, indices exact |
| (a) noise scale/pos (1B/2B/1pct/edges) | CLOSE (values recorded) | ACCEPT | 8 cells; A scales, edges invisible |
| (a) E00 gate (x3 inputs) | CONFIRM (zero triple) | ACCEPT | 3 cells A=B=0 |
| (a) E01/E09 routing (per4/C64/D32) | SAME ROUTING, parse varies | ACCEPT | 6 cells; B same, A counts vary |
| (b) 15-live / 16-blocked ±0 | CONFIRM (size+rep invariant) | ACCEPT | 36+ cells, 0 T-reads at >=16 |
| (b) skip policy (no alias, dec ok) | CONFIRM | ACCEPT | blocked cells match=1, T exact |
| (c) T2 1..7 full table at B | CLOSE (15/15 + 10 confirms) | ACCEPT | sweep 20 + conf 10+, A-side same |
| (c) T3=T1=c7 + soundness audit | HOLDS (100/100, 707 reads, 0 OOB) | ACCEPT | 454 T3 (1..15), 253 T2 (1..7) |
| (d) port rules R1-R6 | STATED (measurement-derived) | n/a | gates+schedule exact; contents open |
| determinism (per4/per16/D32 reps) | IDENTICAL | ACCEPT | 5/5 reps bit-identical counts |

## 7. Unresolved

- B-index value derivation (non-pure): 300 (1pct), 2048 (2B-noise gap), 56000
  (C64), 64-blocked (IDXHIST3 selC) — correlated, not derived. Pure-periodic
  identity (index=period) proven 50+ cells; rest open.
- k predicate (non-firing matches): values 0..7 recorded per stream (§2); len-2
  hypothesis unconfirmed (needs token-lens from bitstream decode, out of scope).
- Table contents + exact sizes: gates give 16/8-valued; bytes need dump probe.
- x9=len / x2,x3,x4 roles: 3-sample inference + invariants; more regs need hunts.
- Stream-vs-block for size regs (x5/6/7): single-block streams only in hunt.
- A-count noise scaling (+1 offset p4 vs run: 1B->2v1, 2B->3v2): values recorded,
  mechanism open.
- 12 rarity (D32 12:0 n29-30 E05+E09; live in IDXHIST3 Fam aggregates): sampling,
  no action.

## Evidence files (this dir only)

idx4_probe.c, idx4_probe, hist4.py, hunt4.py, dbg_slide.py, dbg_mods.py, gen4.py,
gen4b.py, gen4c.py, walk4.py, parse_footer.py, parse_all.py, sum4.py,
run_sweep/bound/trig/sel_rep.sh, run_micro/big inline in run_*.log,
sweep/ trig/ bound/ micro/ big/ (72+20+32+10+4 inputs), enc_*/ (86 streams),
manifest_*.txt, hist_*.txt (100 scored + cal/test), sum_*.log, footer_*.log,
parse_*.log, walk_*.log, baseline_*.log, env_info.log, swvers.log,
hunt_regs.log (regs, behavioral), hunt_dis.log (guard-check disasm, SCRATCH ONLY),
run_*.log, CHECKPOINT-0*.md, gen4*.log. No disassembly pasted above.
