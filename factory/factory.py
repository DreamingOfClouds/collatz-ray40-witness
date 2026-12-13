# factory/factory.py (agent X): certificate factory for an affine buyer family B(t) = A + S*t.
# helper search -> labels (helper forest components) -> 2-adic forest (fx open, CPU cap) -> leaf list -> witnesses (fx wit)
# -> [prune to used labels if the frozen 14/12-bit format overflows] -> shards (shardgen.py = frozen gen5 parameterized) -> manifest.
# usage: python3 -I factory.py --a A --s S --out DIR [--pool POOL.json | --gen [--dg N --umax N]] [--limit L] [--cap SEC]
#        [--wit] [--shards] [--pfx NAME --title T --desc D --pooldesc P]
import sys, os, json, math, time, hashlib, subprocess, argparse, re
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, '..', 'ruleR', 'src', 'Collatz', 'Community', 'Ledger')

def T(a, S):
    e = 0
    while S % 2 == 0:
        if a % 2: a, S = 3 * a + 1, 3 * S
        a //= 2; S //= 2; e += 1
    return a, S

def up(f): return (9 * f[0] - 1, 9 * f[1])

# ---------- helper search ----------
def pool_helpers(path, A, S):
    """kelvin/n-701f926494 pool format: helper slope 2^i 3^j, constant d + slope*floor(A/S)."""
    t, m, cols = json.load(open(path))
    hs = [(d + 2**i * 3**j * A // S, 2**i * 3**j) for i, j, d, tag in zip(*cols)]
    assert len(set(hs)) == len(hs)
    return hs

def gen_helpers(b, s, DG=0, UMAX=99):
    """widecert/gen.py (agent S, 'multiple-center' generator from the prose of n-4e95b167a2), unchanged logic."""
    from pathlib import Path
    cat = Path(CAT)
    gate = r'⟨⟨(\d+),(\d+)⟩,\d+,(?:true|false)⟩'
    def parse(glob, kind, pat):
        books = {}
        for path in sorted(cat.glob('Row314' + glob + '.lean')):
            for k, rhs in re.findall(r'def (\w+) : List ' + kind + r' := \[([^\n]+)', path.read_text()):
                books[k] = [tuple(map(int, v)) for v in re.findall(pat, rhs)]
        return books
    inside = parse('InteriorBooks*', 'Receipt', '⟨' + gate + ',')
    valid = set(re.findall(r'(?:Path) : PathData (b\w+)', (cat / 'Row314JointInteriorCore.lean').read_text()))
    classes = {(a % m, m, 0) for k in valid for a, m in inside[k]}
    direct = [(int(a), int(m)) for i, a, m in re.findall(r'\| gate(\d+) \(t : ℕ\) : Donors \((\d+)\+(\d+)\*t\)', (cat / 'Row314DirectSupport.lean').read_text())]
    classes |= {(a % m, m, a) for a, m in direct}
    RAISED = [(1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184)]
    def crt(r1, m1, r2, m2):
        g = gcd(m1, m2)
        if (r1 - r2) % g: return None
        l = m1 // g * m2
        t = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
        return (r1 + m1 * t) % l, l
    SB = 2**30 * s; BB = 2**30 * b
    base = []
    for x, y, st in classes:
        c = crt(x, y, 2098, 2304)
        if c: base.append((c[0], c[1], y, st))
    smooth = sorted({2**u * 3**w for u in range(0, min(UMAX, 80)) for w in range(0, 40) if 2**u * 3**w <= SB})
    helpers = set()
    nodes = [(0, 0)]
    for dd in range(1, DG + 1): nodes += [(r, dd) for r in range(2**dd)]
    for r, dd in nodes:
        B0, B1 = b + s * r, s * 2**dd
        for a, S3 in [T(B0, B1), T(9 * B0 - 1, 9 * B1)]:
            for R0, M, y, st in base:
                for m in smooth:
                    Yi = y * m
                    if Yi % 2**dd: continue
                    Y = Yi // 2**dd
                    if Y > SB or Y % 2304: continue
                    if Y % y: continue
                    for d in (0, 1, -1, -5, -17):
                        Xs = Yi * (a - d) // S3
                        for o in (0, 1):
                            Xi = R0 + M * ((Xs - R0) // M + o)
                            X = Xi - Y * r
                            if X <= 0 or X >= BB or X < st: continue
                            if X % y != R0 % y or X % 2304 != 2098: continue
                            if any((X - h) % gcd(Y, P) == 0 for h, P in RAISED): continue
                            helpers.add((X, Y))
    return sorted(helpers)

# ---------- labels: helper forest components (mklabels.py order: roots first, BFS per component) ----------
def labels(A, S, helpers):
    roots = [T(A, S), T(*up((A, S)))]
    if roots[0] == roots[1]:
        # B and 9B-1 have the SAME normal form (self-merge inside the forced steps): no helper is needed.
        # Two-label table (same form, components 0 and 1); the forest then closes at depth 1 by a plain collision.
        a, s3 = roots[0]; k = round(math.log(s3, 3)); assert 3**k == s3
        return "2 2\n%d %d 0\n%d %d 1\n" % (a, k, a, k), 2
    g = {}
    for h in helpers:
        x, y = T(*h), T(*up(h)); g.setdefault(x, []).append(y); g.setdefault(y, []).append(x)
    ids = {}; c = 0
    for x in roots + list(g):
        if x in ids: continue
        ids[x] = c; q = [x]
        for y in q:
            for z in g.get(y, []):
                if z not in ids: ids[z] = c; q.append(z)
        c += 1
    if ids[roots[1]] == 0: return None, c          # roots joined at depth 0: trivially closed (not expected)
    assert ids[roots[0]] == 0 and ids[roots[1]] == 1
    out = ["%d %d" % (len(ids), c)]
    for (a, s3), i in ids.items():
        k = round(math.log(s3, 3)); assert 3**k == s3, 'slope not a power of 3 after normalisation'
        out.append("%d %d %d" % (a, k, i))
    return "\n".join(out) + "\n", c

def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''): h.update(blk)
    return h.hexdigest()

def fx_bin():
    b = os.path.join(HERE, 'fx')
    if not os.path.exists(b) or os.path.getmtime(b) < os.path.getmtime(b + '.c'):
        subprocess.check_call(['cc', '-O2', '-o', b, b + '.c'])
    return b

def open_curve(hist, lim):
    """open(d)/2^d for d<=lim from a complete DFS to lim (leaf depth histogram)."""
    cur = 1.0; out = []
    for d in range(lim + 1):
        cur -= hist.get(d, 0) / 2**d; out.append((d, cur))
    return out

# ---------- prune to labels actually used by witnesses (frozen format: <16384 labels, <4096 comps) ----------
def prune(labf, witf, labout, witout):
    L = [tuple(map(int, l.split())) for l in open(labf).read().split('\n')[1:] if l]
    R1 = next(i for i, x in enumerate(L) if x[2] == 1)
    used = {0, R1}
    for l in open(witf):
        if l[0] == 'C':
            p = l.split(); used.add(int(p[1])); used.add(int(p[2]))
    comps = sorted({L[i][2] for i in used})           # 0 and 1 stay first
    cmap = {c: n for n, c in enumerate(comps)}
    order = sorted(used, key=lambda i: (cmap[L[i][2]], i != 0 and i != R1, i))
    lmap = {i: n for n, i in enumerate(order)}
    with open(labout, 'w') as f:
        f.write("%d %d\n" % (len(order), len(comps)))
        for i in order: f.write("%d %d %d\n" % (L[i][0], L[i][1], cmap[L[i][2]]))
    with open(witout, 'w') as g:
        for l in open(witf):
            p = l.split()
            if p[0] == 'C': g.write("C %d %d %s %d %d\n" % (lmap[int(p[1])], lmap[int(p[2])], p[3], cmap[int(p[4])], cmap[int(p[5])]))
            else: g.write(l)
    return len(order), len(comps), lmap[R1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--a', type=int, required=True); ap.add_argument('--s', type=int, required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--pool'); ap.add_argument('--gen', action='store_true')
    ap.add_argument('--dg', type=int, default=0); ap.add_argument('--umax', type=int, default=99)
    ap.add_argument('--limit', type=int, default=47); ap.add_argument('--start', type=int, default=1); ap.add_argument('--budget', type=float, help='per-family CPU s: sets --cap and a start depth from the calibrated cost 1.1e-8 s per label-node'); ap.add_argument('--cap', type=float, default=60)
    ap.add_argument('--jobs', type=int, default=12); ap.add_argument('--par', type=int, default=0, help='open phase on 2^par cylinders t mod 2^par, run concurrently, cap per cylinder');
    ap.add_argument('--wit', action='store_true', help='skip open phase, run witness DFS to --limit directly')
    ap.add_argument('--shards', action='store_true'); ap.add_argument('--leaflim', type=int, default=200)
    ap.add_argument('--modlim', type=int, default=500000)
    ap.add_argument('--reuse', action='store_true', help='reuse labels/witness from a previous run in --out (shards only)')
    ap.add_argument('--pfx'); ap.add_argument('--title'); ap.add_argument('--desc'); ap.add_argument('--pooldesc')
    a = ap.parse_args()
    A, S = a.a, a.s
    os.makedirs(a.out, exist_ok=True)
    man = {'A': A, 'S': S, 'v2S': (S & -S).bit_length() - 1}
    if a.reuse:
        man = json.load(open(os.path.join(a.out, 'manifest.json'))); assert (man['A'], man['S']) == (A, S) and man['verdict'] == 'CLOSED'
        labf, wf, lrd = (os.path.join(a.out, f) for f in ('labels.txt', 'wit.txt', 'leaves_rd.txt'))
        assert sha(labf) == man['labels_sha'] and sha(wf) == man['wit_sha'] and sha(lrd) == man['leaves_rd_sha']
        nc = man['components']; helpers = [None] * man['helpers']
        return emit(a, man, labf, wf, lrd, nc, helpers, A, S)
    t0 = time.time()
    helpers = pool_helpers(a.pool, A, S) if a.pool else gen_helpers(A, S, a.dg, a.umax)
    man['helpers'] = len(helpers); man['helper_source'] = a.pool or 'gen(dg=%d,umax=%d)' % (a.dg, a.umax)
    txt, nc = labels(A, S, helpers)
    man['t_helpers'] = round(time.time() - t0, 1)
    if txt is None:
        man['verdict'] = 'ROOTS-JOINED-AT-DEPTH-0'; json.dump(man, open(os.path.join(a.out, 'manifest.json'), 'w'), indent=1); print(json.dumps(man)); return
    labf = os.path.join(a.out, 'labels.txt'); open(labf, 'w').write(txt)
    man['labels'] = int(txt.split()[0]); man['components'] = nc; man['labels_sha'] = sha(labf)
    fx = fx_bin()
    closed_lim = a.limit
    if a.budget:
        a.cap = a.budget; nodes_ok = a.budget * 0.8 / (1.1e-8 * man['labels'])
        a.start = max(1, min(a.limit, int(math.log2(max(nodes_ok, 2))) - 1))
        man['start'] = a.start; man['cap'] = a.cap
    if not a.wit and a.par:
        t1 = time.time(); P = a.par
        outs = {}
        for b0 in range(0, 2**P, a.jobs):   # batches of `jobs` independent fx processes (one cylinder t mod 2^P each)
            procs = {c: subprocess.Popen([fx, 'open', str(a.limit), str(a.cap), str(max(a.start, P)), str(P), str(c)], stdin=open(labf),
                                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for c in range(b0, min(2**P, b0 + a.jobs))}
            for c, p in procs.items(): outs[c] = p.communicate()[0]
        cyl = []
        for c in range(2**P):
            out = outs[c]; open(os.path.join(a.out, 'open_c%d.log' % c), 'w').write(out)
            last = [l for l in out.split('\n') if l.startswith('LIM')]
            closed = [int(l.split()[2]) for l in out.split('\n') if l.startswith('CLOSED')]
            p_ = last[-1].split() if last else None
            hist = {int(x.split(':')[0]): int(x.split(':')[1]) for x in last[-1].split('hist:')[1].split()} if last else {}
            cyl.append({'c': c, 'lim': int(p_[1]) if p_ else -1, 'open': int(p_[5]) if p_ else -1, 'closed': closed[0] if closed else None, 'hist': hist})
        dmin = min(x['lim'] if x['closed'] is None else 99 for x in cyl)
        dmax = max(x['lim'] for x in cyl)
        D = min(dmin, dmax)
        curve = []
        for d in range(P, D + 1):
            o = sum(2**(d - P) - sum(x['hist'].get(e, 0) * 2**(d - e) for e in range(d + 1)) for x in cyl)
            curve.append((d, o, round(o / 2**d, 6)))
        man['t_open'] = round(time.time() - t1, 1); man['cylinders'] = [{k: v for k, v in x.items() if k != 'hist'} for x in cyl]
        man['R_d'] = curve; man['depth_reached'] = D; man['leaves_total'] = sum(sum(x['hist'].values()) for x in cyl)
        allc = all(x['closed'] is not None for x in cyl)
        man['verdict'] = 'CLOSED' if allc else 'OPEN'
        json.dump(man, open(os.path.join(a.out, 'manifest.json'), 'w'), indent=1)
        print(json.dumps({k: man[k] for k in man if k not in ('cylinders',)}))
        if not allc or not a.shards: return
        closed_lim = max(x['closed'] for x in cyl)
    elif not a.wit:
        t1 = time.time()
        r = subprocess.run([fx, 'open', str(a.limit), str(a.cap), str(a.start)], stdin=open(labf), capture_output=True, text=True)
        open(os.path.join(a.out, 'open.log'), 'w').write(r.stdout + r.stderr)
        last = None; closed = None
        for l in r.stdout.split('\n'):
            if l.startswith('LIM'): last = l
            if l.startswith('CLOSED'): closed = int(l.split()[2])
        man['t_open'] = round(time.time() - t1, 1)
        if last:
            p = last.split(); lim = int(p[1])
            hist = {int(x.split(':')[0]): int(x.split(':')[1]) for x in last.split('hist:')[1].split()}
            man['depth_reached'] = lim; man['leaves_at_depth'] = int(p[3]); man['open_at_depth'] = int(p[5])
            man['open_curve'] = [(d, round(f, 6)) for d, f in open_curve(hist, lim)]
        man['verdict'] = 'CLOSED' if closed is not None else 'OPEN'
        if closed is None:
            json.dump(man, open(os.path.join(a.out, 'manifest.json'), 'w'), indent=1); print(json.dumps({k: man[k] for k in man if k != 'open_curve'})); return
        closed_lim = closed
    # witnesses (full DFS)
    t2 = time.time()
    lv, wf = os.path.join(a.out, 'leaves.txt'), os.path.join(a.out, 'wit.txt')
    r = subprocess.run([fx, 'wit', str(closed_lim), lv, wf], stdin=open(labf), capture_output=True, text=True)
    open(os.path.join(a.out, 'wit.log'), 'w').write(r.stdout + r.stderr)
    man['t_wit'] = round(time.time() - t2, 1)
    p = r.stdout.split()
    man['R1'] = int(p[1]); man['leaves'] = int(p[3]); man['missing'] = int(p[5]); man['nodes'] = int(p[7])
    man['verdict'] = 'CLOSED' if man['missing'] == 0 else 'OPEN'
    lrd = os.path.join(a.out, 'leaves_rd.txt')
    with open(lrd, 'w') as g:
        for l in open(lv):
            res, pw = map(int, l.split()); g.write("%d %d\n" % (res, pw.bit_length() - 1))
    man['leaves_rd_sha'] = sha(lrd); man['wit_sha'] = sha(wf)
    cnt8 = [0] * 8
    for l in open(lrd): cnt8[int(l.split()[0]) & 7] += 1
    man['mod8'] = cnt8
    emit(a, man, labf, wf, lrd, nc, helpers, A, S)

def emit(a, man, labf, wf, lrd, nc, helpers, A, S):
    if man['verdict'] == 'CLOSED' and a.shards:
        labs, wits, R1 = labf, wf, man['R1']
        if man['labels'] >= 16384 or nc >= 4096:
            labs, wits = os.path.join(a.out, 'labels_pruned.txt'), os.path.join(a.out, 'wit_pruned.txt')
            nl, ncp, R1 = prune(labf, wf, labs, wits)
            man['pruned'] = {'labels': nl, 'components': ncp, 'R1': R1}
            assert nl < 16384 and ncp < 4096, 'FORMAT-OVERFLOW even after pruning'
        tag = 'Fam%d_%d' % (A, S)
        prm = {'A': A, 'S': S, 'PFX': a.pfx or tag + 'Witness', 'TITLE': a.title or ('Family B = %d + %d*R' % (A, S)),
               'DESC': a.desc or ('buyer family `B R = A + S*R` (factory.py)'), 'NH': len(helpers),
               'POOLDESC': a.pooldesc or ('factory helper pool (%s)' % man['helper_source']), 'R1': R1, 'E': man['v2S']}
        pf = os.path.join(a.out, 'params.json'); json.dump(prm, open(pf, 'w'))
        sd = os.path.join(a.out, 'shards'); os.makedirs(sd, exist_ok=True)
        env = dict(os.environ, FX_PARAMS=pf); sg = os.path.join(HERE, 'shardgen.py')
        t3 = time.time()
        for args in (['checker', os.path.join(sd, prm['PFX'] + 'Checker.lean')], ['labels', labs, os.path.join(sd, prm['PFX'] + 'Labels.lean')],
                     ['shards', labs, lrd, wits, str(a.leaflim), sd, str(a.modlim)]):
            r = subprocess.run([sys.executable, '-I', sg] + args, env=env, capture_output=True, text=True)
            open(os.path.join(a.out, 'shardgen.log'), 'a').write(' '.join(args[:1]) + '\n' + r.stdout + r.stderr)
            assert r.returncode == 0, r.stderr[-2000:]
        man['t_shards'] = round(time.time() - t3, 1)
        man['shards'] = {f: sha(os.path.join(sd, f)) for f in sorted(os.listdir(sd)) if f.endswith('.lean')}
        man['shard_manifest_sha'] = sha(os.path.join(sd, 'manifest.txt'))
    json.dump(man, open(os.path.join(a.out, 'manifest.json'), 'w'), indent=1)
    print(json.dumps({k: man[k] for k in man if k not in ('open_curve', 'shards')}))

if __name__ == '__main__':
    main()
