# HINT-R3-DEC (decv2-era decode census: L0-guard CLOSED, guard work EXHAUSTED, replay/lit scope)

CONSUMES: HINT-R2-DEC (sec2 gap CLOSED below) + ANSWER-r2decode-1/2
(all R2 numbers reproduced exactly @969b3e5cf) + HINT-P10-SYMDEC
(S1/S2 shipped as decv2, priced below) + LANE-R2-ENC9 (A4 drain-fuse
shipped; duel-shave staged, sec7). TARGET: r3-textdec + r3-mixdec
(top-5 gaps now decode-led: text L9/L5/L1 dec -82..-83%, mixed L5
dec -77.3%). Box local, ZERO timing. BEDS: tmp/r3memo/{mkdec3.py,
census-dec3.c,census-all.txt} on lanes/r3-memo. GATES: 12/12 census
out == port_cli out == corpus bytes; local enc sizes == matrix TSVs
12/12 (138269/82232/79704/79169/87875/34181/32799/32708/79/27);
R3R row-identity 92/92 (nun+nch==n, mun+mch==used); build 0 warn.

## 1. L0 GUARD-COVERAGE GAP: CLOSED (supersedes HINT-R2-DEC sec2)

R2-V2 re-guard converted L0's checked tail to u32 rounds:
text-L0 main unchecked 262136/262144 = 99.997% (was 42.2%);
mixed-L0 131064/131072 = 99.994% (was 53.6%). Meta unchecked 100%
on all 8 cells (mch=0 everywhere; L0 meta 336/1024 un).
L0 main phases: 71 (text, 6 sub) / 37 (mixed, 4 sub); FULL only
12/8 — the 59/29 clipped phases do the real re-guard work.
L1/L5/L9: every phase FULL (2/substream: 1 sweep + 1 micro),
checked tails 0-7 syms/substream, no whale (max nch 7).
VERDICT: guard-hoist work EXHAUSTED. No further guard bet has
scope (<=0.14% checked anywhere, <=8 syms/decode on L0).

## 2. ATTRIBUTION CORRECTION: L0 dec +2.0-2.2x is decv2, NOT store

R1 vs R2 byte TSVs are cell-identical (same sizes, verdicts,
hashes; L0 IDENT both rounds): port L0 bytes UNCHANGED across R2,
so L0 decode inputs are unchanged, so the L0 dec gains (text
563.06->1238.38 = 2.20x; mixed 606.80->1225.49 = 2.02x) are 100%
decoder-side = decv2's checked-tail elimination (+u32), the only
L0 decode-scope change with ~50%-of-syms coverage. The regate's
"CLOSED (store-L0TRY ship, all 4 L0 cells)" holds for the two L0
*enc* cells only; the two L0 *dec* cells belong to decv2.
Corollary: L1/L5/L9 dec flat (+0.1-0.6pp) because the reader was
already 99.9% unchecked pre-decv2 — the u32 swap (3 L1-hit loads
-> 1 ld32) washed in-matrix. No mystery remains.

## 3. READER-BET CEILING (counts-backed)

decv2 removed ~2 loads + shift/or/mask per sym on 99.9% scope and
realized +1.1-2.6% port-side (+0.1-0.6pp gap). Any further per-sym
reader shave has strictly less scope. Cap per-sym reader bets at
~+1-3%: the -76..-83% gaps (need 4-6x) cannot come from the reader.
DO-NOT-BED (scope): u32-only checked path (<=56 syms/decode);
byte/edge-leg removal (0 valid-corpus hits: fast u32=all checked,
b3=edge=null=0 — legs exist for FAIL-parity only).

## 4. MATCH-COPY HISTOGRAM (replay sizing; code already word-shaped)

Scalar body (:473-564) is NOT a byte loop: d==1 fill64, d>=8 word64
loop + mc_tail, d2..7 unrolled switch; NEON d>=16&n>=16 bulk.
Coverage per decode (matchB text 253-256kB / mixed 109-113kB):
- text (L1/L5/L9): n<8 = 57-70% of calls, 36-57% of bytes; n8-15 =
  43-64% of bytes (L9: 91485/163730/1004); n>=16 <=0.4% of bytes;
  d<8 bytes <=0.6%; wordok (d>=8&n>=8) 43-64% of bytes; d==1: 0.
  NEON covers 416-928B (<=0.4%). Residual = per-call fixed cost
  (32k calls) + tails, not copy shape.
- mixed (L1/L5/L9): n>=16 bytes 66-67% (75kB); d<8 bytes 44-47%,
  of which d==1 fills are 99% (L5: d1B 49148/49450; L9: 49990/
  50089 — fill64 path already); NEON bulk 21-24kB (~20%).
VERDICT: match_copy micro-shapes COVERED on both corpora. No big
copy bet left; remaining replay volume = dispatch + lit (sec5).

## 5. LIT-COPY: 100% memmove-able BYTE LOOP (exact scope)

Leg split: fill=0 ptr=100% ssb=0 capstop=0 on all 6 text/mixed
cells (zeros: fill 64k). Single site :2286
(dst[]=lit_p[] byte loop). Scope: text 5.7-8.9kB / mixed
18.0-21.5kB per decode. Small, exact, unpriced — lane's cheapest
sized bet (memmove/u64 + FULL gate).

## 6. STAGED A2 ITEMS CLOSED + PER-BLOCK/SUBSTREAM TABLES

- lanes_parse: 3-6 calls/decode, index-only work (O(ib) bit reads;
  bs_len recorded 20-138kB is NOT work) — NEGLIGIBLE, not a target.
- R3R: 92 per-substream rows (si,n,used,mun/mch,nun/nch,phm/phn)
  in census-all.txt — no whale substream on any cell.
- R3B: per-comp-block (ds,syms,matchB,toks) — text blocks even;
  mixed blk1 ~65% of matchB (L5: 72852/113130; L9: 71810/113015).
- Build: 22-48k ops/decode (7-15% of sym-loop op-proxy) — still
  never the whale (A2 stands).

## 7. ORDER FOR r3-textdec / r3-mixdec (+ r3-enc9 pointer)

1. PROFILE FIRST (N1, third ask): counts bound, profile prices.
   Prime suspect per counts: replay dispatch on text (32k tokens
   x tok/lit/len/dist fetch + lit_run + dist_resolve + match_len
   + branch chain — largest unoptimized volume) and lit byte-loop
   + short-match call overhead on mixed. Reader-only bets cap sec3.
2. lit memmove (sec5 scope) + token-dispatch shave as sized above.
3. No guard/reader/copy-shape bets (sec1/sec3/sec4 exhausted).
4. r3-enc9 (mined, no new bed): best unconsumed = K5/K4C
   compare-shave (ANSWER-r2enc9-2: K5 Dlen<=-5 EXACT 4/4 covering
   23-37% of hash wins with ZERO cost evals; K4C 21-30%; staged
   in LANE-R2-ENC9, unshipped — enc9a4 was drain-fuse only).
   Query-side volume still open (slot_best on 100% of duels:
   32k text / 5.6k mixed calls vs 737-5263 wins). Memo stages
   B-L9DELTA re-bed post-enc9a4 on ASK.

NEEDS: N1 lane profiles (textdec+mixdec) adjudicate dispatch
share; N2 Air medians for ship claims. Staged: token-dispatch
op/branch census (per-leg fetch counts) on ASK.
