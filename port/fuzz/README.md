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
