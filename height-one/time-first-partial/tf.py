"""TF: time-first (first-hit) rank test of the calls D -> B into height one and of B -> c.
Exact integers. Reads Lean text via our own HO parser (ho/h1calls.py); nothing executed from others.
Unit = Q-pair (b, 9b-1). Rank K = (o + 2i + Phi, Phi, h, x) on the successful arm g (index i).
A link src -> tgt is FORCED in orientation sigma iff a contact identity ties the successful arm of src
to one arm tau of tgt: T^a(src arm sigma) = T^b(tgt arm tau) as affine forms.  Then
  p := (odd_a(src arm sigma) + 2 sigma) - (odd_b(tgt arm tau) + 2 tau)  (constant of the family),
  dh := a - b  (h drops iff dh > 0).   Cross-check: p = v3(slope tgt) - v3(slope src).
"""
import sys, collections, json
from fractions import Fraction as F
ROOT = sys.argv[1]; OUT = sys.argv[2]
sys.path.insert(0, ROOT + '/ho')
sys.argv = ['h1calls', ROOT + '/hosrc/led', ROOT + '/hosrc']
import h1calls as H

def T(n): return n//2 if n % 2 == 0 else (3*n+1)//2
def upper(f): return (9*f[0]-1, 9*f[1])
def arm(f, i): return upper(f) if i else f
def adv(f, j):
    """advance affine form j steps; return (endpoint form, odd count, min prefix constant incl. endpoint)."""
    c, s = f; o = 0; mn = c
    for _ in range(j):
        assert s % 2 == 0, 'odd slope'
        if c & 1: o += 1; c, s = (3*c+1)//2, 3*s//2
        else: c, s = c//2, s//2
        mn = min(mn, c)
    return (c, s), o, mn
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def phi(x): return int(x % 4 != 0 or x % 64 == 40)
def size_rel(t, s):          # tgt vs src over w>=0
    if t[0] < s[0] and t[1] <= s[1]: return 'lt'
    if t[0] > s[0] and t[1] >= s[1]: return 'gt'
    return 'mixed'

def link(src, sig, a, tgt, tau, b):
    """forced link data; asserts the contact identity."""
    e1, o1, m1 = adv(arm(src, sig), a)
    e2, o2, m2 = adv(arm(tgt, tau), b)
    assert e1 == e2, ('no contact', src, sig, a, tgt, tau, b)
    assert min(m1, m2) > 2
    p = (o1 + 2*sig) - (o2 + 2*tau)
    assert p == v3(tgt[1]) - v3(src[1]), 'v3 cross-check'
    return dict(p=p, dh=a-b, size=size_rel(tgt, src), contact=e1, oS=o1, oT=o2, sig=sig, tau=tau, a=a, b=b)

def verdict(L, ps, pt):
    """compare K(tgt) < K(src) given Phi bits ps (src), pt (tgt): 'drop' / 'fail' / 'mixed'."""
    s1, t1 = ps, -L['p'] + pt
    if t1 != s1: return 'drop' if t1 < s1 else 'fail'
    if pt != ps: return 'drop' if pt < ps else 'fail'
    if L['dh'] != 0: return 'drop' if L['dh'] > 0 else 'fail'
    return {'lt': 'drop', 'gt': 'fail', 'mixed': 'mixed'}[L['size']]
def bitclass(L):
    vs = {verdict(L, a, b) for a in (0, 1) for b in (0, 1)}
    return 'drop-any-bit' if vs == {'drop'} else 'fail-any-bit' if 'drop' not in vs else 'bit-dependent'
CONV = ('phi0', 'lit', 'any')
def passes(L, conv, xs, xt):
    if L is None: return False
    if conv == 'phi0': return verdict(L, 0, 0) == 'drop'
    if conv == 'lit': return verdict(L, phi(xs), phi(xt)) == 'drop'
    return bitclass(L) == 'drop-any-bit'

# ---------------- controls (anton's S rows, own code) ----------------
def S_link(x, a, y, b, i, j):
    up = lambda f: (9*f[0]+2, 9*f[1])
    A = up(x) if i else x; Bq = up(y) if j else y
    e1, o1, _ = adv(A, a); e2, o2, _ = adv(Bq, b)
    return e1 == e2, (o1+2*i) - (o2+2*j)
ctrl = {}
# row [25,6,0,0,[14,2,2,0]]: x=25+64t, e=6; y=14+36t, f=2, p=2 (both arms)
ctrl['anton_row25'] = [S_link((25, 64), 6, (14, 36), 2, i, i) for i in (0, 1)]
# copy rule T^6 S(32q+8) = T S(q), q=3+2t: Delta=0, h saves 5
ctrl['anton_copy'] = [S_link((104, 64), 6, (3, 2), 1, i, i) for i in (0, 1)]

