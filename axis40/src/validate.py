# axis40/src/validate.py UNZ_DIR OUT_JSON : independent validation of anton's common ray-40 forest ("axis40")
# with OUR tools (neighbour/factory.py T/up, neighbour/prov.py catalogue, verify.py / chkedges.py / mkpool.py semantics).
# The package files are parsed as DATA only (strict integer parsing; json.load for permits/manifest). Nothing from the
# package is executed.
import sys, os, json, hashlib, re
from math import gcd
from collections import Counter
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
NB = os.path.join(HERE, '..', '..', 'neighbour')
sys.path.insert(0, NB)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'factory'))   # ghrepo layout: axis40/src -> factory/
sys.path.insert(0, HERE)
import factory, prov                      # our code (neighbour/)
from factory import T, up
U, OUTJ = sys.argv[1], sys.argv[2]
A, S, E = 5889309568786, 7044820107264, 30
assert S == 2**30 * 3**8 and A % 18345885696 == 280260370 and S % 18345885696 == 0   # chart class of shield_priceAt
R = {}
fail = []
def check(name, cond, info=None):
    R[name] = bool(cond) if info is None else {'ok': bool(cond), 'info': info}
    if not cond: fail.append(name)
    print(('OK  ' if cond else 'FAIL'), name, '' if info is None else info, flush=True)

sha = lambda f: hashlib.sha256(open(os.path.join(U, f), 'rb').read()).hexdigest()
man = json.load(open(os.path.join(U, 'manifest.json')))
# ---- 0. hashes and headline counts
for f, h in man['sha256'].items(): check('sha ' + f, sha(f) == h)
check('manifest A,S,power', (man['A'], man['S'], man['power']) == (A, S, E))
ints = lambda l: tuple(int(x) for x in l.split())
def table(f):
    ls = open(os.path.join(U, f)).read().split('\n'); assert ls[-1] == ''
    hdr = ints(ls[0]); rows = [ints(l) for l in ls[1:-1]]
    assert all(len(r) == 3 for r in rows); return hdr, rows
(nC, cC), CL = table('labels_closed.txt'); (nP, cP), PL = table('labels_pruned.txt')
check('closed header', (nC, cC) == (len(CL), len({c for *_, c in CL})) == (34934, 12051) == (man['vertices'], man['components']))
check('pruned header', (nP, cP) == (len(PL), len({c for *_, c in PL})) == (30068, 12051) and nP == man['terminals'])

# ---- 1. label table structure + anchors
cs = [c for *_, c in CL]
check('closed comps sorted, contiguous from 0', cs == sorted(cs) and cs[0] == 0 and all(cs[i+1]-cs[i] in (0, 1) for i in range(len(cs)-1)))
forms = [(a, 3**k) for a, k, c in CL]
check('closed forms distinct', len(set(forms)) == len(forms))
R1 = cs.index(1)
check('anchor 0 = T^30(B), comp 0', forms[0] == T(A, S) and cs[0] == 0)
check('anchor R1 = T^30(9B-1), comp 1', forms[R1] == T(*up((A, S))) and cs[R1] == 1, 'R1=%d' % R1)
for nm_, (a0, s0) in (('B', (A, S)), ('9B-1', up((A, S)))):
    t = T(a0, s0); assert s0 == 2**30 * (s0 >> 30) and (s0 >> 30) % 2 == 1   # exactly 30 forced steps (v = 30)
fit96 = lambda a, k, c: a < 2**76 and k < 64 and c < 2**14
fitours = lambda a, k, c: a < 2**75 and k < 128 and c < 2**14
check('every closed label fits 76+6+14', all(fit96(*x) for x in CL), 'max a bits %d, max k %d, max c %d' % (
    max(a for a, *_ in CL).bit_length(), max(k for _, k, _ in CL), max(cs)))
