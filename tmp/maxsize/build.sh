#!/bin/sh
set -eu
D=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/maxsize
xcrun clang -g -O2 -o "$D/walk_verify" "$D/walk_verify.c" -lcompression
xcrun clang -g -O2 -o "$D/forge_test" "$D/forge_test.c" -lcompression
xcrun clang -g -O2 -o "$D/encode_big" "$D/encode_big.c" -lcompression
echo BUILD_OK
ls -l "$D"/walk_verify "$D"/forge_test "$D"/encode_big
