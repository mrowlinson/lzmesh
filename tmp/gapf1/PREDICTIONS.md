# GAPF1 PREDICTIONS DECK — committed BEFORE any probe runs

Style: terse fragments. Depth max. Pred=meas required per claim.
 Wall: predictions derived ONLY from LZMESH docs/02 S5.8+S3.9+S5.7+S2/S3 (READ-ALLOW)
 + GAPTABLE.md F1 one-line probe designs (sibling OURS, allowed). No CR text read.
 Constants: 7 / 39 / +5 / 4x / +4 / +8 / ORDER / L9-full / E01-1B / gap50 / s1025 /
   tie-break / L5-sub-+3 / p-len2 / s3 / T3-2B / E01-slot / +3B / min9.

## Method (fixed before probes)
- Harness: own C dlopen/-lcompression encode+decode, selectors E00/E01/E05/E09.
  Own Python block parser per S2/S3 (container walk, footer, byte-region split).
  Inputs small (43..600B) → single compressed block, counts ≤10 → RAW/REPEAT modes
  → tokens readable w/o Huffman. If any cell shows HUFFMAN: redesign smaller, rerun.
- Observables per cell: enc_len, full hex, block parse (modes/counts/tokens/len/dist),
  decode round-trip MOK (Y/N via Apple decode + memcmp), verdict (TAKE/LAZY/etc).
- Verdict rule: token stream decides. TAKE = current-position match emitted as token
  at p (lit_run covers pre-p literals, match len/d as planted). LAZY(+1/+2) = token
  at p covers p as literal(s) then match token at +1/+2. BACKEXT = token match starts
  < p (extends over preceding literals). SIZE-STEP alone never CLOSES; tokens must agree.
- Filler: distinct-byte ramp (pos%251)+1 for <251B (zero accidental matches); planted
  matches copied exactly, capped both ends by forced mismatches unless cell tests cap.
- Prefix-causality control: every trap has control twin (challenger killed by 1B flip);
  twin MUST show TAKE. If twin ≠ TAKE: construction broken, cell VOID, redesign.
- Decode+MOK every cell at E05 (+E09/E01 where cell says). MOK=N → cell VOID + report.
- Bisection: flip searched by 1-step sweep across predicted edge; edge = last-N/first-Y.

## Wave plan (flush each wave; 90 cells total, need ≥80)
- WA backext F1-001..009 (9). WB long F1-010..020 (11). WC rep/new F1-021..032 (12).
- WD masked/ORDER F1-033..042 (10). WE L9/E01/ladder F1-043..054 (12).
- WF gap50/s1025/tie F1-055..068 (14). WG L5sub/plen2/s3/T3 F1-069..080 (12).
- WH E01slot/+3B/min9 F1-081..090 (10).

## WA — backext 0..8 take-Y-N (C1=7)
Construction (all E05): filler ramp 64B prefix; anchor A at [8..8+20); decision match
 M0 at p=48 len 12 dist 40 (fresh: never used before, so recents≠40); preceding run
 R = k bytes before p equal to bytes before A (backext runway k=0..8); cap byte at
 p-k-1 forced mismatch; M0 end capped. Challenger at +1: none (killed) → any LAZY
 can only be backext. Predict: backext extends min(k,7)? + takes immediately.
- F1-001 k=0: pred NO-EXT, TAKE p len12. tokens: lit_run=?, match len12 dist40(new).
- F1-002 k=1: pred EXT-1, token match starts p-1 len13. TAKE.
- F1-003 k=2: pred EXT-2 len14. TAKE.
- F1-004 k=3: pred EXT-3 len15. TAKE.
- F1-005 k=4: pred EXT-4 len16. TAKE.
- F1-006 k=5: pred EXT-5 len17. TAKE.
- F1-007 k=6: pred EXT-6 len18. TAKE.
- F1-008 k=7: pred EXT-7 len19. TAKE. (edge: last full extension)
- F1-009 k=8: pred EXT-CAPPED-7 (starts p-7, len19, leaves 1 literal) OR NO-EXT.
  Predict CAPPED-7 (up-to-7 wording = cap, not all-or-nothing). TAKE either way.
  CLOSED iff 001..008 all EXT==k and 009 shows cap-7 exactly.

