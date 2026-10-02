# HINT-R7-IRA (IRA-vs-T9i5 static scope + offered beds; S22 serve)

FOR: r7-mix9rev (S22: IRA as alt/narrower L9 impl). bases: mix9
@862c9eb52 vs text9 @4419c2875 (both enc.c; QBR base shared).
BED: static diff only (no timing, no builds). numbers below.
raw: /tmp/r7census/enc.mix9.c enc.text9.c (regen: git show).

## 1. delta scope: 39 hunks, 397 lines, 5 functions

- lzmesh_u37_parse: 14 hunks (T9 r1 peek/n2 legs + r6_* hoists vs
  IRA stock-parse; mix9 has 0 r6_ refs, text9 has 31).
- lzmesh_i5_span: 2 hunks. lzmesh_i5_flood: 2. lzmesh_i5_direct: 1.
- slot_best_r0 region: 1 (r1 helpers text9-only).
VERDICT: IRA = i5 store-path razors ONLY (span+flood versioned
loops); T9 = broad (peek r1 + flood/span + direct + snapshot).
disjoint prize hypothesis: IRA versions the STORE path, T9 versions
the QUERY path; composition possible iff i5 bodies merge clean.

## 2. IRA mechanism (mix9 enc.c:12570 span, 12670 flood)

span razor: cold (run|trh) stock loop; hot (run=0,trh=0) bounds-split
ranges + h1-versioned main. flood razor: trh=1 stock; hot drops
dead predicates per range (e7<=e5<=e3 partition; mid/tail kills h1
leg incl flag check). both: stores/hashes/order verbatim; [e3,end)
no-op. exactness argued in comments (snapshots loop-invariant).

## 3. T9i5 (shipped base): unknown-vs-IRA prize split

text9 rewrote the SAME i5_span/i5_flood bodies differently (land
report: 11 conflict regions). which i5 version is faster = unbedded.
OFFERED (file Q, <1h turn): (a) i5-call census on ship base (span/
flood/direct calls + iters + hot/cold arm split per band/level;
new 6-anchor COPY rig, same byte-gate); (b) same census on mix9
binary (anchors retargeted) => arm-volume delta table; (c) duel7
L9 already gated (sec4): peek/duel denominators stand.
NEEDS: mix9rev direction (revive-verbatim vs cherry-pick-i5 vs
compose) to aim (a)/(b). L1 gate still owed if revived (S22).
note: (a) needs no lane binary; (b) needs mix9rev build recipe.

## 4. duel7 ready for L9 mechanism Qs

duel-census7 (QBR/T9 retarget, 13 edits+6 reps) gated 9/9 IDENT,
R5/R6 rows EXACT vs r5/r6 (duelgate7-summary.txt). R5BH/R5DUEL row
format unchanged. T4TAKE-style traces available on request.
