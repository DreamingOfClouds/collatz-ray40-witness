# k23/bin/finishz.py (agent GR6): gate/bin/finish.py with wit read from wit.txt.gz; run with NOEMIT=1. Partial verdict via env VERDICT/MISSING.
# r3x/finish.py NAME A S PFX : after merge.py/verify.py: used labels -> used helpers (BFS-tree paths inside each used
# component of the helper forest T(h) ~ T(9h-1)) with receipts, prune to the frozen 14/12-bit format, emit shards
# (factory.emit -> shardgen.py, frozen gen5 format) and NAME/manifest.json.
import sys, os, json, math, types
sys.dont_write_bytecode = True
HERE = '/private/tmp/claude-501/s/940786387746/scratchpad/collatz/gate/bin'; sys.path.insert(0, HERE)
import factory
nm, A, S, PFX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
d = os.path.join(HERE, nm)
labf, wf, lrd = (os.path.join(d, f) for f in ('labels.txt', 'wit.txt.gz', 'leaves_rd.txt'))
L = [tuple(map(int, l.split())) for l in open(labf).read().split('\n')[1:] if l]
idx = {(a, k): i for i, (a, k, c) in enumerate(L)}
R1 = next(i for i, x in enumerate(L) if x[2] == 1)
used = {0, R1}
import gzip
for l in gzip.open(wf, 'rt'):
    if l[0] == 'C': p = l.split(); used.add(int(p[1])); used.add(int(p[2]))
H = [l.rstrip('\n').split('\t') for l in open(os.path.join(d, 'helpers.tsv'))]
def node(f):
    a, s3 = factory.T(*f); k = round(math.log(s3, 3)); assert 3**k == s3; return idx[(a, k)]
adj = {}
for hi, h in enumerate(H):
    X, Y = int(h[0]), int(h[1]); u, v = node((X, Y)), node(factory.up((X, Y)))
    adj.setdefault(u, []).append((v, hi)); adj.setdefault(v, []).append((u, hi))
bycomp = {}
for i in used: bycomp.setdefault(L[i][2], []).append(i)
uh = set()
for c, mem in bycomp.items():
    src = min(mem); prev = {src: None}; q = [src]; want = set(mem)
    for x in q:
        if want <= prev.keys(): break
        for y, hi in adj.get(x, []):
            if y not in prev: prev[y] = (x, hi); q.append(y)
    assert want <= prev.keys(), c
    for m in mem:
        while prev[m] is not None: x, hi = prev[m]; uh.add(hi); m = x
uh = sorted(uh)
with open(os.path.join(d, 'used_helpers.tsv'), 'w') as f:
    f.write('X\tY\tclass_x\tclass_y\tclass_start\treceipt(kind:book_or_gate:index:a:m:file)\n')
    for hi in uh: f.write('\t'.join(H[hi]) + '\n')
# price re-check of the used helpers (coefficientwise Fit at every t, as in factory/deepsample)
from math import gcd
RAISED = [(1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184)]
for hi in uh:
    X, Y, x, y = map(int, H[hi][:4])
    assert 0 < X < 2**30 * A and Y <= 2**30 * S and X % 2304 == 2098 and Y % 2304 == 0 and X % y == x and Y % y == 0
    assert not any((X - r) % gcd(Y, P) == 0 for r, P in RAISED)
kinds = {}
for hi in uh: kinds[H[hi][5].split(':')[0]] = kinds.get(H[hi][5].split(':')[0], 0) + 1
man = {'A': A, 'S': S, 'v2S': (S & -S).bit_length() - 1, 'helpers': len(H), 'helper_source': 'gen(dg=0,umax=99)',
       'labels': len(L), 'components': max(c for _, _, c in L) + 1, 'labels_sha': factory.sha(labf), 'R1': R1,
       'leaves': sum(1 for _ in open(lrd)), 'missing': os.environ.get('MISSING', 0), 'verdict': os.environ.get('VERDICT', 'CLOSED'), 'leaves_rd_sha': factory.sha(lrd),
       'wit_gz_sha': factory.sha(wf), 'used_labels': len(used), 'used_components': len(bycomp), 'used_helpers': len(uh),
       'used_helper_kinds': kinds, 'used_helpers_sha': factory.sha(os.path.join(d, 'used_helpers.tsv')),
       'rd': [tuple(map(int, l.split())) for l in open(os.path.join(d, 'rd.tsv')).read().split('\n')[1:] if l] if os.path.exists(os.path.join(d, 'rd.tsv')) else None}
a = types.SimpleNamespace(out=d, shards=True, pfx=PFX, title='Family B = %d + %d*R' % (A, S),
                          desc='buyer family `B R = A + S*R` (r3x, agent OR)', leaflim=200, modlim=500000,
                          pooldesc='factory gen pool pruned to the %d helpers used by the witnesses (used_helpers.tsv)' % len(uh))
if os.environ.get('NOEMIT'):
    json.dump(man, open(os.path.join(d, 'manifest.json'), 'w'), indent=1); print(json.dumps(man))
else:
    factory.emit(a, man, labf, wf, lrd, man['components'], [None] * len(uh), A, S)
