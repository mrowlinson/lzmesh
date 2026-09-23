#!/usr/bin/env python3
"""SIMD/accel census over Ghidra Msh listing. Scalar vs vector by operand text."""
import re, sys, collections

path = sys.argv[1]
arr_re = re.compile(r'\.\d+[bhsdq]', re.I)          # .16b .4S .2D ...
lane_re = re.compile(r'\.[bhsdq]([\[}, ]|$)', re.I)  # v3.S}[2] scalar-lane
vreg_re = re.compile(r'\bv\d+\b', re.I)
fpsreg_re = re.compile(r'\b[sd]\d+\b', re.I)         # scalar FP regs
qreg_re = re.compile(r'\b[qd]\d+\b', re.I)

VEC_ONLY_MN = {'ld1','st1','ld2','st2','ld3','st3','ld4','st4','dup','tbl','tbx',
               'addv','uaddlv','saddlv','umaxv','smaxv','um inv'.replace(' ',''),
               'movi','mvni','trn1','trn2','uzp1','uzp2','zip1','zip2','xtn',
               'rev16','rev32','rev64','ins','umov','smov','aesd','aese','aesimc',
               'aesmc','sha1h','sha256h','fmla','fmls','pmull','uabal','sabal'}
DUAL_MN = {'add','sub','mul','mla','mls','shl','sshl','ushl','shr','sshr','ushr',
           'sri','sli','and_','and','orr','eor','bic','rbit','bfxil','mov','mvn',
           'lsl','lsr','neg','cls','clz','cnt','cmeq','cmge','cmgt','cmhi','cmhs',
           'fcmeq','fadd','fsub','fmul','fdiv','fmax','fmin','fmaxnm','fminnm',
           'fabd','fneg','fabs','fsqrt','fmla','fmls','fmov','fcvt','fcmp','fccmp',
           'frintm','frintn','fcsel'}

cur = None
per_func = collections.OrderedDict()   # func -> dict vec/fp/scalar + vec lines
tot = collections.Counter()
veclines = []

for line in open(path):
    line = line.rstrip('\n')
    if line.startswith('FUNC '):
        cur = line.split()[1]
        per_func[cur] = {'vec': 0, 'fp-scalar': 0, 'scalar': 0, 'total': 0,
                         'vec_mn': collections.Counter()}
        continue
    if not line.startswith('  I '):
        continue
    parts = line.split(None, 3)
    addr, hx, text = parts[1], parts[2], parts[3] if len(parts) > 3 else ''
    mn = text.split()[0].lower().rstrip('.') if text else '?'
    has_arr = bool(arr_re.search(text) or lane_re.search(text))
    has_v = bool(vreg_re.search(text))
    is_vec = has_arr or has_v or (mn in VEC_ONLY_MN)
    is_fp = (not is_vec) and bool(fpsreg_re.search(text))
    cls = 'vec' if is_vec else ('fp-scalar' if is_fp else 'scalar')
    per_func[cur][cls] += 1
    per_func[cur]['total'] += 1
    tot[cls] += 1
    if is_vec:
        per_func[cur]['vec_mn'][mn] += 1
        veclines.append((cur, addr, hx, text))

print('=== PER-FUNC CLASS (vec / fp-scalar / scalar / total) ===')
for f, d in per_func.items():
    print('%-28s vec=%-4d fp=%-3d scalar=%-5d total=%d  vecmn=%s' % (
        f, d['vec'], d['fp-scalar'], d['scalar'], d['total'],
        dict(d['vec_mn'])))
print('=== TOTALS === vec=%d fp-scalar=%d scalar=%d total=%d' % (
    tot['vec'], tot['fp-scalar'], tot['scalar'],
    tot['vec'] + tot['fp-scalar'] + tot['scalar']))
print('=== VEC LINES (func addr bytes text) ===')
for f, a, h, t in veclines:
    print('%s %s %s %s' % (f, a, h, t))