check('every closed label fits our 75+7+14 word (c + 2^14*(k + 2^7*a) < 2^96)', all(fitours(*x) for x in CL))
check('every pruned label fits 76+6+14', all(fit96(*x) for x in PL))
cidx = {(a, k): i for i, (a, k, c) in enumerate(CL)}
check('pruned labels in closed table with same component', all((a, k) in cidx and CL[cidx[(a, k)]][2] == c for a, k, c in PL))
check('closed slots < 2^16, pruned slots < 2^15', len(CL) < 2**16 and len(PL) < 2**15)
first = {}
for i, c in enumerate(cs): first.setdefault(c, i)
size = Counter(cs)

# ---- 2. edge table (chkedges.py semantics + head = first slot of its component, as edgeOk kind 1 needs)
El = open(os.path.join(U, 'edges_closed.tsv')).read().split('\n'); assert El[-1] == '' and El[0].startswith('#')
bad = heads = 0; seen = set(); edge_h = []; kinds = Counter()
for n, l in enumerate(El[1:-1]):
    p = l.split(' ')
    assert int(p[0]) == n
    if p[1] == '1':
        assert p[2:] == ['-', '-', '-']; heads += 1
        bad += (cs[n] in seen) or first[cs[n]] != n; seen.add(cs[n]); kinds[1] += 1; continue
    k, par, X, Y = int(p[1]), int(p[2]), int(p[3]), int(p[4]); kinds[k] += 1
    f1, f2 = T(X, Y), T(*up((X, Y)))
    ok = (0 <= par < n and cs[par] == cs[n] and ((k == 2 and f1 == forms[n] and f2 == forms[par]) or
                                                (k == 3 and f2 == forms[n] and f1 == forms[par])))
    bad += not ok; edge_h.append((X, Y))
check('edge table: one row per closed slot', len(El) - 2 == len(CL))
check('edge table: 0 bad edges, one head per component (head = first slot)', bad == 0 and heads == len(first) == cC,
      'slots %d heads %d bad %d kinds %s' % (len(CL), heads, bad, dict(kinds)))
Hl = open(os.path.join(U, 'used_helpers_closed.tsv')).read().split('\n'); assert Hl[-1] == '' and Hl[0].startswith('#')
H = [ints(l) for l in Hl[1:-1]]
check('helpers: 22883 rows, helper i = i-th non-head edge (canonical edge order)', len(H) == 22883 == man['helpers'] and
      [(x, y) for x, y, _ in H] == edge_h)
check('helpers: no duplicate forms', len({(x, y) for x, y, _ in H}) == len(H))

# ---- 3. leaves: exact tiling of Z_2 in depth-first order + R_d
LV = [ints(l) for l in open(os.path.join(U, 'leaves_rd.txt')).read().split('\n') if l]
sys.setrecursionlimit(10000)
def tiles(dep, res, i):
    if i >= len(LV) or dep > 64: return None
    if LV[i] == (res, dep): return i + 1
    j = tiles(dep + 1, res, i)
    return None if j is None else tiles(dep + 1, res + 2**dep, j)
D = max(d for _, d in LV)
check('leaves tile Z_2 exactly (DFS, low bit first, zero child first)', tiles(0, 0, 0) == len(LV) and
      sum(2**(D - d) for _, d in LV) == 2**D and all(0 <= r < 2**d for r, d in LV), '%d leaves, depth %d' % (len(LV), D))
cnt = [0] * (D + 1)
for _, d in LV: cnt[d] += 1
rd = []; op = 1
for d in range(D + 1):
    op = (2 * op if d else 1) - cnt[d]; rd.append([d, op, cnt[d]])
check('R_d per depth matches manifest', rd == man['R_d'] and op == 0)
check('leaves/depth match manifest+FORMAT', len(LV) == man['leaves'] == 91467 and D == man['depth'] == 25)

# ---- 4. every hop of every chain (verify.py semantics, + clock t = d, chain < 64)
def it(n, r, a, s):
    for _ in range(n):
        a = a + (r & 1) * s; r >>= 1
        if a & 1: a, s = (3 * a + 1) // 2, 3 * s
        else: a //= 2
    return a, s
