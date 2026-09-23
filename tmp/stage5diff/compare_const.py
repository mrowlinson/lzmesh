import re
R265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage5diff/data-syms-265.txt"
R270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage5diff/data-syms-270.txt"
A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
b265=open(A265,'rb').read()
b270=open(A270,'rb').read()
C265_ADDR=0x5b160; C265_OFF=373088  # == addr actually, but use formula
C270_ADDR=0x25d300310; C270_OFF=398096
# also need __DATA_CONST/__DATA for full? For now only __TEXT __const (0x5b160..0xd1a21 and 0x25d300310..0x25d377141)
# For 265, fileoff==vm in __TEXT. For 270, fileoff=vm-C270_ADDR+C270_OFF for __TEXT __const.
# For other segments, need different mappings. Let's get segment mappings from otool data we have:
# 265: __DATA_CONST vm 0xd4000 off 868352; __DATA vm 0xd8000 off 884736
# 270: __DATA_CONST vm 0x26453f340 off 888832; __DATA vm 0x268961900 off 897024
SEGS265=[(0x0,0x0d4000,0), (0x0d4000,0x0d8000,868352-0x0d4000), (0x0d8000,0x0dc000,884736-0x0d8000)]
# Actually simpler: for 265 __TEXT (0..0xd4000) fileoff==vm. For __DATA_CONST (0xd4000..0xd8000) fileoff=vm-0xd4000+868352. For __DATA (0xd8000..0xdc000) fileoff=vm-0xd8000+884736, but __common zerofill has no file content (offset 0).
SEGS270_TEXT_VM=0x25d29f000; SEGS270_TEXT_OFF=0  #? No, __text off 1600, vm 0x25d29f640 => off=vm-0x25d29f000? 0x25d29f640-0x25d29f000=0x640=1600 yes. So __TEXT fileoff=vm-0x25d29f000. But __const off 398096 vs vm 0x25d300310: 0x25d300310-0x25d29f000=0x11310=70416, not 398096. So __TEXT fileoff != vm-segvm. Hmm extraction has non-zero segment fileoff? Let's use section-based: for __TEXT __const, use C270 mapping. For __DATA_CONST (__const 4616 @0x26453f340 off 888832): fileoff=vm-0x26453f340+888832. For __DATA (__data 1152 @0x268961900 off 897024): fileoff=vm-0x268961900+897024.
def fo265(vm):
    if vm<0xd4000:
        return vm  # __TEXT
    elif vm<0xd8000:
        return vm-0xd4000+868352
    elif vm<0xd8000+0x4000:
        # __DATA: __data 0xd8000..0xd8080 file, __common zerofill no file
        if vm<0xd8000+0x80:
            return vm-0xd8000+884736
        else:
            return None  # zerofill
    return None
def fo270(vm):
    if 0x25d29f000<=vm<0x25d29f000+0xd9000:
        # __TEXT: use section mappings? For __const range use C270, for others use seg base? Actually __text matches seg base, __const does not. Could be extraction has __TEXT fileoff 0x50000? Let's check: __text vm 0x25d29f640 off 1600 => off=vm-0x25d29f000? 0x640=1600 yes. __const vm 0x25d300310 off 398096 => vm-0x25d29f000=0x11310=70416, +? 398096-70416=327680=0x50000. So __const off = vm-segvm+0x50000. That suggests __TEXT segment has fileoff 0x50000 for later part? Or otool lies? Safer: for vm in __const range, use C270 mapping. For vm in __text range, use seg base. Our data syms are all in __const/__DATA, so use C270 for __const range.
        if 0x25d300310<=vm<0x25d300310+0x76e31:
            return vm-C270_ADDR+C270_OFF
        else:
            # other __TEXT (shouldn't happen for data syms)
            return vm-SEGS270_TEXT_VM
    elif 0x26453f340<=vm<0x26453f340+0x2000:
        return vm-0x26453f340+888832
    elif 0x268961900<=vm<0x268961900+0x2000:
        if vm<0x268961900+0x480:
            return vm-0x268961900+897024
        else:
            return None
    return None

def load(path):
    rows=[]
    for line in open(path):
        p=line.split()
        if len(p)<3: continue
        rows.append((int(p[0],16),p[1],p[2]))
    rows.sort()
    return rows
