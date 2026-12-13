# kelvin29/src/shardgen_k15.py (agent KE): r29full/shardgen_r29v2.py with the component field widened 14 -> 15 bits (x = c + 2^15*(k + 2^6*a), a 75 bits).
# r29full/shardgen_r29v2.py (agent R29): factory/shardgen.py with anton's 96-bit layout: label x = c + 2^14*(k + 2^6*a)
# (c 14 bits, k 6 bits, a 76 bits), CS entry start + 2^16*w (24 bits), label index 16 bits; Labels module sets maxRecDepth 100000. Everything else frozen.
# agent T: frozen ray-40 witness checker, label table, data shards, roots. Python sim of the exact Lean semantics.
# usage: gen5.py checker OUT | labels LABELS OUT | shards LABELS LEAVES_RD WFULL LIMIT OUTDIR
import sys
import json, os
PRM = json.load(open(os.environ['FX_PARAMS']))
B0, B1 = PRM['A'], PRM['S']
PFX, TITLE, POOLDESC, R1, E = PRM['PFX'], PRM['TITLE'], PRM['POOLDESC'], PRM['R1'], PRM['E']
NS = "CollatzConjecture." + PFX
CH, W, CW = 16, 96, 24

CHECKER = r'''import Collatz.Basic

/-! # Ray-40 witness checker (frozen definitions, no theorems)

Data checker for part lean-55665fb21bb7 (note n-701f926494): physical ray 40,
`B R = 27023769890578 + 21134460321792*R`. Definitions only; soundness is proved in a separate module.

* `G : Tr`: label table, 16 labels per leaf chunk, 96 bits each. A label `x = c + 2^15*(k + 2^6*a)` is the
  affine form `a + 3^k*R` (`labA`, `labS`) in component `c` (`labC`) of the paid helper forest
  (`T(h) ~ T(9h-1)` for the 5135 helpers). Component 0 contains `T^30(B)`, component 1 contains `T^30(9B-1)`.
* `CS : Tr`: per component `c`, `start + 2^16*w` (16 per chunk, 24 bits each); the labels of `c` are
  `start, start+1, ...` and a collision indexes them with `w` bits.
* `iter n r a s`: `n` shortcut steps of the value `a + s*(r + 2^n*R')`; the result `(a', s')` has value `a' + s'*R'`.
* Leaf record `d + 2^6*(n + 2^6*x)`: `n` collisions read from `x`, starting at `cur = 1`: `v = start(cur) + x mod 2^w`,
  then `u` (16 bits); require `labC v = cur` and equal `iter d res` images of the forms of `v` and `u`; then
  `cur := labC u`. The leaf passes when `cur = 0` at the end.
* `cover`: leaf records in depth-first order (bit 0 first) tile all residues below the node `(dep, res)`.
* `ok G CS dep res D`: the shard `D` tiles the root `(dep, res)` exactly.
* `tilesOk S`: the shard roots `S` (pairs `(dep, res)`, depth-first order) tile all residues from `(0, 0)`. -/

namespace CollatzConjecture.Ray40Witness

/-- A binary lookup tree, routed by the low bit of the index. -/
inductive Tr where
  | L (x : Nat)
  | N (a b : Tr)

def Tr.get : Tr → Nat → Nat
  | .L x, _ => x
  | .N a b, i => cond (Nat.beq (i % 2) 0) (a.get (i / 2)) (b.get (i / 2))

/-- Label `i` of the table. -/
def lab (G : Tr) (i : Nat) : Nat := G.get (i / 16) / 2 ^ (96 * (i % 16)) % 2 ^ 96

def labC (x : Nat) : Nat := x % 32768
def labS (x : Nat) : Nat := 3 ^ (x / 32768 % 64)
def labA (x : Nat) : Nat := x / 2097152

/-- Component entry `start + 2^16*w`. -/
def cent (CS : Tr) (c : Nat) : Nat := CS.get (c / 16) / 2 ^ (24 * (c % 16)) % 2 ^ 24

/-- `n` shortcut steps on the class `R = r + 2^n*R'` of the form `a + s*R`. -/
def iter : Nat → Nat → Nat → Nat → Nat × Nat
  | 0, _, a, s => (a, s)
  | n+1, r, a, s =>
    cond (Nat.beq ((a + r % 2 * s) % 2) 1)
      (iter n (r / 2) ((3 * (a + r % 2 * s) + 1) / 2) (3 * s))
      (iter n (r / 2) ((a + r % 2 * s) / 2) s)

/-- The labels `x`, `y` have the same form after `d` steps on the class `res mod 2^d`. -/
def same (d res x y : Nat) : Bool :=
  match iter d res (labA x) (labS x), iter d res (labA y) (labS y) with
  | (a, s), (b, t) => Nat.beq a b && Nat.beq s t

/-- One collision: `v`, `u` given as labels. -/
def hop (d res cur v u : Nat) : Bool := Nat.beq (labC v) cur && same d res v u

def chain (G CS : Tr) (res d : Nat) : Nat → Nat → Nat → Bool
  | 0, _, cur => Nat.beq cur 0
  | n+1, x, cur =>
    hop d res cur (lab G (cent CS cur % 65536 + x % 2 ^ (cent CS cur / 65536)))
        (lab G (x / 2 ^ (cent CS cur / 65536) % 65536)) &&
      chain G CS res d n (x / 2 ^ (cent CS cur / 65536) / 65536)
        (labC (lab G (x / 2 ^ (cent CS cur / 65536) % 65536)))

/-- Leaf record check at depth `d`, residue `res`. -/
def leaf (G CS : Tr) (res d x : Nat) : Bool := chain G CS res d (x / 64 % 64) (x / 4096) 1

def cover (G CS : Tr) : Nat → Nat → Nat → List Nat → Option (List Nat)
  | 0, _, _, _ => none
  | _, _, _, [] => none
  | f+1, dep, res, x :: xs =>
    cond (Nat.beq (x % 64) dep)
      (cond (leaf G CS res dep x) (some xs) none)
      (match cover G CS f (dep+1) res (x :: xs) with
       | some ys => cover G CS f (dep+1) (res + 2 ^ dep) ys
       | none => none)

def ok (G CS : Tr) (dep res : Nat) (D : List Nat) : Bool :=
  match cover G CS 48 dep res D with
  | some [] => true
  | _ => false

def tiles : Nat → Nat → Nat → List (Nat × Nat) → Option (List (Nat × Nat))
  | 0, _, _, _ => none
  | _, _, _, [] => none
  | f+1, dep, res, p :: ps =>
    cond (Nat.beq p.1 dep && Nat.beq p.2 res) (some ps)
      (match tiles f (dep+1) res (p :: ps) with
       | some qs => tiles f (dep+1) (res + 2 ^ dep) qs
       | none => none)

def tilesOk (S : List (Nat × Nat)) : Bool :=
  match tiles 48 0 0 S with
  | some [] => true
  | _ => false

end CollatzConjecture.Ray40Witness
'''
CHECKER = (CHECKER.replace("Ray-40 witness checker", TITLE + " witness checker")
  .replace("part lean-55665fb21bb7 (note n-701f926494): physical ray 40,\n`B R = 27023769890578 + 21134460321792*R`",
           PRM["DESC"] + ",\n`B R = %d + %d*R`" % (B0, B1))
  .replace("for the 5135 helpers", "for the %d helpers" % PRM["NH"]).replace("T^30(", "T^%d(" % E)
  .replace("CollatzConjecture.Ray40Witness", NS))

