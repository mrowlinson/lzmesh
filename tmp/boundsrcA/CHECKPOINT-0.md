# CHECKPOINT-0 — boundsrc-A probe start
Style: terse fragments.
Wall: clean-room. LZMESH reads: KICKOFF full (offset1 limit500); 03 full (offset1 limit2000);
02 offset1 limit500 + offset501 limit501 (lines 1-1001); 10 offset133 limit166 ONCE (L133-298).
No LZMESH-doc search. No second window on 10. Sibling: CONSISTENCY*.md heads only
(A,B,B1a,B1b,B2a,B2b,B2c,B2d, 40-60 lines each). No other sibling reads.
Writes: ONLY /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/boundsrcA/.
No commits.

## Background (coordinator-established black-box)
- Encoder takes fresh L3 iff d<=4095; L4 iff d<=65535; L5 iff d<=1048575; L6+ unbounded.
- Decoder ACCEPTS beyond-bound (encoder-only policy).

## Targets
- Static: 26.5-sim Pal dylib (Apple binary, in place, read-only):
  /Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib
- 27.0-sim: NOT on disk (find RuntimeRoot → only 26.5). Pending: simctl runtime list.
- Dynamic: host 27.0 libcompression via own harness + lldb (own process only).

## Plan
- (a) nm + llvm-objdump encoder __TEXT; hunt 0xFFF/0xFFFF/0xFFFFF (+0x1000/0x10000/0x100000 forms);
  attribute each site to enclosing fn via sorted nm.
- (b) Triage match-take-path; decompile TOP-1 with r2+rz-ghidra (output stays in tmp).
- (c) ONE lldb session: own harness encodes L3@d4095 vs L3@d4096; bp at host-mapped site; record fire+regs.
- Save BOUNDSRC_A.md + logs here.
