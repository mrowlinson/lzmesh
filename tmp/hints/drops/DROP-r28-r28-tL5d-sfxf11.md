# DROP-r28-r28-tL5d-sfxf11 (T1 op-cut FOUND: F1 mask+dist fold, -1 insn/token, 0/10240 valid; F2 dead)

lane: r28-r28-tL5d | base fdd6327ba (SHIP tip) | rig: local micro mirror of dec
L2550/L375 exact exprs, cc -O2 (spec probe, memo tip-PGO price requested).

## spec (F1: single mask source for suffix-extract AND dist-base)

- base: `s=(u32)(w64>>ssh)&((1u<<sb)-1); d=(8<<sb)+low3+8*s-7` (2 mask gens).
- F1: `t=(8<<sb); d=t+low3+((u32)(((u64)(w64>>ssh)<<3)&(u64)(t-8)))-7` (1 gen).
- validity: 0/10240 differential (sb 0..31 x ssh 0..7 x low3 0..7 x 5 w64 pats).
  wrap-arm sb>=29 (t==0, t-8=0xFFF..F8) SELF-CORRECTS mod 2^32: dropped hi bits
  of (v<<3) == u32-overflow bits of true 8*(v&mask). sb=0 also exact (t-8=0).
- codegen (-O2, local clang): base 9 ALU [lsr/mov/lsl/bic/mov/lsl/bfxil/
  add+lsl#3/sub] vs F1 8 ALU [mov/lsl/lsr/sub#8/and+lsl#3/bfxil/add/sub].
  -1 static/token. load-chain EQUAL (lsr->and 2c, <<3 folds in barrel shifter).
  sb-chain +1c (lsl->sub->and vs lsl->bic). 3 sites (dec L2550/L2914/L3197).

## F2 (double-shift extract): DEAD x2

- count-equal (compiler rewrites to neg+lsr+and mask: 10v10) AND 248/10240
  mismatch (shift-edge bug). no further work.

## prize read (pre-memo, pre-gate)

- leg exposure ~99% new tokens (decleg1); FORMAL ceiling 2-3 ops ~= 3-5% =>
  F1 1-op ~= 1-2% class. BELOW >=5 flagship bar alone: stack-leg or micro-bank
  pending memo tip-PGO price + gate timing (slot 4th: matrix->mL9-H1N1->
  mL9-stack->tL5d). T2 (acc_put_l0 warmed lottery) carries flagship hope.
- x-sib: mL9 (encode): mechanism (shared mask-gen fold) may mirror on
  encode-side mask+base pairs; no claim, pointer only.

## consumes + ev

- Q1(a) correction sent (msg m1791206596-75686-34cc); Q1 stem r28-r28-tL5d-1.
- ev: worktree sfxmicro.c + sfxmicro.s (lane branch, to commit).
