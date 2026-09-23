# trace_cand.py — log cand+load at visit P. Args: P L d e tag wantPos
import subprocess, sys
P,L,d,e,tag,want=sys.argv[1:7]
lldb_path="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/cand_%s.lldb"%tag
log_path="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/cand_%s.log"%tag
open(lldb_path,"w").write(
 "target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/l1single\n"
 "br set -f l1single.c -l 27\n"
 "process launch -- %s %s %s %s\n"%(P,L,d,e)+
 "br set -a 0x196310620\n"
 "br modify -c '$w28==%s' 2\n"%want+
 "br command add 2\nregister read w28 w9 w19\nregister read x10 x11\ncontinue\nDONE\n"
 "continue\n"
 "quit\n")
r=subprocess.run(["lldb","-b","-s",lldb_path],capture_output=True,text=True,timeout=180)
open(log_path,"w").write(r.stdout+"\n---STDERR---\n"+r.stderr)
print("saved cand",tag,len(r.stdout))
