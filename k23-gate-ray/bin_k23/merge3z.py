# k23/bin/merge3z.py (agent GR6): gate/bin/merge3.py with gzip I/O only: run files l_/w_ are read from .gz when the plain file
# is absent; wit is written as OUTDIR/wit.txt.gz (gzip -1 stream); leaves.txt is not written (= leaves_rd with 2^d). Checks unchanged.
import gzip as _gz, os as _os
def _op(p, m='r'):
    if 'w' in m: return _gz.open(p + '.gz', 'wt', compresslevel=1) if p.endswith('wit.txt') else open(p, m)
    return open(p) if _os.path.exists(p) else _gz.open(p + '.gz', 'rt')
# gate/bin/merge3.py (agent GR4): merge2 + (a) PARTIAL runs: spec lines "pooldir cyldir CB c N FCB fc" use only the first N leaves
# of the run (killed or finished; N from cut.py) and only those inside the filter cylinder t = fc mod 2^FCB (4-field lines =
# merge2 semantics: finished, missing 0, filter = run cylinder); (b) declared open cylinders from file $OPENFILE ("d r" lines) are
# included in the global (sorted) DFS order/disjointness check; wit.txt is written in spec order, leaves_rd.txt in DFS order (so leaves + open cylinders tile Z_2 exactly), besides the measure check.
# Soundness does not depend on N or on which runs are partial: every emitted leaf is checked, and exact tiling is global.
# --- merge2 header follows ---
# gate/merge2.py (agent GR): merge fx2 per-cylinder witness runs from possibly different pools and cylinder sizes into one
# DFS-ordered leaf list + witness re-indexed to the FINAL pool (labels by (a,k); comps from the final labels; requires every
# run's pool to be a helper-subset of the final pool, so every old component lies inside one final component).
# usage: merge2.py FINALPOOLDIR OUTDIR SPECFILE   (SPECFILE lines: "pooldir cyldir CB c")
# Writes OUTDIR/{leaves_rd.txt, leaves.txt, wit.txt, rd.tsv, merge.json}; checks exit 0 per run, missing 0,
# DFS order, pairwise disjointness of consecutive leaves, exact tiling of Z_2, chain endpoints.
import sys, os, json
fin, out, spec = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
def labels(p):
    L = [tuple(map(int, l.split())) for l in open(os.path.join(p, 'labels.txt')).read().split('\n')[1:] if l]
    return L
FL = labels(fin); fidx = {(a, k): i for i, (a, k, c) in enumerate(FL)}
assert FL[0][2] == 0
maps = {}
def getmap(p):
    if p not in maps:
        if os.path.abspath(p) == os.path.abspath(fin): maps[p] = None
        else:
            L = labels(p); maps[p] = [fidx[(a, k)] for a, k, c in L]   # KeyError -> pool not a subset
    return maps[p]
S = []
for l in open(spec):
    q = l.split()
    if not q: continue
    if len(q) == 4: S.append((q[0], q[1], int(q[2]), int(q[3]), None, int(q[2]), int(q[3])))
    else: S.append((q[0], q[1], int(q[2]), int(q[3]), int(q[4]), int(q[5]), int(q[6])))
