# HINT-P10-TABINIT-PS1 (parent spike, own-source + analytic — answers memo's open Q)

## Store path has NO empty-check (memo Q closed)

`big[]` stores are write-only. Own-source @ ed9443a8, port/src/lzmesh_enc.c:
- G6 stores: 10489/10492/10502/10505 `big[h2/h1(...)] = ...` blind.
- Bulk stores: 11745 `big[s] = pos`, 11751 `big[s1] = pos`, 11963/11969,
  12058/12065 — all blind writes, no read.
- EXCEPTION: 12027/12036 `if (big[s] != 0u)` — read-before-write, but marker
  is 0 not EMPTY (different phase/mode — lane verify which call path).
- EMPTY check (`q == LZMESH_U2_EMPTY`, :374) lives on the PROBE path
  (slot_best cascade), not stores.

CONSEQUENCE: touched-list recording ADDS a load+branch per store (or an
unconditional append + dedup). Stores today are pure streaming writes;
touched-list breaks that. Cost it honestly in the prototype.

## Occupancy prior (uniform-hash birthday bound, census still decides)

Stores ≈ 2/pos (h1+h2) → 256KB input ≈ 524K stores over 2^hb slots:

| hb | slots | E[occupancy] | touched-list clear saved vs memset |
|----|-------|--------------|-------------------------------------|
| 18 | 256K  | ~86%         | ~14% of table, pays 2MB append      |
| 19 | 512K  | ~63%         | ~37% of table, pays 2MB append      |
| 21 | 2M    | ~22%         | ~78% of table, pays 2MB append      |

Real hashes cluster → true occupancy varies; but prior says touched-list is
hb-GATED, not universal: at hb 18-19 the 2MB append traffic alone ≈ the
memset it replaces (memset also streams wider). Prototype WITH hb gate
(e.g. touched-list iff hb>=20 else memset); bed per-level, not global.
Epoch stays live (O(1) clear, probe-path tax joins existing load+compare
at :374 — B4 asm check decides). Accept-inherent also live at low hb.

## Recommendation

1. B1 census first (memo's verdict stands; prior above only sizes the bet).
2. Prototype touched-list hb-gated; unconditional-append variant (no
   store-path branch) vs read-checked variant — bed both, branch predictor
   may favor either.
3. Check :12027/:12036 phase — if those sites already pay a load, piggyback
   recording there free.
4. f3arr (per-call 16KB stack memset, :12485) is NOT worth gating — noise.

Wall: own-source + literature + arithmetic only. No oracle contact.
