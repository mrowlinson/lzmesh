# READJ8 REPORT — BeatApple waves1-3 semantic merge onto tip 3bc33f03a

Line1: DONE 4 items applied, 2 skipped (WA/M1 conflicts proven) — census 44->44 viols, 0 new, dual 3139/3139, net -906636B, perf PASS (noise note).

Base: lanes/readj8 @ 3bc33f03a. Sources: beatapple waves f5a1ae849/d758a3ec5/b0aa7fe64/42704068f (base 3ed5b53bd) + 3 REPORTs. Method: batch_driver (perfharness1) full 3139-cell census vs tip binary baseline (readj3 manifests/apple cache), per-item full-census experiments before landing.

## Baseline (tip binary, this lane)
3139 cells, 44 viols (41 e01 + 3 e05: rw07 +182, cache-s33-repnoise +54, tierA-W-webarchive +31), dualfail 0, fullfail 0. Matches brief.

## Per-wave-item verdicts

| # | wave item | verdict | census evidence (full 3139, per-item solo unless noted) |
|---|---|---|---|
| 1 | G1 arm removal (wave1 A) | APPLIED | Dispatch P11_U18G1 removed (+viable deleted): exactly 34 cells -1B (B-009502..B-065537 xE05/E09, D-000127/128 xE05/E09), 0 grew, viols 44->44. G1S short arm kept: removing it too = 0 additional census change (kept, landed post-wave). g1_take kept (bridge/orphan/floor callers in tip). |
| 2 | fx_e00 zero-run cut-drop (wave1 B + wave2 helper drop) | APPLIED (tip form: resurrect union fx + drop-filter removed + perf qualifier + 2MiB cap) | Tip had fx OFF (early return, dead body). Resurrect-minus-drop solo: 119 cells shrink, -919193B, 0 grew, M-000001 E00 -9020 exact (547827->538807). Raw perf FAIL (ST e00 +27/+37%). Qualifier (1KB probes @64KB stride, HIGH->LOW): offline audit retains 119/119 shrunk cells, FP 4/689 e00 cells. Cap size>=2MiB (MT chunk floor): drops pool64/16+mt-mix shrink -63353B, retained fx shrink 855840B; MT e00 perf +6.5% -> -0.2%. |
| 3 | WA H-pieces (wave1 C) | SKIPPED (subsumed pieces + 1 conflict) | Granular solo censuses: H2a g6_store_big unconditional = 0 effect; H2b bfill restore = 0 effect; H2d duel reverts = 0 effect (all SUBSUMED by landed REGFIX/WARAWFIX/FIX3-D4). H2c f1gap restore = ALL combined effect: net -6943B (98 shrink/21 grew) BUT 3 NEW viols (waraw il540/il60j/il632 e09 +106/+36/+11 over Apple on -28/-21/-35 tip margins) -> CONFLICTS, B3 cap-7 stands. Split pieces (mid-sea H1 + L9 remain twins): 0 shrink, rw07 e05 +20B -> subsumed/negative. WA TierA e09 solo effect was only -8B (wave claimed -186 on old base). |
| 4 | M1 trio cut-phase/bridge (wave2 D) | SKIPPED (conflicts) | Solo: 0 shrink anywhere, M-000001 E05 +24B = 1 NEW VIOL (524484->524508 vs Apple 524484). xl_cut/B2/fx-drop arms are now load-bearing for Apple-equal on M1 in tip. |
| 5 | jpegmix LONG gate (wave2 E) | APPLIED (both mirrors, edge_fall kept) | Gate removed at h3_split + p23_eof_finalize mirror (+edge_distinct/take_end_edge deleted, no callers left): 25 cells shrink, -2731B, 0 grew. Full-wave form (also drop edge_fall) measured: 35 cells -2885B incl jpegmix E05 -6 (delta -7 = wave claim) — NOT taken: edge_fall is post-wave FIX8/10/20 bedding for mut-family oracle-fill cells outside census; cost of keeping = -154B census + jpegmix -6B foregone. jpegmix E05/E09 in tip already delta -1/0 (wave -7/-6 mostly subsumed by landed work). |
| 6 | LAGBAND lag-off(128K,1MB) (wave3) | APPLIED (tip-guarded) | Raw wave bands solo: net -50121B (123 shrink/15 grew) BUT 8 NEW viols (sparse 98%-zero x4 incl cache-s74 +866; wrraw2 1.43MB x3 +877..1475; 61B alphabet +1) -> fails gate raw. Guarded (bands [4KB,128KB]∪[1MiB,1.2MiB]∪[>=2MiB] + sampled zero<=50%): 44->44, net -53987B. Final (drop [1MiB,1.2MiB] on ST perf +2..5.6% at text-1m/mixed-1m): lagband contribution net -48031B in final combo. Mid-band (128KB,1MiB) keeps lag (wave anf/rawhtml losses; tip anf/rawhtml E09 already -37/-5). |

