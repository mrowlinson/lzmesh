# TIEBREAK — parser tie-break probing (0xE05, live host)

Style: numbers first, terse fragments. Tags: MEASURED / INFERRED+chain / APPLE-DOC.
Scope: Part A S5.2/S5.8 UNPROVEN — test exact-tie determinism + direction.
Method: own C harness (mesh_tie.c) + scripts, RAW/REPEAT-mode token/distance reads.
Framing: own walk (S2.8) verified first, all cases MATCH (sum==n, END final, 0 trailing).

## 0. Walk + window [MEASURED]

- 0,1,2,10,21,22,30,100,1000B runs; AB/ABCD periods; rand100/1000; text450; all tie inputs (n=35..146): WALK result=0 sum==n MATCH. dec_scratch=65536 enc_scratch=1388428.
- 21B run → RAW (27B). 22B run → COMP (23B, flags 0x0049, tok1 len1 lit1 dis0, EMPTY bitstream). Threshold 21/22 confirmed.
- Small COMP (counts ≤10): modes RAW/REPEAT, tokens/distances byte-readable. Distances ≤8 (sb=0): bitstream EMPTY, distance EXACT from sym (d=1+low3).
- Periods 2..8: sym=p-1 EXACT, EMPTY. Periods 9,10,12,16,20,24: syms 08,09,0B,0F,0B,0F match S3.11 (sb=1). p12 vs p20 share sym 0x0B (suffix differs) — same-sym lattice confirmed.
- Suffix widths [MEASURED, contradicts S3.11.a]: s=1 payload 0x02/0x03 (2 bits: suffix+1); s=2 payload 0x04 (3 bits: suffix00+1). Encoder writes sb+1 bits for s≥1, 0 bits for s=0. S3.11.a "low sb bits, leading 1 not transmitted" FALSE for s≥1. Decoder read width OPEN (single-dist roundtrips pass either way; need same-lane multi-dist length test).
- Terminator len2 rep0 CONFIRMED when trailing literals exist (t lit2/1 + match2 rep0). Overruns decoded_size by 2 (e.g., ds=79 written=81) yet decodes OK → decoder clamps to decoded_size [MEASURED, clause absent in Part A lines 1-1001].

## 1. Two-new exact tie, same pos (Q1a, Q3 same-pos)

Construction: X+P(L)+F1(1)+P+P, f1=1 f2=0. D12=L+1, D_near=L, D_far=2L+1. Caps via F1[0]≠P[0], input end. Both new (D_near≠recent).

- L=25: D12=26 D_near=25(sym10 s2) D_far=51(sym12 s2). Same sb=2, same cost. n=77 → COMP 58B. tok2 len1 lit27 dis2. t1: lit0 match25 new sym10 → NEAR. Lanes 04 04 confirm D26+D25 (not D51=07). [MEASURED]
- Far-longer +1 (far26 near25): t1 match25 sym10 → NEAR (far ignored). [MEASURED]
- Far-longer +26 (far51 near25): t1 match25 sym10 → NEAR; far continuation becomes separate T2 (match26 D51 sym12 at pos77). [MEASURED]
- L=27: D28/D27(sym12)/D55(sym16), len27 → NEAR sym12. [MEASURED]
- Determinism: tie25_base 10 iters + 5 xproc identical; tie27 10 iters identical. [MEASURED]

Verdict: NO TIE OCCURS. Far never taken even +26 longer at equal cost → far not in candidate set. [INFERRED+chain: equal-cost longer-ignored ⇒ single hash slot holding most-recent only; alternative (tie-break prefers near by >26B gain) implausible.]
Choice always most-recent-position (=smallest distance) trivially (sole candidate). Deterministic. Same-cost lattice moot at same pos.

## 2. Lazy p vs p+1 equal gain (Q1c, Q2, Q3 same-cost)

Construction: A*100 + [a0,O,X] + [O,b8,b9,Y] + Fc + [a0,O,b8,b9,c]. M0 at p (len9 D0), M1 at p+1 (len10 D1). Same sb → gains tie (9-C vs 10-C-1).

