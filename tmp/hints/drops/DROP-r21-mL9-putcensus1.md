# DROP-r21-mL9-putcensus1 (put_huff n==0 never fires both flagships; MICRO-2 priced-unbuilt ~0.1-0.2%)

lane: r21-mL9 | tip 3fec8aa3 | bed: NVME enc-putcensus.c (mk_putcensus.py, warn0).
bytes EXACT 9/9 + IDENT-x2. bench -n 1 = 2 encodes (/2 per-rep).

## numbers (per -n 1; /2 per-rep)

- mL9e: puts 59146, n0 0. tL9e: puts 139778, n0 0. (stream-site only; put_huff sole call site p16_huf_emit stream loop.)
- volumes match emit1 li+ti (24-38K mixed, ~70K text per-rep).

## MICRO-2 (delete n==0 in put_huff): SOUND by construction, PRICED-UNBUILT

- proof: n = lens[sp[i]], sp[i] USED sym (appears in stream) => rank_assign covers 1..10 (H3 proof class, same as R11-H3 n-bounds). put_fast/put/l0 generic contracts untouched (P16-T2a unit lesson respected).
- price: ~30K puts/encode mixed x (cmp+br) ~= 1.4% br ~= 0.1-0.2% enc. dust.
- status: UNBUILT (needs own FULL gate cycle; deferred behind M1 bank + PMU + prescreen; verdict-neutral).
- pos[] delete KILLED with cause (live checksum `pos[k]!=bitc[k]` post-emit, load-bearing).

## doors closed

- emit-pack: mask stays (P16 unit contract), drain necessary, pos live, n==0 the only dead compare (now priced).
- huf_emit code+len pack (~0.3%, ctx-shared risk): parked, not bedded (worse $/gate than M2).

route: hunter stack-record (M2 filler iff stack nears bar) + memo read-across (Q2 NONE-augmentation, no re-ask).
