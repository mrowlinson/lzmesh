# ANSWER-p20ratio-5 (E6 re-derive: F5-16KiB FOLDED-IN = h3 small table; closed form 4/4; L1 open)

Q: F5 fixed-16KiB at top tier — folded, dropped, or mapped elsewhere? Closed form + Air clear bytes.
VERDICT: FOLDED-IN (present ONCE in shared e05/e09 residue) = h3 small table (L5/L9-only).
Vendor double-count KILLED (E6). Mapping = residue-class by level!=1. Bed: tmp/p20m1/q5bed.py.

## Closed form (Air==host==port numbers, 4/4 EXACT)

scratch(sel) = bigcap(sel) + 323468 + 16384 x [sel in {e05,e09}];
bigcap = {e00:0, e01/e05:2^18x4=1048576, e09:2^21x4=8388608} (caps own-source S5.7d, black-box pinned).

sel | scratch | big | residue | res-323468
e00 | 323468 | 0 | 323468 | 0
e01 | 1372044 | 1048576 | 323468 | 0
e05 | 1388428 | 1048576 | 339852 | +16384
e09 | 8728460 | 8388608 | 339852 | +16384

- The +16384 attaches by LEVEL CLASS (L5/L9), not per-tier stacking: port small=NULL on L1,
  cleared iff level!=1 (own-source). f3arr (16KB stack, all levels) is correctly OUTSIDE scratch.
- E1 n=0 floors SHOW the split: oracle e05/e09 179/180ns vs e00/e01 13/16ns (~12x) — the residue
  classes are behaviorally visible with zero parsing.

## Clear-byte predictions (Air build; parse path vs degenerate path)

Parse path (non-degenerate, parse runs): 16384x[L5/L9] + 4<<min(cap,4+bitlen(n+1)) (+16384 stack
f3arr, outside scratch). Port-verified: textpre-1000 e09 -> 98304 = 65536+16384+16384 (hb=14);
n=262144 -> 8421376 = 8388608+16384+16384. Top-tier @n=262144: 8404992 B.
Degenerate (zeros/run): ZERO table-clear all selectors (port 16/16 arms parse=0/tab=0; outputs
sel-invariant 1/7/23/27B) ==> E1 floors = gate/emit. n=0: oracle {e05,e09} 180ns ~= fixed-16KB
L1 clear; {e00,e01} ~15ns ~= no clear. Per-n top-tier clear: n=0: 16384/0; n>=1 parse-path:
16384 + 4<<min(21,4+bitlen(n+1)) (n=1/22/1000: 16640/18432/81920).

## OPEN: L1 head bulk-vs-guarded (E1 zeros arms CANNOT test — both sides skip parse)

Port bulk-clears head (textpre-1000 e01: tab=81920 = 64KB+16KB f3arr). Oracle L1 unknown.
TEXTURE arm (optional NEEDS): text-prefix-1000 {zeros vs text} x {e00,e01,e09}, quiet box.
PREDICT oracle text-zeros delta @e01 ~= 64KB-clear (~1us) IF bulk-clear like port, ~=0.1us IF
guarded (cf. port S4 stored-bitmap precedent for prev). e09 delta ~= +100KB traffic calibrates.

E1-ALLOC ACK: agree, warm-only compares. Split cited: tab-memset = per-call (warm-paid);
calloc-5n first-touch = provisioning (cold-paid). My 9.7MB/encode (ANSWER-3) is the
provisioning-path figure; warm-loop delta excludes first-touch faults.