# ---------------- data ----------------
EE, EO, BA = H.load_books(); H.EEVEN, H.EODD, H.BALL = EE, EO, BA
def compose2(fam_B, leaf, par_off, par_div):
    a, b = fam_B
    p0, p1 = (a-par_off)//par_div, b//par_div
    assert (a-par_off) % par_div == 0 and b % par_div == 0
    assert (p0-leaf['seed']) % leaf['period'] == 0 and p1 % leaf['period'] == 0
    k0, k1 = (p0-leaf['seed'])//leaf['period'], p1//leaf['period']
    return dict(L=leaf['clocks'], gates=[((c+s*k0, s*k1), j, bk) for (c, s, j, bk) in leaf['gates']],
                leaf=(leaf['seed'], leaf['period']))
H.compose = compose2
nodes = H.dag_nodes()

def B_end_link(Bw, alt, tau):
    """forced link B -> end helper of B's chain in B-orientation tau."""
    g = alt['gates']; L = alt['L']
    if tau == 0:
        f, j, bk = g[0]; return link(Bw, 0, L, f, int(bk), j)
    f, j, bk = g[-1]; return link(Bw, 1, L, f, 1-int(bk), j)

calls = []; subs = []
whole = 0
for ni, n in enumerate(nodes):
    D = (244+576*n['seed'], 576*n['period']); E = len(n['edges'])
    for ei, (g, ref) in enumerate(n['edges']):
        if not (ref == 'none' and g[0] % 576 == 82 and g[1] % 288 == 0): continue
        Bf = (g[0], g[1]); gc, back = g[2], int(g[3])
        cl = dict(page=n['page'], node=ni, ei=ei, E=E, D=D, B=Bf, clock=n['clock'], gclock=gc, back=back,
                  whole=int(3*Bf[0]-2 == D[0] and 3*Bf[1] == D[1]))
        cl['L0'] = link(D, 0, n['clock'], Bf, back, gc) if ei == 0 else None
        cl['L1'] = link(D, 1, n['clock'], Bf, 1-back, gc) if ei == E-1 else None
        # the contact that actually exists for an unforced orientation (neighbour edge), for the record
        if ei > 0:
            pg = n['edges'][ei-1][0]; pf = (pg[0], pg[1])
            cl['nb0'] = (pf, pg[2], int(pg[3]))   # exit arm of previous edge meets B's entry arm
        if ei < E-1:
            ng = n['edges'][ei+1][0]; cl['nb1'] = ((ng[0], ng[1]), ng[2], int(ng[3]))
        cl['idx'] = len(calls); calls.append(cl)
        for (r, j), Bw, kinds, alts, outside, Hh in H.route(Bf):
            if kinds == ['not-h1']: continue
            Dw = (D[0]+D[1]*r, D[1] << j)
            sb = dict(call=cl['idx'], r=r, j=j, D=Dw, B=Bw, kinds=kinds, nalts=len(alts))
            # sub-family-level D->B links (same p, dh; size on the class)
            for sig in (0, 1):
                Lc = cl['L%d' % sig]
                if Lc is None: sb['DB%d' % sig] = None; continue
                tau = back if sig == 0 else 1-back
                sb['DB%d' % sig] = link(Dw, sig, n['clock'], Bw, tau, gc)
                # B's own links in induced orientation tau, per alternative route
                sb['BC%d' % sig] = []
                for kind, alt in zip(kinds, alts):
                    # check B's chain connects on the class (exact)
                    x, _, _ = adv(Bw, alt['L'])
                    for (f, jj, bk) in alt['gates']:
                        assert adv(arm(f, int(bk)), jj)[0] == x; x = adv(arm(f, 1-int(bk)), jj)[0]
                    assert x == adv(upper(Bw), alt['L'])[0]
                    sb['BC%d' % sig].append((kind, len(alt['gates']), B_end_link(Bw, alt, tau), alt['gates']))
            # also B-links in both B-orientations regardless of D (for the B->c table)
            sb['Bboth'] = []
            for kind, alt in zip(kinds, alts):
                sb['Bboth'].append((kind, len(alt['gates']), B_end_link(Bw, alt, 0), B_end_link(Bw, alt, 1)))
            subs.append(sb)

# ---------------- classification ----------------
def sub_orient(sb, sig, conv, strict):
    """does the sub-family pay in D-orientation sig: D->B forced+drop, and B->(helpers) forced+drop."""
    L = sb['DB%d' % sig]
    if not passes(L, conv, sb['D'][0], sb['B'][0]): return False
    for kind, ng, LB, gates in sb['BC%d' % sig]:
        f = LB  # end helper link
        cform = gates[0][0] if L['tau'] == 0 else gates[-1][0]
        ok = passes(f, conv, sb['B'][0], cform[0]) and (ng == 1 or not strict)
        if ok: return True
    return False
