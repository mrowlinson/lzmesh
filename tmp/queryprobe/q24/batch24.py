# Q24 batch decode: appends to res_q24.json (resume-safe).
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run24 import one

Q = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(Q, 'res_q24.json')

def main(names):
    done = []
    if os.path.exists(P):
        done = json.load(open(P))
    have = set(r['name'] for r in done)
    for n in names:
        if n in have:
            continue
        try:
            r = one(n)
        except Exception as e:
            r = {'name': n, 'EXC': repr(e)}
        done.append(r)
        have.add(n)
        if len(done) % 10 == 0:
            json.dump(done, open(P, 'w'))
            print(len(done), 'cells', [x for x in (r.get('decFAIL'), r.get('replayFAIL'), r.get('EXC')) if x] or r['name'], flush=True)
    json.dump(done, open(P, 'w'))
    print('DONE', len(done))

if __name__ == '__main__':
    main(sys.argv[1:])
