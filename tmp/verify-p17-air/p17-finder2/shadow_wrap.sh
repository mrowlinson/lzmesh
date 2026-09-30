#!/bin/sh
# P17-finder2 shadow FULL: battery --port wrapper capturing P17SHADOW stderr.
# SHLOG set by shadow_batt.sh per chunk. ROAD: port-shadow/shadow_wrap.sh
LZMESH_P17SHADOW=1 ./port_cli "$@" 2>>"$SHLOG"