- Tie A (s1): q0=100 q1=110 p=121. D0=21(sym0C) D1=12(sym0B). n=133 → COMP. t2: lit3 match9 new D21 → M0 CURRENT. M1 (10,D12) rejected. [MEASURED]
- Tie B 10v11 (s1): X=b8,c=Y. M0=10 M1=11 tie → M0 (lit2 match10 D21). [MEASURED]
- Tie C (s2): Fc13, p=134. D0=34(sym11) D1=25(sym10). M0=9 M1=10 tie → M0 (lit16 match9 D34). [MEASURED]
- Control M1+1 gain (11v9): → M1 lazy (lit4 match11 D12). Proves M1 considered when strictly better. [MEASURED]
- Control M0 better (10v10): → M0. [MEASURED]
- Determinism: all 3 ties 10 iters + 5 xproc identical. [MEASURED]

Verdict: EXACT GAIN TIE → CURRENT (p, no skip). Requires strictly greater gain to skip.
Direction (Q2): first-found (M0) WINS over smallest-distance (M1: D12<D21, D12<D21, D25<D34) and most-recent-position (p+1>p). 3/3 discriminated (construction forces D1<D0 since q1 most-recent O ⇒ q1>q0+1 ⇒ D1<D0; symmetric D0<D1 impossible without overlap conflict). [MEASURED + INFERRED layout argument]

## 3. Match-vs-literals (Q1b)

Construction: A*100+F0(10)+P(L)+F1(D-L)+P+S(2). Isolated match L at D. Taken = token+dis present; else literals+terminator.

- D=12(s1): L5,6 NOT (tok2 dis0); L7,8,9,10 TAKEN (tok3 dis1 sym0B, match L). Threshold 7. [MEASURED]
- D=8(s0): L5 NOT; L5D8 NOT; L6D8 NOT; L7D8 TAKEN (match7 D8 sym07 EXACT). Threshold 7 at cheapest cost → rule-based, not cost-based. [MEASURED]
- D=40(s2): L5,6 NOT; L7,8,9,10 TAKEN (sym17). Threshold 7. [MEASURED]
- D=200(s4): L6 NOT; L7,8 TAKEN (sym27). Threshold 7. [MEASURED]
- D=1000(s6): P L7 TAKEN, P L6 NOT (consistent). BUT accidental len3 new D672 (sym37) TAKEN at pos978 (unique 3-byte repeat, verified). Contradicts monotonic threshold. [MEASURED anomaly, OPEN]
- Determinism: minL7D12 + minL6D12 5 iters identical. [MEASURED]

Verdict: fresh threshold L≥7 taken / L≤6 literals, distance-independent (s0–s4). No equal-cost tie observed (discrete jump 6→7). CONTRADICTS Part A S3.9.c "min 9, never fresh <9" (observed 7,8 fresh new). [MEASURED contradiction]
Note: L=7 taken despite 8th byte differing (S[0]≠F1[0]) → finder hash ≤7B or multi-hash; S3.9.c "hashes 8B words" insufficient alone. Hash-length vs min-length not separable black-box (same output). OPEN.

## 4. Same-cost lattice (Q3)

- Same sb = same encoder bits (s+1 for s≥1 per §0; 0 for s=0). Lattice = same-sb buckets: s1:9..24, s2:25..56, etc. Same sym covers 2+ distances (e.g., 0x0B: d12 suffix0 / d20 suffix1; payload 02 vs 03). [MEASURED]
- Same-pos same-cost: moot (single candidate, §1). Taken = most-recent-position always. [MEASURED+INFERRED]
- p-vs-p+1 same-cost (same sb, L1=L0+1): taken = CURRENT (M0). 3/3 (s1×2, s2×1). [MEASURED]

## 5. Rules (byte-identity contract additions, all [MEASURED] unless noted)

