# GAP-10 EXTENSION DECK 3 (committed before ext3 probes run)
Hypothesis: sub-16K FLATs are distinct-word-density-gated, not structural. M60 tail = repetitive
text (~200 distinct 8-words -> <1 expected hash collision -> same matches across mask change).
R8MIX tail = R8 bytes (~800 distinct 8-words at 2047 -> ~10 collisions -> mask flip visible).
Gen R8MIX: 60% xorshift full-byte head + 40% R8 tail (same seeds as M60 ladder).

## W1W density-gated ladder (5 cells)
| W1W-1 | R8MIX | 2047 | L9 | STEP (density unlocks 15->16) |
| W1W-2 | R8MIX | 4095 | L9 | STEP (16->17) |
| W1W-3 | R8MIX | 8191 | L9 | STEP (18->19) |
| W1W-4 | R8MIX | 8191 | L5 | FLAT (clamp 18->18 ctrl) |
| W1W-5 | R8MIX | 4095 | L0 | FLAT (no-matcher ctrl) |
If W1W-1..3 STEP: sub-16K steps OBSERVABLE-content-gated (refines W1 verdict).
If FLAT: unobservable verdict stands (tables oversized regardless of density).
