# DISTCOST — match distance-cost probing (0xE05, live host)

Tags: MEASURED = bytes out of Apple codec; INFERRED+chain = fits all cited points.
No SYMBOL/APPLE-DOC in this file (pure black-box). Depth max, fragments terse.

## 0. Method (own harness, own framing)

- `enc.c`: thin `compression_encode_buffer`/`decode_buffer` CLI, algo param. Built `-O2`, system libcompression, macOS 27 host.
- `walk.py`: own S2.8 block walk + C1–C12 checks. Verified exact on 10 vectors: empty (0 blks, `ff`), 1 B raw, 100 B run comp, 1 KB/50 KB random raw-only (+6 overhead), 4.5 KB text comp (all-RAW, tc=2), 1 MB zeros comp (27 B), 6.2 KB zeros+plants comp. Every walk: sum(ds)==input, terminator final, zero trailing, constraints ALL-PASS. MEASURED.
- `extract.py`: own token/length/distance decoder for all-RAW/REPEAT blocks + LSB-first lane reader for distance suffix bits. Balances (out==expect, all cursors exact) on ~250 decoded blocks. 40+ fresh distances verified exact 100–500000. First-byte rule + move-to-front replay confirmed by balance. MEASURED (grammar hypothesis from 02-PtA-S3, confirmed by balance — not assumed).
- Filler: zeros (random filler → raw blocks, unusable; zeros → single comp block, all-RAW, tc 3–9). Plants: nonzero P + distinct terms. Input self-checks (direct byte match-length) on Q2b+.
- Determinism re-verified: re-encode byte-identical. Roundtrip OK on probe vectors. MEASURED.

## 1. Q1 — near-vs-far EQUAL length: 54/54 NEAR

- L=20, near=1000, far ∈ {1200,1500,2040,2041,2042,3000,4088,4089,4090,5000,8184,8185,8186,10000,16376,16377,16378,20000,32761,50000,65529,100000}: all NEAR (fresh-coded, mlen=20). MEASURED.
- near=100, far ∈ {300,500,1016,1017,1018,1500,2041,5000}: all NEAR. MEASURED.
- Straddle pairs (bound±30): 1017,2041,4089,8185,16377,32761,65529: all NEAR. MEASURED.
- Same-bucket pairs (1500/1600, 3000/3100, 5000/5100, 10000/10100, 20000/20100): all NEAR. MEASURED.
- Ladder pairs (1000/5000, 1000/20000, 1000/100000, 5000/20000, 5000/100000, 20000/100000): all NEAR. MEASURED.
- L ∈ {12,16,24,32,48,64} @ (1000,5000): all NEAR, mlen==L exact. MEASURED.
- No far win anywhere. No 2^k boundary effect on equal-length choice. Tie-break = most-recent = cheapest. MEASURED.
- Verdict Q1: NEAR always. Cost-vs-recency indistinguishable here — Q2 resolves (no comparison at all).

## 2. Q2 — length-vs-distance: same-position DEGENERATE, lazy REAL

### 2a. Same position: NO tradeoff (first-adequate-wins, T=7)

- Ln=20 vs Lf=20..64 (ΔL 0..44), 12 distance pairs (Δsb 0..7): 174/174 NEAR, mpos==p2, mlen==Ln. Far never wins. MEASURED.
- Extreme Ln=12 vs Lf ∈ {20,32,64,100,200} (ΔL to +188, 17× longer): 5/5 NEAR. MEASURED.
- Far-in-isolation (2 plants, no competitor) @ {1000,2000,5000,20000,100000}: 5/5 found, exact len 20, fresh. Finder reaches 100K. MEASURED.
- Sub-threshold near (Ln,Lf) @ (1000,5000): Ln=5→FAR@ p2 (mlen 30/64); Ln=6→FAR@p2; Ln=7→FAR@p2+1 (skip! mlen Lf-1); Ln=8/9/10→NEAR@p2 (mlen==Ln). MEASURED.
- INFERRED+chain: hash chain holds ≥2 positions, searched most-recent-first, first with length ≥7 wins, NO cross-comparison, NO cost. Explains: all Q1 (near adequate → far invisible), Q2a (ΔL≤188 irrelevant), Ln≤6 fall-through, Ln=7 skip (current near-7, next far: lazy), Ln≥8 stay (next=near-adequate shadows far). 180+ points, zero exceptions.
- Adequacy threshold T=7 exact (6 falls through, 7 stops). MEASURED (boundary pair).
- 8-byte fresh matches TAKEN (mlen=8, fresh-coded, 0xE05). Tension with S3.9.c min-9 as hard floor — note, out of scope. MEASURED.
- Verdict Q2-same-position: no indifference curve exists (degenerate: near-adequate always wins). Claim "parser scores matches by distance cost" FALSE at same position.