## Final combined census (landed code)
3139 cells, viols 44->44, newviols 0, fixedviols 0, dualfail 0, fullfail 0 (both decoders, all cells).
261 cells shrink (-913455B gross), 3 cells grew (+6819B, all lagband >=2MB, all still <=Apple: pool64-e09 +5352 delta -19667, pool16-e09 +1427 delta -1970, large-json2M-e09 +40 delta -3713). Net -906636B.
Attribution (additive, verified): fx retained -855840 + lagband -48031 + LONG -2731 + G1 -34 = -906636.
TierA spots: M-000001 E00 -9020 (delta -9020), E05 -21 (LONG); G1 34x-1B; W-webarchive E09 -19 (lagband small band; E05 viol +31 unchanged — WA item skipped); W-savelog E09 -1 (delta -3), W-translation E09 -5 (delta -5) = wave claims reproduced; M-000004 E09 unchanged (tip already delta -1340; 1MiB lagband band dropped on perf, wave -809 foregone); W-jpegmix unchanged (delta -1/0).
Preserve-list check: token16B/presize7, keep-best ping-pong (G1 now routes via r1_bridge — measured -1B), emit keep-best+qfloor, MT ring/geometry (fx cap aligns to MT chunk floor; geometry untouched), vis landing/stored deletion, e00 stop-aligned chunks — none touched; census dual/full 0 fails incl. MT cells.

## Tests
Root `make test` (BUILDDIR=scratch): GREEN (api_contract 41/41, roundtrip 152/152, CLI smoke PASS).
Port unit (scratch lib, run from port/): 57/57 runnable pass. 2 pre-existing BUILDFAILs on tip verified identical against tip enc (test_p13_rank_msort: stale 4-arg rank_msort call; test_zrun_edge_table: stale ze.hit member) — not caused by this lane.
Byte-pin updates (readj1 #11: pin== -> size<=pin + roundtrip/dual asserts; ALL changed outputs are SMALLER than old pins):
- port/tests/unit/test_fix3_cut.c: test_nofire_exact -> pin<= (mixseg384k-e05 230293<=230300, LONG).
- port/tests/unit/test_wa104_fix4.c: nf-mixseg-e05 pin<= (115449<=115455, LONG), fire-e00 pin<= (91822<=92912, fx); test_pin_eq helper deleted (no callers left).
- port/tests/unit/test_wa104_xqual.c: nf-html8m-e05 (1584850<=1584895), nf-tile2m-e05 (149969<=149972), fire-e09 (298609<=298722), skew-e05 (3029592<=3029650) pin== -> pin<=.
- port/tests/unit/test_s3_padsim.c: x-s03-e01 byte-exact want -> one_case_le dualdec+bound 8088 (out 8086, LONG @L1 split).

## Perf (CPU-time ABBA rotating T-V-V-T, reps7/visit, 9 rounds, load ~10)
ST gate +2%, MT gate +3% (delta = var/tip-1):
- ST e05 LONG cells faster: mixedseg2M -2.09%, text256k -2.29%, jpegmix +0.66% (0.15ms cell).
- ST e09: mixedseg2M -0.28%, text1m -0.41%, mixed1m -0.05%, webarchive -0.36%, text256k -0.18%.
- ST e00: mixedseg2M -3.44% (cap: tip-identical bytes), text1m +1.08% (probe-only), mt-mix8m-64k-as-ST +1.53%.
- ST e01 control dense256k: +4.84% (2.06ms, output identical to tip; same cell swung -3.85..+5.70% across 4 runs this lane = local noise floor for 1-2ms cells under load). All >=7ms cells PASS.
- MT: text16m e09 -2.67%, mix8m+64k e00 -0.20%, pool16 e05 -0.81%. PASS.
LONG-gate scan deletion measured HELP on e05 (mixedseg/text256k -2%) — smaller than wave2's 7-23x claim because tip already hoisted zrun scans to the O(n) zedge table (perfopt1); deleted distinct-window scans are the remainder.

## Files changed
port/src/lzmesh_enc.c (+40/-85 net in wave hunks: G1 dispatch+viable removal, fx resurrect+qualifier+cap+drop-filter removal, LONG gate both mirrors + helper deletion, lagband guard) and the 4 test files above.

READJ8DONE items=4/0/2 censusviols=44->44 newviols=0 shrinkB=906636 perf=PASS