## WB — long 35..45 take-all (C2=39)
Construction (all E05): M0 at p len L=35..45 fresh dist 60; strong challenger M1 at
 p+1 rep0 len L+6 (planted: first force D1=recent via setup match at p-30 len10 dist
 D1=25; then M1 at p+1 len L+6 dist D1). If lazy runs, M1 MUST win (beats by 6 ≫
 any penalty). If long-take fires, M0 taken, M1 ignored. Predict: L≤39 LAZY(+1);
 L≥40 TAKE (M0). Edge between 39/40.
- F1-010 L=35: pred LAZY+1. - F1-011 L=36: LAZY+1. - F1-012 L=37: LAZY+1.
- F1-013 L=38: LAZY+1. - F1-014 L=39: LAZY+1 (last lazy). - F1-015 L=40: TAKE (first take).
- F1-016 L=41: TAKE. - F1-017 L=42: TAKE. - F1-018 L=43: TAKE. - F1-019 L=44: TAKE.
- F1-020 L=45: TAKE. CLOSED iff single flip 39→40, no flip elsewhere.

## WC — rep-vs-new +4/+8 edges (C5/C6)
Wording in S5.8: step5 rep0@+1 wins "if length beats current by enough to cover cost";
 step7 rep0@+2 "larger fixed penalty". S5.8.a names +4 and +8. Predict: +1 needs Δ≥+4
 (rep challenger vs fresh current, equal-cost baseline); +2 needs Δ≥+8.
 Baseline: M0 fresh len 20 dist D0 (large-ish, fixed); challenger rep0 len 20+Δ.
 Isolate rep-vs-new by holding distances fixed within sub-battery.
WC-a +1 edge (M1 rep0@+1 vs M0 fresh@0), Δ sweep:
- F1-021 Δ=+2 (22v20): pred TAKE. - F1-022 Δ=+3: pred TAKE (last take).
- F1-023 Δ=+4: pred LAZY+1 (first lazy). - F1-024 Δ=+5: LAZY+1.
- F1-025 Δ=+6: LAZY+1. (CLOSED iff flip 3→4.)
WC-b +2 edge (M2 rep0@+2 vs M0 fresh@0, +1 killed):
- F1-026 Δ=+6 (26v20): pred TAKE. - F1-027 Δ=+7: pred TAKE (last take).
- F1-028 Δ=+8: pred LAZY+2 (first lazy). - F1-029 Δ=+9: LAZY+2. (flip 7→8.)
WC-c direction flip (M0 rep0 len20 vs M1 fresh@+1 len20+Δ): does +4 hold both ways?
- F1-030 Δ=+4 fresh-challenger: pred LAZY+1 (symmetric). - F1-031 Δ=+3: pred TAKE.
WC-d new-vs-new (+1 fresh vs current fresh, both new dist, similar bitlen):
- F1-032 Δ=+4: pred LAZY+1; if TAKE → penalty asymmetric (rep discount), record OPEN.

## WD — masked p+1/p+2 grids + ORDER (C7)
WD-a masked grid (M0 fresh len16; challengers each len24 = always-win-if-considered):
- F1-033 none (+1k,+2k): pred TAKE. (control)
- F1-034 +1rep only: pred LAZY+1.
- F1-035 +1fresh only: pred LAZY+1.
- F1-036 +2rep only: pred LAZY+2.
- F1-037 +1rep AND +2rep: pred LAZY+1 (+1 beats +2).
- F1-038 +1fresh AND +2rep: pred LAZY+1.
WD-b ORDER (+1rep vs +1fresh both winning; which wins reveals step5<step6 order):
 both len24 at +1 (rep uses recent D1; fresh uses new D2; both capped to coexist?
 construction: D1≠D2, bytes arranged so both matches valid — pick D1=25,D2=60 with
 compatible overlaps; if infeasible, use Δ ladder: rep 24 vs fresh 26 and vice versa).
- F1-039 rep24 vs fresh24 tie: pred rep wins (step5 first) → LAZY+1-rep.
- F1-040 rep24 vs fresh26: pred fresh wins (length beats order?) OR rep (order absolute).
  Predict fresh (score-based, order only breaks ties). If rep → ORDER absolute, record.
- F1-041 rep26 vs fresh24: pred rep. - F1-042 +1fresh-only vs +1rep-only byte-compare:
  pred different token dist (fresh=new_dist=1 token; rep=new_dist=0) — validates grid labels.

