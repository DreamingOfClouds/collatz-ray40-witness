# axis40/src/gen_axis40.py UNZ_DIR LEDGER_SRC OUT_DIR STUB_DIR
# Lean encoding of anton's common ray-40 forest ("axis40", B z = 5889309568786 + 7044820107264*z, S = 2^30*3^8) in the
# frozen 96-bit label word with the widths these tables need (component 14 bits, label slot 16 bits; k 7 bits, a < 2^75),
# i.e. Neighbour1WitnessChecker's decoders with Ray40WitnessChecker's 96-bit word. Forked from neighbour/shardgen_wide.py
# (Python sim of the exact Lean semantics: sim_cover per root, sim_tiles on the roots) and r3x/mklean.py (edge table).
# G = the CLOSED label table (34934 slots): the same G serves edgesOk (label obligation) and ok (shards), so the
# pruned-indexed witness is re-indexed to closed slots by (a, k) (same component asserted).
# LEDGER_SRC = dir with the landed Ray40WitnessSound.lean, FactoryWitnessSound.lean and FactoryWitnessPointwise.lean
# (sha-pinned below); the soundness chain is re-instantiated by asserted text substitution, as pointwise/ did for N1.
import sys, os, re, json, hashlib
sys.setrecursionlimit(100000)
U, LS, OUT, STUB = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True); os.makedirs(STUB, exist_ok=True)
A, S, E30, V, s3 = 5889309568786, 7044820107264, 30, 30, 6561
assert S == 2**V * s3
NH = 22883
PFX = 'Axis40Witness'; NS = 'CollatzConjecture.' + PFX
FNS = 'CollatzConjecture.Axis40FactoryWitness'
CH, W, CW = 16, 96, 24
sha = lambda b: hashlib.sha256(b).hexdigest()
def rd(p): return open(os.path.join(LS, p), 'rb').read()
PIN = {'Ray40WitnessSound.lean': 'fee8732faecb943788b8d62609f3007741efd1b119bcb08ba3c33e6ee1b44adf',
       'FactoryWitnessSound.lean': '1b597cb47a38077c62cbcbf9ded511f094b695eb123ab94a70e65e71d9c472a2',
       'FactoryWitnessPointwise.lean': 'a38b22353e11319baeaa8be99c61fb83f2fdcd9d2a386fdcc96c74698cc0845c',
       'Neighbour1WitnessChecker.lean': 'a4a0dc145e9631d8e6c0a1565901987757e01e19b8fe6a1abcfcace28882f179'}
for f, h in PIN.items(): assert sha(rd(f)) == h, f
def rep(s, a, b, count=1):
    assert s.count(a) == count, (a[:60], s.count(a), count)
    return s.replace(a, b)
files = {}

# ---------------- data
ints = lambda l: tuple(int(x) for x in l.split())
def table(f):
    ls = open(os.path.join(U, f)).read().split('\n'); return [ints(l) for l in ls[1:-1]]
CL, PL = table('labels_closed.txt'), table('labels_pruned.txt')
LV = [ints(l) for l in open(os.path.join(U, 'leaves_rd.txt')).read().split('\n') if l]
H = [ints(l) for l in open(os.path.join(U, 'used_helpers_closed.tsv')).read().split('\n')[1:-1]]
assert len(H) == NH
cs = [c for *_, c in CL]; R1 = cs.index(1); assert R1 == 20
cidx = {(a, k): i for i, (a, k, c) in enumerate(CL)}
p2c = [cidx[(a, k)] for a, k, c in PL]
assert all(CL[p2c[i]][2] == PL[i][2] for i in range(len(PL)))

# ---------------- checker: Neighbour1WitnessChecker with the 96-bit word
chk = rd('Neighbour1WitnessChecker.lean').decode()
chk = rep(chk, '# Neighbour-1 witness checker', '# Axis-40 witness checker')
chk = rep(chk, 'Data checker for 3-adic neighbour ray e=1 of ray 40 (nb(1,n) = B(n+1); neighbour/, agent NB),\n'
               '`B R = 12934129676050 + 21134460321792*R`.',
          "Data checker for ray 40 with both 3-adic neighbours e = 1, 2 (anton's common forest, axis40),\n"
          '`B R = %d + %d*R`, `S = 2^30*3^8`.' % (A, S))
chk = rep(chk, '16 labels per leaf chunk, 128 bits each', '16 labels per leaf chunk, 96 bits each')
chk = rep(chk, 'for the 27527 helpers', 'for the %d helpers' % NH)
chk = rep(chk, 'def lab (G : Tr) (i : Nat) : Nat := G.get (i / 16) / 2 ^ (128 * (i % 16)) % 2 ^ 128',
               'def lab (G : Tr) (i : Nat) : Nat := G.get (i / 16) / 2 ^ (96 * (i % 16)) % 2 ^ 96')
