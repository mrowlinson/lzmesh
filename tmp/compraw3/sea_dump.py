"""sea_dump — dump original sea around P2000 + island edges."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea
s = sea(0xC0FFEE)
for start in [1990, 2000, 2030, 2040, 2045]:
    chunk = s[start:start+32]
    print(f"{start:5d}: {chunk.hex(' ')}  ascii={''.join(chr(c) if 32<=c<127 else '.' for c in chunk)}")
# check for 0x41 in 1990..2060
print("41 positions 1990..2060:", [i for i in range(1990,2060) if s[i]==0x41])
# 8-mers at island start for sizes 41/47 (sea tail + A head)
for sz in [41,46,47,48]:
    # island at 2000, left7 => match start 2007, 8-mer at 2007 = A*8 (pure)
    # 8-mers at 2000..2006 include sea tail
    print(f"--- size {sz} island 2000..{2000+sz-1}, suffix starts {2000+sz} byte={s[2000+sz]:02x} ---")
    for p in [2000,2001,2002,2003,2004,2005,2006,2007]:
        # construct 8-mer: bytes from island (A) or sea?
        mer = bytearray()
        for k in range(8):
            pos = p+k
            if 2000 <= pos < 2000+sz:
                mer.append(0x41)
            else:
                mer.append(s[pos])
        print(f" 8-mer @ {p}: {bytes(mer).hex(' ')}")
