#!/bin/sh
# -S census recipe (R20-recovered): parse-fn ld/st/b./bl + frame + file/parse line counts.
S=${1:?usage: scensus.sh <enc.s>}
START=$(grep -n "^_lzmesh_u37_parse:" $S | cut -d: -f1)
NEXTF=$(grep -n "^_[A-Za-z0-9_]*:" $S | cut -d: -f1 | awk -v s=$START '$1>s{print $1; exit}')
R=$(mktemp); sed -n "${START},$((NEXTF-1))p" $S > $R
echo "file=$(wc -l < $S) parse=$((NEXTF-START)) ld=$(grep -cE '^[[:space:]]+ld' $R) st=$(grep -cE '^[[:space:]]+st' $R) bdot=$(grep -cE '^[[:space:]]+b\.' $R) bl=$(grep -cE '^[[:space:]]+bl[[:space:]]' $R) frame=$(grep -E 'sub[[:space:]]+sp' $R | head -1 | grep -o '#[0-9]*')"; rm -f $R