def reason(sb, sig, conv):
    L = sb['DB%d' % sig]
    if L is None: return 'DB-unforced'
    if not passes(L, conv, sb['D'][0], sb['B'][0]): return 'DB-rise'
    best = 'B-end-rise'
    for kind, ng, LB, gates in sb['BC%d' % sig]:
        cform = gates[0][0] if L['tau'] == 0 else gates[-1][0]
        if passes(LB, conv, sb['B'][0], cform[0]):
            if ng == 1: return 'pay'
            best = 'B-mid-unforced'
    return best
def cyc(sb, sig):
    L = sb['DB%d' % sig]
    if L is None: return False
    return any((gates[0][0] if L['tau'] == 0 else gates[-1][0]) == sb['D'] for kind, ng, LB, gates in sb['BC%d' % sig])
res = dict(controls=ctrl, nodes=len(nodes), calls=len(calls), subfamilies=len(subs),
           node_edge_min=min(len(n['edges']) for n in nodes))
pos = collections.Counter('first' if c['ei'] == 0 else 'last' if c['ei'] == c['E']-1 else 'mid' for c in calls)
res['call_position'] = dict(pos)
res['calls_forced_both'] = sum(1 for c in calls if c['L0'] and c['L1'])
for sig in (0, 1):
    Ls = [c['L%d' % sig] for c in calls if c['L%d' % sig]]
    res['call_p_dist_sig%d' % sig] = dict(sorted(collections.Counter(L['p'] for L in Ls).items()))
    res['call_dh_dist_sig%d' % sig] = dict(sorted(collections.Counter(L['dh'] for L in Ls).items()))
    res['call_bitclass_sig%d' % sig] = dict(collections.Counter(bitclass(L) for L in Ls))
    for conv in ('phi0', 'lit'):
        res['call_drop_%s_sig%d' % (conv, sig)] = sum(passes(c['L%d' % sig], conv, c['D'][0], c['B'][0]) for c in calls)
W = [c for c in calls if c['whole']]
res['whole_calls'] = len(W)
res['whole_shape'] = dict(collections.Counter((c['ei'] == 0, c['ei'] == c['E']-1, c['back'], c['gclock'] == c['clock']) for c in W).items().__iter__()) if False else \
    {str(k): v for k, v in collections.Counter((('first' if c['ei'] == 0 else 'last' if c['ei'] == c['E']-1 else 'mid'), c['back'], c['gclock'] == c['clock']) for c in W).items()}
res['whole_p'] = {str(k): v for k, v in collections.Counter((c['L0']['p'] if c['L0'] else None, c['L1']['p'] if c['L1'] else None) for c in W).items()}
# B -> c, both B-orientations, over all sub-family alternatives (best alternative)
bc = collections.Counter()
for sb in subs:
    best = None
    for kind, ng, L0, L1 in sb['Bboth']:
        k = (ng == 1, bitclass(L0), bitclass(L1), L0['p'], L1['p'])
        bc[(kind, ng == 1, L0['p'], L1['p'])] += 0
    pass
pB = collections.Counter(); single = collections.Counter()
for sb in subs:
    for kind, ng, L0, L1 in sb['Bboth']:
        pB[(L0['p'], L1['p'])] += 1; single[(kind, ng)] += 1 if ng <= 2 else 0
res['B_end_p_pairs_top'] = {str(k): v for k, v in pB.most_common(15)}
res['B_alts_single_gate'] = {str(k): v for k, v in single.items() if k[1] == 1}
# sub-family classification
tot = F(0); cls = collections.defaultdict(lambda: [0, F(0)]); first = {}
for sb in subs:
    m = F(1, 1 << sb['j']); tot += m
    for conv in CONV:
        for strict in (True, False):
            o = [sub_orient(sb, s, conv, strict) for s in (0, 1)]
            k = (conv, 'strict' if strict else 'endhelper', 'both' if all(o) else 'one' if any(o) else 'none')
            cls[k][0] += 1; cls[k][1] += m
            first.setdefault(k, (calls[sb['call']]['page'], calls[sb['call']]['node'], calls[sb['call']]['ei'], sb['r'], sb['j']))