### 2b. Lazy +1: COST CONFIRMED, steps at d+7=2^k, curve mapped

- Trick: Ln=7 → p2+1 sees near-6 (inadequate) → far surfaces. Current=fresh-7@near, next=fresh-(Lf-1)@far. Skip iff next wins lazy. MEASURED setup.
- Flip = min Lf with SKIP (token at p2+1, far). near=1000: far ≤8184 → flip Lf10 (next 9, Δ+2); far ≥8185 → flip Lf11 (next 10, Δ+3). Edge pinned EXACTLY at 8185 = 2^13−7 (8184→10, 8185/8186/8187→11, single-distance resolution). MEASURED.
- Full flip table (Δsb = sb(far)−sb(near), sb(d)=⌊log2(d+7)⌋−3):
  - Δsb 0,1,2,3 → flip Δ+2 (pairs: (1000,1200/1500/2040/2042/2060/3000/5000/8184), (5000,8000/20000), (2000,3000)). MEASURED, 11 pts.
  - Δsb 4,5,6,7 → flip Δ+3 (pairs: (1000,8191/8192/10000/16376/16378/20000/100000), (100,1200/5000)). MEASURED, 9 pts.
  - Δsb 8,9,10,11 → flip Δ+4 (pairs: (100,20000/50000/100000/200000)). MEASURED, 4 pts.
  - Δsb 12 → flip Δ+5 (pair (100,500000)). MEASURED, 1 pt.
  - 25+ flip points total (each = 3–8 encodes bracketing STAY/SKIP).
- INFERRED+chain: skip iff 4×(len_next − len_cur) > sb(far) − sb(near) + 4 (STRICT). Fits all 25/25; predicted 3/3 held-out big-gap flips (Lf12 ×3) + exact 8185 edge before running. Strictness confirmed by Δsb=8 flipping at Δ4 not Δ3 (12>12 false → stay).
- Cost form = suffix_bits steps (d+7=2^k), NOT bitlen(d) (would step at 8192; observed 8185). MEASURED distinction.
- Verdict Q2-lazy: claim CONFIRMED here — lazy +1 hash comparison prices Δdistance in suffix bits against 4×Δlength +4 penalty. Quantified curve above; formula INFERRED (fits all, alternatives not excluded — Ln=7 forced, current-length dimension untestable).

## 3. Q3 — rep discount: INFINITE (no fresh threshold to +80/+100)

- rep0 equal (zero-gap equidistant gap=21, rep-21 vs fresh-42, 20/20): REP sel=0. MEASURED (1/1).
- rep1-20 vs fresh-far-4000 len ∈ {30,50,80,100}: REP sel=1, 4/4, mlen=20. Fresh never wins to +80. MEASURED.
- rep short-circuits lazy: rep-7 (equidistant far=2000, sel=1) STAYS; fresh-7 SKIPS at 15/15 other fars (Lf=30). MEASURED.
- Fresh-win threshold: NONE observed. "Rep always wins" SUPPORTED (same-position, rep0+rep1).
- Verdict Q3: rep discount unbounded in tested range. No indifference point exists.

## 4. S5.8 verdicts (all 0xE05; S5.8 was UNPROVEN — now partial)

