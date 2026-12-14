# Decoder coverage corpus (archcov lane)

411 seed files replayed by `port/fuzz/lzmesh_dec_replay.c` for the
llvm-cov branch profile of `port/src/lzmesh_dec.c`. File names keep
their generator suffixes (`sNNNN-` = guard-minimized selection,
`aNNNN-` = force-added crafts; the suffix after the prefix is the
original generator name).

Classes:

- Valid streams (`v-…`, `scatter-…`): encoder output over shapes
  (zeros, runs, periodic, small alphabets, text, sparse, far-repeat,
  incompressible) × sizes × levels e00/e01/e05/e09.
- Streaming-encode streams (`st-…`): produced by the bounded-window
  streaming encoder, including 1-byte feeds (t1/t2/t3 at W=256KiB,
  t3 at W=32MiB). There is no streaming decode API; these decode
  through the buffer walker like any multi-block stream.
- Targeted crafts: COMP header fields (ds/bo/fo), footer
  modes/counts (reserved modes, count0-nonRAW, dist>tok, scratch
  ceiling, REPEAT-lit ceiling), b1_gate run-shape fields (dist-mode,
  br_len, tok byte, L-value legs), lane-index fields (ib corruptions,
  margin-false lane lengths), exact-end truncations (block complete,
  END missing; END+trailing), RAW ds>DS_MAX, len-escape u32 boundary
  (match-len wrap leg), Huffman count bumps exhausting lane bits.
- Hand-built streams (`hand-…`, `hand2-…`): all-RAW COMP streams
  built byte-by-byte (sb=0 dists) for grouped-slot edges; the same
  builder is in `port/tests/unit/test_archcov_dec.c`.
- Fuzz finds (`fNNNNN.bin`): coverage-increasing mutations kept by
  the trace-pc-guard feedback driver (archcov scratch campaign,
  ~14M execs, ASan/UBSan clean), guard-minimized into this corpus.

Replay (profile build, outputs in scratch):

    clang -O1 -g -std=c11 -fprofile-instr-generate -fcoverage-mapping \
      -Iport/include -o dec_replay port/fuzz/lzmesh_dec_replay.c \
      port/src/lzmesh_dec.c port/src/lzmesh_enc.c -lpthread
    LLVM_PROFILE_FILE=profraw/%p.profraw ./dec_replay port/fuzz/corpus/*.bin
    llvm-profdata merge -o cov.profdata profraw/*.profraw
    llvm-cov report dec_replay -instr-profile=cov.profdata

Behavior pins for a subset live in `test_archcov_dec.c` (fixed 1MiB
cap return values recorded at lane time).
