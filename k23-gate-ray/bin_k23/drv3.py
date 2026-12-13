# k23/bin/drv3.py (agent GR6): copy of gate/bin/drv.py with NP=3 and binaries from gate/bin
# gate/drv.py (agent GR): round driver. Max 4 concurrent children, each under `timeout`.
#  drv.py open POOLDIR LIMIT CB CAP [cyls]  -> fxo opn per cylinder t=c mod 2^CB; POOLDIR/open_LIMIT.txt (+ stats); cyls default all
#  drv.py samp FULLLABELS OPENFILE N SEED OUT [MAXD] -> N targeted t (mktr) -> dst in 4 chunks -> OUT (chains)
import sys, os, subprocess, random, time
HERE = '/private/tmp/claude-501/s/940786387746/scratchpad/collatz/gate/bin'; NP = 3
def par(cmds):  # cmds: list of (argv, stdout_path)
    run = []; i = 0; rc = {}
    while i < len(cmds) or run:
        while i < len(cmds) and len(run) < NP:
            a, o = cmds[i]; run.append((i, subprocess.Popen(a, stdout=open(o, 'w'), stderr=subprocess.DEVNULL))); i += 1
        time.sleep(0.2)
        for j, p in list(run):
            if p.poll() is not None: rc[j] = p.returncode; run.remove((j, p))
    return rc
m = sys.argv[1]
if m == 'open':
    P, L, CB, CAP = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    cy = list(map(int, sys.argv[6].split(','))) if len(sys.argv) > 6 else list(range(2**CB))
    od = os.path.join(P, 'op%d' % L); os.makedirs(od, exist_ok=True)
    cmds = [(['timeout', str(int(CAP + 60)), 'sh', '-c', '%s/fxo opn %d %g %s/o_%d.txt %d %d < %s/labels.txt' % (HERE, L, CAP, od, c, CB, c, P)], '%s/s_%d.txt' % (od, c)) for c in cy]
    t0 = time.time(); rc = par(cmds)
    tot = 0; lv = 0; ab = []
    for c in cy:
        s = open('%s/s_%d.txt' % (od, c)).read()
        if not s.startswith('DONE'): ab.append(c); continue
        f = s.split(); lv += int(f[4]); tot += int(f[6])
    with open(os.path.join(P, 'open_%d.txt' % L), 'w') as f:
        for c in cy:
            if c not in ab: f.write(open('%s/o_%d.txt' % (od, c)).read())
    print('open L %d cyl %d aborted %s leaves %d open %d frac %.4g wall %.0fs' % (L, len(cy), ab, lv, tot, tot / 2**L / (len(cy) - len(ab)) * 2**CB if len(cy) > len(ab) else -1, time.time() - t0))
elif m == 'samp':
    LAB, OF, N, SEED, OUT = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    MAXD = sys.argv[7] if len(sys.argv) > 7 else '62'
    R = random.Random(SEED); O = [tuple(map(int, l.split())) for l in open(OF)]
    ts = []
    for _ in range(N):
        r, d = R.choice(O); ts.append('%x' % (r + (R.getrandbits(128 - d) << d)))
    rv = lambda h: int(format(int(h, 16), '0128b')[::-1], 2)
    ts.sort(key=rv); k = (len(ts) + NP - 1) // NP
    cmds = []
    for j in range(NP):
        tf = '%s.t%d' % (OUT, j); open(tf, 'w').write('\n'.join(ts[j * k:(j + 1) * k]) + '\n')
        cmds.append((['timeout', os.environ.get('DTO', '1500'), HERE + '/dst', LAB, tf, MAXD], '%s.c%d' % (OUT, j)))
    t0 = time.time(); rc = par(cmds)
    with open(OUT, 'w') as f:
        for j in range(NP): f.write(open('%s.c%d' % (OUT, j)).read()); os.remove('%s.c%d' % (OUT, j)); os.remove('%s.t%d' % (OUT, j))
    L = [l.split() for l in open(OUT)]
    ds = [int(x[1]) for x in L if x[1] != 'OPEN']
    print('samp N %d got %d open %d rc %s maxd %s wall %.0fs' % (N, len(L), sum(1 for x in L if x[1] == 'OPEN'), rc, max(ds) if ds else None, time.time() - t0))
