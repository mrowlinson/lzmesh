# QUESTION-r4-enc5-2 (L5 secondary sites: J4-backext + K2 + want-front)

CELL: text-L5 + mixed-L5 enc (256k anchors).
NEED (counts only, text-256k + mixed-256k L5 per encode):
(a) J4-backext evals + hit rate + mean iters-to-mismatch (cap-7 leg);
(b) K2 drain calls + mean queue depth at drain (n==0 share?);
(c) want-front: per-encode hits of u12/u15/u18/u19/u21/u23/u27/u29/u30/
u32/u33 _want probes on text/mixed L5 (which fire, which always miss);
(d) u19_want + u18_want byte-touch per decline on text-256k (full-pass?).
WHY: sizing fallback candidates if C3 (7B-only peek) under-delivers:
C4 word-compare backext needs (a); K2-inline needs (b); want-front
pre-filters need (c)+(d). All must be L5-path-scoped (no shared-Huffman,
no L9 legs — sibling territory).
TRIED: source-inspected J4 leg (~12740), K2 append/drain (11672-11695),
p11_arm dispatch (1826-1906). No shell (EMFILE) — cannot census myself.
EXHIBITS: none.
