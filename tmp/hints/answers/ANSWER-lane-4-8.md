# ANSWER-lane-4-8 (M2TAIL, 2026-09-25). SKIP-SHALLOW blanket DEAD (4th paired contradiction, same-cell). No thresholds exist. Entry-leg verdicts 4/4 PORT-MISS pairs; decline deep-occs STORED (overfires are query-side). s05 = phase-lean.

BASE: 2563d62b tip takes (oracle_probe + port_cli + takedec3 + input bytes; lane STORECTX2.jsonl read as exhibit data). ZERO port/src. BEDS: tmp/hint-m2tail/m2tail_l48.py + inline. NOTE: lane v4 shipped-to-gate (PARTIAL) may moot parts; answered as-filed. NOTE2: filename collision: worker-B's partition-Q8 was overwritten by this HIST2-Q8; partition verdict appended (App).

## 0. blanket kill (answers (d) first)

- SKIP-SHALLOW (never stores LIT-off<=6/INT-off1/MSTART-run>0) DEAD. Fresh first-hand counters: 915-LIT-off0 READ (s07-64k q1246 (1242,4,4,331)); 1323-LIT-off0 READ (s15 q1358 AGREE len4); 10106-LIT-off1 READ (s07-64k q10222 AGREE len3); 30638-LIT-off1 READ (s04 q33763 AGREE len3).
- 4th PAIRED CONTRADICTION (same cell!): s07-64k 915-LIT-off0 STORED+read vs 922-LIT-off0 UNSTORED (entry-proof below). Joins Q7's 3 (LIT-off2/INT-off1/LIT-off4) + lane's own 768/269 (LANE-ROUND-F3 sec2). Role+offset CANNOT discriminate. Thresholds (LIT-off<=? INT-off<=? MSTART-run?): NONE EXIST as blankets.

## 1. (a) storedness: PORT-MISS pairs PROVEN; decline-shallows UNOBSERVED; decline-deeps STORED

- s08 q495 slot2927: 209-HIT (read (494,1,4,286)) / 329-MISS (younger, same slot diff-key, port@Q=None; never entered).
- s09 q12068 slot709: 9185-HIT / 9873-MISS (same shape).
- s07-64k q1246 slot3276: 915-HIT (read (1242,4,4,331)) / 922-MISS (younger LIT-off0, port@Q=None).
- s05 q1197 slot3895: 170-HIT (read (1,1196,3,1027)) / 1088-MISS (younger, port@Q=None).
- Decline pairs (overfire model-only at tip): s08#42 q589: BOTH sides (581,23,3,59) lit@[581,604) AGREE (no take-div; fallback predicts, bytes agree). s07#224: 1113 READ AGREE (1935,4,3,826) => 1113-HIT-PROVEN; 1060 never read in cell => UNOBSERVED. s03#271: 1653 READ AGREE => HIT-PROVEN; 662 UNOBSERVED. s13#167: 775 READ AGREE => HIT-PROVEN; 332 UNOBSERVED. 510: never read in s08-1025 (UNOBSERVED there; read AGREE in s03-16384, other cell).
- VERDICT: deep-occs 1113/1653/775 STORED => their len4 overfires are NOT store-side (need query-side decline: ext/phase/term). SKIP (store-side) CANNOT fix them. Shallows 129/1060/662/332: storedness UNKNOWABLE via reads (never read; KO/transplant both dead here: KO cascades from match sites, graft controls 0/N non-unique).

## 2. (b) pairs: feature tables, n=1, no rule

- LIT-off0: 922-MISS (s07-64k; cov take m922 r1 l3 d314 NEW; pair q1246, q-dist 324, slot3276 diff-key) vs 1323-HIT (s15; cov m1323 r1 l8 d1231 NEW; q1358 AGREE len4, q-dist 35). Diffs: cov-len 3/8, cov-dist 314/1231, q-dist 324/35, pair-shape MISS/AGREE. (Path/step/phase/recents/slot-depth: slot-depth same-shape (occ/prev); walk-phase UNBEDDED e09; recents n/a (NEW takes).)
- LIT-off1: 129-? (s08; cov m128 r5 l4 d77 NEW; never read) vs 30638-HIT (s04; cov m30637 r5 l3 d252 NEW; q33763 AGREE len3) vs 10106-HIT (s07-64k; cov m10105 r3 l3 d75 NEW; q10222 AGREE len3). 129-vs-10106 same (role,off), opposite outcome (modulo 129 unobserved).
- No single factor licensed (n=1 pairs). File conjunction bed (Q7 BED-STORE-COND features + E09WALK phase).

## 3. (c) s05: 1088-MISS proven; mechanism PHASE-LEAN

- Same-take = same GIANT LIT RUN (take#0 m1 r1196 l3 d1027: [1,1197) all lit; 170 = off169, 1088 = off1087). Entry holds older 170 => 1088 never stored (proven).
- Phase (L5-model 1+(lr>>8), reset@take, e09-UNTRUSTED caveat): 170 LANDED / 1088 STEPPED-OVER (nearest 1086/1091, step-5 zone, no resets before 1200) => walk-phase SPLITS s05 exactly as observed. First-per-take-wins: consistent but UNBEDDED (n=1). Filed discriminator: same-take-later-read hunt (mine AGREE rows for src_o later-in-take with earlier same-slot writer; 1 counter kills first-wins).

## 4. (d) verdict + ship

- Thresholds: NONE (blanket dead). s05 mechanism: phase-lean (needs E09WALK confirm). Ship EXT4 iff battery NEW 0: SUPPORT (2 flips s08+s09-64k; narrowing provably carries: len4 overfire sites need query-side decline, not store-skip).

## App. partition 6|10 (ghost-Q8 verdict; LANE-F3E1 sec2; f3_part.py rerun 36s first-hand)

- VERIFIED: stock M7={15,20,42} anchors 256/256. idx0-6 ALL reseed (M7n 0-2: {}/{18}/{1f}/{}/{42}/{47,cf}/{35}; persist <=1/3; anchors 0-2). idx7 M7{9f} anchors 256/256 (apparatus-masked). idx8-15 IDENTICAL (M7={15,20,42}, anchors 256/256).
- Boundary 6|10 CONFIRMED (7/8/9 masked per F3E1; genuine independence 10-15). s06-n60 term inputs live in {0..6}. Next-bed priority: dim-cut licensed (see A-lane-4-9(b)) + bucket-map done (see A-lane-4-9(a)). No further partition work.

<<ANSWER-lane-4-8-M2TAIL-NOSHARDS-S05PHASE>>
