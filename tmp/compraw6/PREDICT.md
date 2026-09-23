# COMPRAW6 PREDICTIONS — committed BEFORE any encoder contact

Status: disk-first. No harness built, no encode run, no Apple binary touched.
Method so far: python random.Random(sea).getrandbits(8) x8192 + island A-run [P,P+S). Scan pure bytes.
TOTAL 8192, P 2000, seeds {100,101,102,103} blind fresh (COMPRAW5 used 0xC0FFEE, 0x1).
Sizes {38,39,40,41,42,46,47,48} -> ends {2038..2042,2046..2048} -> TRIG(end%6==1) at S41(2041), S47(2047) only.

## Rule extracted from COMPRAW5.md (sibling-allowed)

- R1 TRIGGER: e05 lazy takes len3 2nd match iff (downstream exact 3-mer pair: cnt2, ml==3, dst>island_end) AND (island_end%6==1). e01 blind (single 8B hash, min9). Observable: e05!=e01 (sha+size) at trigger; e05==e01 elsewhere.
- R2 COST+GATE: T3 attempt costs +9B over T2 (1tok+5len+1dist+5bs-3lit). Keep iff T2enc+9<=8193 else RAW. RAW size 8198 (n+6). Single-block always. Decode match always.
- R3 MARGIN (heuristic): small S discards, large S keeps (COMPRAW5: P2000 S41 R with T2 8191; S47-class kept). Applied: S41->RAW, S47->COMP-T3 when trigger fires.

## Scan results (from SCAN.txt, all S share same cands: island never overlaps)

- seed100: 3 DOWN ml3 cnt2: 6c73e5 5292->5432 d140; 47d57b 637(up)->5448 d4811; aceae3 409(up)->6514 d6105. up0 wide0. MULTI (3x) confound flagged.
- seed101: 0 DOWN, up0 wide0. Clean negative control.
- seed102: 1 DOWN ml3 cnt2: cfe942 5297->6558 d1261 (both down). Closest COMPRAW5 analog (single pair).
- seed103: 6 DOWN ml3 cnt2: bf718a 1537->2800 d1263; f690ea 1508->3648 d2140; e55460 4227->4481 d254; 1ff2b2 3901->5214 d1313; a12092 6150->6392 d242; 3a0b1e 2141->7938 d5797. MULTI (6x) confound flagged.

## 32 predictions (primary: verdict COMP/RAW; secondary: class + size relation + e05-vs-e01)

Size key: R8198 = RAW exactly 8198. E=E01size (T2 baseline, measured post-hoc). T2: e05size==E. T3: e05size==E+9 (single-take; multi-seeds: E+9k k>=1, primary k=1).

| # | seed | S | end | trig | cands | pred verdict | pred class | pred size | pred e05vsE01 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 38 | 2038 | 0 | 3 | COMP | T2 | ==E | same |
| 2 | 100 | 39 | 2039 | 0 | 3 | COMP | T2 | ==E | same |
| 3 | 100 | 40 | 2040 | 0 | 3 | COMP | T2 | ==E | same |
| 4 | 100 | 41 | 2041 | 1 | 3 | RAW | R(disc T3) | R8198 | diff |
| 5 | 100 | 42 | 2042 | 0 | 3 | COMP | T2 | ==E | same |
| 6 | 100 | 46 | 2046 | 0 | 3 | COMP | T2 | ==E | same |
| 7 | 100 | 47 | 2047 | 1 | 3 | COMP | T3 | E+9 (multi-risk: E+9k or R) | diff |
| 8 | 100 | 48 | 2048 | 0 | 3 | COMP | T2 | ==E | same |
| 9 | 101 | 38 | 2038 | 0 | 0 | COMP | T2 | ==E | same |
| 10 | 101 | 39 | 2039 | 0 | 0 | COMP | T2 | ==E | same |
| 11 | 101 | 40 | 2040 | 0 | 0 | COMP | T2 | ==E | same |
| 12 | 101 | 41 | 2041 | 1 | 0 | COMP | T2 | ==E | same |
| 13 | 101 | 42 | 2042 | 0 | 0 | COMP | T2 | ==E | same |
| 14 | 101 | 46 | 2046 | 0 | 0 | COMP | T2 | ==E | same |
| 15 | 101 | 47 | 2047 | 1 | 0 | COMP | T2 | ==E | same |
| 16 | 101 | 48 | 2048 | 0 | 0 | COMP | T2 | ==E | same |
| 17 | 102 | 38 | 2038 | 0 | 1 | COMP | T2 | ==E | same |
| 18 | 102 | 39 | 2039 | 0 | 1 | COMP | T2 | ==E | same |
| 19 | 102 | 40 | 2040 | 0 | 1 | COMP | T2 | ==E | same |
| 20 | 102 | 41 | 2041 | 1 | 1 | RAW | R(disc T3) | R8198 | diff |
| 21 | 102 | 42 | 2042 | 0 | 1 | COMP | T2 | ==E | same |
| 22 | 102 | 46 | 2046 | 0 | 1 | COMP | T2 | ==E | same |
| 23 | 102 | 47 | 2047 | 1 | 1 | COMP | T3 | E+9 | diff |
| 24 | 102 | 48 | 2048 | 0 | 1 | COMP | T2 | ==E | same |
| 25 | 103 | 38 | 2038 | 0 | 6 | COMP | T2 | ==E | same |
| 26 | 103 | 39 | 2039 | 0 | 6 | COMP | T2 | ==E | same |
| 27 | 103 | 40 | 2040 | 0 | 6 | COMP | T2 | ==E | same |
| 28 | 103 | 41 | 2041 | 1 | 6 | RAW | R(disc T3) | R8198 | diff |
| 29 | 103 | 42 | 2042 | 0 | 6 | COMP | T2 | ==E | same |
| 30 | 103 | 46 | 2046 | 0 | 6 | COMP | T2 | ==E | same |
| 31 | 103 | 47 | 2047 | 1 | 6 | COMP | T3 | E+9 (multi-risk: E+9k or R) | diff |
| 32 | 103 | 48 | 2048 | 0 | 6 | COMP | T2 | ==E | same |

Predict RAW count: 3 (#4, #20, #28). Predict diff count: 6 (#4, #7, #20, #23, #28, #31).
Also predict: decode match 32/32, single-block 32/32, e01 always COMP.

## Scoring (defined pre-run)

- Primary: verdict COMP/RAW match -> x/32. CONFIRMED >=30, PARTLY (miss pattern), REFUTED.
- Secondary: trigger-class e05vsE01 same/diff -> y/32. Size relations: R==8198? T2 e05==E? T3 e05==E+9?
- Margin-only miss (trigger right, verdict wrong) counts against primary but noted as R3 failure, not R1.