elif m == 'samp2':  # filtered: M candidates from OPENFILE, keep those OPEN at depth D2 on the pruned pool, full dst on N of them
    LAB, PL, OF, M, D2, N, SEED, OUT = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6], int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
    R = random.Random(SEED); O = [tuple(map(int, l.split())) for l in open(OF)]
    ts = []
    for _ in range(M):
        r, d = R.choice(O); ts.append('%x' % (r + (R.getrandbits(128 - d) << d)))
    rv = lambda h: int(format(int(h, 16), '0128b')[::-1], 2)
    def dst(lab, ts, md, out):
        ts = sorted(ts, key=rv); k = (len(ts) + NP - 1) // NP; cmds = []
        for j in range(NP):
            tf = '%s.t%d' % (out, j); open(tf, 'w').write('\n'.join(ts[j * k:(j + 1) * k]) + '\n')
            cmds.append((['timeout', os.environ.get('DTO', '1500'), HERE + '/dst', lab, tf, md], '%s.c%d' % (out, j)))
        rc = par(cmds)
        with open(out, 'w') as f:
            for j in range(NP): f.write(open('%s.c%d' % (out, j)).read()); os.remove('%s.c%d' % (out, j)); os.remove('%s.t%d' % (out, j))
        return rc
    t0 = time.time(); dst(PL, ts, D2, OUT + '.pre')
    Lp = [l.split() for l in open(OUT + '.pre')]
    op = [x[0] for x in Lp if x[1] == 'OPEN']
    R.shuffle(op); sel = op[:N]
    print('pre M %d open@%s %d (%.3f) wall %.0fs' % (M, D2, len(op), len(op) / M, time.time() - t0)); sys.stdout.flush()
    rc = dst(LAB, sel, '62', OUT)
    L = [l.split() for l in open(OUT)]; ds = [int(x[1]) for x in L if x[1] != 'OPEN']
    hist = {}
    for x in ds: hist[x] = hist.get(x, 0) + 1
    print('samp2 N %d got %d open %d rc %s hist %s wall %.0fs' % (len(sel), len(L), sum(1 for x in L if x[1] == 'OPEN'), rc, dict(sorted(hist.items())), time.time() - t0))
elif m == 'wit':  # drv.py wit POOLDIR LIMIT CB TO OUTDIR [cyls] : fx2 wit per cylinder t=c mod 2^CB -> OUTDIR/{l,w,e,x}_c.txt
    P, L, CB, TO, OD = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    cy = list(map(int, sys.argv[7].split(','))) if len(sys.argv) > 7 else list(range(2**CB))
    os.makedirs(OD, exist_ok=True)
    cmds = [(['sh', '-c', 'timeout %d %s/fx2 wit %d %s/l_%d.txt %s/w_%d.txt %d %d < %s/labels.txt; echo $? > %s/x_%d.txt' % (TO, HERE, L, OD, c, OD, c, CB, c, P, OD, c)], '%s/e_%d.txt' % (OD, c)) for c in cy]
    t0 = time.time(); par(cmds)
    bad = [c for c in cy if open('%s/x_%d.txt' % (OD, c)).read().strip() != '0']
    lv = sum(int(open('%s/e_%d.txt' % (OD, c)).read().split()[3]) for c in cy if c not in bad)
    print('wit L %d CB %d cyl %d bad %s leaves(good) %d wall %.0fs' % (L, CB, len(cy), [(c, open('%s/x_%d.txt' % (OD, c)).read().strip()) for c in bad], lv, time.time() - t0))
