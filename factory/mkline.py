# r3x/mkline.py NAME OUT : rebuild the witness label table so that every helper path is inside it (Steiner nodes of the
# helper forest joining the used labels of each used component), with an edge record per label for the Lean bridge
# LabelsSoundFit <- (edge table + HelpersReady).  Writes OUT/{labels.txt, wit.txt, leaves_rd.txt, records.txt}.
# Record r = kind + 4*(p + 2^14*(e + 2^7*(j + 2^7*X))):
#   kind 1: label i is the head of its component (first label);  kind 0 (r = 0 for pad slots): lab i = lab p (p = 0);
#   kind 2: label i = T(h), parent p = T(9h-1), h = X + 2^e 3^j R;  kind 3: label i = T(9h-1), parent p = T(h).
import sys, os, math, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory
nm, out = sys.argv[1], sys.argv[2]
d = os.path.join(HERE, nm); o = os.path.join(HERE, out); os.makedirs(o, exist_ok=True)
L = [tuple(map(int, l.split())) for l in open(os.path.join(d, 'labels.txt')).read().split('\n')[1:] if l]
idx = {(a, k): i for i, (a, k, c) in enumerate(L)}
R1 = next(i for i, x in enumerate(L) if x[2] == 1)
used = {0, R1}
for l in open(os.path.join(d, 'wit.txt')):
    if l[0] == 'C': p = l.split(); used.add(int(p[1])); used.add(int(p[2]))
H = [l.rstrip('\n').split('\t') for l in open(os.path.join(d, 'helpers.tsv'))]
def node(f):
    a, s3 = factory.T(*f); k = round(math.log(s3, 3)); assert 3**k == s3; return idx[(a, k)]
adj = {}
for hi, h in enumerate(H):
    X, Y = int(h[0]), int(h[1]); u, v = node((X, Y)), node(factory.up((X, Y)))
    if u == v: continue
    adj.setdefault(u, []).append((v, hi, 3)); adj.setdefault(v, []).append((u, hi, 2))   # (nbr, helper, kind of nbr)
bycomp = {}
for i in used: bycomp.setdefault(L[i][2], []).append(i)
order = []; rec = {}
for c in sorted(bycomp):
    mem = bycomp[c]; src = 0 if c == 0 else (R1 if c == 1 else min(mem))
    prev = {src: None}; q = [src]; want = set(mem)
    for x in q:
        if want <= prev.keys(): break
        for y, hi, kd in adj.get(x, []):
            if y not in prev and L[y][0] < 2**77: prev[y] = (x, hi, kd); q.append(y)   # 96-bit label slot: a < 2^77
    assert want <= prev.keys(), c
    keep = set()
    for m in mem:
        while m is not None and m not in keep: keep.add(m); m = prev[m][0] if prev[m] else None
    pos = {x: n for n, x in enumerate(q)}
    for x in sorted(keep, key=lambda z: pos[z]): order.append(x); rec[x] = prev[x]
new = {x: n for n, x in enumerate(order)}
cmap = {c: n for n, c in enumerate(sorted(bycomp))}
assert new[0] == 0 and cmap[0] == 0 and cmap[1] == 1
N = len(order); NC = len(cmap)
assert N < 16384 and NC < 4096, (N, NC)
with open(os.path.join(o, 'labels.txt'), 'w') as f:
    f.write('%d %d\n' % (N, NC))
    for x in order: f.write('%d %d %d\n' % (L[x][0], L[x][1], cmap[L[x][2]]))
with open(os.path.join(o, 'wit.txt'), 'w') as g:
    for l in open(os.path.join(d, 'wit.txt')):
        p = l.split()
        if p[0] == 'C': g.write('C %d %d %s %d %d\n' % (new[int(p[1])], new[int(p[2])], p[3], cmap[int(p[4])], cmap[int(p[5])]))
        else: g.write(l)
shutil.copy(os.path.join(d, 'leaves_rd.txt'), os.path.join(o, 'leaves_rd.txt'))
def it(n, r, a, s):
    for _ in range(n):
        a = a + (r & 1) * s; r >>= 1
        if a & 1: a, s = (3 * a + 1) // 2, 3 * s
        else: a //= 2
    return a, s
recs = []; helpers = []
for n, x in enumerate(order):
    if rec[x] is None: recs.append(1); continue
    px, hi, kd = rec[x]; p = new[px]; assert p < n
    X, Y = int(H[hi][0]), int(H[hi][1]); e = (Y & -Y).bit_length() - 1; j = round(math.log(Y >> e, 3)); assert 2**e * 3**j == Y
    hf = it(e, 0, X, 3**j); uf = it(e, 0, 9 * X - 1, 3**(j + 2))
    me, pe = (L[x][0], 3**L[x][1]), (L[px][0], 3**L[px][1])
    if kd == 2: assert hf == me and uf == pe
    else: assert hf == pe and uf == me
    assert e < 128 and j < 128
    recs.append(kd + 4 * (p + 16384 * (e + 128 * (j + 128 * X)))); helpers.append((X, Y))
open(os.path.join(o, 'records.txt'), 'w').write(''.join('%d\n' % r for r in recs))
print(nm, '->', out, 'labels', N, 'components', NC, 'R1', new[R1], 'helper edges', len(helpers), 'distinct', len(set(helpers)))
