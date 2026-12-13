# gate/bin/roots20.py (agent GR7): hull-pruned root tiling of Z_2 for a ray with a pure 2-adic Shield hull (no 3-adic row).
# usage: roots20.py HULL_TSV JMIN OUT_JOBS OUT_OFF
# Recursive split from Z_2: a node (r,d) disjoint from every hull cylinder -> off leaf (never descended); a node contained in a
# hull cylinder -> job root (further split to depth >= JMIN for parallelism); otherwise split. Writes OUT_JOBS ("d r") and
# OUT_OFF ("d r", merge3 OPENFILE format). Checks: off leaves avoid hull (brute), jobs inside hull, Kraft(jobs+off) = 1.
import sys
from fractions import Fraction as Fr
hf, JMIN, oj, oo = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
cyl = []; three = []
for l in open(hf):
    p = l.split('\t')
    if p[0] == 'cyl': cyl.append((int(p[1]), int(p[2])))
    elif p[0] == 'three': three.append(p)
assert not three, 'this tool is for hulls without a 3-adic row'
meets = lambda r, d: any((r - hr) % 2**min(a, d) == 0 for hr, a in cyl)
inside = lambda r, d: any(a <= d and (r - hr) % 2**a == 0 for hr, a in cyl)
J, O = [], []
st = [(0, 0)]
while st:
    r, d = st.pop()
    if not meets(r, d): O.append((d, r)); continue
    if inside(r, d) and d >= JMIN: J.append((d, r)); continue
    st.append((r | 1 << d, d + 1)); st.append((r, d + 1))
assert sum(Fr(1, 2**d) for d, r in J + O) == 1
assert all(inside(r, d) for d, r in J) and not any(meets(r, d) for d, r in O)
open(oj, 'w').write(''.join('%d %d\n' % x for x in J)); open(oo, 'w').write(''.join('%d %d\n' % x for x in O))
from collections import Counter
print('hull cyl', len(cyl), 'maxd', max(a for _, a in cyl), 'mass %.5f' % float(sum(Fr(1, 2**a) for _, a in cyl)),
      '| jobs', len(J), 'mass %.5f' % sum(2.0**-d for d, r in J), '| off', len(O), 'maxd', max(d for d, r in O), dict(sorted(Counter(d for d, r in J).items())))
