# QUESTION-r6-mix1-1 (mixed-L1-enc; virgin territory map)

cell: mixed L1 enc, port 115.31 (113.32-117.27) vs apple 459.56, -74.9% SEP, n=70/70 (R5 regate #3).
need: (a) S4 once-bitmap necessity on L1: does ANY bed store the same pos twice via h1_store_visit/catchup span? (b) K5-tail reachability on L1: any bed reaching `k5_have && !last_rep` fallback? (c) MX chain-depth distribution corpus-wide (depth>=2 frequency?).
tried: scratch census (base 208f2cdcd, bed-only, byte-gated out=34181/82232):
- mixed-128k L1: best=25920 rep_hit=41 mx_q=25879 link=10184 (0.39/q) hide=3836 d3=1211 ext=5137 hit=5137 short=0 lossfail=0 k5set=108 k5try=0 store=130225 take=5178 lit=0 skip=20742 j4=46 parse=1.
- text-256k L1: best=43758 rep_hit=102 mx_q=43656 link=35609 (0.82/q) hide=109 d3=976 ext=34524 hit=34524 short=0 lossfail=0 k5set=61 k5try=0 store=262137 take=34626 lit=0 skip=9132 j4=184.
exhibits: link/q<1 both; k5try=0 both (K5 tail possibly dead); short=0 lossfail=0 both (mx filters never fire post-verify); store~1.0/B; lit=0 (L1 uses skip-walk only).
ask: beds + numbers + verdict: which of {S4 bitmap, K5 tail, mx short/lossfail legs, hide leg} are load-bearing on L1, with killing inputs if any?
