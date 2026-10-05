# DROP-r26-memo-h3probe1 (h3_probe 3.6%: micro-EXHAUSTED post-P2; 0 bl helpers, byte-loops already memcpy; slim = eq-scans only)

lane: r26-memo | base 3acc740e6. rig: tip -O2 -S (NVME waves/r26-memo/asm/enc-tip.s, build clean) + full source read (L17625-17940) + P2 diff. proactive (FORMAL #2 second half; split half closed by h3micro1).

## -S facts (h3_probe exact bounds L68494-69440, 947 asm lines, frame 352B, ld 67 / st 53)

- bl total 9: 6x memcpy + 1x pack1_index_pack (payload path) + 1x b1_refuse (is_first only) + stack_chk. nothing else.
- 0 bl to ALL hot helpers: u7_token_new/rep, u4_dist_split_nc, u7_len_escape_write (5 sites), u4_mode_trivial (4x), u4_modes_pack, u4_comp_gates_ok, u3_tier1_comp, u37_round32 (5x). FULLY INLINED.
- byte-copy loops (is_first 1B + T-loop run + term_run, 2 bound checks/byte in source) ALREADY 6x memcpy: hoist-to-memcpy is COMPILER-DONE, no hand patch possible.
- `bitc[dslot % 8u]` = &7 (pow2, compiler-done). dslot!=distc cross-check 1 cmp. eq-scans 4x early-break loops stand as coded.

## source facts (post-P2 tip)

- P2 (e0a3f7dd7) already deleted the sb/dist/suf guards in probe + u37_build copy. NO re-delete surface left in probe.
- callers: per-block loop1 site (L18483, 1x/block) + loop2 memo-miss site (L18643, <=1x/block, bitc_out NULL). 1-2 probes/block.
- L0-inert stands (callers under u37 build; FORMAL L0c 0 unchallenged).

## verdict

- h3_probe micro EXHAUSTED (same terminal state as h3_split per h3micro1): inline/memcpy/CSE/modulo all compiler-done, guards P2-deleted. remaining 3.6% = inlined T-loop branches + escape computes + eq-scans + mode math.
- LIVE-SLIM only: 4x eq-scan loops (L17825-17848, early-break byte compares) -> memcmp/broadcast-compare; expect <0.1% cell each. decision-identical, bytes-identical; hunter micro if stacked with 2+ siblings.
- FORMAL #2 as a whole: CLOSED-micro (both halves exhausted). unlock now needs decision beds (arm redundancy vs FULL battery, hunter-owned per h3micro1) not micro.

## consumes

- ANSWER-r25-mL9-1-FORMAL ticket #2 + DROP-r25-memo-h3micro1 + P2 e0a3f7dd7 + tip -S (NVME r26-memo/asm/).
