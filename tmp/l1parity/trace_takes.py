# trace_takes.py — driver: run lldb take-trace for given cell, save log. Args: P L d e tag
import subprocess, sys
P,L,d,e,tag=sys.argv[1:6]
cmds=[
 "target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/l1single",
 "br set -n msh_encode_buffer",
 "br set -a msh_encode_buffer+6752",
 "br command add 2",
 "register read w28 w21 w26 w9",
 "continue",
 "DONE",
 "process launch -- %s %s %s %s"%(P,L,d,e),
 "quit",
]
# lldb batch: feed via -o repeatedly
args=["lldb","-b"]
for c in cmds:
    if c in ("register read w28 w21 w26 w9","continue","DONE"):
        args+=["-o",c]
    else:
        args+=["-o",c]
# actually br command add needs interactive; use --batch + script? fallback: use lldb -s file
open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/trace_%s.lldb"%tag,"w").write(
 "target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/l1single\n"
 "br set -n msh_encode_buffer\n"
 "br set -a msh_encode_buffer+6752\n"
 "br command add 2\nregister read w28 w21 w26 w9\ncontinue\nDONE\n"
 "process launch -- %s %s %s %s\nquit\n"%(P,L,d,e))
r=subprocess.run(["lldb","-b","-s","/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/trace_%s.lldb"%tag],
 capture_output=True,text=True,timeout=120)
open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/trace_%s.log"%tag,"w").write(r.stdout+"\n---STDERR---\n"+r.stderr)
print("saved trace_%s.log bytes"%tag,len(r.stdout))
