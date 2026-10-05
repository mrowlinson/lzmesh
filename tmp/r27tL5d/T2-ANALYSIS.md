# T2-ANALYSIS r27-tL5d (structure-only, pre-FORMAL; beds decide)

## MC-LADDER (match-copy take<=16 inline, dec-d1.c 2968-3004): NEGATIVE, do-not-stage

- shape: take<=8? -> take<=3? -> take!=0? -> >1? -> >2? (worst 5 branches,
  take=3) + u32/u64 overlap pairs for 4-8/9-16. census (text-L9): 66.1%
  take<=8, 33.8% take 9-16.
- branchless sketch (take<=3 via masked u32 blend: 2 loads + and/or + store):
  REJECTED on structure -- ladder branches are data-predictable (take dist
  stable per corpus), blend puts 2 loads + ALU on the addr chain with no
  fewer memory ops. needs census reversal (take<=3 share tiny?) to revive.
- verdict: no stage without memo bed showing ladder mispredict mass. memo
  family (b) prices it.

## LIT-TAKE (lit take<=3 inline, 2836-2850): same ladder, same verdict

- predictable, tiny share (lit_f==0 skips 82% text-L9). no stage.

## SFX-MASK (staged e3781a97): only staged candidate

- shift-chain (1<<sb)-1 x3 sites -> 1 indexed load. byte-identical by
  construction. burns gated FORMAL (needs sb census: sb==0 share?).

## explicitly NOT pursued

- rotation/unroll of didx&7 (D3 unfuse lesson: 10.6K-line outline killed
  comp_block fusion; any size-class repeat vetoed).
- dist-ALU (bfxil-fused 5insn, D1 drop), rev-rbit (rbit+2lsr emitted),
  lanes_parse (8K insns/decode), take-ladder reorder (predictable).
