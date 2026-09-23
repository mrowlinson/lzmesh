#!/bin/sh
# sim oracle wrapper: tvOS 27.0 build 24J360 (4th Apple build, other platform).
export DYLD_ROOT_PATH="/private/var/run/com.apple.security.cryptexd/mnt/com.apple.AppleTVOS.SimulatorRuntime-v24.10.360.0.8eL9dm/Library/Developer/CoreSimulator/Profiles/Runtimes/tvOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
exec /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/oracle_probe_tvos "$@"
