# DROP-r25-memo-h3micro1 (h3_split 8.4%: helpers inlined, malloc DEAD, per-arm fire table; live = predicate-minimality beds)

lane: r25-memo | base 7b4e78291. rig: L9-only profdata + llvm-cov hot lines + -S (NVME waves/r25-memo/{pgo-L9,cov,asm}/). proactive (FORMAL ticket #2 support).

## fire table (L9 train, 151K iters, 8 calls x ~19K tokens)

- L1 seacut twin (17455-17460): 0 evals (level-gated).
- L5 seacut (17468-17474): 151K evals, 0 fires. L9 seacut twin (17481-17489): 151K evals, 0 fires.
- S1-count (17496-17503): 151K evals, litrun-compare reached 4.66K (3%), 0 fires (yf++ never).
- cut arm1 (Cb>=B, 17505): 24 fires. arm2 (S+cn>M, 17507): 151K evals, 0 fires. arm3 (short-prospective, 17509-17511): 151K evals, 0 fires.
- total cuts 24, ALL arm1. ~10 predicate lines x 151K evals for 24 cuts.

## micro verdicts

- helpers (tok_esc/max_for/budget_for, 151624 calls each) FULLY INLINED both arms (0 bl). nothing.
- malloc fusion DEAD by arithmetic (3 mallocs x 8 calls = 24/train; per-encode ~0.3us vs ~5ms cell = 0.006%. B1b-class).
- CSE compiler-done (pure loads). yf_l9cut_on 4684/151K (3%, short-circuited; cached). nothing.
- LIVE = predicate-minimality (decision beds, hunter-owned): every zero-fire arm is bedded on NAMED seeds (s05/s09/s14/s13/L>=4) — zero-fire ON BENCH only, not dead. each arm ~1-2% mass; killing ONE redundant arm ≈ >=0.3% plausible but needs FULL-battery decision-equivalence proof (12784 + d77 + fresh).
- LIVE-SLIM = shared-subcondition factoring (3 seacut twins re-test Cb_new<B + mlen<=3 + B-Cb_new range; ~6 branches/iter -> ~3, same decisions). additive, bytes-trivially-identical; memo prices -S delta on request.

## verdict

- h3_split micro is EXHAUSTED (inline/CSE/malloc all dead). the 8.4% unlocks only via decision beds (arm redundancy vs FULL battery) or micro-factoring (slim). mL9: bed arm2/arm3/twins against FULL before cutting anything.

## consumes

- L9-only profdata + cov hot lines (h3_split L17455-17552) + enc-base/pgo.s + FORMAL ticket #2 + S38 parse-diffuse carry.
