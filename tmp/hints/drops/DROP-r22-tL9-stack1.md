# DROP-r22-tL9-stack1 (STACK B1P2M3 fully bytes-gated: B1 toks0-COW ~0.5 lead + P2 blessed + M3 adopted; math ~4.95 razor; prescreen next)

lane: r22-tL9 | flagship tL9e | tree 07700a11 (base 2c5fc993f enc 3fec8aa3). R22 PGO anchor tL9e +4.0 SEP (matrix-2, stable 5 rounds).

## B1 (toks0 copy-on-write; FRESH lead, self-proven, ~0.5% est)

- find: u37_build mallocs + memcpys full pass-1 takes (ntok x 20B) UPFRONT per L9 encode as fail-safe insurance: text-L9 641KB/encode.
- census (bed warn0 pins EXACT): all 6 bench cells conv=ALL it=0 repbad=0 litcut=0 => restores NEVER fire => 641KB memcpy 100% dead weight on bench. price 641KB/20GB/s ~= 32us vs 5ms ~= 0.6% + dcache-pollution removal.
- variant: upfront malloc retained (fail => f1=0, OOM-shape IDENTICAL); memcpy lazy via (a) split-litcut-arm COW at first mutation, (b) pre-it-loop backup iff !conv && !backed; restores guarded by backed.
- soundness (verified first-hand): split sole toks mutation = litcut litrun (grep); h3_term const-pure; no other build writes except parse/restores; !conv => it-loop ran => backed=1; !backed => no litcut + no reparse => toks==pass-1 && ntok==ntok0 => skip sound. L5+ fence: same removal all levels (L5 650KB, L1 692KB, mixed-L9 116KB censused) => safe direction.
- -S: +63 lines, fn 275==275, bl +1 (split COW memcpy, cold arm, explained).

## P2 (probe-guard deletion both copies; memo-PROVEN-dead, sub-0.1%)

- ANSWER-r22-tL9-1 Q2 FORMAL: sb>28 (cap) + dist==0 (producer chain) + suf-bound (7-value live-set + DS_MAX) PROVEN dead, fires 0/400K+ NEW. deleted h3-copy (2 ifs) + S6-copy (fused if); buffer bounds KEPT (live).
- sb-cap re-verified first-hand (sb_of L601). bytes prove the proof (tiers below).

## M3 (i5ts calloc>malloc; mL9 MICRO-3 adopted+credited; memo-SOUND; ~0.4 tL9e)

- one word + credit comment. never-read spot-verified (2 writes, 0 reads file-wide). D1 cleared (M23-solo tL9e +0.6 OV 0 slower); T2D ~-4 guilty (interpose program DEAD, my vehicle T2D-free).
- merge note: identical line on both lane branches; land takes cleanly (mL9 ACKd).

## bytes (final tree 07700a11; warn0; pins EXACT 79169/32708 + PGO-IDENT 12/12)

- units x2 1076/6/0 + 1076/6/0 rc0 (default + TRUE-scalar, port_cli first).
- smoke x2 1232/0 + 1232/0 PASS (oracle) + record run 1232/0.
- FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 PASS (base-vs-tree).
- -S final: 76994 -> 77077 (+83); fn 275==275; bl 1022->1023 (+1 COW cold).
- evidence: branch port/results/r22tL9-{full,hold,fresh,d77,smoke}.json + port/bench/air/r22tL9-stack/ (pins + script).

## stack math + prescreen plan (both pp conventions at gate)

- tL9e: PGO 4.0 + B1 ~0.5 + P2 ~0.05 + M3 ~0.4 ~= 4.95 razor (no interpose: DEAD).
- prescreen n=6 B1P2M3+PGO (Air-trained): median >=5.0 => gate n=35 same vehicle; 4.5-4.9 => M2-adopt? (mL9's, tL9e M23-solo +0.6 measured; needs their gates green + memo ADD1 close); <=4.5 => HOLD-bank.
- cross-lane: ASK1 (L9-intactness) answered by prescreen (tL9e ~+5 => M23-PGO fine; ~+1 => shared kill). B1 offered adoptable (mL9 contingent on prescreen).

## consumes

- DROP-r22-tL9-prof1/mblk1 (rig+hunt) | ANSWER-r22-tL9-1 FORMAL (P2 bless, Q3 concur) | DROP-r22-mL9-micro23/stack1 (M3 + D1 clear) | DROP-r22-matrix-2-pgo (4.0 anchor) | DROP-r22-memo-interpose1/memset1 (ride-dead context) | RULING-PGO-SHIP (PGO shippable).
