# LANE-P13-MEMO (p13-memo; base 0199f229; DONE)

STYLE: caveman. wall: black-box + own-source only. research-only:
zero port/, zero Air compute, zero bench.

## 0. verdicts (numbers first)

- 2 HINT-P13 memos filed (theory + beds, wall-clean sources only).
- Mailbox: 0 open perf Qs at poll (p10-tabinit-1 + p12-stores-1 both
  answered; no p13 QUESTION filed by either code lane yet). 0 answers
  owed. Q/A diff 0 verified by loop over tmp/queries x answers/.
- Consumed (>=1): LANE-P12-W8 (336/336 hfit=100%, timing, re-profile),
  LANE-P12-STORES (D5a kill numbers, D5c bed, D5d 0/319600),
  ANSWER-p12-stores-1 (parent KILL CONFIRMED + align-sensitivity note),
  README ## Performance @0199f229 (5 gap cells).
- Coordination: p13-pack1 owns H1/H2/H3 execution (CLAIM-p13-pack1);
  p13-spanfuse owns within-call fuse (CLAIM-p13-spanfuse). This memo
  briefs theory + follow-up beds only, no double-bed.

## 1. headlines (1 line each)

- HINT-P13-PACK2: W8 INVERTED Huffman priorities — PM fallback ~0 on
  bench (hfit=100%) so H2 suspends until B5 FULL-battery fallback
  census shows mass; always-run s3_huff + rank_assign sorts are the
  new top (rank self to 6.8% mx-e00); B2b chl/chr dead stores are
  grep-VERIFIED (cheapest new find: pure deletion).
- HINT-P13-SPANFUSE2: F2 site map @0199f229 (direct :11903/:11931/
  :11937, span :12009/:12107/:12159, flood pattern) branch-neutral
  fuse; S2 heq-CSE likely DEAD (kd/f3/tc 0 fires bench, asm decides);
  S3 F1 reframed as loop FISSION (D5a-proof: zero per-i branches);
  S4 qlink removal (0/319600 walks) parked to follow-up.

## 2. beds ordered (code-lane backlog)

1. Post-W8 profile 6 cells (sizes s3 vs rank vs canon/gather/meta).
2. B5 PM-fallback census FULL (kills or greens H2).
3. S1 direct-fuse asm+diff, then span-fuse (per-site Air A/B).
4. S3 co-fire census (fission iff ~all re-stored).
5. B4 n==2 rate (analytic iff >0). S2 asm check (expect DEAD).

## 3. literature (fetched 2026-09-29, wall-clean)

- van Leeuwen 1976 two-queue O(n) Huffman on sorted weights:
  Wikipedia "Huffman coding" + arXiv 1204.5801 (Gagie-Nekrich style
  restatement) + Moffat DCC2015 keynote slides. Grounds B2 (sort
  dominates s3_huff_ord) + B2a/B3 unique-permutation swap legality
  alongside in-tree P2-bitio precedent (:7037-7039).
