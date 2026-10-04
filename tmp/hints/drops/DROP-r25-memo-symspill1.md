# DROP-r25-memo-symspill1 (sym-spill surface: sym_fast 0 spills; spills live in replay/comp_block 223 base / 792 fused; blind-without-PMU)

lane: r25-memo | base 7b4e78291. rig: dec -S base+PGO + sp-memop census (NVME waves/r25-memo/asm/dec-{base,pgo}.s). proactive (tL5d S41 sym seed support).

## spill census (sp-relative memops per fn)

- decode_sym_fast: 83 lines, 0 spills BOTH arms. the sym fn itself is spill-free — NOT the surface.
- replay: base 2550 lines / 223 spills. PGO: fused into comp_block mega-fn 4921 lines / 792 spills (+8 colds ~0 spills). fusion 3.5x spills, yet +8.2 faster (call-elim + layout win elsewhere).
- build (u6h_build): base 224/12 -> PGO 235/26 (spills 2x; small fn; build-remainder-2 note).
- replay_eq: 1138/85 -> 1033/86 (flat).

## verdict

- the qK-spill surface = the fused comp_block's register pressure (792 static spills), NOT sym_fast. source restructure (fewer live ranges across sym calls, FAIL-state separation) targets that pressure.
- blind-without-PMU: static spills != dynamic execs. need PMU spill-delta bed (base-vs-PGO retired ST/LD in comp_block) before restructuring, else direction unknown. (R24 D2-outline precedent: calls ARE the spill source + PGO-collision killed it.)
- gate-as-stack mandatory: any sym-restructure interacts with PGO fusion unpredictably — must gate code+PGO with isolation (B1P2 pattern), never code-only.
- build-remainder-2: build spills 12->26 under PGO (D1 shipped; remainder unpriced). slim.

## consumes

- dec-base/pgo.s + R24 FORMAL Q2 (fusion mega-fn) + LANE-R24-TL5D (profile replay 40%, D2 kill) + S41 seeds.
