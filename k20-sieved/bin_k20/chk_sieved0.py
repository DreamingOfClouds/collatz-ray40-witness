# gate/bin/chk_sieved0.py (agent GR7): chk_sieved.py (agent SR) for a hull with NO 3-adic row (k20, odd-u); otherwise identical.
# usage: chk_sieved.py HULL_TSV LEAVES_SIEVED OFF_TSV [WIT_SIEVED]
#  (1) hull has exactly one 3-adic row, modulus 27 (r*); (2) every off leaf avoids every 2-adic hull cylinder (brute-force
#  prefix compatibility); (3) chain leaves + off leaves are prefix-free with exact Kraft sum 1 (exact tiling of Z_2);
#  (4) optional: the L lines of WIT_SIEVED are exactly the chain leaves, in order. Exit 1 on any failure.
import sys
from fractions import Fraction as Fr
hullf, lf, of = sys.argv[1:4]; wf = sys.argv[4] if len(sys.argv) > 4 else None
cyl, three = [], []
for l in open(hullf):
    p = l.split('\t')
    if p[0] == 'cyl': cyl.append((int(p[1]), int(p[2])))
    elif p[0] == 'three': three.append((int(p[1]), int(p[2])))
def fail(m): print('FAIL', m); sys.exit(1)
if three: fail('3-adic rows present (use chk_sieved.py): %s' % three)
rd = lambda f: [tuple(map(int, l.split())) for l in open(f) if l.strip() and l[0] != '#']
C, O = rd(lf), rd(of)
for r, d in C + O:
    if not (0 <= r < 2**d): fail('bad cylinder %d %d' % (r, d))
for r, d in O:
    if any((r - hr) % 2**min(a, d) == 0 for hr, a in cyl): fail('off leaf meets hull: %d %d' % (r, d))
key = lambda r, d: format(r, '0%db' % d)[::-1] if d else ''
S = sorted(key(r, d) for r, d in C + O)
for a, b in zip(S, S[1:]):
    if b.startswith(a): fail('overlap %s %s' % (a, b))
if sum(Fr(1, 2**d) for _, d in C + O) != 1: fail('Kraft sum %s' % sum(Fr(1, 2**d) for _, d in C + O))
if wf:
    W = [tuple(map(int, l.split()[1:])) for l in open(wf) if l[0] == 'L']
    if W != C: fail('wit L lines differ from leaves_sieved')
print('OK hull (no 3-adic row), cyl %d | chain %d off %d | off avoid hull, exact tiling%s' % (len(cyl), len(C), len(O), ', wit L-lines match' if wf else ''))
