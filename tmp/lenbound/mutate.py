#!/usr/bin/env python3
"""lenbound mutate — forge length_count + length_bytes, adjust framing exactly.
Own code, operates on Apple-produced enc files in this dir only.
Usage examples in run_all.sh / manual calls.
"""
import sys, struct

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def p16(v): return struct.pack('<H', v)
def p32(v): return struct.pack('<I', v)

def consumed(mode,cnt):
    if mode==0: return cnt
    if mode==1: return (1 if cnt>0 else 0)
    return 0

def parse_single_comp(path):
    b=open(path,'rb').read()
    assert len(b)>=10, "too short"
    assert b[0]==0x01, f"tag {b[0]:02x} != 01"
    ds=u32le(b,1); bso=u16le(b,5); fso=u16le(b,7)
    assert fso+10 < len(b), "C7 fail in orig?"
    assert b[fso+10]==0xFF and fso+10==len(b)-1, "not single-block+END"
    flags=u16le(b,fso); tok=u16le(b,fso+2); lenc=u16le(b,fso+4)
    litc=u16le(b,fso+6); distc=u16le(b,fso+8)
    m_lit=flags&7; m_tok=(flags>>3)&7; m_len=(flags>>6)&7; m_dist=(flags>>9)&7
    br=b[9:bso]; bs=b[bso:fso]
    lc=consumed(m_lit,litc); tc=consumed(m_tok,tok); nc=consumed(m_len,lenc); dc=consumed(m_dist,distc)
    assert lc+tc+nc+dc==len(br), f"orig slack? used {lc+tc+nc+dc} br {len(br)}"
    o=0
    lit_pay=br[o:o+lc]; o+=lc
    tok_pay=br[o:o+tc]; o+=tc
    len_pay=br[o:o+nc]; o+=nc
    dist_pay=br[o:o+dc]; o+=dc
    return dict(b=b,ds=ds,bso=bso,fso=fso,flags=flags,tok=tok,lenc=lenc,litc=litc,distc=distc,
                m_lit=m_lit,m_tok=m_tok,m_len=m_len,m_dist=m_dist,br=br,bs=bs,
                lit_pay=lit_pay,tok_pay=tok_pay,len_pay=len_pay,dist_pay=dist_pay)

def forge(orig_path, new_count, new_mode, new_len_payload, out_path):
    """new_len_payload: bytes for byte_region slice (len == consumed(new_mode,new_count))."""
    p=parse_single_comp(orig_path)
    old_consumed=consumed(p['m_len'],p['lenc'])
    assert len(p['len_pay'])==old_consumed, "parse mismatch"
    assert len(new_len_payload)==consumed(new_mode,new_count), \
        f"payload len {len(new_len_payload)} != consumed(mode{new_mode},cnt{new_count})"
    delta=len(new_len_payload)-old_consumed
    new_bso=p['bso']+delta
    new_fso=p['fso']+delta
    new_flags=(p['flags'] & ~(7<<6)) | ((new_mode&7)<<6)
    # build
    out=bytearray()
    out.append(0x01)
    out+=p32(p['ds'])
    out+=p16(new_bso)
    out+=p16(new_fso)
    out+=p['lit_pay']
    out+=p['tok_pay']
    out+=new_len_payload
    out+=p['dist_pay']
    out+=p['bs']
    out+=p16(new_flags)
    out+=p16(p['tok'])
    out+=p16(new_count)
    out+=p16(p['litc'])
    out+=p16(p['distc'])
    out.append(0xFF)
    # sanity: sizes
    assert len(out)==len(p['b'])+delta, f"len {len(out)} vs {len(p['b'])}+{delta}"
    assert new_bso>=9 and new_bso<=new_fso
    assert new_fso < p['ds'], f"C6 new_fso {new_fso} < ds {p['ds']}?"
    assert new_fso+10 < len(out), "C7 new?"
    open(out_path,'wb').write(out)
    print(f"forge {orig_path} -> {out_path}")
    print(f"  old: fso={p['fso']} bso={p['bso']} flags=0x{p['flags']:04x} m_len={p['m_len']} lenc={p['lenc']} len_pay={' '.join(f'{x:02x}' for x in p['len_pay'])} total={len(p['b'])}")
    print(f"  new: fso={new_fso} bso={new_bso} flags=0x{new_flags:04x} m_len={new_mode} lenc={new_count} len_pay={' '.join(f'{x:02x}' for x in new_len_payload) if new_len_payload else '(empty)'} total={len(out)} delta={delta}")
    print(f"  new_hex: {' '.join(f'{x:02x}' for x in out)}")
    return out_path

if __name__=="__main__":
    # CLI: orig new_count new_mode hexpayload out
    # hexpayload: e.g. "5a" or "ffde0300" or "empty"
    if len(sys.argv)!=6:
        print("usage: mutate.py orig new_count new_mode hexpayload out")
        print("  hexpayload 'empty' for zero-length, else hex without spaces")
        sys.exit(2)
    orig=sys.argv[1]; nc=int(sys.argv[2]); nm=int(sys.argv[3])
    hx=sys.argv[4]; out=sys.argv[5]
    pay=b'' if hx=='empty' else bytes.fromhex(hx)
    forge(orig,nc,nm,pay,out)