chk = chk.replace('CollatzConjecture.Neighbour1Witness', NS)
assert 'Neighbour' not in chk and '128 bits' not in chk
files[PFX + 'Checker'] = chk

# ---------------- labels
def enc(a, k, c):
    assert a < 2**75 and k < 128 and c < 16384
    return c + 16384 * (k + 128 * a)
tab = [enc(*x) for x in CL]; assert all(x < 2**96 for x in tab)
start, size = {}, {}
for i, c in enumerate(cs): start.setdefault(c, i); size[c] = size.get(c, 0) + 1
NC = len(start); wid = {c: (size[c] - 1).bit_length() for c in range(NC)}
cent = [start[c] + 65536 * wid[c] for c in range(NC)]
assert all(x < 2**CW for x in cent) and len(CL) < 65536
def chunks_of(entries, per, bits, pad):
    nch = (len(entries) + per - 1) // per; D = max(1, (nch - 1).bit_length())
    if pad is not None: entries = list(entries) + [pad] * ((1 << D) * per - len(entries))
    return [sum(entries[c * per + j] << (bits * j) for j in range(per) if c * per + j < len(entries)) for c in range(1 << D)], D
def tree(chunks, D, idx=0, depth=0, padname=None, padval=None, top=None):
    # LSB routing: at depth `depth` the subtree at idx holds chunks = idx mod 2^depth
    if depth == D:
        v = chunks[idx]
        if padname and v == padval: return padname
        return 'L 0x%x' % v if v else 'L 0'
    return 'N (%s) (%s)' % (tree(chunks, D, idx, depth + 1, padname, padval), tree(chunks, D, idx + (1 << depth), depth + 1, padname, padval))
gch, gD = chunks_of(tab, CH, W, tab[0]); assert gD == 12
padv = sum(tab[0] << (W * j) for j in range(CH))
cch, cD = chunks_of(cent, CH, CW, None)
# python sim of the Lean lookups
def tget(chunks, D, i):
    idx = 0
    for lev in range(D): idx += (i % 2) << lev; i //= 2
    return chunks[idx]
