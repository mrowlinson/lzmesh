# web-canon1 (B-canon recurrence == RFC 1951 next_code verbatim)

lane: r28-flex6 | 2026-10-05 | query: RFC 1951 canonical Huffman next_code bl_count recurrence (1 search).
finding: RFC 1951 §3.2.2: `code = (code + bl_count[bits-1]) << 1; next_code[bits] = code;` with `bl_count[0] = 0`.
vehicle recurrence: `code <<= (len-prev); start[len] = code; code += bl_count[len];` with code=0/prev=0.
equivalence: consecutive lens expand identically ((start+count)<<1 both); gaps: chained <<=1 == single <<=gap; len-1 step == (0+0)<<1 == RFC bl_count[0]=0. VERBATIM-match.
verdict: web step DONE: independent public-spec corroboration of B-canon equivalence proof (2nd route alongside 10000-case differential). no Apple/vendor sources touched.
