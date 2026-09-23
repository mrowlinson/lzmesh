# CHECKPOINT-5 — probe complete
(a) Immediate hunt: 4 encoder hits, all OUT. Bounds not immediate-encoded. DONE.
(b) Table maxD[7]=[0,0,0,4096,65536,1048576,0x80000000]; 6 load sites sim27 + 6 host27,
all _msh_encode_buffer match-take-path, 0 OUT. TOP-1 decompiled (top1-*.txt). DONE.
(c) ONE dynamic confirm: H2 idx=3 d=4095 bound=4096 → TAKE; d=4096 → SKIP. DONE.
Deliverable: BOUNDSRC_A.md + logs, all in tmp/boundsrcA/. No commits. No LZMESH writes.
Wall intact: LZMESH reads = allow-list only (10 read ONCE); no doc search; sibling = CONSISTENCY heads.
Unresolved: U1-U8 in BOUNDSRC_A.md.
