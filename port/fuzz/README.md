# port/fuzz — decoder fuzz harness (fuzzdec lane)

`lzmesh_fuzz.c` is a libFuzzer target over the decoder entries in
`port/include/lzmesh.h`: `lzmesh_decoded_size`, `lzmesh_decode`
(NULL and caller scratch), and `lzmesh_decode_strict`, at full,
half, 1-byte, and 0 destinations plus derived input prefixes
(the API has no streaming decode; prefixes cover truncated feeds).

Build (outputs to scratch, never in-tree):

    clang -O1 -g -std=c11 -fsanitize=fuzzer,address,undefined \
          -fno-sanitize-recover=all -Iport/include \
          -o lzmesh_fuzz port/fuzz/lzmesh_fuzz.c \
          port/src/lzmesh_dec.c port/src/lzmesh_enc.c -lpthread

Note: Xcode clang 21 on macOS ships no `libclang_rt.fuzzer_osx.a`,
so `-fsanitize=fuzzer` cannot link there. The fuzzdec campaign ran
a standalone mutational driver over this same
`LLVMFuzzerTestOneInput` entry with `-fsanitize=address,undefined
-fno-sanitize-recover=all`; see REPORT.md at the repo root for the
campaign record.

`lzmesh_enc_harness.c` is a structure-aware ENCODER harness
(encfuzz2 lane): generator prefix(rand) + block(L) + filler(D) +
block(L)xk, every encode roundtrip-checked (our decode, plus Apple
libcompression decode on every 5th cell). Sweeps sit on the window
constants in `port/src/lzmesh_enc.c` (2MiB/4MiB/8MiB D boundaries,
256KiB/2MiB totals, 20KiB small-band edges; k in {2,3,4},
L in {256,4KiB,64KiB}, fillers random/small-alphabet/periodic,
levels e01/e05/e09, LZMESH_MT_WORKERS in {1,8}).

Build (outputs to scratch, never in-tree):

    clang -O1 -g -std=c11 -fsanitize=address,undefined \
          -fno-sanitize-recover=all -Iport/include \
          -o lzmesh_enc_harness port/fuzz/lzmesh_enc_harness.c \
          port/src/lzmesh_enc.c port/src/lzmesh_dec.c -lpthread -ldl

Run: `lzmesh_enc_harness sweep <seedbase> <shardmod> <shardrem> <out.tsv>`
(390 cells per seed) or `one <n> <D> <L> <k> <filler> <levelbare>
<workers> <seed> [fam]` for a single cell. See REPORT.md at the repo
root for the campaign record.

`lzmesh_dec_replay.c` is the decoder coverage replay driver
(archcov lane): it replays corpus files through the fuzzdec harness
sequence plus API-edge calls for llvm-cov branch profiling of
`lzmesh_dec.c`. Seeds live in `corpus/` (see `corpus/README.md`);
behavior pins are in `port/tests/unit/test_archcov_dec.c`.
