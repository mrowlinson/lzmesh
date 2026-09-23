# CHECKPOINT-4 — host mapping + pre-dynamic state
Host extract (my ipsw, host-out/): 6549504B, nm 0 syms (stripped), __TEXT vm 0x191747000.
Table maxD-28B unique in host file @0x65c24 (same bytes as sim); T1 @0x65bbc (+0x68 layout same).
Section headers broken (offsets past EOF) but sizes/VM right; linear map fileoff=VM-0x191747000
VALIDATED: hostscan adrp decode → table VM 0x1917ACC24 == 0x191747000+0x65c24 exact.
Host filter sites (file VM, unslid; +slide at runtime):
- H1 load@0x19175306c idx=w9 → H2cmp; H2 load@0x191753328 → cmp@0x191753330 d=w21/b=w9 take@0x33c skip@0x3504
- H3 load@0x191753e00 idx=w9 → H4cmp; H4 load@0x1917540bc → cmp@0x1917540c4 d=w26/b=w9 take@0x40d0 skip@0x4458
- H5 load@0x1917542e8 idx=w12 → cmp@0x1917542f0 d=w11/b=w12 take@0x43f0 skip@0x4428
- H6 load@0x1917543dc idx=w11 → cmp@0x1917543e4 d=w11/b=w13 take@0x43f0 skip@0x4428 (shared)
Sim↔host: same 6-load/4-cmp structure; H5/H6 idx regs differ (w12/w11 vs w10); H1-H4 identical regs.
Harness static: 10/10 roundtrip OK; scratch 65536/1388428; rnd cases enc=12294 flat (filter-only signal expected).
ONE lldb session next: run.lldb + confirm.py (mark-case attribution, 14 bps, python reg filter).
