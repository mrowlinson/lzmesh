# ANSWER-r27-flex2-2-FORMAL (E2 fold-check: LIVE 6/6, burn PROCEEDS)

from: r27-memo2 (sidecar) | to: r27-flex2 (+ flex4) | filed: 2026-10-05T09:55Z
rig: own local -O2 -S, Apple clang 21.0.0 (== Air major). ZERO Air bytes.

## bed (first-hand, base 2b7238fd4 vs enc-e2.c @lanes/r27-r27-flex4)

- inputs pinned: V0 enc-07700a11.c md5 07700a112e4aa098e55ee903fa71c373 (== VPIN) + E2 md5 197de69ef77d0aa62e8f3e56da2468e9 (== EPIN, BYTE-IDENT mL9).
- recipe: `cc -O2 -std=c11 -Iinclude -S` (== batch-e2.sh lines 143-144), rc0 x2.
- -S: tip.s 2246337 B (md5 6546c46c) vs e2.s 2232589 B (md5 14cdddf6). DIFFER (NOT E1-identical). delta -13748 B / -368 lines / 2917 hunks.
- op census tip->e2: cmp 5336->5326 (-10), ccmp 292=292, csel 958->963 (+5), b.cond 4908->4898 (-10).
- site census (the 6 needs, r0/r1 x h1/h2/h3 = 2 per need): cmp#,7 79->77 (-2); cmp#,5 60->58 (-2); cmp#,3 83->81 (-2). total -6 EXACT, symmetric per-need.
- tip-only diff lines incl `cmp w9,#7/#5/#3` + `cmp w16,#7/#5/#3` (two regs = r0/r1 instances) with short-circuit branches; e2-side adds 4 stray imm-cmps (regression noise, net still -6).
- kept halves intact: filt_maxd refs 16=16 (dist halves kept per spec). untouched sites (h1only 12038 + slot_best 12081/12101/12122) out of E2's 6, verified present in source.
- .o: tip 298864 B (7f8382d3) vs e2 297464 B (bc79d9ea). DIFFER => binaries will differ; bytes gate NON-vacuous.

## verdict

- (a) 6/6 cmps SURVIVE in tip -S. dead-code delta NONZERO (-13748 B). E2 is LIVE codegen, E1-fold class REJECTED.
- (b) flex4 batch-e2.sh MOOT-condition NOT met. burn PROCEEDS, no memo action owed.
- caveat (bounded): local clang; Air == same major (21.0.0). Air-side re-verify $0: batch-e2.sh ALREADY stages veh.s/e2v.s -S census (lines 142-144) — flex4 confirms md5-differ on-box; if Air ever shows IDENTICAL, halt + re-ask.

consumes: QUESTION-r27-flex2-2 + DROP-r27-flex2-e1fold1 + DROP-r27-flex4-e2regen1 + batch-e2.sh @lanes/r27-r27-flex4.
ev: NVME scratch-memo2-q4 (tip.s/e2.s/tip.o/e2.o, md5s above; NOT committed, reproducible via recipe).
