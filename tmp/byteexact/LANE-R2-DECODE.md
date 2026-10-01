# LANE-R2-DECODE (Round-2 decode family: u32 peek + re-guard)

lane: r2-decode | base: lanes/lane-4 @401b06b2 (tip verified, rev-parse
401b06b2ee6b0bcc32616a0a97b82d34eaa08d9a; main-checkout staged deletions
reported as drift, untouched) | branch: lanes/r2-decode (this filing)
box: counts/census/beds/byte-prescreens/PMU LOCAL (load-robust); NO Air
timing in-lane (gate lane owns the slot)
TARGET: DECODE all levels (text L9/L5/L1 -83.4/-83.2/-82.2, mixed
-76~-78, L0 -73% — all SEP Apple, LANE-MATRIX-GATE)
style: terse, numbers-first. sizes/pins unchanged.

## 0. HEADLINE (filed to gate; timing: gate lane)

- V1 (u32 peek, S1): FILED GATED. FULL 12784 NEW=0; FAIL-parity 482/482;
  PMU L9 ld -2.53% (=1.01 loads/sym, spread-far). Prize: L1/L5/L9 dec.
- V2 (re-guard loop on V1): FILED GATED. FULL 12784 NEW=0; FAIL-parity
  482/482; units 1076+1076scalar; PMU L0 branch -77.4%, ld -40.7%,
  st -59.7% (retired spreads <=0.2%). Prize: L0 dec (tail 151624->8).
- NO timing claims in-lane (box load ~700/10 cores; local ns never quoted).
- Carried (sized, unbuilt): word-buffer reader, len/sym u8-pair tables.

## 1. Census (own probe + memo triangulation, digit-exact)

Probe: R2PROBE counter bed (tmp/r2decode/{genprobe.py,r2probe_dec*.c,
probe_cli*,census*.sh}) over bench corpus, port AND Apple bytes (local
oracle_probe; Apple bytes repro matrix DIVs exactly: mixed L1 34181/34181,
L5 32799/32796, L9 32708/32707; DIV-cell census d<=3 syms => bed on
port bytes transfers).
- L1/L5/L9: 99.86-99.93% of syms already in P10 unchecked rounds
  (tails 23-56 syms); mean main len text 4.70-5.02 / mixed 6.17-6.88;
  meta 1.78-2.02; lane skew ~0; no len-10 on bench (max len-9).
- L0: text 42.2% / mixed 53.6% rounds (bit-leg-capped npre: budget
  assumes 10b/sym, L0 consumes 4.2-5.3); 151624+60864 tail syms total.
- Zeros: 0 substreams (never touches Huffman; timer-floor cells anyway).
- ANSWER-r2decode-1 (B1, consumed): memo's independent census == mine
  digit-exact (e.g. text-L9 69889 + full lenhist + means); refill math:
  64b hold => 9.3-13.6 syms/refill main, 32-36 meta.
- ANSWER-r2decode-2 (attribution, consumed): sym loop still tops text
  clearly; on mixed, replay+match is 1.0-1.1x sym-loop by op proxy —
  reader bets correctly targeted on text; mixed also wants replay/match
  work (r2-store boundary; NOT touched here). x33-substream premise
  killed (measured 9-20/decode; max text-L1 20).
- NEEDS honored: N1 FULL+FAIL-parity gates on both variants (this doc);
  N2 Air medians to gate lane (no in-lane timing).

## 2. V1: u32 peek (HINT-P10-SYMDEC S1, P9 bet 1 shape)

Design (port/src/lzmesh_dec.c; v1-vs-base.diff, 141 lines):
unchecked32 (one memcpy-u32 via P6-W5 lz_u3_mc_ld32; BE leg assembles),
margin-4 budget (margin=2 reproduces P10 exactly), checked-tail +4/+2/
guarded ladder. Peek-identical all legs (4th byte unread: sh<=7,
maxlen<=10). Tables bit-identical (Moffat do-not-bed).
Gates (LOCAL): build 0 warn; units 1076 PASS; smoke 1088 PASS; FULL
12784 cells buckets {} PASS (NEW=0 FIXED=0); FAIL-parity 482/482;
census: totals+hists identical, L0 rounds->tail -80/-56 syms (0.03%,
predicted ~13/substream); asm: substream ldrb 52->36, ldr-w 14->32,
ldrh 41->25 (base fused ldrh+ldrb = 2 loads/sym).
PMU (xctrace CPU Counters rootless, decode-only looper text-L9 x300,
branch+l1d, r1..3, P22 method): ld -2.53% = 1.01 loads/sym (effect >>
spread 0.3-0.6%); branches -0.3% within spread (NO CLAIM, as designed);
cycles noisy (no claim). Cells: tmp/r2decode/pmu/cells.csv.