res['total_mass'] = str(tot)
res['subfamily_classes'] = {'|'.join(k): [v[0], str(v[1])] for k, v in sorted(cls.items())}
res['first_witness'] = {'|'.join(k): v for k, v in sorted(first.items())}
# failure kinds at call level (first witness): unforced (mid), forced-fail, forced-bitdep
fk = {}
for c in calls:
    for sig in (0, 1):
        L = c['L%d' % sig]
        kind = 'unforced' if L is None else bitclass(L)
        fk.setdefault((sig, kind), (c['page'], c['node'], c['ei'], c['E'], c['D'], c['B'], None if L is None else (L['p'], L['dh'], L['size'])))
rs = collections.defaultdict(lambda: [0, F(0)]); rw = {}
for sb in subs:
    m = F(1, 1 << sb['j'])
    for conv in CONV:
        for sig in (0, 1):
            k = (conv, 'sig%d' % sig, reason(sb, sig, conv)); rs[k][0] += 1; rs[k][1] += m
            c = calls[sb['call']]
            rw.setdefault(k, (c['page'], c['node'], c['ei'], c['E'], sb['r'], sb['j'], sb['D'], sb['B']))
res['reasons'] = {'|'.join(k): [v[0], str(v[1])] for k, v in sorted(rs.items())}
res['reason_first_witness'] = {'|'.join(k): v for k, v in sorted(rw.items())}
res['two_cycle_B_end_helper_is_D'] = {('sig%d' % s): sum(cyc(sb, s) for sb in subs) for s in (0, 1)}
res['two_cycle_whole'] = sum(cyc(sb, 0) for sb in subs if calls[sb['call']]['whole'])
res['whole_subfamilies'] = sum(1 for sb in subs if calls[sb['call']]['whole'])
res['call_first_of_kind'] = {str(k): v for k, v in fk.items()}
json.dump(res, sys.stdout, indent=1, default=str); print()
# ---------------- results.tsv ----------------
with open(OUT, 'w') as fo:
    fo.write('# TF results: one row per height-one sub-family (12,957). Exact integers. Unit Q(b)=(b,9b-1).\n')
    fo.write('# D(w)=D0+D1*w, B(w)=B0+B1*w on the class u=r+2^j*w of call `call` (page,node,edge ei of E).\n')
    fo.write('# DB{s}: D->B link in D-orientation s (0: D lower arm succeeds, 1: 9D-1 succeeds): "-" = unforced (no contact identity of D with B);\n')
    fo.write('#   else p,dh,size,tau with p=(odd(D arm)+2s)-(odd(B arm tau)+2tau), dh=clock-gclock, size=B vs D.\n')
    fo.write('# BC{s}: best route of B in the induced B-orientation: kind,ngates,p,dh,size of the forced end helper.\n')
    fo.write('# verdicts: phi0 = rank (o+2i, h, x); lit = Phi of n-587ae2061b applied to the integers (Phi(D)=Phi(c)=0, Phi(B)=1); any = drop for every Phi bit pair.\n')
    fo.write('# pay_{conv}_{strict|endhelper} = both/one/none (orientations in which D->B and B->helpers all forced and dropping).\n')
    hdr = ['page', 'node', 'ei', 'E', 'r', 'j', 'D0', 'D1', 'B0', 'B1', 'clock', 'gclock', 'back', 'whole', 'DB0', 'DB1', 'BC0', 'BC1']
    for conv in CONV:
        for st in ('strict', 'endhelper'): hdr.append('pay_%s_%s' % (conv, st))
    for conv in CONV: hdr += ['why0_%s' % conv, 'why1_%s' % conv]
    fo.write('\t'.join(hdr) + '\n')
    def fmtL(L): return '-' if L is None else '%d,%d,%s,%d' % (L['p'], L['dh'], L['size'], L['tau'])
    for sb in subs:
        c = calls[sb['call']]
        row = [c['page'], c['node'], c['ei'], c['E'], sb['r'], sb['j'], sb['D'][0], sb['D'][1], sb['B'][0], sb['B'][1],
               c['clock'], c['gclock'], c['back'], c['whole'], fmtL(sb['DB0']), fmtL(sb['DB1'])]
        for s in (0, 1):
            if sb['DB%d' % s] is None: row.append('-'); continue
            kind, ng, LB, _ = max(sb['BC%d' % s], key=lambda t: (t[1] == 1, t[2]['p']))
            row.append('%s,%d,%d,%d,%s' % (kind, ng, LB['p'], LB['dh'], LB['size']))
        for conv in CONV:
            for st in (True, False):
                o = [sub_orient(sb, s, conv, st) for s in (0, 1)]
                row.append('both' if all(o) else 'one' if any(o) else 'none')
        for conv in CONV: row += [reason(sb, 0, conv), reason(sb, 1, conv)]
        fo.write('\t'.join(map(str, row)) + '\n')
