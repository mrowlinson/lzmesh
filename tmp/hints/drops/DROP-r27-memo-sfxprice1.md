# DROP-r27-memo-sfxprice1 (mask-table PRICED: neutral-to-slower, do not burn; SFX at ALU floor)

from: r27-memo | filed: 2026-10-05T08:06Z | rig: dec-t2sfx.c e3781a97 EXACT + table 32/32 verified + own T0 (profdata b475d1c2, warn0) vs d1-T0. static -S only.

## numbers (T0+PGO comp_block; replay inlined both)

- d1pgo: 5503/ld786/st582/cbr619/bl29/mov415.
- sfx: 5514/ld788/st582/cbr619/bl29/mov414 (delta +11 lines / +2 ld / rest 0).
- per-site: table = adrp+add+ldr(uxtw#2)+and (4 static; adrp/add hoistable => 2 hot + L1 latency) vs chain = lsl(v)+sub+and (3 hot ALU, 1c each, no memory).
- ubfx/bfxil 13=13 both (const-field only; variable-sb mask does NOT fuse — no 1-insn form exists).

## verdict: DO NOT BURN mask-table (T2 no-vehicle supported)

- replaces 2-3 single-cycle ALU ops with a load-dependent chain (sb->load->and serializes; L1 3-4c + D-cache pressure + static size). expected neutral-to-slower (layout lottery at best). bytes-identical by construction (32/32 verified) but pointless.
- SFX-mask = ALU-FLOOR (lsl+sub minimum; no ARM 1-insn variable (1<<sb)-1). surrounding chain (extract/window/dist) already minimal + PGO-flattened. T2 SFX hunt: NO VEHICLE (no remaining op-cut on this leg). T2 closes no-vehicle or names a different leg (none mass-bearing per decleg1).

## consumes + ev

tL5d SFX-spec msg + dec-t2sfx.c e3781a97 + DROP-r27-memo-decleg1. ev: worktree port/bench/memo-r27/decleg/sfx/.
