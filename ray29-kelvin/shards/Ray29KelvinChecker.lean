import Collatz.Basic

/-! # Ray-29 (kelvinleung forest) witness checker (frozen definitions, no theorems)

Data checker for physical ray 29, kelvinleung wallet n-87f52a1ce4/n-d80f4b08fa re-derived by agent KE (15-bit component variant),
`B R = 5004055690642 + 2972033482752*R`. Definitions only; soundness is proved in a separate module.

* `G : Tr`: label table, 16 labels per leaf chunk, 96 bits each. A label `x = c + 2^15*(k + 2^6*a)` is the
  affine form `a + 3^k*R` (`labA`, `labS`) in component `c` (`labC`) of the paid helper forest
  (`T(h) ~ T(9h-1)` for the 26490 helpers). Component 0 contains `T^24(B)`, component 1 contains `T^24(9B-1)`.
* `CS : Tr`: per component `c`, `start + 2^16*w` (16 per chunk, 24 bits each); the labels of `c` are
  `start, start+1, ...` and a collision indexes them with `w` bits.
* `iter n r a s`: `n` shortcut steps of the value `a + s*(r + 2^n*R')`; the result `(a', s')` has value `a' + s'*R'`.
* Leaf record `d + 2^6*(n + 2^6*x)`: `n` collisions read from `x`, starting at `cur = 1`: `v = start(cur) + x mod 2^w`,
  then `u` (16 bits); require `labC v = cur` and equal `iter d res` images of the forms of `v` and `u`; then
  `cur := labC u`. The leaf passes when `cur = 0` at the end.
* `cover`: leaf records in depth-first order (bit 0 first) tile all residues below the node `(dep, res)`.
* `ok G CS dep res D`: the shard `D` tiles the root `(dep, res)` exactly.
* `tilesOk S`: the shard roots `S` (pairs `(dep, res)`, depth-first order) tile all residues from `(0, 0)`. -/

namespace CollatzConjecture.Ray29Kelvin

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

end CollatzConjecture.Ray29Kelvin
