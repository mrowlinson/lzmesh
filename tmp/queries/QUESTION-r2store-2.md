# QUESTION-r2store-2. Oracle e00 cost model: per-block fixed (Huffman build) vs per-byte/per-bit (emit)?

cell: e00 kept-COMP inputs (text/mixed/alphabet-soup 64k/128k/256k). port today: per-block cost = census O(bs) + Huffman build (s3_huff + PM-solve + rank + canon + meta + bitc O(bs)) + emit O(bs symbols); 4 builds/block pre-fusion (counts bed), 2 post-fusion (this lane, V1).
need: oracle e00 in-process medians (same box/pin, n>=20) + out sizes + block tags for content ladder {text, mixed, alphabet-soup, period-64} x {64k, 128k, 256k}: (a) time vs n slope per class (linear-through-origin = per-byte; intercept = per-block/per-encode fixed); (b) time vs OUT-BYTES slope (emit-dominated would track bits); (c) tags (block counts/schedule vs port u20: 16385/32768/62448-repeat?); (d) alphabet-soup (u=256 near-uniform but COMP-kept if kept: time vs text at same n — build-cost probe, worst-case Huffman shape).
tried: port-side phase split (this lane, post-V1 instrumented build: census/build/emit cycle shares on text-256k + mixed-128k, filed in LANE-R2-STORE). need oracle-side to route V3 (build-diet vs emit-diet vs census-diet).
exhibits: tmp/r2store/phase.tsv (at file time) + base lanes/lane-4 @401b06b2.
verdict if unanswered: route V3 by port-side phase split alone (Amdahl on own profile); oracle-shape mismatch risk carried openly, Air gate adjudicates.
