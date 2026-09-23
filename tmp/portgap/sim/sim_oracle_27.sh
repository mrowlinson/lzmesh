#!/bin/sh
# sim oracle wrapper: iOS 27.0 build 24A434 (3rd Apple build, same version other branch).
export DYLD_ROOT_PATH="/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
exec /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/oracle_probe_sim "$@"