- R-TB1: same-pos fresh candidates: only most-recent occurrence considered (single slot). No tie-break needed. Deterministic.
- R-TB2: lazy p-vs-p+1: skip iff gain(p+1) > gain(p) strictly; tie → stay (current). Gain includes distance cost (same-sb ties broken to current; +1 gain skips).
- R-TB3: fresh有利 threshold: L≥7 take, L≤6 skip (s0–s4 tested; s6 P-consistent). Cost-independent in tested range.
- R-TB4: terminator: trailing literals + len2 rep0; decoder clamps to decoded_size (overrun OK).
- R-TB5 (encoder widths): distance suffix lanes carry sb+1 bits for s≥1 (suffix + leading 1, LSB-first), 0 bits for s=0. [MEASURED encoder; decoder OPEN]

## 6. Unresolved (OPEN with data)

- U1: D1000 accidental fresh len3 taken (pos978 D672, unique). Vs threshold 7. Single case, random filler. Need structured retest (no random) + suffix decode to confirm D672 (lanes under HUFFMAN lits). Data: v_minL6D1000.bin, tok e1 len1 dis sym37.
- U2: decoder suffix read width (s vs s+1 for s≥1). Need 33+ same-sym distances (REPEAT dis) to force 5+/lane: lane0 len 1 (s) vs 2 (s+1). Data: s1 payloads 02/03, s2 04 (encoder s+1 firm).
- U3: rep-vs-rep / rep-vs-new equal-length ties: judged IMPOSSIBLE (intermediate occurrence updates recent before p; chain in §7). No construction found; not proven exhaustive. No data (absence).
- U4: hash length(s): 7B matches without 8B hash ⇒ ≤7B or multi-hash ("three hashes" S5.7.c untested). Threshold 7 consistent with 7B hash or 4B+min7. Not separable. Data: L7D12 taken with S[0]≠F1[0].
- U5: S3.9.c min9 vs measured min7: direct contradiction. S3.9.c method (gain step) vs ours (taken/not). Both 0xE05? S3.9.c level unspecified in allowed lines. Need level sweep (0xE00/01/09) — out of scope (0xE05 only).

## 7. Chains (INFERRED)

- Single-slot (§1): equal-cost far+26 ignored ⇒ far absent from candidates ⇒ one entry/hash (most-recent). Alt (near bias >26B) rejected as implausible; lazy (p+1) proven sensitive to +1 (§2), so parser is gain-sensitive — same-pos insensitivity ⇒ absence, not preference.
- Rep-tie impossibility (U3): tie needs S at p-R0,p-R1,p with R0≠R1 both ≥7-matched. Second S (p-R1) parsed before p (no cover) ⇒ match at R0-R1 updates recent ⇒ at p rep0≠R0. Covering second S needs overlapping different-pattern match (bytes conflict). Hence no equal-length rep tie constructible. Strength: argument, not proof.
- p-vs-p+1 D1<D0 forced: M1 needs q1 most-recent O ⇒ q1>q0+1 ⇒ D1=D0+1-(q1-q0)≤D0-9. Discriminates first-found vs smallest without symmetric case.

## Evidence index (scratch files)

- mesh_tie.c (own harness, walk+RAW/REPEAT dump+replay), gen0_walk.py, gen1_dist.py, gen1b_suffix.py, gen1c_suffix2.py, gen2_tie.py, gen2b_tie25.py, gen2c_farlong.py, gen2d_far51.py, gen3_lazy.py, gen3b_lazy2.py, gen3c_lazy3.py, gen4_minmatch.py, gen4b_thresh.py, gen4c_s0.py, gen5_final.py, diag_acc.py, v_*.bin (inputs).
- Key vectors: v_tie25_base.bin (77B→58B, sym10 near); v_tie25_farlong (79B, far26 ignored); v_tie25_far51 (104B, far51→T2); v_lazy2_tie (133B, M0 9v10); v_lazy2_10v11; v_lazy2_s2tie (146B); v_minL7D12 (taken) vs v_minL6D12 (not); v_minL6D1000 (anomaly len3).
