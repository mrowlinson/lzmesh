# Q3 FLUSH2 — task2 N-rule (4851 oracle decodes, 0 crash/nondet)

## Headline
N-rule is NOT fixed-N-per-shape: (form, N, active-class, bit1-pinning) ALL
content-keyed. p100 N=7 = one cell (01-led period regime). P1 SAFE (i)+(ii)
REFUTED beyond s01-context (see UNSAFE).

## Regime catalog (measured; form/N/class/pinning)
- R8R1 (s01, 09, L0[4,5,6,8]=02,00,08,02): low2 / N=1 / {01,10} (P1).
- runs100/ab100 (51B-geometry, 09, L0=0900000000020000007e/00): bit0 / N=2 /
  bit1-FREE (11-tags ACCEPTED: L1->03 ok DIFF, L1->11 ok; joints: kill ref,
  move ok DIFF, 3-odds ref, 1-odd ref).
- sparse128 (09): bit0 / N=1 / free (sole-odd move ok).
- period4-100 (41): bit0 / N=4 (kill ref, move ok, kill2 ref).
- abc100 (91): bit0 / N=3 + bit1-PINNED on L1,L2,L3 (to 0,1,1), L4-7 free
  (moves ok DIFF, L6->01 ref, all-zero ref; L1->11 ref despite count kept).
- mix128 (91): bit0 / N=3 + pin (1,1,0 on L1-3), L4-7 free.
- p100/p128/p150/p200 (01-led period): low2 / N=7 / {01,10} (all-0110 maps).
- period16-128 (01): N=7 / class {11} ALL heads (all->01/all->10 ref).
- period12-120 (02): STRUCTURED non-count: L1-4 pin-10, L5-7 in {01,10}
  with joint structure ((L1,L5): (10,10),(01,00),(10,01) ok; (00,10),(10,00),
  (01,10) ref; two/three-01s ok). No linear count fits (measured 5 ok + 2 ref
  count-pairs). RAW pairs in res_qa_pinform.txt.

## Key bytes (51B-09; transplant-proven, both directions)
- L0[1..9] wholesale R8R1->runs100 FLIPS regime (base ref = 2 actives under
  N=1; +L2even ok; +0act ref). Bisection: L0[8] DOMINANT; [4],[6],[9] keep;
  [5] 02->00 breaks both (neither-regime).
- runs100-context (L0[4,5,6]=00,02,00) L0[8]-low3 COMPLETE MAP (8/8 + highs):
  N=2-bit0-free iff low3 in {0,1,4} (vals 00,01,04,0c,10,20); N=1-bit0-free
  iff low3 in {2,3,5,6} (02,03,05,0a + 06 HIT); DEAD iff low3==7 (07,ff).
  Form stays bit0/free; only N flips (+dead). Class test: N=1 here accepts
  L1=11-only (bit0-form, NOT low2/{01}).
- R8R1-context (02,00,08): L0[8]=02 -> low2/N=1/{01,10}; L0[8]=00 ->
  bit0/N=1 + odd-following bit1-pin-to-base (L5->01 ref, L5->03 ok,
  L1=01+L2=03 ref = 2 odds).
- N and FORM are JOINT in (L0[8], L0[4,5,6]): same L0[8]=00 gives N=2
  (runs100-ctx) vs N=1 (R8R1-ctx). 2x2 table measured; full key OPEN.

## UNSAFE (P1 guidance beyond s01-context)
- (i) "tag-11 refuse (TRUE Apple MUST)": REFUTED. runs100 L1->03/11 ok;
  period16 REQUIRES 11 (all 7 heads); abc/mix base heads carry 11.
- (ii) "shape-gated (L0len10,2B,dc0)->N=1": REFUTED. runs100/ab100 match
  gate but are bit0/N=2 (base has 2 odds; port would refuse VALID Apple
  blobs). Shape gate does NOT isolate regime. Same caveat hits P1's
  59B/75B N=2 (single-context each).
- Fail-closed: impl MUST NOT apply P1 (i)/(ii) outside s01-exact L0
  (or re-derive per L0-key cell). P1 A2/A3/A4-A6 also s01-context-only
  (runs100 has L0[4]=00, L0[5]=02, L0[6]=00 — all P1-refused values).

## Still OPEN (a)
Full L0-key function (4D+); mechanism (why); abc pin-positional vs deeper;
p12 structured rule; non-51B multi-context (P1 59B/75B single-ctx).

## Files: probe_qa_{mint,full,joint,map,key,pinform,final,close,form}.py + res_*
## Parse-bug note: idx parse MUST use 8B for ib>=5 (35 bits); 4B trunc
## corrupts L6/L7 on ib=5 shapes (caught + fixed mid-Q3; maps redone).