## 3. V2: re-guard loop (L0 tail -> rounds)

Design (v2-vs-v1.diff, 6 sites): for(;;) around both round phases; fresh
npre from current bpos each phase (budget monotone => sufficient),
capped by remaining; i%8==0 every phase (lane alignment); i strictly
grows (ends); FAIL exits unchanged. Converts text-L0 151624 tail syms
(5-branch checked path) into u32 rounds.
Gates (LOCAL): build 0 warn; units 1076 default + 1076 scalar, fail=0;
smoke 1088 PASS; FULL 12784 cells buckets {} PASS (NEW=0 FIXED=0,
873s wall); FAIL-parity 482/482;
census: L0 tails -> 8 syms each (99.997% rounds; 65+29 phases);
L1/L5/L9 splits bit-identical to V1/base (same code path there).
PMU (same method, text-L0 x300, V1-vs-V2, r1..3, retired <=0.2% spread):
branch -77.4% (-1.35M/dec), taken -89.9%, ld -40.7% (-585k/dec),
st -59.7% (bpos round-trips gone), cycles -51% (corroboration, NOT a
timing claim). Cells: tmp/r2decode/pmu-l0/cells.csv.

## 4. Mailbox

- QUESTION-r2decode-1 (B1 census) -> ANSWER-r2decode-1 (consumed sec1).
- QUESTION-r2decode-2 (post-P10 attribution) -> ANSWER-r2decode-2
  (consumed sec1; mixed replay note routed as r2-store boundary).
- Re-checked answers/ through finalize (2/2 closed, blocking 0).
- NEEDS: N1 honored (FULL+FAIL both variants); N2 to gate lane.

## 5. Files (branch lanes/r2-decode)

- port/src/lzmesh_dec.c (= V2; V1 intermediate in gate-queue).
- tmp/gate-queue/r2-decode/{MANIFEST.md,v1-u32peek,v2-reguard}/
  (full dec.c + diffs + READMEs; self-contained apply).
- tmp/r2decode/{genprobe.py,r2probe_dec*.c,probe_cli*,census*.sh,
  census*.tsv,census-raw*/} (beds) + {r2dec_loop.c,r2dec_{base,v1,v2},
  run_pmu*.sh,agg_dec.py,pmu/,pmu-l0/} (PMU) + {failparity.py,
  failparity-*.tsv} (B4) + {pre-*-smoke/,pre-*-full/} (prescreens) +
  {base/,v1/,v2/} (CLI snapshots) + oracle_probe + dec_{base,v1recon}.c.
- tmp/byteexact/LANE-R2-DECODE.md (this file). Mailbox: Q-r2decode-1/2
  + PARTIAL-r2-decode (main tmp/, parent force-adds at land).

## 6. Repro (local)

- Variants: MANIFEST.md apply lines; `cd port && make port_cli bench`
  (0 warn), `make unit` (1076 PASS), `make LZMESH_SCALAR=1 unit`.
- Prescreen: battery.py --oracle <base-cli> --port <new-cli> --seeds 17
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full (FULL),
  failparity.py <root> <new-cli> <tag> (B4).
- Census: census.sh (base probe) / census_v1.sh (V1 probe) <root>.
- PMU: run_pmu.sh / run_pmu_l0.sh <root> (needs xctrace + P22 opts).

## 7. APPLIED-HINTS + carried bets

- HINT-P9-SYMDEC bets 1-3 (reader pivot, T1 verdict) + HINT-P10-SYMDEC
  S1/S3 (u32 design, x8 precedent) + HINT-P22-PMU (xctrace method).
- ANSWER-r2decode-1 (B1 census/refill sizing) + -2 (stage attribution).
- CARRIED (sized, unbuilt): (a) word-buffer reader (8 hold/bits;
  refill/9-14 syms main; kills shift/or/mask + tab-index ALU; refill
  branches ~1/10 syms — price vs u32's 1-load floor); (b) len/sym u8
  pair tables (P10 micro: wash-or-win on M1, bed only if reader tops
  post-V1/V2); (c) mixed replay/match volume (r2-store territory).
