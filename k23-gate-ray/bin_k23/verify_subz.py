# k23/bin/verify_subz.py (agent GR6): gate/bin/verify_sub.py reading WIT from .gz if the name ends in .gz. Checks unchanged.
# gate/bin/verify_sub.py (agent GR2): verify.py semantics (unchanged checks) on a subset of leaves of a merged witness:
# every leaf with res = 56 mod 256 (the newly closed cylinder) plus every leaf whose (res,d) hash is 0 mod SAMPLE; worker
# J of N takes the selected leaves with ordinal = J mod N.   usage: LABELS WIT SAMPLE J N
import sys, hashlib
def it(n, r, a, s):
    for _ in range(n):
        a = a + (r & 1) * s; r >>= 1
        if a & 1: a, s = (3 * a + 1) // 2, 3 * s
        else: a //= 2
    return a, s
L = [tuple(map(int, l.split())) for l in open(sys.argv[1]).read().split('\n')[1:] if l]
assert L[0][2] == 0
SAMPLE, J, N = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
sel = lambda r, d: r % 256 == 56 or int(hashlib.md5(b'%d %d' % (r, d)).hexdigest()[:8], 16) % SAMPLE == 0
nleaf = nnew = nold = hops = 0; ordn = -1; cur = None; tot = 0
def close(c):
    global hops
    if c is None: return
    res, d, ch = c
    b = 1
    for (u, v, t, a, bb) in ch:
        assert bb == b and L[u][2] == a and L[v][2] == bb, (res, d)
        assert it(d, res, L[u][0], 3**L[u][1]) == it(d, res, L[v][0], 3**L[v][1]), (res, d, u, v)
        b = a; hops += 1
    assert b == 0, (res, d)
take = False
import gzip
for l in (gzip.open(sys.argv[2], 'rt') if sys.argv[2].endswith('.gz') else open(sys.argv[2])):
    p = l.split()
    if p[0] == 'L':
        if take: close(cur)
        tot += 1; r, d = int(p[1]), int(p[2]); take = False
        if sel(r, d):
            ordn += 1
            if ordn % N == J: take = True; nleaf += 1; nnew += r % 256 == 56; nold += r % 256 != 56
        cur = (r, d, [])
    elif take: cur[2].append(tuple(map(int, p[1:])))
if take: close(cur)
print('worker %d/%d verified leaves %d (cyl56 %d, sampled old %d) hops %d of total leaves %d' % (J, N, nleaf, nnew, nold, hops, tot))
