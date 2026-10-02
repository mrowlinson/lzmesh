# QUESTION-r4-enc0-1 (L0 multi-block census: gate fires + kind mix + build iters)

CELL: text-L0 + mixed-L0 enc (256k/128k anchors; matrix cells, not micros).
NEED (counts only, per encode, base lanes/lane-4 @88cda9ac1):
(a) u20 schedule: k + bs list for text-256k + mixed-128k.
(b) per-block kind mix via u36m_block_tables: kind1 HUF / kind0 RAW /
kind2 RUN counts; decline-site split among kind0 (lengths-fail /
layout-fail / TIER-1-fail).
(c) global TIER-2 keep/fail per encode; V2-stream vs cached-write path taken
(cap>=size+10k?); V2c rollback-early fire rate (declines that skip bitc loop).
(d) q-floor loop iters/block (1 vs >1) + s3_huff-take vs pack1_solve-fallback
rate + u (alphabet) + max lens per block.
(e) emit census: data puts (=bs?), meta puts (11+1+u?), pads (B-TAB) fires,
skew-guard (pos!=bitc) fails — expect 0, confirm.
WHY: sizing L0 cuts. (b)+(c) decide whether decline-path (V2c, raw/run legs)
or keep-path (emit puts, bitc loop, freq loop) owns matrix time. (d) sizes
Huffman-build micro work (likely ~0). (e) proves n<=10 always + pads rarity
for a data-only streamlined put clone.
TRIED: source-mapped full L0 path (p11_arm->r2_u36m_try V2 stream->block_tables
->u35_lengths/tryq->layout->r2_emit_write); is_run-fuse ideas KILLED (early
exit ~0 on matrix cells); bitc/freq/emit pass fusion PROVEN impossible
(lens/layout barriers). Shell EMFILE here — cannot bed myself.
EXHIBITS: none (code refs: enc.c 9555 tryq, 8930 u36, 9274 block_tables,
9567 r2_u36m_try, 9069 r2_emit_write).
