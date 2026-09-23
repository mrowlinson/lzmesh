#!/bin/sh
# sim oracle wrapper: iOS 26.5 build 23F77 (2nd Apple build, older branch).
export DYLD_ROOT_PATH="/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
exec /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/oracle_probe_sim "$@"
