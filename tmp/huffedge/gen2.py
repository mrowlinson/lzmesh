import random,os,subprocess
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
for n in [5000,8000,10000,12000,15000,20000]:
    r=random.Random(100+n)
    b=bytes(r.choice(b"ABCD") for _ in range(n))
    open(os.path.join(d,f"a4_{n}.bin"),"wb").write(b)
    subprocess.run(["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge/probe","enc",os.path.join(d,f"a4_{n}.bin"),os.path.join(d,f"a4_{n}.lzmesh"),"5"])
for n in [5000,10000,15000]:
    r=random.Random(200+n)
    b=bytes(r.randrange(16) for _ in range(n))
    open(os.path.join(d,f"a16_{n}.bin"),"wb").write(b)
    subprocess.run(["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge/probe","enc",os.path.join(d,f"a16_{n}.bin"),os.path.join(d,f"a16_{n}.lzmesh"),"5"])
