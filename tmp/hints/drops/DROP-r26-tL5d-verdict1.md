# DROP-r26-tL5d-verdict1 (P1 n=14: code-d1 +5.0 SEP 14/14; stack-d1 -0.5 mixed 9/14 UNRESOLVED; stackW-d1 +2.8 14/14 sub-bar; D3 RED both; L0d +18-20 SEP x5; -> v2 G1, HOLD path)

lane: r26-tL5d | P1 exit 0 (pid 60865, load 1.1-1.4, bb none, pins 7/7, PGO-IDENT 24/24 x3, std warn0, PGO known-class, falsifier clean all-6 same-direction).

## flagship tL5d-dec (n=14)

- code-d1 (B1B2a+D1 std vs tip): +5.0% SEPARATED (826.45->868.06), paired 14/14 POS [+4.2,+5.2]. D1-code REAL (~+3 cross-wave over B1B2a +2.0).
- stack-d1 (d1pgo vs tippgo std): -0.5% OV (888.12->883.39), paired 9/14 mixed [-1.8,+3.4]. UNRESOLVED (0+-3, needs n=35; collider-vs-null undecided).
- stackW-d1 (warmed k=7): +2.8% OV (892.87->917.43), paired 14/14 POS [+0.7,+3.7]. Warmed lift REAL but sub-bar (+2.8 < +4.5).
- stack-d3 (D3-alone pgo): -4.3% OV + UNFUSED (-S) = collider CONFIRMED (mechanism + sign).
- stack-full: +0.4% OV (wide [827,956], noise-dominated, non-additive legs).
- code-full: -3.4% SEPARATED-SLOWER (D3-code drags ~-8 cross-arm; spill soup confirmed).

## L0-dec surprise (not flagship; banked)

- tL0d +19.5-20.6 SEP + mL0d +16.7-18.1 SEP on ALL FIVE d1/full arms (code+stack+warmed). D1 L0-win MASSIVE + ROBUST (+-D3 invariant; d3-alone L0 +0.8 null). Mechanism: overhead-bound small-table path (D1 halves loads+loop-cost) vs ILP-bound big-table path (chain-lengthening cancels under fusion). FRESH GATE OWED for any L0-ship (land judges).

## selection (binding v1 rule)

- vehicle: full beats d1 (+0.4 > -0.5) BUT code-full SEP-slower -> vehicle = d1.
- primary: vehicle==d1 + stackW 0-slower + median lift (917>883) -> primary = WARMED.
- GREEN? +2.8 < +4.5 -> RED -> HOLD path, NO laypad. v2 G1 n=35 (code + std-stack + warmed-stack) to: (a) fully-gate flagship HOLD, (b) bank L0 at n=35, (c) resolve rig gap (std-vs-warmed at gate precision).

## consumes

- own P1 TSVs (6 A/Bs + drop-1s, ab/) + flex10 replay1 (gate razor, L0-no-veto concur) + R25 G1 baselines.
