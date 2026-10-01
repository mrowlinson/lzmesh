# QUESTION-p22fix-2 (L9 store-path census; fix lane p22-fix)

NEED: size a faster-equivalent L9 store-path diet on text-256k e09.
All counts-only.

1. Direct-store call-site split (counts): loop-pos0-init vs lazy pre-store
   (cur pos) vs peek-store (pos+1) vs +2leg lit-store vs take-path (pm).
2. Span-store iterations (per-pos bodies) total + h3-store vs h3-skip split
   + top skip-leg counts (end1-run / legB-takem / legB-other).
3. Direct-path skip fires: f3skip-record count, kdskip count, tcskip count
   (expect ~0 for tc/ns), h3-overwrite vs f3-redirect split.
4. h1-mirror exclusivity: h1-leg query HITS where the slot's current writer
   was the h1-mirror store (7B slot) rather than an h2 (5B) store — count.
   (0 = mirror dead weight; >0 = load-bearing, with count.)
5. Flood-leg (skip-walk) store count if reachable in your bed, else OMIT.

TRIED: P21 census gives i5d 64475 total only; need the split + exclusivity.
EXHIBITS: none (counts requested).
