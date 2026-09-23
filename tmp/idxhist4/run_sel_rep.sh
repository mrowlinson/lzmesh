# run_sel_rep.sh — selector sweep + determinism reps. Bound, sequential.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist4 || exit 1
export PYTHONPATH=/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python
export PYTHONDONTWRITEBYTECODE=1
D=$PWD
n=0
run1() { # alg input outfile
  n=$((n+1)); if [ $n -gt 25 ]; then return; fi
  echo "=== sel $1 $2 ===" >> run_sel_rep.log 2>&1
  xcrun python3 hist4.py "$D/idx4_probe" "$1" "$2" full "$3" 300 100000 >> run_sel_rep.log 2>&1
  echo "$3 rc=$?"
}
run1 0xE00 "$D/sweep/per4_4096.bin" hist_sel_E00_per4.txt
run1 0xE01 "$D/sweep/per4_4096.bin" hist_sel_E01_per4.txt
run1 0xE09 "$D/sweep/per4_4096.bin" hist_sel_E09_per4.txt
run1 0xE00 "$D/trig/t_C64_64k.bin" hist_sel_E00_C64.txt
run1 0xE01 "$D/trig/t_C64_64k.bin" hist_sel_E01_C64.txt
run1 0xE09 "$D/trig/t_C64_64k.bin" hist_sel_E09_C64.txt
run1 0xE00 "$D/trig/t_D32_64k.bin" hist_sel_E00_D32.txt
run1 0xE01 "$D/trig/t_D32_64k.bin" hist_sel_E01_D32.txt
run1 0xE09 "$D/trig/t_D32_64k.bin" hist_sel_E09_D32.txt
run1 0xE05 "$D/sweep/per4_4096.bin" hist_rep_per4_r2.txt
run1 0xE05 "$D/sweep/per4_4096.bin" hist_rep_per4_r3.txt
run1 0xE05 "$D/sweep/per16_4096.bin" hist_rep_per16_r2.txt
run1 0xE05 "$D/sweep/per16_4096.bin" hist_rep_per16_r3.txt
run1 0xE05 "$D/trig/t_D32_64k.bin" hist_rep_D32_r2.txt
echo "sel_rep runs n=$n"