r265=load(R265); r270=load(R270)
# compute sizes
def with_sizes(rows):
    out=[]
    for i,(a,t,n) in enumerate(rows):
        sz=rows[i+1][0]-a if i+1<len(rows) else 0
        out.append((a,t,n,sz))
    return out
w265=with_sizes(r265); w270=with_sizes(r270)

def norm(n):
    # strip leading underscores
    nn=n.lstrip('_')
    # Pal->Msh mapping for comparison
    # Replace Pal with Msh and pal_ with msh_? Careful: only for codec family, not Palette (but noise 0)
    # Do: __ZL14Pal... -> ZL14Msh..., _pal_ -> msh_, _Pal -> Msh
    # After stripping _, we have ZL14Pal..., pal_..., Pal...
    nn=nn.replace('Pal','Msh').replace('pal_','msh_')
    return nn

# build maps norm->(orig,addr,size)
m265={}
for a,t,n,sz in w265:
    m265[norm(n)]=(n,a,t,sz)
m270={}
for a,t,n,sz in w270:
    m270[norm(n)]=(n,a,t,sz)

allkeys=set(m265)|set(m270)
print(f"265 data syms={len(r265)} 270={len(r270)} union norms={len(allkeys)}")
only265=sorted(set(m265)-set(m270))
only270=sorted(set(m270)-set(m265))
print(f"only265 ({len(only265)}): {only265}")
for k in only265:
    print(f"  265 {m265[k]}")
print(f"only270 ({len(only270)}): {only270}")
for k in only270:
    print(f"  270 {m270[k]}")

# compare common
print("== common ==")
ndiff=0; nsame=0; nsize_diff=0
for k in sorted(set(m265)&set(m270)):
    n1,a1,t1,sz1=m265[k]
    n2,a2,t2,sz2=m270[k]
    # get fileoffs
    f1=fo265(a1); f2=fo270(a2)
    if f1 is None or f2 is None:
        print(f"{k}: zerofill/no-file (265 fo={f1} 270 fo={f2}) sizes {sz1}/{sz2}")
        continue
    # compare up to min size, but cap to avoid huge cross-segment gaps (e.g., last __TEXT to first __DATA). Cap at 200000? Actually largest legit __const table is ~120k (Brotli dict). Cross-segment gaps are millions. So if size>200000, it's cross-segment artifact, skip detailed compare, just note.
    if sz1>200000 or sz2>200000:
        print(f"{k}: HUGE size (cross-seg?) 265 {sz1} 270 {sz2} addrs {a1:#x}/{a2:#x} -- skip byte compare")
        continue
    ln=min(sz1,sz2)
    # avoid reading beyond file
    if f1+ln>len(b265) or f2+ln>len(b270):
        print(f"{k}: out-of-file (f1 {f1}+{ln}>{len(b265)} or f2 {f2}+{ln}>{len(b270)})")
        continue
    b1=b265[f1:f1+ln]; b2=b270[f2:f2+ln]
    same=b1==b2
    sz_same=(sz1==sz2)
    if same and sz_same:
        nsame+=1
        # print only Msh family + a few? To keep output short, print all sames in compact?
        # print(f"SAME {k} size {sz1}")
    else:
        ndiff+=1
        if not sz_same:
            nsize_diff+=1
        print(f"{'SAME-BYTES-DIFF-SIZE' if same else 'DIFF'} {k} sizes {sz1}/{sz2} addrs {a1:#x}/{a2:#x} fo {f1:#x}/{f2:#x}")
        if not same:
            # find first diff
            for i,(x,y) in enumerate(zip(b1,b2)):
                if x!=y:
                    print(f"  first diff at +{i}: 265={x:02x} 270={y:02x}")
                    # show context 16
                    s=max(0,i-8); e=min(ln,i+24)
                    print(f"  265[{s}:{e}]={b1[s:e].hex(' ')}")
                    print(f"  270[{s}:{e}]={b2[s:e].hex(' ')}")
                    break
            else:
                print(f"  prefix same len {ln}, sizes differ")
print(f"common same={nsame} diff={ndiff} (size-diff among diff={nsize_diff})")
