#!/usr/bin/env python3
"""Stage6 battery2 driver — own harness + port CLI only. Writes evidence to this dir."""
import subprocess, pathlib, hashlib, sys
D = pathlib.Path("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6battery2")
P = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6build/build/lzmesh_cli"
C = pathlib.Path("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/corpus/inputs")
SEL2LVL = {"0xe00":0,"0xe01":1,"0xe05":5,"0xe09":9}

def apple_enc(inp, selhex, cap=None):
    out = D/"_a.tmp"
    cmd=[str(D/"apple2"),"enc",selhex,str(inp),str(out)]+( [str(cap)] if cap is not None else [])
    r=subprocess.run(cmd,capture_output=True,text=True)
    assert r.returncode==0, r.stderr
    ret=int(r.stdout.strip())
    return ret, out.read_bytes()

def port_enc(inp, level):
    out=D/"_p.tmp"
    r=subprocess.run([P,"encode","--level",str(level),str(inp),str(out)],capture_output=True,text=True)
    if r.returncode!=0:
        return r.returncode,None,r.stderr+r.stdout
    return 0,out.read_bytes(),r.stdout

def apple_dec(encbytes, selhex, cap):
    einf=D/"_ad_in.tmp"; einf.write_bytes(encbytes)
    out=D/"_ad_out.tmp"
    r=subprocess.run([str(D/"apple2"),"dec",selhex,str(einf),str(out),str(cap)],capture_output=True,text=True)
    assert r.returncode==0, r.stderr
    ret=int(r.stdout.strip())
    return ret,out.read_bytes()

def port_dec_file(encfile):
    out=D/"_pd_out.tmp"
    if out.exists(): out.unlink()
    r=subprocess.run([P,"decode",str(encfile),str(out)],capture_output=True,text=True)
    if r.returncode!=0:
        return r.returncode,None,r.stderr+r.stdout
    return 0,out.read_bytes(),r.stdout

def port_walk_file(f):
    r=subprocess.run([P,"walk",str(f)],capture_output=True,text=True)
    return r.returncode,r.stdout+r.stderr

def port_size_file(f):
    r=subprocess.run([P,"size",str(f)],capture_output=True,text=True)
    return r.returncode,r.stdout.strip()

if __name__=="__main__":
    print("driver-ok")
