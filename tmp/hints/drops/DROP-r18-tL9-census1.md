# DROP-r18-tL9-census1 (drain census v1+v2: S7 100% empty, win256=0, flood+span ~490k)

lane: r18-tL9 | tip c9f8cefd | text-256k L9 per-rep, bytes EXACT m0=79169 both beds.
rig: counters-only enc copies (NVME census/), -O2 warn 0, LZMESH_CENSUS=1, -n 1.

## v1 (site totals)
- drain=64324 calls, pend=32083 (avg 0.5/drain), pmok=134.
- catchup=32083, win256=0 (else-leg walk NEVER fires flagship; early-return already free).
- spanlen=229509 (~7.2/pend), flood=302 calls, floodlen=262135 (~868/call, ~full input).
- direct=64475 (~1/drain + pos0), best=32620, peek_r1=31948 (h1only/oth 0).

## v2 (per-site empties; memo S2/S5/S7 numbering)
- S2 peek-drain: 31948 calls, 298 empty (0.9%, nearly always full).
- S5 skip-drain: 537 calls, 235 empty (44%, tiny volume).
- S7 NEW-drain: 31839 calls, 31839 EMPTY (100%! S2 drains every iter first).
- S7 = pure overhead on flagship: 31839 x inline body-entry (~flag stores + loop head).

## reads
- D21: empty-guard t4 sites (`&& t4q.n != 0`, ordered last; all 3 L9-only arms,
  i5_on==L9 verified, zero new L1/L5 executed branches). S7 skips ~32k empties
  (~1.5-2% est); S2/S5 guards ~wash but uniform. env-safe (no delete; knob configs intact).
- outline (memo-a) held as D22 if D21 < bar (12-arg call overhead prices vs fetch win).
- win256: dead leg, already free (early return), no hunt.
- flood+span ~490k iters combined, heavy overlap: jointly-dead fusion = memo rig (cite when lands).

## consumes
- DROP-r18-tL9-shape1 (own; drain 19% motivated census).
- DROP-r18-memo-census1 (site table S1-S8, all-L1-dead; candidates a/b/c).
- DROP-r18-memo-census2 (outline -S ceiling -5.4K asm).
