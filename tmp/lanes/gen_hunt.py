#!/usr/bin/env python3
"""Hunt missing ib: tiny sizes for ib 2-4, medium for 7-8, huge for 13."""
import subprocess, random
random.seed(1234)

def enc(data, name):
    open(name,'wb').write(data)
    r=subprocess.run(["./enc_probe",name,name.replace(".bin",".lz")],capture_output=True,text=True)
    return r.stderr.splitlines()[0] if r.returncode==0 else f"FAIL {r.stderr[:150]}"

# tiny: highly compressible small inputs (runs with slight variation to force HUFFMAN literals?)
# To force HUFFMAN need count>10, >1 distinct, Huffman pays. Try: 30-150 bytes of skewed text.
base=b"hello world, hello world, hello there world hello "
for n in [30,40,50,60,80,100,120,150,180,250,400,600]:
    data=(base*(n//len(base)+1))[:n]
    print(f"tiny_text n={n} {enc(data,f'h_tiny{n}.bin')}")

# tiny skewed binary: 2 symbols skewed, independent (few matches, Huffman pays)
for n in [40,60,80,100,150,250,400]:
    data=bytes(random.choices([0x41,0x42],[0.8,0.2],k=n))
    print(f"tiny_skew n={n} {enc(data,f'h_skew{n}.bin')}")

# medium: independent skewed over 8 symbols for ib 7-8 (payload ~0.5-2KB -> literals ~2-8KB?)
for n in [2000,4000,6000,10000]:
    alpha=b"abcdefgh"
    data=bytes(random.choice(alpha) for _ in range(n))
    print(f"med_u8 n={n} {enc(data,f'h_med8_{n}.bin')}")

# huge: try to maximize bitstream: 200KB independent skewed over 64 symbols?
for n in [100000,200000]:
    data=bytes(random.choices(range(64),k=n))
    print(f"huge64 n={n} {enc(data,f'h_huge64_{n}.bin')}")
# huge: json amplified 1MB
import string
rows=[]
for i in range(12000):
    rows.append('{"name":"item%d","id":%d,"value":"%s","type":"%s","count":%d}' % (
        i%500, i, ''.join(random.choices(string.ascii_lowercase,k=12)),
        random.choice(["a","b","c","dd","eee"]), random.randint(0,9999)))
print(f"huge_json {enc((chr(10).join(rows)).encode(), 'h_hugejson.bin')}")
