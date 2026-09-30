#!/bin/sh
# p18-finder takeshadow FULL: battery --port wrapper capturing stderr.
# SHLOG set by take_batt.sh per chunk. ROAD: port-take/takes_wrap.sh
LZMESH_TAKESHADOW=1 ./port_cli "$@" 2>>"$SHLOG"