## WE — L9-full-vs-probe + E01-1B + ladders
WE-a L9+1 isolation (C8): craft +1 match findable by full search but NOT by single
 probe. Single-probe model (from S5.7c/S5.8.6 wording): one hash lookup at +1.
 Probe-miss construction: flood hash slot? Without hash formula, approximate: plant
 decoy: at +1, true match dist D_true; also plant 2+ other occurrences of +1's first
 8B at other distances inserted EARLIER (hash chain collision → single probe returns
 wrong candidate, full search finds true). Predict L5 takes M0 (misses +1), L9 goes
 +1 (finds). 6 cells varying decoy count/geometry:
- F1-043 0 decoys (control): pred L5==L9 bytes, both LAZY+1.
- F1-044 1 decoy earlier: pred L5 LAZY+1 still (probe hits true? depends chain order).
  Predict L5==L9 (1 decoy insufficient).
- F1-045 2 decoys: pred L5 TAKE, L9 LAZY+1 (first divergence).
- F1-046 3 decoys: pred L5 TAKE, L9 LAZY+1.
- F1-047 decoys AFTER (not earlier): pred L5==L9 LAZY+1 (chain order matters).
- F1-048 same as 045 but E05-vs-E05 rerun determinism: pred byte-identical (control).
WE-b E01-1B minimal pair (C9: E01 = rep0-2B-check else single-hash, no lazy):
- F1-049 E01 pair A: rep0 2B-match present at p, better fresh nearby: pred E01 takes
  rep0-2B (fast path, no lazy), E05 takes better (lazy). Minimal pair base.
- F1-050 E01 pair B = A +1B flip killing rep0-2B: pred E01 flips to hash path (bytes
  change >1B diff in token stream), E05 nearly unchanged. If E01 identical A→B →
  1B-hypothesis wrong, OPEN.
WE-c ladders L1/L9 (level parse ladders: sweep match-length threshold per level):
- F1-051 L1 (E01) len ladder L=2..9 single-match input: pred takes len≥2? (rep0 path)
  fresh takes len≥9? Record take/no-take per L.
- F1-052 L9 (E09) same ladder: pred same takes as L5 (levels change effort, not grammar).
- F1-053 E00 (literal-only) control: pred NO matches ever (tokens all lit? block still
  compressed w/ matches absent; sizes largest).
- F1-054 E00 vs E01 byte-compare on WE-c input: pred differ (E00 lit-only vs E01 hash).

## WF — gap50 / s1025 / tie-break
WF-a gap50 sweep (C10; name-only inference: gap of ~50 between matches influences
 parser, e.g. skip-ahead or cost horizon): two len-12 matches separated by gap G.
- F1-055 G=40: pred both taken, 2 tokens. - F1-056 G=45: same. - F1-057 G=50: same?
  Predict NO behavioral edge (gap50 = geometry note, not threshold) → all identical
  token counts; any flip → fit edge, record. - F1-058 G=55, F1-059 G=60: same.
  (5 cells; CLOSED if flat or single edge found + bisected.)
WF-b s1025 rebuild (C11; inference: size/stride 1025 ≈ 1K+1, maybe hash/budget step):
 inputs of total size S around 1025 with identical prefix; compare first-block bytes.
- F1-060 S=1023 vs 1024: pred identical prefix bytes (prefix-causal, S5.7.d warns only
  hash_bits steps at 2^k-1: 1023=2^10-1 IS a step candidate!). Predict MAYBE-DIFF at
  1023→1024 (hash_bits step). Record DIFF/SAME.
