# Q5 FLUSH2 — Task-2 Q1 sub-leg attribution DONE (9 minted valids, 1796 probes)

Cumulative oracle decodes: 2013 (mint 217 + subleg 750 + subleg2 1046).
Per-process counters summed; all verbs in res_subleg*.txt. 0 crash/nondet.

## A1 (N/count leg): FIRES on 8/9 — as DUAL-CLASS tag count, regime-keyed

| shape | len/led | A1 rule (measured) | kill/move/add |
|---|---|---|---|
| S1 cyc7-u14-n79 | 51B 09 | low2 {01,10}x1, 11x0 (=P1 A1 EXACT) | K R / M D / A R |
| S2 cyc0-u3-n50 | 51B 91 | 01x1 AND 11x1 (10 filler-free) | K R / M D / A R |
| S3 cyc0-u4-n50 | 51B 41 | oddx3, bit1 free | K R / M D / A R |
| S4 cyc0-u5-n58 | 59B 42 | 01x3 AND 11x2 (swaps ok => count not positional) | K R / M R* / A R |
| S5 cyc0-u6-n58 | 59B 82 | 01x2 AND 11x2 (swap ok) | K R / M R* / A R |
| S6 cyc7-u5-n58 | 59B 42 | 01x3 AND 11x2 (same map as S4) | K R / M R* / A R |
| S7 cyc0-u11-n74 | 75B 0214 | POSITIONAL, no count: H1{00,11} H2{00,01} H3-7{00,11}; 10 nowhere; 11-count free (4/5/6 ok) | n/a |
| S8 cyc0-u10-n74 | 75B 0222 | non-00x6 AND 11x4 (={01,10}x2+11x4; 3-way move ok) | K R / M D / A R |
| S9 cyc0-u4-n128 | 75B 41 | oddx3, bit1 free (IDENTICAL map to S3 => length-independent) | K R / M D / A R |

*S4/S5/S6 MOVE R because H1->01 breaks class (H1 bit1-pin=1: H1->11+H3->00 ok).
Tag-11: refused only in S1; required/native elsewhere (P1-UNSAFE re-confirmed).

## A2 (L0[4]@15): FIRES on 9/9 — gated everywhere, TWO set-shapes

- nat=02 ctx (S2,S3,S4,S5,S6,S9): one-hot-7 EXACT {02,04,08,10,20,40,80}
  (= P1 T=1 set; all have T=1: inactive head with bit2 set).
- nat=06 ctx (S1,S7,S8): FULL sweep n=21 = popcount==2 & even (bit0=0):
  {06,0a,0c,12,14,18,22,24,28,30,42,44,48,50,60,82,84,88,90,a0,c0}.
  One-hot REFUSED here => P1 A2 REFUTED even in 09-led ctx when L0[6]=00
  (S1 L0=09..06..04.. vs s01 L0[6]=one-hot). Joint-context key CONFIRMED.
- P1 T=0 (even-127) never observed (all 9 have T=1).

## A3 (L0[8]@19): FIRES on 9/9 — lo-nibble gated, hi-nibble FREE (3 FULL sweeps)

- S1: n=64 lo{2,4,a,c} (P1-strict-minus-1: L0[6]=00 drops the 1).
- S2: n=32 lo{6,e}. S3/S9: subset lo{2,6,a,e}. S4/S5/S6: n=64 lo{0,4,8,c}
  (lo=0 ACCEPTS => P1 "lo-nib 0 refused both" REFUTED outside s01).
- S7: {00,08,0e,10,18,1a} (6/32 subset; hi-asymmetric, needs full sweep if
  u6x gates 0214-ctx — flagged, not spent). S8: subset {x0,x8}.
- Factorization within fixed ctx: hi FREE x lo-set (3/3 FULL).

## Mechanism verdict for u6x (Q1-side)

Every 51/59/75B valid carries ALL THREE legs live (A1 count/positional +
A2 + A3) with CONTEXT-KEYED sets. Port must key FULL L0 (led+[4,5,6]+[8]),
never bare length or led. s01-EXACT ctx (L0[6]=one-hot etc.) keeps P1 sets;
all other ctxs need their own measured sets (table above + Q3-QA).

Files: probe_subleg*.py, res_subleg*.txt, mint_*.bin/.raw (217 shapes).
