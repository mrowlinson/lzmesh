#!/usr/bin/env python3
"""Own detectors: Kraft, LUT packing, bucket. No sibling import."""
from fractions import Fraction
import struct, collections

def kraft_frac(lens):
    return sum((Fraction(1, 1<<L) for L in lens if L), Fraction(0,1))

def kraft_1024(lens):
    s = 0
    for L in lens:
        if L:
            if L>10: return None
            s += 1<<(10-L)
    return s

def kraft_report(lens):
    nz=[L for L in lens if L]
    if not nz: return "empty"
    mx=max(nz); ns=len(nz)
    f=kraft_frac(lens)
    k10=kraft_1024(lens)
    return f"nsym={ns} maxlen={mx} kraft_frac={f}==1?{f==1} kraft1024={k10}==1024?{k10==1024}"

def rev_bits(c, L):
    r=0
    for i in range(L):
        r=(r<<1)|((c>>i)&1)
    return r

def check_lut_u16_sym8(buf, off, nentries, lengths, maxlen):
    """Check buf[off:off+2*n] as u16 (sym<<8)|len vs lengths+bitrev fill.
    Returns (disagree, total, lenmismatch)."""
    disag=0; lenmis=0
    for i in range(nentries):
        v=struct.unpack_from('<H', buf, off+2*i)[0]
        sym=v>>8; ln=v&0xFF
        # expected: which symbol maps here? invert: find sym whose replica covers i
        # Instead verify: lengths[sym]==ln and i is valid replica of sym's base
        if sym>=256: disag+=1; continue
        expL=lengths[sym]
        if expL!=ln: disag+=1; continue
        # check bitrev consistency: need canonical codes; approximate: accept if L matches
    return disag, nentries

def build_canonical(lengths):
    """Returns (codes dict sym->(code,len), maxlen) per S3.7.b."""
    mx=max(lengths) if any(lengths) else 0
    cnt=collections.Counter(L for L in lengths if L)
    code=0
    first={}
    for ln in range(1, mx+1):
        code=(code+cnt.get(ln-1,0))<<1
        first[ln]=code
    nxt=dict(first)
    codes={}
    for sym in range(256):
        L=lengths[sym]
        if L:
            codes[sym]=(nxt[L],L)
            nxt[L]+=1
    return codes, mx

def verify_lut_full(buf, off, lengths):
    """Full bit-reversed verify per S3.7.d. Returns (disagree, nentries, maxlen, details)."""
    codes, mx = build_canonical(lengths)
    if mx==0: return (None,0,0,"empty")
    n=1<<mx
    disag=0
    bad=[]
    for idx in range(n):
        v=struct.unpack_from('<H', buf, off+2*idx)[0]
        sym=v>>8; ln=v&0xFF
        # find expected sym at idx: which code covers idx?
        exp=None
        for s,(c,L) in codes.items():
            base=rev_bits(c,L)
            if (idx-base)%(1<<L)==0:
                # canonical overlap: smallest L wins? In fill order ascending sym, later overwrites?
                # S3.7.d fills per sym ascending; overlapping slots: shorter codes cover more, but
                # Kraft-complete => no overlap ambiguity if fill correct. Just record first match.
                exp=(s,L); break
        # Note: this naive search may find wrong sym if multiple cover (shouldn't for complete code).
        # Instead check: sym's base covers idx and L matches.
        if sym>=256 or lengths[sym]==0:
            disag+=1; bad.append(idx); continue
        L=lengths[sym]
        if L!=ln:
            disag+=1; bad.append(idx); continue
        # check idx is replica of sym's base
        c,_=codes[sym]
        base=rev_bits(c,L)
        if (idx-base)%(1<<L)!=0:
            disag+=1; bad.append(idx)
    return disag, n, mx, bad[:8]

def lut_run_histogram_msb(buf, off, n):
    """03 6.4 MSB-first run test (expect FAIL for bit-reversed tables)."""
    v=[struct.unpack_from('<H', buf, off+2*i)[0] for i in range(n)]
    runs=[]; cur=v[0]; c=1
    for x in v[1:]:
        if x==cur: c+=1
        else: runs.append(c); cur=x; c=1
    runs.append(c)
    hist=collections.Counter(runs)
    pow2=all((r&(r-1))==0 for r in runs)
    return pow2, hist.most_common(8), len(runs)

def scan_kraft256(buf, lo, hi):
    """Slide 256B window, report offsets where Kraft==1 (Fraction) and maxlen<=10."""
    hits=[]
    for off in range(lo, hi-256+1):
        lens=list(buf[off:off+256])
        if not any(lens): continue
        if max(lens)>10: continue
        if any(l==0 for l in lens):
            pass
        f=kraft_frac(lens)
        if f==1:
            nz=sum(1 for L in lens if L)
            hits.append((off, nz, max(lens)))
    return hits

def bucket_deltas(vals):
    deltas=[vals[i+1]-vals[i] for i in range(len(vals)-1)]
    ok=all(d>0 and (d&(d-1))==0 for d in deltas)
    nondec=all(deltas[i]<=deltas[i+1] for i in range(len(deltas)-1)) if deltas else True
    return ok, nondec, deltas[:8]
