#!/bin/sh
# gap4units.sh: build+run tests/unit/test_*.c per platform slice.
# outputs under tmp/portgap/sim/units/; runs from portrepo root (fixtures).
# usage: gap4units.sh <host|ios-sim|tvos-sim|ios-device|tvos-device|macosx64> [run]
set -u
PR=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo
UO=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/units
T=$1; RUN=${2:-run}
case $T in
  host) CC="cc"; LIB=$PR/liblzmesh.a; D=$UO/host; ENV="";;
  ios-sim) CC="xcrun --sdk iphonesimulator clang -target arm64-apple-ios14.0-simulator"; LIB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/ios-build/sim-arm64/liblzmesh.a; D=$UO/ios-sim; ENV=R26R27;;
  tvos-sim) CC="xcrun --sdk appletvsimulator clang -target arm64-apple-tvos14.0-simulator"; LIB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/tvos-build/sim-arm64/liblzmesh.a; D=$UO/tvos-sim; ENV=RTV;;
  ios-device) CC="xcrun --sdk iphoneos clang -target arm64-apple-ios7.0"; LIB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/ios-build/device/liblzmesh.a; D=$UO/ios-device; ENV=""; RUN=norun;;
  tvos-device) CC="xcrun --sdk appletvos clang -target arm64-apple-tvos9.0"; LIB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/tvos-build/device/liblzmesh.a; D=$UO/tvos-device; ENV=""; RUN=norun;;
  macosx64) CC="xcrun --sdk macosx clang -target x86_64-apple-macosx13.0"; LIB=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim/macosx64/liblzmesh.a; D=$UO/macosx64; ENV=""; RUN=norun;;
esac
mkdir -p $D
fail=0
for src in $PR/tests/unit/test_*.c; do
  base=$(basename $src .c)
  if ! $CC -O2 -std=c11 -Wall -Wextra -I$PR/include -o $D/$base $src $LIB 2>$D/$base.build-err; then
    echo "BUILD-FAIL $T/$base"; fail=1
  fi
  rm -f $D/$base.build-err
done
n=$(ls $D/test_* 2>/dev/null | grep -v build-err | wc -l)
echo "$T built=$n buildfail=$fail"
[ "$RUN" = "norun" ] && exit $fail
codesign -s - $D/test_* 2>/dev/null
R26="/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
R27="/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
RTV="/private/var/run/com.apple.security.cryptexd/mnt/com.apple.AppleTVOS.SimulatorRuntime-v24.10.360.0.8eL9dm/Library/Developer/CoreSimulator/Profiles/Runtimes/tvOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
runone() { # $1=root-or-empty $2=label
  cd $PR
  pf=0; rc=0
  for t in $D/test_*; do
    case $t in *.build-err) continue;; esac
    out=$([ -z "$1" ] && "$t" 2>&1 || DYLD_ROOT_PATH="$1" "$t" 2>&1)
    r=$?
    echo "$out" >> $D/$2.log
    [ $r -ne 0 ] && { echo "RC=$r $t"; rc=1; }
  done
  pass=$(grep PASS $D/$2.log | grep -v XPASS | wc -l); xpass=$(grep -c XPASS $D/$2.log); xfail=$(grep -c XFAIL $D/$2.log); failed=$(grep FAIL $D/$2.log | grep -v XFAIL | wc -l)
  suites=$(ls $D/test_* | grep -v build-err | wc -l)
  echo "$T/$2 suites=$suites suites_rc=$rc PASS=$pass XPASS=$xpass XFAIL=$xfail FAIL=$failed"
}
rm -f $D/*.log
case $ENV in
  "") runone "" host;;
  R26R27) runone "$R26" ios26 & runone "$R27" ios27 & wait;;
  RTV) runone "$RTV" tvos27;;
esac
