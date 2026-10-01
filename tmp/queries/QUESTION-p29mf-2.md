# QUESTION-p29mf-2: L9 n1-peek hash scope (7B-only like L5, or full cascade?)

lane: p29-mf | base: lanes/lane-4 @25236985 | step: A2-scope (peek fuse)
need: BEHAVIOR beds + numbers:
  (a) does oracle's L9 n1 hash peek EVER take a tier-5 or tier-3 challenger
      over a losing/shorter cur (I4 FIX-A beds L5 n1 = 7B-only, 12/12 —
      is L9 the same, rep-only, or full-cascade)?
  (b) ONE proving cell per winning scope (tier5-win / tier3-win at L9 n1),
      or a bedded NEVER (kills the L9 cascade peek as pure waste).
shape: e09 cur NEW len L at P loses/skips; n1 challenger at P+1 with
  longest tier-5-only (5-6B) or tier-3-only (3-4B) match; oracle SKIP@P
  (challenger won) vs TAKE@P (challenger ignored) decides scope.
tried: port L9 peek runs full cascade + YF/W9 (byte-exact on corpus, so
  narrow challengers never WIN there — but per-query cost is paid
  everywhere: PMU 2658x calls). L5 7B-only does NOT transfer unbedded
  (I4 FIX-A is level-5-gated; L9 duel legs differ: M4/J3/u3-score).
exhibits: HINT-P23 V4 (level = disjoint call-free loop bands; e09 legs
  full with duel compares) + HINT-P22-PMU (per-query call/branch volume).
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored.
