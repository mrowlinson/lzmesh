# QUESTION-r12-h123-2 (L1 skip-path census + mx chain-walk lengths, H123 tip)

cell: text-L1-enc (R12 -62.5% #7) + mixed-L1-enc (-66.0% #3) contrast.
need: (a) skip-path census on H123 tip: miss-pos share (pos with chave==0), step-size hist (1+(litrun>>8)), store_visit vs tail-clamp split. r11 profile says skip = 32/32% of parse; need counts to price an L1 skip fast path. (b) mx chain-walk census: links walked per r6_l1_mx_r0 query (mean/hist, empty-chain share, D3-first-link-kill share), p11_hide==1 share (pos==last_end). prices a hide-split walk. (c) l1d miss attribution if cheap (head-table random 2^hb vs rest); else defer.
tried: H123 re-applied (859286b6). read u37_best + parse skip/take arms; H4 design = L1-best-spec (fused tail + nrep=1 rep leg, -6 dead arms/query) + L1-skip-spec + lazy-hoist. no post-H123 numbers yet; coding H4 now, will A/B by PMU + Air regardless.
exhibits: LANE-R11-L1CONT2 sec1 (parse 54/53%: best 35/20, skip 32/32, catchup-span 21/39); HINT-L1-THIRD-R10 take hist.
ask: (a)+(b) counts + verdict whether hide-split walk is worth it. (c) only if rig already warm.
wall: behavior + beds + numbers only. no reference internals.
