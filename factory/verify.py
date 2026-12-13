# r3x/verify.py LABELS WIT : independent re-check of every leaf witness with the Lean checker's `iter`/`same` semantics:
# each leaf's C-chain runs comp 1 -> ... -> comp 0, each hop C u v t a b has comp(u)=a, comp(v)=b and
# iter(d,res,form u) == iter(d,res,form v) (same form after d shortcut steps on the class res mod 2^d).
import sys
def it(n, r, a, s):
    for _ in range(n):
        a = a + (r & 1) * s; r >>= 1
        if a & 1: a, s = (3 * a + 1) // 2, 3 * s
        else: a //= 2
    return a, s
L = [tuple(map(int, l.split())) for l in open(sys.argv[1]).read().split('\n')[1:] if l]
R1 = next(i for i, x in enumerate(L) if x[2] == 1); assert L[0][2] == 0
nleaf = 0; hops = 0; cur = None
def close(c):
    if c is None: return
    res, d, ch = c
    b = 1
    for (u, v, t, a, bb) in ch:
        assert bb == b and L[u][2] == a and L[v][2] == bb, (res, d)
        assert it(d, res, L[u][0], 3**L[u][1]) == it(d, res, L[v][0], 3**L[v][1]), (res, d, u, v)
        b = a
    assert b == 0, (res, d)
for l in open(sys.argv[2]):
    p = l.split()
    if p[0] == 'L': close(cur); cur = (int(p[1]), int(p[2]), []); nleaf += 1
    else: cur[2].append(tuple(map(int, p[1:]))); hops += 1
close(cur)
print('verified leaves', nleaf, 'hops', hops, 'R1', R1)