rev = lambda c, n: int(format(c, '0%db' % n)[::-1], 2) if n else 0
OC = [tuple(map(int, l.split())) for l in open(os.environ['OPENFILE'])] if os.environ.get('OPENFILE') else []
for cb, c in OC: S.append((None, None, cb, c, -1, cb, c))
S.sort(key=lambda s: (rev(s[6] % 2**s[5], s[5]) / 2**s[5], -s[5]))
D = 63; tot = 0; seen = set(); prev = None; nleaf = 0; maxhop = 0; hist = {}
key = lambda r: int(format(r, '064b')[::-1], 2)
lo = open(os.path.join(out, 'leaves_rd.txt'), 'w'); wo = _op(os.path.join(out, 'wit.txt'), 'w')
nopen = 0; ORD = []
for p, cd, cb, c, N, fcb, fc in S:
    assert fcb >= cb and fc % 2**cb == c % 2**cb
    if N == -1:   # declared open cylinder
        res, d = fc % 2**fcb, fcb
        ORD.append(key(res) << 7 | 64 | d); nopen += 1; continue
    if N is None:
        assert open(os.path.join(cd, 'x_%d.txt' % c)).read().strip() == '0', (cd, c)
        e = open(os.path.join(cd, 'e_%d.txt' % c)).read().split(); assert e[4] == 'missing' and e[5] == '0', (cd, c)
    mp = getmap(p)
    lf = _op(os.path.join(cd, 'l_%d.txt' % c)); wf = _op(os.path.join(cd, 'w_%d.txt' % c))
    line = wf.readline(); cnt = 0
    for ll in lf:
        if N is not None and cnt == N: break
        cnt += 1
        res, pw = map(int, ll.split()); d = pw.bit_length() - 1
        assert line.split() == ['L', str(res), str(d)], (cd, c, line)
        blk = []; line = wf.readline()
        while line and line[0] == 'C':
            u, v, t, a, b = map(int, line.split()[1:])
            if mp is not None: u, v = mp[u], mp[v]; a, b = FL[u][2], FL[v][2]
            blk.append('C %d %d %d %d %d\n' % (u, v, t, a, b)); line = wf.readline()
        assert res % 2**min(d, cb) == c % 2**min(d, cb)
        if res % 2**min(d, fcb) != fc % 2**min(d, fcb): continue      # outside the filter cylinder
        if d < fcb and N is not None:     # 7-field run: a leaf shallower than its cylinder is restricted to the cylinder (its
            res, d = fc % 2**fcb, fcb      # depth-d chain stays valid at depth fcb: equal forms stay equal); merge2 dedup otherwise
        elif d < fcb:
            if (res, d) in seen: continue
            seen.add((res, d))
        assert blk and blk[0].split()[5] == '1' and blk[-1].split()[4] == '0', (res, d)
        ORD.append(key(res) << 7 | d); nleaf += 1; tot += 2**(D - d); hist[d] = hist.get(d, 0) + 1; maxhop = max(maxhop, len(blk))
        wo.write('L %d %d\n' % (res, d)); wo.writelines(blk)
    if N is None: assert line == '', (cd, c)
    else: assert cnt == N and (line == '' or line[0] == 'L'), (cd, c, cnt, N)
wo.close()
# global DFS order + disjointness over leaves AND declared open cylinders (wit is in spec order; leaves_rd in DFS order)
ORD.sort(); prev = None
for x in ORD:
    k, d = x >> 7, x & 63; res = int(format(k, '064b')[::-1], 2)
    if prev is not None:
        assert prev[2] < k, (prev, res)
        m = min(prev[1], d); assert prev[0] % 2**m != res % 2**m, (prev, res, d)
    prev = (res, d, k)
    if not x & 64: lo.write('%d %d\n' % (res, d))
lo.close(); del ORD
assert tot == 2**D - sum(2**(D - cb) for cb, c in OC), ('tiling', tot, 2**D)
MX = max(hist); rows = []
for k in range(MX + 1):
    R = 2**k - sum(n * 2**(k - e) for e, n in hist.items() if e <= k); rows.append((k, R, hist.get(k, 0)))
open(os.path.join(out, 'rd.tsv'), 'w').write('d\tR_d\tleaves_at_d\n' + ''.join('%d\t%d\t%d\n' % r for r in rows))
json.dump({'open_cylinders': len(OC), 'open_measure': sum(2.0**-cb for cb, c in OC), 'leaves': nleaf, 'maxdepth': MX, 'maxchain': maxhop, 'runs': len(S), 'hist': hist}, open(os.path.join(out, 'merge.json'), 'w'))
print('open cylinders', len(OC), 'measure %.6g' % sum(2.0**-cb for cb, c in OC)); print('leaves', nleaf, 'maxdepth', MX, 'maxchain', maxhop, 'runs', len(S))
print('R_d', ' '.join('%d:%d' % (k, R) for k, R, _ in rows))
