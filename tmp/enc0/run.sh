#!/bin/bash
set -e
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/enc0
xcrun clang -g -O0 -o enc0_probe enc0_probe.c -lcompression
./enc0_probe 2>&1 | tee enc0_raw.txt
echo "exit=$?"
