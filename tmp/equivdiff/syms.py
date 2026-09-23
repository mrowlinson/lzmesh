# syms.py — list host Msh/pal symbols + bases while alive.
import lldb
def syms(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    import time
    # process stops at decode entry (after encode). Now query symbols.
    # Use HandleCommand for image lookup (output to result)
    for pat in ["^_?msh_", "^_?Msh", "^_?pal_", "^_?Pal",
                "^_?compression_decode_buffer$", "^_?compression_encode_buffer$",
                "HuffmanBufferDecodeIO", "HuffmanBufferEncodeIO",
                "MshEncoderFlush", "MshDecoderFetchStream", "MshEncoderAppendStream",
                "rep_distance", "maxDistance"]:
        print(f"--- pattern {pat} ---")
        debugger.HandleCommand(f"image lookup -rn '{pat}'")
    # module count? nm equivalent not available; just count via breakpoint? skip.
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("syms: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f syms.syms syms")
    print("syms: command installed")
