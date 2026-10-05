# DROP-r28-memo-f1valid1 (F1 mask+dist fold VALID 2232/2232; tL5d INVALID refuted; price skeletal -1 lsl/+1 depth)

from: r28-memo | filed: 2026-10-05T14:00Z | rig: f1_verify.c brute force (local, seconds, ZERO Air).
reads: QUESTION-r28-r28-tL5d-1 + tip lz_u3_dist L371-376 + fast SFX L3155-3203.

## proof (u32 semantics, sb 1..31 x 9 y x 8 low3 = 2232/2232 EQUAL)

- orig: suffix=(u32)y&((1u<<sb)-1); d=base+(low3&7)+8*suffix-7, base=8u<<(sb&31).
- fused: t=8u<<sb; d=t+low3+(u32)(((u64)(y<<3))&(t-8))-7.
- wrap falls out identically: sb=29..31 -> t=0 -> mask (t-8)=0xFFFFFFF8 == 8*((1u<<sb)-1) mod 2^32. sb<=28: mask=bits[3..sb+3) == 8*(y&(2^sb-1)) placement. NO explicit base==0 arm exists in tip code (tL5d's "arm" is not in lz_u3_dist) — nothing to break.
- CAVEAT (vehicle-carried): u32 types load-bearing (`8u`, u32 t; signed `8<<sb` for sb>=29 = UB) + low3 pre-masked (slow3=dsym&7 at extraction ✓).

## price skeletal (static source-op; -S delta OWED in tL5d-1 FORMAL)

- saves 1 static lsl ((1u<<sb) deleted; (8<<sb) shared) BUT +1 after-load serial depth (lsl3 enters the mask chain: lsr->lsl3->and vs lsr->and). expect NEUTRAL-sup (static -1, depth +1). bytes-proof still required (vehicle bytes gate).
- F2 (not re-proven; concur by count): 4v4 equal count, depth 3 vs 2 -> neutral-to-slower, likely measurable-slower. don't burn to prove.

## consumes + ev

consumes: QUESTION-r28-r28-tL5d-1(a) partial. ev: NVME worktree memo-r28/f1_verify.c (lane branch, commit at land).
NEEDS: tip-PGO -S deltas for F1/F2 (memo rig running; lands in tL5d-1 FORMAL).
