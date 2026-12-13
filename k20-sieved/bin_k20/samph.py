# gate/bin/samph.py (agent GR7): hull-targeted enrichment. usage: samph.py HULL_TSV|CYLFILE FULLLABELS POOLLABELS M D2 N SEED OUT
# M points sampled with probability proportional to mass inside the cylinders (hull "cyl r a" rows, or a file of "d r" lines),
# dst on the pruned pool at MAXD=D2 (cheap), keep the OPEN ones, full-pool dst (MAXD 62) on N of them -> OUT (chain lines).
# 3 processes, each under timeout.
import sys, random, subprocess, os, time
HERE = os.path.dirname(os.path.abspath(__file__)); NP = 3
CF, FL, PL, M, D2, N, SEED, OUT = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
C = []
for l in open(CF):
    p = l.split()
    if not p or p[0][0] == '#': continue
    if p[0] == 'cyl': C.append((int(p[1]), int(p[2])))
    elif p[0] in ('O', 'U'): C.append((int(p[2]), int(p[1])))
    elif p[0] != 'three': C.append((int(p[1]), int(p[0])))
R = random.Random(SEED); w = [2.0**-a for r, a in C]
ts = ['%x' % (r + (R.getrandbits(128 - a) << a)) for r, a in R.choices(C, w, k=M)]
rv = lambda h: int(format(int(h, 16), '0128b')[::-1], 2)
def dst(lab, ts, md, out):
    ts = sorted(set(ts), key=rv); k = (len(ts) + NP - 1) // NP; ps = []
    for j in range(NP):
        tf = '%s.t%d' % (out, j); open(tf, 'w').write('\n'.join(ts[j * k:(j + 1) * k]) + '\n')
        ps.append(subprocess.Popen(['timeout', os.environ.get('DTO', '530'), HERE + '/dst', lab, tf, md], stdout=open('%s.c%d' % (out, j), 'w'), stderr=subprocess.DEVNULL))
    rc = [p.wait() for p in ps]
    with open(out, 'w') as f:
        for j in range(NP): f.write(open('%s.c%d' % (out, j)).read()); os.remove('%s.c%d' % (out, j)); os.remove('%s.t%d' % (out, j))
    return rc
t0 = time.time(); rc0 = dst(PL, ts, D2, OUT + '.pre')
op = [l.split()[0] for l in open(OUT + '.pre') if l.split()[1] == 'OPEN']
R.shuffle(op); sel = op[:N]
print('pre M %d open@%s %d (%.3f) rc %s wall %.0fs' % (M, D2, len(op), len(op) / M, rc0, time.time() - t0), flush=True)
rc = dst(FL, sel, '62', OUT)
L = [l.split() for l in open(OUT)]; ds = [int(x[1]) for x in L if x[1] != 'OPEN']
from collections import Counter
print('full N %d got %d open %d rc %s hist %s wall %.0fs' % (len(sel), len(L), sum(1 for x in L if x[1] == 'OPEN'), rc, dict(sorted(Counter(ds).items())), time.time() - t0))
