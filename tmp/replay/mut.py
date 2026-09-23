"""mut.py — mutation + decode harness driver (own work).
Usage: python3 mut.py <encfile> <patchspec> [cap]
patchspec: comma-separated ops:
  b<off>=<hexbytes>   overwrite bytes at offset
  w16<off>=<int>      write u16le
  w32<off>=<int>      write u32le
  ins<off>=<hexbytes> insert bytes at offset
  del<off>:<n>        delete n bytes at offset
Prints: ret, outlen, sha/first-diff vs expected optional.
Decode via ./mesh_replay dec into tmp files.
"""
import struct
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HR = os.path.join(HERE, 'mesh_replay')

def apply_patch(data, spec):
    b = bytearray(data)
    if not spec:
        return b
    for op in spec.split(','):
        op = op.strip()
        if op.startswith('b'):
            off_s, hx = op[1:].split('=')
            off = int(off_s, 0)
            raw = bytes.fromhex(hx)
            b[off:off+len(raw)] = raw
        elif op.startswith('w16'):
            off_s, v = op[3:].split('=')
            struct.pack_into('<H', b, int(off_s, 0), int(v, 0))
        elif op.startswith('w32'):
            off_s, v = op[3:].split('=')
            struct.pack_into('<I', b, int(off_s, 0), int(v, 0))
        elif op.startswith('ins'):
            off_s, hx = op[3:].split('=')
            off = int(off_s, 0)
            b[off:0] = bytes.fromhex(hx)
        elif op.startswith('del'):
            off_s, n = op[3:].split(':')
            off = int(off_s, 0)
            del b[off:off+int(n, 0)]
        else:
            raise ValueError(op)
    return bytes(b)

def decode(data, cap=0):
    inp = os.path.join(HERE, '_m_in.bin')
    outp = os.path.join(HERE, '_m_out.bin')
    open(inp, 'wb').write(bytes(data))
    if os.path.exists(outp):
        os.remove(outp)
    args = [HR, 'dec', inp, outp]
    if cap:
        args.append(str(cap))
    p = subprocess.run(args, capture_output=True, text=True)
    ret = None
    for tok in p.stdout.split():
        if tok.startswith('ret='):
            ret = int(tok[4:])
    out = open(outp, 'rb').read() if os.path.exists(outp) else b''
    return ret, out, p.stdout.strip()

def main():
    path, spec = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ''
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    data = open(path, 'rb').read()
    m = apply_patch(data, spec)
    open(os.path.join(HERE, '_m_last.bin'), 'wb').write(m)
    ret, out, log = decode(m, cap)
    print(f"patch=[{spec}] cap={cap} -> {log} outlen={len(out)}")
    if out:
        print(f"  out[:32]={out[:32].hex()} out[-16:]={out[-16:].hex()}")

if __name__ == '__main__':
    main()