def read_labels(f):
    L = [tuple(map(int, l.split())) for l in open(f).read().split('\n')[1:] if l]
    cs = [c for _, _, c in L]
    assert cs == sorted(cs) and cs[0] == 0 and all(cs[i+1]-cs[i] in (0, 1) for i in range(len(cs)-1))
    start, size = {}, {}
    for i, c in enumerate(cs):
        start.setdefault(c, i); size[c] = size.get(c, 0)+1
    NC = len(start)
    wid = {c: (size[c]-1).bit_length() for c in range(NC)}
    tab = []
    for a, k, c in L:
        assert a < 2**75 and k < 64 and c < 32768
        tab.append(c + 32768*(k + 64*a))
    assert all(x < 2**W for x in tab)
    cent = [start[c] + 65536*wid[c] for c in range(NC)]
    assert all(x < 2**CW for x in cent) and len(L) < 65536
    return L, tab, cent, start, size, wid

def mktree(entries, per, bits, pad=None):
    nch = (len(entries)+per-1)//per
    D = max(1, (nch-1).bit_length())
    if pad is not None: entries = list(entries) + [pad]*((1 << D)*per - len(entries))
    chunks = [sum(entries[c*per+j] << (bits*j) for j in range(per) if c*per+j < len(entries)) for c in range(1 << D)]
    def tree(idx, depth):
        if depth == D: return f"L 0x{chunks[idx]:x}" if chunks[idx] else "L 0"
        return f"N ({tree(idx, depth+1)}) ({tree(idx+(1 << depth), depth+1)})"
    return tree(0, 0), chunks, D

