# DROP-r24-tL5d-prof1 (tip profile x2 corroborated: replay ~40%, unchecked32 ~21%, build ~13%, substream ~9%, rev GONE)

lane: r24-tL5d | flagship tL5d-DECODE | base add6cd20d dec 0dae2df4 | rig: NVME xt/ (decbench-g -O2 -g text-L5 3000reps, xctrace CPU Profiler x2, PMU CONFIRMd+RELEASEd, packs verified-unpack + raws deleted same run; footgun: diff -r path error, owned, packs re-verified by clean unpack).

## leaves run1/run2 (framed ~200/168 of 3145/2410 rows; 93% empty-backtrace under load 135, same as R22/R23)

- replay 65/65, unchecked32 37/33, build 20/25, substream 18/11, lanes_parse 6/2, u37_parse 5/5 (encode-resid, 1 encode/run), mc_ld32 7/0, mc_ld64 2/2, memmove 5/2, malloc/free 6/6, memset 1/2, dist 1/1, fetch 2/1.
- shares of framed: replay ~37-43%, unchecked32 ~21-22%, build ~11-17%, substream ~7-10%, lanes_parse ~1-4%, encode-resid ~3%, malloc/memmove/memset ~3%.

## delta vs R23 pre-ship (replay ~30 / sym ~19 / build ~12 / sub ~9 / rev ~2.5)

- rev 0 samples (was 5/3): D1 branchless rev DISSOLVED into build. build still 20/25: remainder = 2KB memset + Kraft/counting loops + scatter stores.
- replay share UP (~30->~40): P4 cut lit legs, remainder (suffix-fetch 32.2K ld64 + dist-resolve + match ladder + C13/mlen) now the whale.
- unchecked32 shows REAL frames (37/33, not fully inlined as R23 asm-read suggested — or out-of-line copy sampled): per-sym cost directly visible.
- substream ex-sym ~9%: round-loop overhead + re-guard + checked tails (55 syms).

## priced next (shared-decode surface, L5-neutral by construction)

- S1 unchecked-sym per-sym (~21%): len-check fuse (len-1>=maxlen single cmp?), -S read first; dual-sym unrolled rounds if loop overhead visible.
- R1 replay-remainder (~40%): suffix-fetch ld64+mask+bitpos traffic 32.2K (window-check hoist? sbmask table?); dist ALU fuse; match-ladder shape.
- P2 single-alloc (16 mallocs/~70KB, R23-parked local-neutral): rebuild vehicle, Air A/B followup.
- B1 build-remainder (~13%): memset/scatter/Kraft loop shape post-D1.
- asm: -S census base-vs-variant gates every bed (fold-check before Air per S33 datum).

## consumes

- DROP-r24-tL5d-census1 (volumes) | DROP-r23-tL9d-prof1 (priors) | DROP-r24-memo-deccensus-L5 (cross-check) | BUS-UP + PMU-CONFIRM/RELEASE.
