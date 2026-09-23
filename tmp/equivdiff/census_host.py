# census_host.py — host Msh mnemonic census via ReadInstructions, counts only.
import lldb
from collections import Counter

SYMS = ["msh_decode_scratch_size","msh_decode_buffer","MshDecoderFetchStream",
        "msh_encode_scratch_size","msh_encode_buffer","MshEncoderFlush",
        "MshEncoderAppendStream","HuffmanBufferEncodeIO","HuffmanBufferDecodeIO"]

def census(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    # stopped at decode entry; read instructions while alive (slides resolved)
    addrs = {}
    for s in SYMS:
        sc = target.FindSymbols(s)
        if sc.GetSize()>0:
            a = sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
            addrs[s]=a
            print(f"census: {s} runtime=0x{a:x}")
        else:
            print(f"census: {s} NOT-FOUND")
    # sizes via order (host order same as sim): use next-addr distance
    order = ["msh_decode_scratch_size","msh_decode_buffer","MshDecoderFetchStream",
             "msh_encode_scratch_size","msh_encode_buffer","MshEncoderFlush",
             "MshEncoderAppendStream","HuffmanBufferEncodeIO"]
    for i, s in enumerate(order):
        if s not in addrs: continue
        a = addrs[s]
        # next addr
        na = None
        for t in order[i+1:]:
            if t in addrs: na = addrs[t]; break
        if na is None: continue
        size = na - a
        n = size//4
        insns = target.ReadInstructions(lldb.SBAddress(a, target), n)
        cnt = insns.GetSize()
        c = Counter()
        ouid = {}
        for j in range(cnt):
            ins = insns.GetInstructionAtIndex(j)
            m = ins.GetMnemonic(target)
            c[m]+=1
        # key families
        keys = ["rbit","clz","dup","mul","add","sub","shl","addv","fmov","movi",
                "ld1","st1","tbl","tbx","cnt","crc32","crc32c","aesd","aese",
                "udiv","sdiv","bl","br","blr","ret","adrp","ldr","str","ldp","stp",
                "ldrb","strb","ldrh","strh","ldur","stur"]
        fam = {k: sum(v for mk,v in c.items() if mk==k or mk.startswith(k+".") or mk.startswith(k+" ")) for k in keys}
        # vector-arrangement detail for dup/mul/add/sub/shl/movi/ld1/st1
        detail = sorted([f"{mk}x{v}" for mk,v in c.items() if "." in mk])
        print(f"census: {s} size={size} (0x{size:x}) nins_read={cnt} expect_n={n} distinct={len(c)}")
        print(f"census: {s} fam=" + " ".join(f"{k}={fam[k]}" for k in keys if fam[k]))
        print(f"census: {s} vec=[{', '.join(detail)}]")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("census: done")

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f census_host.census census_host")
    print("census_host: command installed")
