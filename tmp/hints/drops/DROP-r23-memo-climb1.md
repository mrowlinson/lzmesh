# DROP-r23-memo-climb1 (warmup-climb mechanism: allocator/page/ctx DEAD first-hand; heap-reuse gradient partial; residual carrier OPEN; drop-rep1 hides no code term)

lane: r23-memo | base 9a4c6fc0c enc 3fec8aa3/dec db4ae6b7 EXACT first-hand. box load 177: wall untrusted, counts only. rigs NVME waves/r23-memo/climb/ (bins+logs), sources tmp/r23memo/ on lane branch (commit at wrap).

## beds (all bytes-gated: mL9e out 32708 EXACT every rep every round, tL9e 79169 EXACT)

- A rusage-per-rep (bench_rusage.c, warn0): 10 rounds x7 reps x2 cells (mL9e mixed-128k, tL9e text-256k). per-rep minflt/majflt/nvcsw/nivcsw deltas.
- B malloc-latency-per-rep (libclimbstat.dylib interpose + bench_climb driver, warn0): 20 rounds x7 mL9e. per-call mach_absolute_time, bins by rep. counts flat 140/140 (malloc 18 / calloc 5 / realloc 1 / free 28, bytes 11.88MB+656KB identical) = same-work proven.
- C heap-address-reuse (libclimbaddr.dylib, warn0): 5 rounds x7 mL9e. sequential live-set scan: alloc addr previously-freed?

## verdicts

- (a) malloc-internals: DEAD two ways. ceiling: total allocator time/rep median ~13-24us (~1.2% of 1.6ms rep); climb needs 64-128us (4-8%). even 100% decline cannot carry it. trend: rep1-rep7 per-round diff median +2.2us, sign 12/20 = coin flip. per-call medians show no rep1-high pattern (malloc ns/call by rep: 358/106/94/463/212/341/159; calloc flat ~1.6-2.2us; free flat ~93-170ns).
- pages: DEAD. minflt positional medians mL9e 1/0/0/2/0/0/0, tL9e 4.5/0/0/0/0/0/0; majflt 0/140 both cells. rep1 touches ~single-digit fresh pages, reps2+ zero. confirms R22 rusage, extends to positional.
- ctx/preemption: jitter source, not mechanism. csw medians noisy no trend (mL9e 6.5-16, tL9e 36-97). explains OV tails (pgoflip1 read stands), not climb.
- (c) recycled-heap addresses: PARTIAL. reuse fraction by rep (5/5 rounds): warmup 4-5/30, rep1 15-22/24, rep2 18-24/24, reps3-7 20-24/24. real cold→warm gradient reps1-2 (rep1 still touches 2-9 fresh blocks), flat from rep3. cannot carry ramp converging ~rep7 alone.
- residual reps3-7 carrier: OPEN. needs PMU LLC-miss-per-rep (unavailable headless, R22 interpose1) or quiet-wall ABBA. spec offered: Air bench -n 7 x10 mL9e tip, positional medians + per-run rep7/rep1; if ramp persists quiet => core/cache-line warmth confirmed.
- calloc detail: 5 calls x ~1.9us = ~10us/rep = half allocator total, flat across reps. M3 attacks exactly this term on i5ts slice (direction intact, price unchanged).

## methodology legitimacy (for mL9 Q + matrix mission B)

- rep1-cold is REAL execution state (fresh heap addresses + cold lines), not measurement artifact: bimodal cold/warm pooling genuine.
- drop-rep1 hides NO fixable code term: the fixable candidates (alloc-path overhead, page cost) measure ~0/DEAD. dropping narrows bands without masking opportunity.
- position STANDS from ANSWER-r22-mL9-1 Q2: SUPPORT prospective adoption (pre-register + fresh re-run), OPPOSE retroactive re-verdict. mechanism beds strengthen the hygiene case, do not bless outcome-driven adoption.
- scale anchor (both pp): mL9e rep-climb ~3.9% base = rel +3.9pts / gap-share ~+1.5pp (vs apple ~297 MiB/s R21 anchor, approx).

## consumes

- ANSWER-r22-mL9-1-Q1/Q2 (clean-bed spec + prospective-only) | DROP-r22-{memo-pgoflip1,mL9-repclimb1,repclimb2} (flip 2/2 + re-anchor 4.4-4.8) | DROP-r22-memo-interpose1 (dyld rule + PMU-headless limit) | STATUS-r23-{mL9,matrix}-hb1 (methodology threads).
