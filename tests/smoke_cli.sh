#!/bin/sh
# smoke_cli.sh — root gate: port_cli enc|dec roundtrip per selector.
# Usage: smoke_cli.sh <port_cli> <workdir>
# Written from scratch from the battery CLI contract (exit 0/10,
# DECODE_SIZE, determinism). POSIX sh. Exit nonzero on any FAIL.
set -u
CLI=${1:?usage: smoke_cli.sh <port_cli> <workdir>}
WORK=${2:?usage: smoke_cli.sh <port_cli> <workdir>}
mkdir -p "$WORK" || exit 1
fail=0
printf 'hello lzmesh root gate smoke 0123456789' > "$WORK/in.bin"
for s in e00 e01 e05 e09; do
    "$CLI" enc "$s" < "$WORK/in.bin" > "$WORK/enc.$s" 2> "$WORK/enc.$s.err"
    ec=$?
    if [ "$ec" != "0" ]; then echo "FAIL cli enc $s exit=$ec"; fail=1; continue; fi
    if [ -s "$WORK/enc.$s.err" ]; then echo "FAIL cli enc $s stderr"; fail=1; fi
    DECODE_SIZE=2048 "$CLI" dec "$s" < "$WORK/enc.$s" > "$WORK/dec.$s" 2> "$WORK/dec.$s.err"
    dc=$?
    if [ "$dc" != "0" ]; then echo "FAIL cli dec $s exit=$dc"; fail=1; continue; fi
    if cmp -s "$WORK/dec.$s" "$WORK/in.bin"; then
        echo "PASS cli $s"
    else
        echo "FAIL cli $s roundtrip-diff"; fail=1
    fi
done
"$CLI" enc e05 < "$WORK/in.bin" > "$WORK/enc.e05.b" 2>/dev/null
if cmp -s "$WORK/enc.e05" "$WORK/enc.e05.b"; then
    echo "PASS cli determinism"
else
    echo "FAIL cli determinism"; fail=1
fi
# clean refusal: garbage decodes to exit 10 on every selector
printf 'garbage-not-a-frame-0123456789' > "$WORK/garbage.bin"
for s in e00 e01 e05 e09; do
    DECODE_SIZE=2048 "$CLI" dec "$s" < "$WORK/garbage.bin" > "$WORK/garbage.out" 2>/dev/null
    gc=$?
    if [ "$gc" = "10" ]; then
        echo "PASS cli garbage-$s"
    else
        echo "FAIL cli garbage-$s exit=$gc"; fail=1
    fi
done
# empty input encodes to exit 0, single end-marker byte
"$CLI" enc e00 < /dev/null > "$WORK/empty.enc" 2>/dev/null
if [ "$?" = "0" ] && [ "$(wc -c < "$WORK/empty.enc" | tr -d ' ')" = "1" ]; then
    echo "PASS cli empty-enc"
else
    echo "FAIL cli empty-enc"; fail=1
fi
exit "$fail"
