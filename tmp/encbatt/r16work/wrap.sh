#!/bin/sh
LOG=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r16work/wrap.log
{ echo "ARGV: $0 $*"; echo "CWD: $(pwd)"; } >> "$LOG"
exec "$@"