nleaf = hops = badh = 0; maxch = 0; blocks = []; cur = None
for l in open(os.path.join(U, 'wit_pruned.txt')):
    p = l.split()
    if p[0] == 'L': assert len(p) == 3; cur = ((int(p[1]), int(p[2])), []); blocks.append(cur)
    else: assert p[0] == 'C' and len(p) == 6; cur[1].append(tuple(map(int, p[1:])))
check('wit blocks = leaves_rd (same order)', [b[0] for b in blocks] == LV)
for (res, d), ch in blocks:
    b = 1; okc = len(ch) < 64
    for (u, v, t, a, bb) in ch:
        okc &= (bb == b and PL[u][2] == a and PL[v][2] == bb and t == d and
                it(d, res, PL[u][0], 3**PL[u][1]) == it(d, res, PL[v][0], 3**PL[v][1]))
        b = a
    okc &= b == 0
    badh += not okc; hops += len(ch); maxch = max(maxch, len(ch))
check('every chain verifies (comp 1 -> 0, iter(d) equal, t = d)', badh == 0, '%d leaves, %d hops, longest %d, bad %d' % (len(blocks), hops, maxch, badh))
check('hops/longest match manifest+FORMAT', hops == man['joins'] == 691476 and maxch == man['maxchain'] == 42)
# negative control: one corrupted hop label must be rejected
(res, d), ch = blocks[len(blocks) // 2]; u, v, t, a, bb = ch[0]
alt = next(j for j in range(len(PL)) if PL[j][2] == a and j != u)
check('negative control: corrupted hop rejected', it(d, res, PL[alt][0], 3**PL[alt][1]) != it(d, res, PL[v][0], 3**PL[v][1]))

# ---- 5. helpers re-priced against B (mkpool.py asserts; Fit coefficientwise <=> for every z >= 0)
RAISED = [(1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184)]
def ej(Y):
    e = 0
    while Y % 2 == 0: Y //= 2; e += 1
    j = 0
    while Y % 3 == 0: Y //= 3; j += 1
    return e, j, Y
pbad = Counter(); EJ = []
for X, Y, pid in H:
    e, j, rest = ej(Y); EJ.append((e, j))
    if rest != 1: pbad['Y not 2^e3^j'] += 1
    if not (0 < X < 2**E * A): pbad['X range'] += 1
    if not (0 < Y <= 2**E * S): pbad['Y > 2^30 S'] += 1
    if X % 2304 != 2098 or Y % 2304: pbad['mod 2304'] += 1
    if any((X - h) % gcd(Y, P) == 0 for h, P in RAISED): pbad['Raised'] += 1
    if X >= 2**80 or e >= 128 or j >= 128: pbad['pack 80+7+7'] += 1
check('helpers re-priced: c < 2^30 B(z) for all z, c = 2098 mod 2304, never Raised, Y = 2^e 3^j', not pbad, dict(pbad) or
      'max X bits %d, e in [%d,%d], j in [%d,%d]' % (max(x for x, _, _ in H).bit_length(), min(e for e, _ in EJ), max(e for e, _ in EJ),
                                                    min(j for _, j in EJ), max(j for _, j in EJ)))

# ---- 6. receipts against OUR catalogue snapshot (ruleR ledger copy)
PM = json.load(open(os.path.join(U, 'permits.json')))
check('permits: 641 entries, class counts', len(PM) == man['permits'] and dict(Counter(p[0][0] for p in PM)) == {'I': 446, 'P': 179, 'R': 13, 'F': 3})
cls = Counter(PM[pid][0][0] for _, _, pid in H)
check('helper classes match manifest', dict(cls) == man['classes'], dict(cls))
CAT = factory.CAT
org = prov.catalogue()
inside = {}; valid = set()
for (key, lst) in org.items():
    for (kind, bk, j, a, m, fn) in lst:
        if kind == 'I': inside.setdefault(bk, {})[j] = (a, m)
direct = {}
for (key, lst) in org.items():
    for (kind, bk, j, a, m, fn) in lst:
        if kind == 'D': direct[j] = (a, m)
gate = r'⟨⟨(\d+),(\d+)⟩,\d+,(?:true|false)⟩'
def books(glob, kind='Gate'):
    out = {}
    for fn in sorted(os.listdir(CAT)):
        if re.fullmatch(glob, fn):
            for k, rhs in re.findall(r'def (\w+) : List ' + kind + r' := \[([^\n]+)', open(os.path.join(CAT, fn)).read()):
                out[k] = [tuple(map(int, v)) for v in re.findall(gate, rhs)]
    return out
joint = books(r'Row314JointCheapData\d*\.lean')
foot = books(r'Row314FootData\d*\.lean')
companion = set(re.findall(r'\| of\w+ : CompanionBook (\w+)', open(os.path.join(CAT, 'Row314FootData.lean')).read()))
paired = {bk: (int(a), int(m)) for a, m, bk in re.findall(r'\| of\w+ : Paired ⟨(\d+),(\d+)⟩ (\w+)', open(os.path.join(CAT, 'Row314FootCallerCheapCatalog.lean')).read())}
inclass = lambda X, Y, a, m, st=0: Y % m == 0 and X % m == a % m and X >= st
res = Counter(); miss = Counter(); missdetail = {}
for X, Y, pid in H:
    p = PM[pid]; tag = p[0][0]; (a, m) = p[1]
    if tag == 'I':
        _, bk, j = p[0]
        ok = bk in inside and inside[bk].get(j) == (a, m) and inclass(X, Y, a, m)
    elif tag == 'R':
        j = p[0][1]
        ok = direct.get(j) == (a, m) and inclass(X, Y, a, m, a)
        if not ok and (a, m) in direct.values() and inclass(X, Y, a, m, a): ok = True; res['R matched by value'] += 1
    elif tag == 'P':
        _, bk, j, cb, cj = p[0]; caller, ft = tuple(p[2]), tuple(p[3])
        ok = (bk in joint and j < len(joint[bk]) and joint[bk][j] == (a, m) and paired.get(bk) == caller and
              cb in companion and cb in foot and cj < len(foot[cb]) and foot[cb][cj] == ft and inclass(X, Y, a, m, a))
    else:  # F
        _, cb, cj = p[0]; caller, ft = tuple(p[2]), tuple(p[3])
        ok = (cb in companion and cb in foot and cj < len(foot[cb]) and foot[cb][cj] == ft and inclass(X, Y, a, m, a))
    if ok: res[tag] += 1
    else: miss[tag] += 1; missdetail.setdefault(tag, p)
# P / F: "the caller at this same t hits the Foot residue": with X + Y z = a + m t (t = t0 + (Y/m) z),
# caller(t) = ca + cm t must lie in fa mod fm for every z: ca + cm t0 = fa (mod fm) and cm (Y/m) = 0 (mod fm).
cf = Counter(); cfbad = Counter()
for X, Y, pid in H:
    p = PM[pid]; tag = p[0][0]
    if tag not in ('P', 'F'): continue
    (a, m), (ca, cm), (fa, fm) = p[1], p[2], p[3]
    t0, q = (X - a) // m, Y // m
    ok = (X - a) % m == 0 and Y % m == 0 and (ca + cm * t0 - fa) % fm == 0 and (cm * q) % fm == 0
    (cf if ok else cfbad)[tag] += 1
check('P/F caller at the same t hits the Foot residue (every z)', not cfbad, {'ok': dict(cf), 'bad': dict(cfbad)})
nmatch = sum(v for k, v in res.items() if len(k) == 1)
R['receipts'] = {'matched': nmatch, 'of': len(H), 'matched_by_kind': dict(res), 'unmatched_by_kind': dict(miss),
                 'example_unmatched': missdetail, 'catalogue': 'ruleR/src/Collatz/Community/Ledger snapshot (11 Dec)'}
print('receipts', json.dumps(R['receipts'])[:1500])
R['summary'] = {'A': A, 'S': S, 'R1': R1, 'closed': [nC, cC], 'pruned': [nP, cP], 'leaves': len(LV), 'depth': D,
                'hops': hops, 'maxchain': maxch, 'helpers': len(H), 'fail': fail}
json.dump(R, open(OUTJ, 'w'), indent=1)
print('FAILURES:', fail)