- F1-061 S=1024 vs 1025: pred SAME. - F1-062 S=1025 vs 2047/2048 step pair: pred
  DIFF at 2047→2048 iff hash-step visible; s1025 itself SAME. (If 1025 flips but 2047
  doesn't → s1025 special, OPEN-new.)
WF-c tie-break non-periodic (C12: exact ties on non-periodic carriers):
- F1-063 tie +1rep len20 vs +0fresh len20 (Δ=0): pred TAKE (incumbent wins ties).
- F1-064 tie +1fresh vs +1rep both len20: pred rep (ORDER).
- F1-065 tie +2rep vs +1rep both len20: pred +1 (earlier wins).
- F1-066 tie two fresh at +0 (two distances, same len): pred smaller distance? or
  first-found? Predict smaller-dist wins. Record either, needs 2nd pair to confirm.
- F1-067 tie on text-fragment carrier (non-periodic real words): pred same rule as
  synthetic (tie rule context-free). - F1-068 tie with Δ=+4 exactly at edge: pred
  LAZY (≥ wins, not >). Confirms edge inclusivity.

## WG — L5-sub-+3 / p-len2 / s3 / T3-2B
WG-a L5-sub-+3 (C13; inference: L5 subtracts 3 somewhere, e.g. effective-len or cost):
 vary challenger length in +1..+5 window where +3 matters; look for flip at 3 not 4.
- F1-069 Δ=+3 @L5 vs @L9: pred both TAKE (per WC); if L5-LAZY but L9-TAKE → L5-sub-3
  confirmed (L5 needs only +3). - F1-070 Δ=+3 short-match variant (M0 len10): pred
  same as 069. - F1-071 Δ=+4 short: pred LAZY both.
WG-b p-len2 hunt (C14; len-2 matches: only legal terminator per S3.9.b/S5.3.a?):
- F1-072 craft input forcing mid-block len2 opportunity (rep0 len2 mid-parse, no longer
  alternative): pred NOT taken mid-block (min-useful-9), only block-terminator len2
  exists in dump. - F1-073 terminator census: every E05 single-block dump MUST end
  with len2-rep0 token (S5.3.a). Pred holds on all WA..WF dumps (meta-check).
WG-c s3 census (C15; inference: step-3/short-3 census: short matches 3..8 takes?):
- F1-074..077: single fresh match len L=3,5,7,8 alone in block (no competition):
  pred NONE taken (min9: need ≥9); tokens show all-literal + terminator. Any take →
  min9-scope OPEN.
WG-d T3-2B (C16; inference: token-3 / 2-byte divergence pair):
- F1-078 base input with ≥3 tokens; - F1-079 = base +2B flip at token-3 site: pred
  token-3 changes, tokens 1-2 identical (causality), tokens 4+ MAY change (recents).
- F1-080 T3-2B L9: pred same locality at L9.

## WH — E01-slot / +3B upstream / min9-scope
WH-a E01-slot matrix (C17: which rep slot does E01 fast-path check? S5.7c says rep-slot 0):
- F1-081 rep0-only 2B present: pred E01 takes it. - F1-082 rep1-only 2B (rep0 killed):
  pred E01 does NOT take (slot0 only) → hash path. - F1-083 rep2-only: pred not-take.
- F1-084 rep3-only: pred not-take. (CLOSED iff 081-take + 082/083/084-no-take.)
WH-b +3B upstream (C18; inference: 3 upstream bytes change gate outcome):
- F1-085 base gate input (Δ=+3 losing challenger at +1); - F1-086 = base +3B upstream
  edit altering recent/dist history: pred verdict flips (upstream recents change cost)
  OR bytes change w/ verdict same. Record which; CLOSED iff upstream effect localized
  to cost (dist bytes), not verdict flip. - F1-087 +3B downstream (control): pred no
  effect on decision at p (causal prefix only).
WH-c min9-scope (C19: does min-9 apply to rep? +1/+2? E01? L9?):
- F1-088 rep0 len5 alone (no competition): pred TAKEN (rep exempt from min9? S3.9.c
  says parser never selects fresh<9; rep path step1 "take as is" → rep short OK).
  If not taken → min9 universal, record.
- F1-089 fresh len5 at +1 vs M0 fresh len9: pred +1 ignored (min9 filters challenger).
- F1-090 E01 fresh len5: pred not-taken (min9 holds at L1 too); E01 rep0 len2: pred
  taken (fast-path exempt). Split verdict predicted.

## Per-constant predicted verdicts (to confirm/deny)
C1 backext-7: PREDICT cap-7. C2 39: flip 39→40. C3 +5: in cost formula (fit in WC
 data; predict cost = floor((bitlen(dist)+5)/4)? or score=4*len-(bitlen+5); fit picks).
 C4 4x: slope 4 len-units per bit. C5 +4: +1 edge. C6 +8: +2 edge. C7 ORDER: step5
 before step6, ties→rep. C8 L9-full: diverges w/ ≥2 decoys. C9 E01-1B: 1B flips path.
 C10 gap50: flat (no edge). C11 s1025: SAME (steps only at 2^k-1). C12 tie: incumbent/
 rep/earlier wins; ≥ inclusive. C13 L5sub3: no effect (WC edges hold at L5). C14 plen2:
 only terminator. C15 s3: none taken <9 fresh. C16 T3-2B: local. C17 E01slot: slot0 only.
 C18 +3B: cost-local. C19 min9: fresh-only, rep exempt.