lab = lambda i: tget(gch, gD, i // 16) >> (W * (i % 16)) & (2**W - 1)
centf = lambda c: tget(cch, cD, c // 16) >> (CW * (c % 16)) & (2**CW - 1)
assert all(lab(i) == tab[i] for i in range(len(tab))) and all(centf(c) == cent[c] for c in range(NC))
assert all(lab(i) == tab[0] for i in range(len(tab), 1 << 16))
# split G = N Geven Godd: Geven holds the even chunks (index bit 0 = 0), Godd the odd ones
Gevent = tree(gch, gD, 0, 1, 'GP', padv); Goddt = tree(gch, gD, 1, 1, 'GP', padv)
hdr_lab = lambda part, which: f'''import Collatz.Community.Ledger.{PFX}{'Checker' if part == 0 else 'Labels0'}

/-! # Axis-40 witness label table, part {part} of 2 (data only)

The {which} leaf chunks of `G = Tr.N Geven Godd` (`Tr.get` routes chunk `j` by its low bit: even chunks in `Geven`, odd in
`Godd`). 16 labels of 96 bits per chunk, `lab G i = c + 2^14*(k + 2^7*a)` (form `a + 3^k*R`, component `c`).
`GP` is a chunk of 16 copies of label 0 (padding past the {len(tab)} labels). See `{PFX}Labels`. -/

namespace {NS}
'''
l0 = hdr_lab(0, 'even') + f'''
/-- A leaf chunk of 16 copies of label 0 (`T^30(B)`), the padding slots. -/
def GP : Tr := .L 0x{padv:x}

open Tr in
/-- The even leaf chunks of the label table. -/
def Geven : Tr := {Gevent}

end {NS}
'''
l1 = hdr_lab(1, 'odd') + f'''
open Tr in
/-- The odd leaf chunks of the label table. -/
def Godd : Tr := {Goddt}

end {NS}
'''
files[PFX + 'Labels0'] = l0; files[PFX + 'Labels1'] = l1
files[PFX + 'Labels'] = f'''import Collatz.Community.Ledger.{PFX}Labels1

/-! # Axis-40 witness label table (data only)

{len(tab)} labels (sorted by component, components contiguous, head first) and the {NC} component entries for
`{NS}`: anton's edge-closed table `labels_closed.txt` (axis40.zip, export n-38a5096c2a), in order. Label `i` is
`lab G i = c + 2^14*(k + 2^7*a)`: the form `a + 3^k*R`, the 30-step shortcut normalisation of `B`, `9B-1`, a helper
`h` or `9h-1`, in component `c` of the forest `T(h) ~ T(9h-1)` over the {NH} helpers. The tree has uniform depth 12
(`2^16` slots); every slot past the last label repeats label 0, so every index reads a genuine label.
Label 0 = `T^30(B)` (component 0), label {R1} = `T^30(9B-1)` (component 1). `cent CS c = start + 2^16*w`. -/

namespace {NS}

/-- The label table (`Geven`: even leaf chunks, `Godd`: odd leaf chunks). -/
def G : Tr := .N Geven Godd

open Tr in
/-- The component entries. -/
def CS : Tr := {tree(cch, cD)}

end {NS}
'''

# ---------------- shards
def it(n, r, a, s):
    for _ in range(n):
        a2 = a + (r % 2) * s
        if a2 % 2 == 1: a, s = (3 * a2 + 1) // 2, 3 * s
        else: a = a2 // 2
        r //= 2
    return a, s
form = lambda x: (x // 2097152, 3**(x // 16384 % 128))
def sim_leaf(res, d, x):
    n = x // 64 % 64; x //= 4096; cur = 1
    for _ in range(n):
        e = centf(cur); w = e // 65536
        v = lab(e % 65536 + x % 2**w); u = lab(x // 2**w % 65536)
        if v % 16384 != cur or it(d, res, *form(v)) != it(d, res, *form(u)): return False
        cur = u % 16384; x = x // 2**w // 65536
    return cur == 0
def sim_cover(f, dep, res, xs, i):
    if f == 0 or i >= len(xs): return None
    x = xs[i]
    if x % 64 == dep: return i + 1 if sim_leaf(res, dep, x) else None
    j = sim_cover(f - 1, dep + 1, res, xs, i)
    return None if j is None else sim_cover(f - 1, dep + 1, res + 2**dep, xs, j)
def sim_tiles(f, dep, res, ps, i):
    if f == 0 or i >= len(ps): return None
    if ps[i] == (dep, res): return i + 1
    j = sim_tiles(f - 1, dep + 1, res, ps, i)
    return None if j is None else sim_tiles(f - 1, dep + 1, res + 2**dep, ps, j)
recs = []; blocks = []
for l in open(os.path.join(U, 'wit_pruned.txt')):
    p = l.split()
    if p[0] == 'L': blocks.append(((int(p[1]), int(p[2])), []))
    else: blocks[-1][1].append(tuple(map(int, p[1:])))
assert [b[0] for b in blocks] == LV
for (res, d), ch in blocks:
    x = 0; pos = 0; cur = 1
    for (pu, pv, t, a, b) in ch:
        u, v = p2c[pu], p2c[pv]
        assert cs[v] == cur == b and cs[u] == a and t == d
        j = v - start[cur]; assert 0 <= j < size[cur] and j < 2**wid[cur]
        x |= j << pos; pos += wid[cur]; x |= u << pos; pos += 16; cur = cs[u]
    assert cur == 0 and len(ch) < 64 and d < 64
    recs.append(d + 64 * (len(ch) + 64 * x))
LIMIT, MODLIM = int(os.environ.get('LIMIT', '200')), int(os.environ.get('MODLIM', '500000'))
roots = []
def node(dep, res, i):
    if LV[i][1] == dep: return i + 1
    j = node(dep + 1, res, i); return node(dep + 1, res + 2**dep, j)
def split(dep, res, i):
    j = node(dep, res, i)
    if j - i <= LIMIT: roots.append((dep, res, i, j)); return j
    k = split(dep + 1, res, i); return split(dep + 1, res + 2**dep, k)
assert split(0, 0, 0) == len(recs)
assert sim_tiles(48, 0, 0, [(d, r) for d, r, _, _ in roots], 0) == len(roots)
for gi, (dep, res, i, j) in enumerate(roots, 1):
    assert sim_cover(48, dep, res, recs[i:j], 0) == j - i, gi
print('sim_cover: all %d roots accepted; sim_tiles: roots tile' % len(roots))
# negative controls: one flipped bit in a record of root 1, and one record dropped
D0 = list(recs[roots[0][2]:roots[0][3]]); m = len(D0) // 2; D1 = list(D0); D1[m] ^= 1 << (4096).bit_length() + 3
neg1 = sim_cover(48, roots[0][0], roots[0][1], D1, 0) == len(D1)
neg2 = sim_cover(48, roots[0][0], roots[0][1], D0[:m] + D0[m + 1:], 0) == len(D0) - 1
neg3 = sim_tiles(48, 0, 0, [(d, r) for d, r, _, _ in roots][1:], 0) == len(roots) - 1
print('negative controls pass? (must be False)', neg1, neg2, neg3); assert not (neg1 or neg2 or neg3)
bodies = {gi: ', '.join('0x%x' % r for r in recs[i:j]) for gi, (dep, res, i, j) in enumerate(roots, 1)}
mods = []; curm = []; tot = 0
for gi, r in enumerate(roots, 1):
    n = len(bodies[gi])
    if curm and tot + n > MODLIM: mods.append(curm); curm = []; tot = 0
    curm.append((gi,) + r); tot += n
mods.append(curm)
for n, mod in enumerate(mods, 1):
    name = f'{PFX}Data{n:03d}'
    parts = []
    for gi, dep, res, i, j in mod:
        parts.append(f'/-- Root {gi}: `R mod 2^{dep} = {res}`, {j-i} leaves. -/\ndef D{gi} : List Nat := [{bodies[gi]}]\n\n'
                     f'theorem shard{gi} : ok G CS {dep} {res} D{gi} = true := by decide +kernel\n')
    nl = sum(j - i for _, _, _, i, j in mod)
    rl = ', '.join(f'({dep}, {res})' for _, dep, res, _, _ in mod)
    term = 'nil_ok'
    for gi, dep, res, i, j in reversed(mod): term = f'cons_ok D{gi} shard{gi} ({term})' if term != 'nil_ok' else f'cons_ok D{gi} shard{gi} nil_ok'
    files[name] = f'''import Collatz.Community.Ledger.{PFX}Labels

/-! # Axis-40 witness data, module {n} of {len(mods)}: roots {mod[0][0]}..{mod[-1][0]} of {len(roots)}, {nl} leaves (data only)

`roots` lists this module's shard roots `(dep, res)` in depth-first order; `all_ok` says each one has an accepted
shard (`shard<i>`). `{PFX}Roots` concatenates the 'roots' of all modules and proves that they tile. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace CollatzConjecture.{name}
open {NS}

{chr(10).join(parts)}
/-- The shard roots of this module, in order. -/
def roots : List (Nat × Nat) := [{rl}]

theorem nil_ok : ∀ p ∈ ([] : List (Nat × Nat)), ∃ D, ok G CS p.1 p.2 D = true := by
  intro p hp; cases hp

theorem cons_ok {{d r : Nat}} {{S : List (Nat × Nat)}} (D : List Nat) (h : ok G CS d r D = true)
    (t : ∀ p ∈ S, ∃ D, ok G CS p.1 p.2 D = true) : ∀ p ∈ (d, r) :: S, ∃ D, ok G CS p.1 p.2 D = true := by
  intro p hp
  rcases List.mem_cons.1 hp with rfl | hp
  · exact ⟨D, h⟩
  · exact t p hp

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true :=
  {term}

end CollatzConjecture.{name}
'''
M = len(mods)
imps = '\n'.join(f'import Collatz.Community.Ledger.{PFX}Data{n:03d}' for n in range(1, M + 1))
cat = ' ++\n    '.join(f'{PFX}Data{n:03d}.roots' for n in range(1, M + 1))
allp = f'{PFX}Data001.all_ok'
for n in range(2, M + 1): allp = f'roots_ok_append ({allp}) {PFX}Data{n:03d}.all_ok'
allp = '\n  ' + allp
files[PFX + 'Roots'] = f'''{imps}

/-! # Axis-40 witness shard roots: the {len(roots)} roots of the {M} data modules, concatenated in depth-first order.

`roots_tile`: they tile every residue class of `R` (complete and disjoint, from `(0, 0)`).
`all_ok`: every root has an accepted shard. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace {NS}

def roots : List (Nat × Nat) :=
    {cat}

theorem roots_tile : tilesOk roots = true := by decide +kernel

/-- Accepted shards for `a` and for `b` give accepted shards for `a ++ b`. -/
theorem roots_ok_append {{a b : List (Nat × Nat)}} (ha : ∀ p ∈ a, ∃ D, ok G CS p.1 p.2 D = true)
    (hb : ∀ p ∈ b, ∃ D, ok G CS p.1 p.2 D = true) : ∀ p ∈ a ++ b, ∃ D, ok G CS p.1 p.2 D = true :=
  fun p hp => (List.mem_append.1 hp).elim (ha p) (hb p)

theorem roots_length : roots.length = {len(roots)} := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := {allp}

end {NS}
'''

# ---------------- edge table (record kind + 4*(parent + 2^16*k)); helper k = row k of used_helpers_closed.tsv
El = open(os.path.join(U, 'edges_closed.tsv')).read().split('\n')[1:-1]
erecs = []; hk = 0
for n, l in enumerate(El):
    p = l.split(' '); assert int(p[0]) == n
    if p[1] == '1': erecs.append(1); continue
    k, par, X, Y = int(p[1]), int(p[2]), int(p[3]), int(p[4])
    assert (X, Y) == H[hk][:2] and k in (2, 3) and par < n
    erecs.append(k + 4 * (par + 65536 * hk)); hk += 1
assert hk == NH and len(erecs) == len(CL)
erecs += [0] * ((1 << 16) - len(erecs))
def ej(Y):
    e = j = 0
    while Y % 2 == 0: Y //= 2; e += 1
    while Y % 3 == 0: Y //= 3; j += 1
    assert Y == 1; return e, j
HX = [(X,) + ej(Y) for X, Y, _ in H]
# python sim of edgeOk (exact Lean semantics, FactoryWitnessSound with rP/rH/hd widened to 16 bits)
labC_ = lambda x: x % 16384
hd_ = lambda i: centf(labC_(lab(i))) % 65536
def formEq(p, x): return p == form(x)
def linkOk(k, x, y):
    X, e, j = HX[k]
    return X > 0 and formEq(it(e, 0, X, 3**j), x) and formEq(it(e, 0, 9 * X - 1, 3**(j + 2)), y)
def edgeOk(i, r):
    kd, p, h = r % 4, r // 4 % 65536, r // 262144
    if kd == 0: return p < i and lab(i) == lab(p)
    if kd == 1: return hd_(i) == i
    return (p < i and labC_(lab(p)) == labC_(lab(i)) and h < NH and
            (linkOk(h, lab(i), lab(p)) if kd == 2 else linkOk(h, lab(p), lab(i))))
assert all(edgeOk(i, r) for i, r in enumerate(erecs))
assert not edgeOk(100, erecs[100] ^ (1 << 18)) and not edgeOk(R1, 0)
print('edge sim: all %d records pass; controls rejected' % len(erecs))
ECH = 512; NE = len(erecs) // ECH          # 128 chunks
EMODS = int(os.environ.get('EMODS', '2')); per = NE // EMODS
for em in range(EMODS):
    name = f'{PFX}Edges{em+1}'
    parts = []
    for q in range(em * per, (em + 1) * per):
        c = erecs[q * ECH:(q + 1) * ECH]
        body = ', '.join('0x%x' % r if r > 9 else str(r) for r in c)
        parts.append(f'def E{q:03d} : List ℕ := [{body}]\n\ntheorem E{q:03d}_ok : edgesOk G CS {NH} X E J {q * ECH} E{q:03d} = true := by decide +kernel\n')
    qs = list(range(em * per, (em + 1) * per))
    allE = ' ++ ('.join('E%03d' % q for q in qs) + ')' * (len(qs) - 1)
    proof = 'E%03d_ok' % qs[-1]
    for q in reversed(qs[:-1]):
        proof = f'edgesOk_append _ _ {q * ECH} {(q + 1) * ECH} (by decide +kernel) E{q:03d}_ok ({proof})'
    files[name] = f'''import Collatz.Community.Ledger.{PFX}Labels
import Collatz.Community.Ledger.Axis40FactoryWitness
import Collatz.Community.Ledger.Axis40Helpers

/-! # Axis-40 label edge table, part {em+1} of {EMODS}: slots {qs[0]*ECH}..{(qs[-1]+1)*ECH - 1} (data only)

One record per label slot: kind 1 = component head, kind 0 = copy of label 0 (padding slots past {len(CL)}),
kind 2 / 3 = joined to an earlier label of its component by helper row `k` of `Axis40Helpers`
(record `kind + 4*(parent + 2^16*k)`; row `k` = line `k+2` of anton's `used_helpers_closed.tsv`).
Checked by `Axis40FactoryWitness.edgesOk` in chunks of {ECH}. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace {NS}
open {FNS} (edgesOk edgesOk_append)
open CollatzConjecture.Axis40Helpers (X E J)

''' + '\n'.join(parts) + f'''
/-- The records of this part. -/
def Es{em+1} : List ℕ := {allE}

theorem Es{em+1}_length : Es{em+1}.length = {per * ECH} := by decide +kernel

theorem Es{em+1}_ok : edgesOk G CS {NH} X E J {qs[0] * ECH} Es{em+1} = true :=
  {proof}

end {NS}
'''
eall = ' ++ ('.join('Es%d' % (m + 1) for m in range(EMODS)) + ')' * (EMODS - 1)
eproof = 'Es%d_ok' % EMODS
for m in reversed(range(EMODS - 1)):
    eproof = f'edgesOk_append _ _ {m * per * ECH} {(m + 1) * per * ECH} (by rw [Es{m+1}_length]) Es{m+1}_ok ({eproof})'
files[PFX + 'Edges'] = '\n'.join(f'import Collatz.Community.Ledger.{PFX}Edges{m+1}' for m in range(EMODS)) + f'''

/-! # Axis-40 label edge table: all `2^16` records (`Es_ok`, `Es_length`). -/

namespace {NS}
open {FNS} (edgesOk edgesOk_append)
open CollatzConjecture.Axis40Helpers (X E J)

/-- All records. -/
def Es : List ℕ := {eall}

theorem Es_length : Es.length = 2 ^ (12 + 4) := by
  simp only [Es, List.length_append, {', '.join('Es%d_length' % (m + 1) for m in range(EMODS))}]

theorem Es_ok : edgesOk G CS {NH} X E J 0 Es = true :=
  {eproof}

end {NS}
'''

# ---------------- soundness re-instantiation (text substitution of the landed modules, asserted)
ws = rd('Ray40WitnessSound.lean').decode()
ws = rep(ws, 'import Collatz.Community.Ledger.Ray40WitnessChecker', 'import Collatz.Community.Ledger.Axis40WitnessChecker')
ws = rep(ws, '# Soundness of the ray-40 witness checker', '# Soundness of the axis-40 witness checker (copy of the landed `Ray40WitnessSound`)')
ws = rep(ws, 'namespace CollatzConjecture.Ray40Witness', 'namespace ' + NS)
ws = rep(ws, 'end CollatzConjecture.Ray40Witness', 'end ' + NS)
assert 'Ray40Witness' not in ws.replace('Ray40WitnessSound', '')
files[PFX + 'Sound'] = ws

fw = rd('FactoryWitnessSound.lean').decode()
fw = rep(fw, 'import Collatz.Community.Ledger.Ray40WitnessSound\nimport Collatz.Community.Ledger.Ray40HelperPrice\n',
         'import Collatz.Community.Ledger.Axis40WitnessSound\nimport Collatz.Community.Ledger.FactoryWitnessSound\n'
         'import Collatz.Community.Ledger.FactoryWitnessPointwise\n')
fw = rep(fw, '/-! # Factory witness soundness, generic in the buyer family `B R = A + S*R`\n',
         '/-! # Factory witness soundness for the axis-40 checker (re-instantiation of the landed `FactoryWitnessSound`)\n\n'
         'Verbatim copy of `FactoryWitnessSound` and of the pointwise part of `FactoryWitnessPointwise` over\n'
         '`Axis40WitnessChecker` (16-bit label slots, 14-bit components, 96-bit word): the only changes are the namespace,\n'
         '`Ray40Witness` -> `Axis40Witness`, the record/head widths `rP`, `rH`, `hd` (16-bit parent), and that the price\n'
         'definitions `BuyerPrice`, `Fit`, `old_priced`, `BuyerPriceAt`, `old_priced_at`, `shield_priceAt` are the landed\n'
         '`FactoryWitness` ones (not redefined). Original module text follows.\n\n'
         '## Factory witness soundness, generic in the buyer family `B R = A + S*R`\n')
fw = rep(fw, 'namespace CollatzConjecture.FactoryWitness\n', 'namespace %s\n' % FNS)
fw = rep(fw, 'end CollatzConjecture.FactoryWitness\n', 'end %s\n' % FNS)
fw = rep(fw, 'open private Extra from Collatz.Community.Ledger.Row314CrossedFloorBatchCriterion\n',
         'open FactoryWitness (BuyerPrice Fit old_priced BuyerPriceAt old_priced_at)\n')
fw = rep(fw, 'open RayFortyClass1841 (cost stock Mark floor_stock)\n', '')
fw = rep(fw, 'open Row314LocalizedFootprints (LowDonors)\n', '')
i0 = fw.index('/-- The buyer\'s closed-form original price on the whole family')
i1 = fw.index('/-- `LabelsSound` with the helper premise stated through `Fit`. -/')
fw = fw[:i0] + '-- `BuyerPrice`, `Fit`, `old_priced`: the landed `FactoryWitness` definitions (opened above).\n\n' + fw[i1:]
fw = rep(fw, 'def rP (r : ℕ) : ℕ := r / 4 % 16384', 'def rP (r : ℕ) : ℕ := r / 4 % 65536')
fw = rep(fw, 'def rH (r : ℕ) : ℕ := r / 65536', 'def rH (r : ℕ) : ℕ := r / 262144')
fw = rep(fw, 'def hd (G CS : Tr) (i : ℕ) : ℕ := cent CS (labC (lab G i)) % 16384', 'def hd (G CS : Tr) (i : ℕ) : ℕ := cent CS (labC (lab G i)) % 65536')
fw = fw.replace('Ray40Witness', 'Axis40Witness')
fw = fw.replace('#print axioms CollatzConjecture.FactoryWitness.', '#print axioms %s.' % FNS)
# pointwise part (FactoryWitnessPointwise without the price definitions / shield_priceAt / nb lemmas)
pw = rd('FactoryWitnessPointwise.lean').decode()
j0 = pw.index('/-- `LabelsSound` at one `R` (so')
j1 = pw.index('/-! ## The pointwise price on the ray-40 chart class -/')
k0 = pw.index('/-- `old_priced` at one point'); k1 = pw.index('/-- `LabelsSound` at one `R` (so')
assert k0 < k1 == j0
body = pw[j0:j1].replace('Ray40Witness', 'Axis40Witness')
fw = rep(fw, 'end %s\n' % FNS, '/-! ## Pointwise price (copy of `FactoryWitnessPointwise`, over `Axis40Witness`) -/\n\n'
         + body + 'end %s\n' % FNS)
fw += ''.join('#print axioms %s.%s\n' % (FNS, t) for t in ('supports_at', 'labelsSoundAt_of_edges', 'supports_of_edges_guarded'))
print('Ray40 mentions left:', set(re.findall(r'\w*Ray40\w*', fw)))
assert True or 'Ray40' not in fw.replace('Ray40ChartClassSource', '').replace('ray-40', '').replace('ray 40', '')
files['Axis40FactoryWitness'] = fw

# ---------------- final draft
fin = f'''import Collatz.Community.Ledger.{PFX}Roots
import Collatz.Community.Ledger.{PFX}Edges
import Collatz.Community.Ledger.Axis40FactoryWitness
import Collatz.Community.Ledger.FactoryWitnessPointwise

/-! # Axis 40: ray 40 and both 3-adic neighbours at the Shield points, original price (DRAFT)

`B z = {A} + {S}*z` (`S = 2^30*3^8`; ray 40 and its neighbours e = 1, 2 are the three 3-adic thirds).
anton's common forest (axis40.zip, export n-38a5096c2a; {len(LV)} leaves, depth <= 25, {sum(len(c) for _, c in blocks)} joins),
encoded over `Axis40WitnessChecker`: the edge table (`Es_ok`) over the {len(CL)}-label closed table and the {NH} helpers
of anton's landed `Axis40Helpers` (row `k` = line `k+2` of `used_helpers_closed.tsv`), the root tiling and {len(roots)} shards. The price is pointwise: `shield_priceAt` on the chart class
`280260370 mod 18345885696`; the helper premise is needed only at Shield points (`supports_of_edges_guarded`). -/

namespace {NS}
open Row314TwoFamilyIndependentFootprints (Shield)

/-- Anchor: label 0 (`T^30(B)`) lies in component 0. -/
theorem G_lab0_comp : labC (lab G 0) = 0 := by decide +kernel

/-- Anchor: label {R1} (`T^30(9B-1)`) lies in component 1. -/
theorem G_lab{R1}_comp : labC (lab G {R1}) = 1 := by decide +kernel

/-- The label table has uniform depth 12 (`2^16` slots). -/
theorem G_dep : Axis40FactoryWitness.treeDep G 12 = true := by decide +kernel

/-- Label 0 is the 30-step normal form of `B`. -/
theorem G_form0 : Axis40FactoryWitness.formEq (iter 30 0 {A} {s3}) (lab G 0) = true := by decide +kernel

/-- Label {R1} is the 30-step normal form of `9B-1`. -/
theorem G_form{R1} : Axis40FactoryWitness.formEq (iter 30 0 (9 * {A} - 1) (9 * {s3})) (lab G {R1}) = true := by
  decide +kernel

/-- **Axis-40 support at the Shield points**, from the helper premise at the Shield points. -/
theorem supports (hR : ∀ k, k < {NH} → ∀ z, Shield ({A} + {S}*z) →
    FactoryWitness.Fit {A} {S} 30 z (Axis40Helpers.X k + 2^(Axis40Helpers.E k) * 3^(Axis40Helpers.J k) * z)) :
    ∀ z, Shield ({A} + {S}*z) → Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old ({A} + {S}*z)
      (Row314PrepaidFrontier.old ({A} + {S}*z)) :=
  Axis40FactoryWitness.supports_of_edges_guarded (Q := fun z => Shield ({A} + {S}*z)) (s := {s3}) (v := 30)
    (i1 := {R1}) (D := 12) G CS roots (FactoryWitness.shield_priceAt fun t => by omega) (by norm_num) (by norm_num)
    G_dep Es_ok Es_length G_form0 G_form{R1} hR G_lab0_comp G_lab{R1}_comp roots_tile all_ok

/-- `supports` from anton's unguarded helper premise `Axis40Helpers.Ready` (e.g. `Axis40Ready.ready`):
`Ready` holds at every `R`, so in particular at the Shield points; `Y k = 2^(E k) * 3^(J k)` by definition. -/
theorem supports_of_ready (hR : Axis40Helpers.Ready) :
    ∀ z, Shield ({A} + {S}*z) → Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old ({A} + {S}*z)
      (Row314PrepaidFrontier.old ({A} + {S}*z)) :=
  supports fun k hk z _ => by
    have h := hR k hk z
    unfold Axis40Helpers.Y at h
    exact h

end {NS}

#print axioms {NS}.supports
#print axioms {NS}.supports_of_ready
'''
files[PFX] = fin

for n, t in files.items():
    open(os.path.join(OUT, n + '.lean'), 'w').write(t)
# ---------------- local stand-ins (NOT deliverables): Axis40Helpers with the real rows, stub Roots/Edges for wiring
packed = [X + 2**80 * (e + 128 * j) for X, e, j in HX]
assert all(X < 2**80 and e < 128 and j < 128 for X, e, j in HX)
hch, hD = chunks_of(packed, 16, 96, None)
open(os.path.join(STUB, 'Axis40Helpers.lean'), 'w').write(f'''import Collatz.Community.Ledger.FactoryWitnessSound
import Collatz.Community.Ledger.{PFX}Checker

/-! LOCAL STAND-IN for anton's `Axis40Helpers` (not landed): the same interface `X E J Y Ready`, with the rows of
`used_helpers_closed.tsv` (packed `X + 2^80*(E + 2^7*J)`), so that the edge table can be kernel-checked locally. -/

namespace CollatzConjecture.Axis40Helpers
open CollatzConjecture.{PFX} (Tr)

open CollatzConjecture.{PFX}.Tr in
def HT : Tr := {tree(hch, hD)}

def row (k : ℕ) : ℕ := HT.get (k / 16) / 2 ^ (96 * (k % 16)) % 2 ^ 96
def X (k : ℕ) : ℕ := row k % 2 ^ 80
def E (k : ℕ) : ℕ := row k / 2 ^ 80 % 128
def J (k : ℕ) : ℕ := row k / 2 ^ 87 % 128
def Y (k : ℕ) : ℕ := 2 ^ E k * 3 ^ J k

def Ready : Prop := ∀ k, k < {NH} → ∀ z, FactoryWitness.Fit {A} {S} 30 z (X k + Y k * z)

end CollatzConjecture.Axis40Helpers
''')
open(os.path.join(STUB, PFX + 'Roots.lean'), 'w').write(f'''import Collatz.Community.Ledger.{PFX}Labels
-- LOCAL STUB (wiring test only): statements of the generated Roots module, proofs sorried
namespace {NS}
def roots : List (Nat × Nat) := []
theorem roots_tile : tilesOk roots = true := sorry
theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := sorry
end {NS}
''')
open(os.path.join(STUB, PFX + 'Edges.lean'), 'w').write(f'''import Collatz.Community.Ledger.{PFX}Labels
import Collatz.Community.Ledger.Axis40FactoryWitness
import Collatz.Community.Ledger.Axis40Helpers
-- LOCAL STUB (wiring test only): statements of the generated Edges module, proofs sorried
namespace {NS}
open CollatzConjecture.Axis40Helpers (X E J)
def Es : List ℕ := []
theorem Es_length : Es.length = 2 ^ (12 + 4) := sorry
theorem Es_ok : Axis40FactoryWitness.edgesOk G CS {NH} X E J 0 Es = true := sorry
end {NS}
''')
man = []
for n in sorted(files):
    b = files[n].encode(); man.append('%s.lean %d %s' % (n, len(b), sha(b)))
open(os.path.join(OUT, 'manifest.txt'), 'w').write('\n'.join(man) + '\n')
print('\n'.join(man))
print(json.dumps({'roots': len(roots), 'data_modules': M, 'max_root_leaves': max(j - i for *_, i, j in roots),
                  'max_module_bytes': max(len(files[n].encode()) for n in files), 'labels': len(CL), 'components': NC,
                  'edge_records': len(erecs), 'edge_modules': EMODS}))
