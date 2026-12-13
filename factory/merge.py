# r3x/merge.py NAME P : merge per-cylinder fx4 witness runs (t = c mod 2^P) into one DFS-ordered (bit 0 first) leaf list +
# witness file, deduping leaves shallower than P (they appear in several cylinders). Writes NAME/{leaves_rd.txt, wit.txt,
# rd.tsv} and prints hist, R_d by depth, and checks: every cylinder exit 0, no OPEN lines, leaves tile Z_2 exactly.
import sys, os
from fractions import Fraction
nm, P = sys.argv[1], int(sys.argv[2])
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), nm); cy = os.path.join(d, 'cyl')
rev = lambda c: int(format(c, '0%db' % P)[::-1], 2)
order = sorted(range(2**P), key=rev)
seen = set(); leaves = []; wit = []
for c in order:
    assert open(os.path.join(cy, 'x_%d.txt' % c)).read().strip() == '0', c
    assert 'OPEN' not in open(os.path.join(cy, 'e_%d.txt' % c)).read(), c
    blocks = []; cur = None
    for l in open(os.path.join(cy, 'w_%d.txt' % c)):
        if l[0] == 'L':
            cur = [l]; blocks.append(cur)
        else: cur.append(l)
    L = [tuple(map(int, l.split())) for l in open(os.path.join(cy, 'l_%d.txt' % c))]
    assert len(L) == len(blocks)
    for (res, pw), b in zip(L, blocks):
        dd = pw.bit_length() - 1; assert b[0].split() == ['L', str(res), str(dd)]
        if (res, dd) in seen: assert dd < P; continue
        seen.add((res, dd)); leaves.append((res, dd)); wit += b
# global DFS order check: bit-reversed residues strictly increasing
key = lambda x: int(format(x[0], '064b')[::-1], 2)
assert all(key(leaves[i]) < key(leaves[i + 1]) for i in range(len(leaves) - 1))
assert sum(Fraction(1, 2**dd) for _, dd in leaves) == 1
# disjointness: sorted by key, consecutive cylinders must not be nested
for (r1, d1), (r2, d2) in zip(leaves, leaves[1:]):
    m = min(d1, d2); assert r1 % 2**m != r2 % 2**m
open(os.path.join(d, 'leaves_rd.txt'), 'w').write(''.join('%d %d\n' % x for x in leaves))
open(os.path.join(d, 'leaves.txt'), 'w').write(''.join('%d %d\n' % (r, 2**dd) for r, dd in leaves))
open(os.path.join(d, 'wit.txt'), 'w').write(''.join(wit))
hist = {}
for _, dd in leaves: hist[dd] = hist.get(dd, 0) + 1
D = max(hist); rows = []
for k in range(D + 1):
    R = 2**k - sum(n * 2**(k - e) for e, n in hist.items() if e <= k); rows.append((k, R, hist.get(k, 0)))
open(os.path.join(d, 'rd.tsv'), 'w').write('d\tR_d\tleaves_at_d\n' + ''.join('%d\t%d\t%d\n' % r for r in rows))
print(nm, 'leaves', len(leaves), 'maxdepth', D, 'hist', dict(sorted(hist.items())))
print('R_d', [(k, R) for k, R, _ in rows])
