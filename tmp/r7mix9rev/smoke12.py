#!/usr/bin/env python3
"""r7mix9rev smoke: base-vs-new rc+bytes IDENT over 3 corpus inputs x 4 levels."""
import subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, '..', '..', 'port', 'bench', 'corpus')
INPUTS = ['mixed-128k.bin', 'text-256k.bin', 'zeros-64k.bin']
SELS = ['e00', 'e01', 'e05', 'e09']

def run(cli, sel, data):
    p = subprocess.run([cli, 'enc', sel], input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

def main():
    base, new = sys.argv[1], sys.argv[2]
    n = ok = 0
    lens = {}
    for inp in INPUTS:
        data = open(os.path.join(CORPUS, inp), 'rb').read()
        for sel in SELS:
            n += 1
            brc, bout = run(base, sel, data)
            nrc, nout = run(new, sel, data)
            match = (brc == nrc and bout == nout)
            ok += match
            lens.setdefault(inp, []).append(str(len(nout) if nrc == 0 else f'rc{nrc}'))
            print(f'{"OK " if match else "DIV"} {inp} {sel} rc={brc}/{nrc} len={len(bout)}/{len(nout)}', flush=True)
    for inp, ls in lens.items():
        print(f'{inp}: {"/".join(ls)}')
    print(f'smoke {ok}/{n} IDENT')
    return 0 if ok == n else 1

if __name__ == '__main__':
    sys.exit(main())
