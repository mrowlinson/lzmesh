# CEILINGSRC6 PREDICTIONS (BEFORE RUN, fresh family alph64 seed999 L5)
Wall: KICKOFF o1/l500; 03 o1/l500+o501/l500+o1001/l500+o1201/l100(full1200);
02 o1/l500+o501/l501(1-1001); 10 o133/l166 ONCE closed; sibling CEILINGSRC5 o1/l500+o144/l100(full144).
No search/grep/rg docs. Writes tmp/ceilingsrc6/ only. No commits.
Target: host /usr/lib/libcompression.dylib arm64e via own dlopen harness (build locally).
Family FRESH: alph64 seed999 (python random.Random(999).randrange(64)), L5=0xE05.
Source thresholds (CEILINGSRC5 alph96 seed1234 L5):
b0=16384 b1=32768 b2+=62448; full sums=budget+6/+7 (16391/32774/62454);
final sums=+40/+59/+31 (16424/32827/62479); collapse sum>=62480 global whole-RAW;
tots=19088/19120,35408/35472,65104/65136; max tot65168 margin368 structural;
T1 16403/16404 tail34; T2 49191/49192 tail54; T3 111611/collapse83(111612..111694)/111695 tail109;
T4 174055/collapse132(174056..174187)/174188 tail158; start-tail 26B both windows.
Created BEFORE any encode run (see file mtime vs logs).

## (a) split-rule hypotheses + predicted T1/T2/T3 fresh
H-tot: split when tot>=fixed (19120/35472/65136 or max65168). Predicts SAME tots fresh,
sums vary with waste. FALSIFIED if tots shift >100 while sums exact.
H-sum: split when sum=tc+lc+litc+5dc hits budget+6/+7 full, final +30..+60, collapse>=62480.
Parse/budget/token-cost+terminator L2-rep0 ds-2. Predicts SAME sums fresh, n shifted by
compressibility/seed, tots=sum+waste+2576 consequence. EXPECTED TRUE per SRC5.
H-n: split at fixed n (16403/49191/111611...). Predicts SAME n fresh +-0. FALSIFIED if
shift >50B with sums exact (seed1 already -79B, L1 +15B).
H-margin: encoder checks tot margin368 (tot>65168 reject/collapse). Predicts collapse at
tot65168, no tot65136 collapse, max tot enforced. FALSIFIED if collapse at tot65136 while
safe tot65136 exists (SRC5) or tot65168 never checked.

Predicted fresh alph64 seed999 L5 (H-sum, PRIMARY):
T1: last1 n=16403+-300 sum16424+-15 (budget+40) tot19120+-60; first2 n=last1+1 b0 sum16391+-2
(budget+7) tot19088+-60 tail RAW 20..60B (SRC5 34B). b0 ds=sum-21+-5.
T2: last2 n=49191+-500 b1 sum32827+-15 (+59) tot35472+-60; first3 n=last2+1 b1 sum32774+-2
(+6) tot35408+-60 tail RAW 40..80B (SRC5 54B).
T3: last3 n=111611+-500 b2 sum62479 EXACT (+31) tot65136+-30; collapse window start=last3+1,
width 60..140B (SRC5 83/132/61), single WHOLE RAW enc=n+6; first4 n=last3+1+width b2
sum62454 EXACT (+6) tot65104+-30 tail RAW 80..170B (SRC5 109B). Start-tail 26B EXACT
(n_start - (b0+b1 ds) - b2_full ds = 26).
Non-final sums EXACT: 16391/32774/62454. Final T3/T4 sums EXACT 62479. Tots CONSEQUENCE:
tot=sum+round32waste+2576 waste 70..140, max tot65168 margin368, no tot>65168.
H-n predicts n EXACT 16403/49191/111611 (expect FAIL by 50..300B). H-tot predicts tots
EXACT 19120/35472/65136 (expect FAIL waste jitter +-60). H-margin predicts collapse at
tot65168 only (expect FAIL, collapse at 65136).

## (b) collapse-window rule + why 83B + fresh prediction
Rule: ANY block would-be sum>=62480 ((tc+lc+litc+5dc)//16>0xf40) -> WHOLE encode collapses
to single RAW (global fallback, NOT per-block RAW). Non-final sums<=62455 (+7) <62480 so
fires final-only. Verified SRC5 across seeds/mixes/levels byte-exact.
Why 83B: last3 sum62479 ok, n+1 would-be 62480 rejected -> 3-block impossible. Natural
4-block (b2_full 62454 + tail) not yet parsed (budget-stop unreached, U1 race) until tail
grows 26->109B. So window = tail 26..108 =83 sizes, all single RAW. T4 same start 26B,
tail 26..157=132 sizes, end 158B. Start-tail 26B invariant (both windows), end-tail varies
(109/158) via parser-stop (OPEN U1). NOT 2nd-level total>input (3-block COMP,COMP,RAW total
103422<input, no trigger) -> S5.4.d global.
Fresh prediction: collapse at same sum62479->62480 boundary, start-tail 26B EXACT, width
60..140B, end-tail 80..170B, output single RAW enc=n+6, roundtrip match=1, determ ident.
No-collapse if sums<62480 (like SRC5 seeds 3/99/2024 sums62464..62469). L1 same sums,
n shifted +-20B, window narrower (~60B). L9 ident L5.

## Scoring
PASS H-sum if: non-final sums EXACT (16391/32774/62454), last3/first4 sums EXACT
(62479/62454), collapse start=last3+1 with would-be 62480, start-tail 26B, tots within
+-80 of SRC5 (waste jitter), max tot<=65168, roundtrip/determ/prefix hold (non-collapse).
FAIL H-n if n shift >50B. FAIL H-tot if sums exact while tots jitter. FAIL H-margin if
collapse tot<>65168 or safe tot65136 exists at same tot as collapse.
Verdict needs: rule FORM exact + collapse explanation + port-harness MUSTs (MUST port
split identically for byte-identity? YES per S5.2/S2.9.b causal prefix fn).
Logs: this file mtime BEFORE sweep*.log/bisect*.log/cell*.dump.log (predictions-first proof).
