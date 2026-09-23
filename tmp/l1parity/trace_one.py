# trace_one.py — lldb take-trace for one cell. Args: P L d e tag
import subprocess, sys
P,L,d,e,tag=sys.argv[1:6]
lldb_path="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/trace_%s.lldb"%tag
log_path="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/trace_%s.log"%tag
open(lldb_path,"w").write(
 "target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/l1single\n"
 "br set -f l1single.c -l 27\n"
 "process launch -- %s %s %s %s\n"%(P,L,d,e)+
 "br set -a 0x1963105A0\n"
 "br command add 2\nregister read w28 w21 w26\ncontinue\nDONE\n"
 "continue\n"
 "quit\n")
r=subprocess.run(["lldb","-b","-s",lldb_path],capture_output=True,text=True,timeout=180)
open(log_path,"w").write(r.stdout+"\n---STDERR---\n"+r.stderr)
print("saved",tag,len(r.stdout))
