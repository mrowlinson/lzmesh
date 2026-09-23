# FOLLOWUP2 — absorption threshold hunt. committed before H/I runs.
finding: cum+1 does NOT split. trailing 1-5 absorbed into current block (F07-F11 nb=2, G07-G11 nb=3).
last-vs-middle: same raw span, different footer (F06 B1 len=1/modes2212 vs A02 B1 len=0/modes2202). end-lookahead effect. refines S2.9.b (byte-identical iff prefix extends >=9 past boundary).
style: terse fragments.

## H. first-3-block threshold (5 coarse). BASE L5. trailing = n-31489.
- H01 31550 (trail 61). guess: 2 (absorbed).
- H02 31600 (trail 111). guess: 2.
- H03 32000 (trail 511). guess: 2.
- H04 33000 (trail 1511). guess: 3 (split).
- H05 34000 (trail 2511). guess: 3.
- threshold guess: in (511,1511]. narrow with step1 after (J cells).

## I. first-4-block threshold (4 coarse). BASE L5. trailing = n-79884.
- I01 79950 (trail 66). guess: 3.
- I02 80100 (trail 216). guess: 3.
- I03 81000 (trail 1116). guess: 3 or 4? guess 3.
- I04 83000 (trail 3116). guess: 4.
- threshold guess: in (1116,3116]? or same as H? record both, compare.

## D rerun note
- D01-D07 preds in FOLLOWUP.md. run now (harness v2 rebuilt, same v2 used for F/G — F/G logs already v2, fine).
