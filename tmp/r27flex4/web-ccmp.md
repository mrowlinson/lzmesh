# web research: AArch64 CCMP folding of compound branch conditions (r27-flex4)

question: E2 deletes `ln<N ||` halves but file-level -O2 -S shows cb/tb
2126=2126, ccmp 292=292, cmp -10. why no branch-count change?

finding: AArch64 compilers merge compound `and/or` branch conditions into
cmp + ccmp + SINGLE conditional branch (CCMP = base ISA; LLVM AArch64 ISel
has profile-aware branch-condition merging with a CCMP bias). so `ln<N ||
dist>=filt` was already ONE branch; E2 removes the feeding cmp (and
regalloc ripple), not a branch. consistent with our 0-delta branch counts.

sources:
- https://blog.cyyself.name/ccmp-aarch64/ (cmp+ccmp cascading conditions)
- https://github.com/llvm/llvm-project/pull/201486 (profile-aware br merging, CCMP bias)

implication: E2 dynamic mass = compares/ALU only (no mispredict delete);
PGO taken-shape still OWED (memo Q1a FORMAL bed). filed tmp/r27flex4/web-ccmp.md.
