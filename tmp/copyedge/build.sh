#!/bin/sh
# rebuild harness from source. run from tmp/copyedge/.
set -e
cc -g -O0 -o copydec copydec.c
./copydec /usr/lib/libcompression.dylib info