class Sim:
    def __init__(self, tab, cent):
        self.tabn = len(tab); _, self.gch, self.gD = mktree(tab, CH, W, tab[0]); _, self.cch, self.cD = mktree(cent, CH, CW)
    @staticmethod
    def tget(chunks, D, i):  # LSB routing, D levels
        idx = 0
        for lev in range(D):
            idx += (i % 2) << lev; i //= 2
        return chunks[idx]
    def lab(self, i): return self.tget(self.gch, self.gD, i//16) >> (96*(i % 16)) & (2**96-1)
    def cent(self, c): return self.tget(self.cch, self.cD, c//16) >> (24*(c % 16)) & (2**24-1)

def it(n, r, a, s):
    for _ in range(n):
        a2 = a+(r % 2)*s
        if a2 % 2 == 1: a, s = (3*a2+1)//2, 3*s
        else: a = a2//2
        r //= 2
    return a, s

def form(x): return x//2097152, 3**(x//32768 % 64)

def sim_leaf(S, res, d, x):
    n = x//64 % 64; x //= 4096; cur = 1
    for _ in range(n):
        e = S.cent(cur); w = e//65536
        v = S.lab(e % 65536 + x % 2**w); u = S.lab(x//2**w % 65536)
        if v % 32768 != cur or it(d, res, *form(v)) != it(d, res, *form(u)): return False
        cur = u % 32768; x = x//2**w//65536
    return cur == 0

def sim_cover(S, f, dep, res, xs, i):
    # returns new index or None (iterative over list via index)
    if f == 0 or i >= len(xs): return None
    x = xs[i]
    if x % 64 == dep: return i+1 if sim_leaf(S, res, dep, x) else None
    j = sim_cover(S, f-1, dep+1, res, xs, i)
    return None if j is None else sim_cover(S, f-1, dep+1, res+2**dep, xs, j)

def sim_tiles(f, dep, res, ps, i):
    if f == 0 or i >= len(ps): return None
    if ps[i] == (dep, res): return i+1
    j = sim_tiles(f-1, dep+1, res, ps, i)
    return None if j is None else sim_tiles(f-1, dep+1, res+2**dep, ps, j)

mode = sys.argv[1]
sys.setrecursionlimit(100000)
if mode == 'checker':
    open(sys.argv[2], 'w').write(CHECKER); print("checker chars", len(CHECKER))
elif mode == 'labels':
    L, tab, cent, start, size, wid = read_labels(sys.argv[2])
    gt, _, _ = mktree(tab, CH, W, tab[0]); ct, _, _ = mktree(cent, CH, CW)
    S = Sim(tab, cent)
    assert all(S.lab(i) == tab[i] for i in range(len(tab))) and all(S.cent(c) == cent[c] for c in range(len(cent)))
    if S.gD >= 12: assert all(S.lab(i) == tab[0] for i in range(len(tab), 1 << 16))
    else: assert all(S.lab(i) in set(tab) for i in range(1 << 16))  # small table: indices wrap onto genuine labels
    WRAPTXT = ('Every slot past the last label repeats label 0,\nso every index reads a genuine label.' if S.gD >= 12 else
               'Indices past the table wrap around onto its slots (slots past the last label repeat label 0),\nso every index reads a genuine label.')
    txt = f'''import Collatz.Community.Ledger.{PFX}Checker

/-! # {TITLE} witness label table (data only)

{len(tab)} labels (sorted by component, components contiguous) and the {len(cent)} component entries for
`{NS}`. Label `i` is `lab G i = c + 2^15*(k + 2^6*a)`: the form `a + 3^k*R`, the shortcut normalisation
(all forced even-slope steps) of `B`, `9B-1`, a helper `h` or `9h-1` of the {POOLDESC},
component `c` of the forest `T(h) ~ T(9h-1)`. {WRAPTXT} Label 0 = `T^{E}(B)` (component 0), label {R1} = `T^{E}(9B-1)` (component 1).
`cent CS c = start + 2^16*w`. -/

set_option maxRecDepth 100000

namespace {NS}

open Tr in
/-- The label table. -/
def G : Tr := {gt}

open Tr in
/-- The component entries. -/
def CS : Tr := {ct}

end {NS}
'''
    open(sys.argv[3], 'w').write(txt); print("labels chars", len(txt))
elif mode == 'shards':
    labf, lrd, wfull, LIMIT, outdir = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
    MODLIM = int(sys.argv[7]) if len(sys.argv) > 7 else LIMIT
    L, tab, cent, start, size, wid = read_labels(labf)
    comp = [c for _, _, c in L]
    S = Sim(tab, cent)
    LV = [tuple(map(int, l.split())) for l in open(lrd)]
    recs = []; li = -1; ch = None
    def flush():
        res, d = LV[len(recs)]
        assert (res, d) == leafkey, (res, d, leafkey)
        x = 0; pos = 0; cur = 1
        for (u, v) in ch:
            assert comp[v] == cur
            j = v-start[cur]; assert 0 <= j < size[cur] and j < 2**wid[cur]
            x |= j << pos; pos += wid[cur]; x |= u << pos; pos += 16; cur = comp[u]
        assert cur == 0 and len(ch) < 64 and d < 64
        recs.append(d + 64*(len(ch) + 64*x))
    leafkey = None
    for l in open(wfull):
        p = l.split()
        if p[0] == 'L':
            if leafkey is not None: flush()
            leafkey = (int(p[1]), int(p[2])); ch = []
        else: ch.append((int(p[1]), int(p[2])))
    flush()
    assert len(recs) == len(LV)
    # node ranges over the DFS leaf list
    roots = []
    def node(dep, res, i):  # returns end index; leaves i..end-1 lie under (dep,res)
        if LV[i][1] == dep: return i+1
        j = node(dep+1, res, i); return node(dep+1, res+2**dep, j)
    def split(dep, res, i):
        j = node(dep, res, i)
        if j-i <= LIMIT: roots.append((dep, res, i, j)); return j
        k = split(dep+1, res, i); return split(dep+1, res+2**dep, k)
    assert split(0, 0, 0) == len(recs)
    assert sim_tiles(48, 0, 0, [(d, r) for d, r, _, _ in roots], 0) == len(roots)
    import hashlib, os
    for gi, (dep, res, i, j) in enumerate(roots, 1):
        assert sim_cover(S, 48, dep, res, recs[i:j], 0) == j-i, gi
    bodies = {gi: ", ".join(f"0x{r:x}" for r in recs[i:j]) for gi, (dep, res, i, j) in enumerate(roots, 1)}
    mods = []; curm = []; tot = 0
    for gi, r in enumerate(roots, 1):
        n = len(bodies[gi])
        if curm and tot+n > MODLIM: mods.append(curm); curm = []; tot = 0
        curm.append((gi,)+r); tot += n
    mods.append(curm)
    man = []
    for n, mod in enumerate(mods, 1):
        name = f"{PFX}Data{n:03d}"
        parts = []
        for gi, dep, res, i, j in mod:
            parts.append(f"/-- Root {gi}: `R mod 2^{dep} = {res}`, {j-i} leaves. -/\ndef D{gi} : List Nat := [{bodies[gi]}]\n\n"
                         f"theorem shard{gi} : ok G CS {dep} {res} D{gi} = true := by decide +kernel\n")
        nl = sum(j-i for _, _, _, i, j in mod)
        rl = ", ".join(f"({dep}, {res})" for _, dep, res, _, _ in mod)
        term = "nil_ok"
        for gi, dep, res, i, j in reversed(mod): term = f"cons_ok D{gi} shard{gi} ({term})" if term != "nil_ok" else f"cons_ok D{gi} shard{gi} nil_ok"
        txt = f'''import Collatz.Community.Ledger.{PFX}Labels

/-! # {TITLE} witness data, module {n} of {len(mods)}: roots {mod[0][0]}..{mod[-1][0]} of {len(roots)}, {nl} leaves (data only)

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
        fn = os.path.join(outdir, name+".lean"); open(fn, 'w').write(txt)
        man.append(f"{n:03d} roots {mod[0][0]}-{mod[-1][0]} first ({mod[0][1]},{mod[0][2]}) leaves {nl} chars {len(txt.encode())} {hashlib.sha256(txt.encode()).hexdigest()}")
    open(os.path.join(outdir, "manifest.txt"), 'w').write("\n".join(man)+"\n")
    M = len(mods)
    imps = "\n".join(f"import Collatz.Community.Ledger.{PFX}Data{n:03d}" for n in range(1, M+1))
    cat = " ++\n    ".join(f"{PFX}Data{n:03d}.roots" for n in range(1, M+1))
    allp = "fun p hp => by\n  simp only [roots, List.mem_append] at hp\n  rcases hp with " + " | ".join("h" for _ in range(M)) + "\n" + \
        "\n".join(f"  · exact {PFX}Data{n:03d}.all_ok p h" for n in range(1, M+1))
    rt = f'''{imps}

/-! # {TITLE} witness shard roots: the {len(roots)} roots of the {M} data modules, concatenated in depth-first order.

`roots_tile`: they tile every residue class of `R` (complete and disjoint, from `(0, 0)`).
`all_ok`: every root has an accepted shard. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace {NS}

def roots : List (Nat × Nat) :=
    {cat}

theorem roots_tile : tilesOk roots = true := by decide +kernel

theorem roots_length : roots.length = {len(roots)} := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := {allp}

end {NS}
'''
    open(os.path.join(outdir, f"{PFX}Roots.lean"), 'w').write(rt)
    sz = [j-i for _, _, i, j in roots]
    print("roots", len(roots), "modules", len(mods), "max root leaves", max(sz), "min", min(sz), "max chars", max(int(m.split()[8]) for m in man))
    # negative control on shard 1
    D = list(recs[roots[0][2]:roots[0][3]]); m = len(D)//2; D[m] ^= (1 << (4096).bit_length()+3)
    print("neg control passes?", sim_cover(S, 48, roots[0][0], roots[0][1], D, 0) == len(D))