- Step 1 (rep/no-match taken as-is): SUPPORTED. rep0 (zg-eq20), rep1 (4/4 + far=2000 STAY vs 15/15 fresh SKIP). No lazy after rep. MEASURED.
- Step 2 (backward extension): OPEN — layouts lack preceding literals. Untested.
- Step 3 (>39 take it): INDIRECT SUPPORT, direct OPEN. t3 hash-1978 taken fresh (rep1-1 available, bypassed) vs t4 hash-20 → rep1 taken: consistent with hash>39 preempting rep check. Direct lazy-bypass untestable (Ln≥8 shadows far at +1; only Ln=7 exposes, Ln=7<39). INFERRED (order refinement below) + OPEN (direct).
- Step 4 (cost from distance bit-length): CONFIRMED for +1 hash comparison (cost = suffix_bits(d+7), strict 4Δlen>Δsb+4). No cost at same position. MEASURED curve + INFERRED form.
- Step 5 (rep0 at +1): OPEN — no rep0 match at +1 in any layout. Untested.
- Step 6 (hash at +1, single probe): REFINED. +1 uses SAME first-adequate chain (near-6 falls through to far at +1 — a "single most-recent probe" would stop at inadequate near). Cost comparison per §2b (penalty +4 in this comparison; S5.8.a's `+5`/`+8` not probed). MEASURED.
- Step 7 (+2 larger penalty): OPEN — untested.
- INFERRED order refinement (t3/t4 pair + zg + far2000): H-probe → H>39 take H fresh → rep0? → rep1+? → else H → lazy. S5.8's stated order (rep step-1 before >39 step-3) is INCOMPLETE as written: t3's rep1-1 (1978) lost to hash-1978 taken fresh. Chain cited; single-pair evidence — needs more rep1+long-hash points (construction untestable per §5 separation note — stays INFERRED-weak).

## 5. Method theorems (why naive probes fail; all MEASURED-backed)

- Through-match: equidistant + pre-query rep0-match ⟹ query prefix absorbed (d1bit Lf20/21 NOMPOS; rep1-Lf20 NOMPOS). Break iff p0 plant covers t3 source (Lf>21 → t3 fresh, rep demotes to rep1) or zero-gap (no t3). Proven by construction + observation.
- Shadowing: adequate (≥7) most-recent hides ALL older chain entries at that position (Q2a). Only Ln=7 exposes far at +1.
- Separation impossibility: rep0-vs-fresh-longer-different-distance and hash>39-vs-rep0-precedence are CONSTRUCTIBLY UNTESTABLE (plants perturb recent; proof sketches in session). Reported OPEN with reason, not for lack of trying.

## 6. Cross-selector spot (1 probe, Ln=8 Lf=64)

- 0xE09 byte-identical to 0xE05 (127 B, same 7 tokens). No level-9 lazy difference here. MEASURED.
- 0xE01 differs (9 tokens; 6-byte matches taken: len-6/dist-71, len-6/dist-15) — adequacy T lower/faster path; query still near-8 (first-adequate holds). MEASURED.
- 0xE00 literals-only (tc=1, dc=0, lit-HUFFMAN). Extractor correctly refuses (HUFFMAN). MEASURED.

## 7. Unresolved (OPEN with data or reason)

1. S5.8 step 2 (backward extension over literals): no design run. Needs literals immediately before query.
2. S5.8 step 5 (rep0 at +1): no design run. Needs rep0 match at p2+1 with hash competitor.
3. S5.8 step 7 (+2 penalty): no design run.
4. S5.8 step 3 direct (long-current lazy bypass): untestable via fresh (shadowing forces Ln=7<39). Indirect support only.
5. hash>39 vs rep0 precedence: separation-impossible (see §5).
6. rep0 vs fresh-longer: through-match/dense-cap impossibility (see §5). rep0-equal only (REP wins).
7. Lazy curve Δsb≥13 (far ≳1–2 MB): untested (to 501 KB done). Predict Δ5 at Δsb 13–15, Δ6 at 16+ per fit.
8. Formula uniqueness: 4×/strict/+4 fits 25/25 but current-length dimension fixed (Ln=7 forced) — alternatives with same boundary unexcluded. INFERRED, not proven.
9. Selector generality: T=7 + lazy curve are 0xE05-only (0xE01 takes 6-byte; 0xE09 1-probe identical).
10. Mixed raw+comp streams: not reproduced in this probe set (all vectors single-block). Framing walk itself verified on both kinds separately.

## 8. Files (all in this dir)

enc.c, enc, walk.py, extract.py, q1.py, q1_results.tsv (54 rows), q2.py, q2_results.tsv (176 rows), q2b.py, q3.py, DISTCOST.md. Per-case .bin/.lz retained.
