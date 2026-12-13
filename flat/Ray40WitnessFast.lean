import Collatz.Community.Ledger.Row314WitnessBlocks
import Collatz.Community.Ledger.Ray40WitnessLabels

/-! # Ray-40 witness checker on eight-step blocks

`same_block`, `hopB`, `chainB`, `leafB`, `coverB`, `okB` are `same`, `hop`, `chain`, `leaf`, `cover`, `ok`
of `Ray40WitnessChecker` with `iter` replaced by anton's `Row314WitnessBlocks.fast_iter`
(eight shortcut steps per table lookup). The bridge theorems (`okB_eq`, ...) follow from
`fast_iter_eq`, so a shard accepted by `okB` is accepted by `ok`, and the landed soundness
`hcert_of_shards` applies unchanged (`all_ok_of_okB`, `hcert_of_shardsB`). -/

namespace CollatzConjecture.Ray40Witness
open Row314WitnessBlocks (fast_iter fast_iter_eq)

/-- `same`, computed with `fast_iter`. -/
def same_block (d res x y : Nat) : Bool :=
  match fast_iter d res (labA x) (labS x), fast_iter d res (labA y) (labS y) with
  | (a, s), (b, t) => Nat.beq a b && Nat.beq s t

def hopB (d res cur v u : Nat) : Bool := Nat.beq (labC v) cur && same_block d res v u

def chainB (G CS : Tr) (res d : Nat) : Nat → Nat → Nat → Bool
  | 0, _, cur => Nat.beq cur 0
  | n+1, x, cur =>
    hopB d res cur (lab G (cent CS cur % 16384 + x % 2 ^ (cent CS cur / 16384)))
        (lab G (x / 2 ^ (cent CS cur / 16384) % 16384)) &&
      chainB G CS res d n (x / 2 ^ (cent CS cur / 16384) / 16384)
        (labC (lab G (x / 2 ^ (cent CS cur / 16384) % 16384)))

def leafB (G CS : Tr) (res d x : Nat) : Bool := chainB G CS res d (x / 64 % 64) (x / 4096) 1

def coverB (G CS : Tr) : Nat → Nat → Nat → List Nat → Option (List Nat)
  | 0, _, _, _ => none
  | _, _, _, [] => none
  | f+1, dep, res, x :: xs =>
    cond (Nat.beq (x % 64) dep)
      (cond (leafB G CS res dep x) (some xs) none)
      (match coverB G CS f (dep+1) res (x :: xs) with
       | some ys => coverB G CS f (dep+1) (res + 2 ^ dep) ys
       | none => none)

def okB (G CS : Tr) (dep res : Nat) (D : List Nat) : Bool :=
  match coverB G CS 48 dep res D with
  | some [] => true
  | _ => false

/-! ## Bridge -/

theorem same_block_eq (d res x y : Nat) : same_block d res x y = same d res x y := by
  unfold same_block same
  simp only [fast_iter_eq]

theorem hopB_eq (d res cur v u : Nat) : hopB d res cur v u = hop d res cur v u := by
  unfold hopB hop
  rw [same_block_eq]

theorem chainB_eq (G CS : Tr) (res d : Nat) :
    ∀ n x cur, chainB G CS res d n x cur = chain G CS res d n x cur
  | 0, _, _ => rfl
  | n+1, x, cur => by
    simp only [chainB, chain, hopB_eq, chainB_eq G CS res d n]

theorem leafB_eq (G CS : Tr) (res d x : Nat) : leafB G CS res d x = leaf G CS res d x := by
  unfold leafB leaf
  rw [chainB_eq]

theorem coverB_eq (G CS : Tr) :
    ∀ f dep res D, coverB G CS f dep res D = cover G CS f dep res D
  | 0, _, _, _ => rfl
  | _+1, _, _, [] => rfl
  | f+1, dep, res, x :: xs => by
    simp only [coverB, cover, leafB_eq, coverB_eq G CS f]
    rfl

theorem okB_eq (G CS : Tr) (dep res : Nat) (D : List Nat) : okB G CS dep res D = ok G CS dep res D := by
  unfold okB ok
  rw [coverB_eq]
  rfl

theorem ok_of_okB {G CS : Tr} {dep res : Nat} {D : List Nat} (h : okB G CS dep res D = true) :
    ok G CS dep res D = true := by
  rw [← okB_eq]; exact h

/-- The shape `hcert_of_shards` consumes (`hD`), from shards accepted by `okB`. -/
theorem all_ok_of_okB {G CS : Tr} {roots : List (Nat × Nat)}
    (h : ∀ p ∈ roots, ∃ D, okB G CS p.1 p.2 D = true) :
    ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := fun p hp => by
  obtain ⟨D, hD⟩ := h p hp
  exact ⟨D, ok_of_okB hD⟩

/-- `hcert_of_shards` with `okB` shards. -/
theorem hcert_of_shardsB (G CS : Tr) (roots : List (Nat × Nat)) (h0 : labC (lab G 0) = 0)
    (h28 : labC (lab G 28) = 1) (hLS : LabelsSound G) (ht : tilesOk roots = true)
    (hD : ∀ p ∈ roots, ∃ D, okB G CS p.1 p.2 D = true) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (27023769890578 + 21134460321792 * R)
      (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R)) :=
  hcert_of_shards G CS roots h0 h28 hLS ht (all_ok_of_okB hD)

#print axioms okB_eq
#print axioms all_ok_of_okB
#print axioms hcert_of_shardsB

end CollatzConjecture.Ray40Witness
