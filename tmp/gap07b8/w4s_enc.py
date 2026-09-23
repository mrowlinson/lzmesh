import sys; sys.path.insert(0,".")
import harness as H
src = H.g_text(1000, 2)
e = H.enc(src, H.E01)
print("W4S-ENC elen=%d" % len(e), flush=True)
