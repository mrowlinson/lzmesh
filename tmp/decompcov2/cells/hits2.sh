#!/bin/bash
# hits2.sh — own routine hit-profiler. 13 auto-continue bps, br-list hit counts per job.
D2=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2
NAMES="msh_decode_scratch_size msh_decode_buffer MshDecoderFetchStream msh_encode_scratch_size msh_encode_buffer MshEncoderFlush MshEncoderAppendStream HuffmanBufferEncodeIO CountsCreateWithBuffer HuffmanCreateTreeWithCounts HuffmanBufferEncodeWithLenghts HuffmanBufferDecodeIO HuffmanBufferDecodeWithLengths"
runjob() { # $1=tag $2...=dcprobe args
  local tag="$1"; shift
  local cmds=()
  for n in $NAMES; do cmds+=(-o "br set -n $n -G true"); done
  cmds+=(-o "run $*" -o "br list" -o "quit")
  echo "== $tag"
  lldb -b "${cmds[@]}" -- "$D2/scripts/dcprobe2" 2>&1 | grep -E 'hit count|where =' | sed 's/^ *//'
}
{
runjob dec-a16k dec "$D2/vectors/a16k.msh" "$D2/vectors/h.out" 16384
runjob dec-ab16k dec "$D2/vectors/ab16k.msh" "$D2/vectors/h.out" 16384
runjob dec-rand dec "$D2/vectors/rand256.msh" "$D2/vectors/h.out" 16384
runjob dec-text dec "$D2/vectors/text16k.msh" "$D2/vectors/h.out" 16384
for v in a16k ab16k rand256 text16k; do for lv in 0 1 5 9; do
runjob enc-$v-L$lv enc $lv "$D2/vectors/$v.bin" "$D2/vectors/h.msh"
done; done
} > "$D2/cells/hits2-raw.txt" 2>&1
cat "$D2/cells/hits2-raw.txt"
