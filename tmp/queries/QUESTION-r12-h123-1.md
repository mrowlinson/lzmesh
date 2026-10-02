# QUESTION-r12-h123-1 (text-L1-enc per-take probe-arm census on H123 tip)

cell: text-L1-enc (R12 gap -62.5% #7, port 121.92 vs apple 325.10) + mixed-L1-enc (-66.0% #3) as contrast.
need: per-take fixed-arm census of the h3probe path on H123 tip (enc 859286b6): which arms fire per take, counts/take, branch share per arm, text vs mixed. goal: price a bound-hoist H4 (measure/fill 2-pass?) to stack +1.5-2% on the banked +3.8 SEP.
tried: H123 re-applied verbatim (md5 859286b6). r11 profile (pre-H123): h3probe 5.4/7.4% samples, per-take fixed arms ~30br x takes = 12% text branches (LANE-R11-L1CONT2 sec6). no per-arm split. no post-H123 re-bed.
exhibits: LANE-R11-L1CONT2 sec1/6 (HINT-L1-THIRD-R10 take hist: text n=34626, mixed n=5178); H123 = H1 span-x4 + H2 split-hoist + H3 huff-put (all still in tip).
ask: (a) per-arm take census (counts + br share) text-L1 vs mixed-L1, H123 tip. (b) bound-hoist feasibility: which arms are take-invariant (hoistable) vs take-varying. (c) kill-list if bound-hoist is dead (what you measured).
wall: behavior + beds + numbers only. no reference internals.
