import Collatz.Community.Ledger.Axis40WitnessData001
import Collatz.Community.Ledger.Axis40WitnessData002
import Collatz.Community.Ledger.Axis40WitnessData003
import Collatz.Community.Ledger.Axis40WitnessData004
import Collatz.Community.Ledger.Axis40WitnessData005
import Collatz.Community.Ledger.Axis40WitnessData006
import Collatz.Community.Ledger.Axis40WitnessData007
import Collatz.Community.Ledger.Axis40WitnessData008

/-! # Axis-40 witness shard roots: the 690 roots of the 8 data modules, concatenated in depth-first order.

`roots_tile`: they tile every residue class of `R` (complete and disjoint, from `(0, 0)`).
`all_ok`: every root has an accepted shard. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace CollatzConjecture.Axis40Witness

def roots : List (Nat × Nat) :=
    Axis40WitnessData001.roots ++
    Axis40WitnessData002.roots ++
    Axis40WitnessData003.roots ++
    Axis40WitnessData004.roots ++
    Axis40WitnessData005.roots ++
    Axis40WitnessData006.roots ++
    Axis40WitnessData007.roots ++
    Axis40WitnessData008.roots

theorem roots_tile : tilesOk roots = true := by decide +kernel

/-- Accepted shards for `a` and for `b` give accepted shards for `a ++ b`. -/
theorem roots_ok_append {a b : List (Nat × Nat)} (ha : ∀ p ∈ a, ∃ D, ok G CS p.1 p.2 D = true)
    (hb : ∀ p ∈ b, ∃ D, ok G CS p.1 p.2 D = true) : ∀ p ∈ a ++ b, ∃ D, ok G CS p.1 p.2 D = true :=
  fun p hp => (List.mem_append.1 hp).elim (ha p) (hb p)

theorem roots_length : roots.length = 690 := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := 
  roots_ok_append (roots_ok_append (roots_ok_append (roots_ok_append (roots_ok_append (roots_ok_append (roots_ok_append (Axis40WitnessData001.all_ok) Axis40WitnessData002.all_ok) Axis40WitnessData003.all_ok) Axis40WitnessData004.all_ok) Axis40WitnessData005.all_ok) Axis40WitnessData006.all_ok) Axis40WitnessData007.all_ok) Axis40WitnessData008.all_ok

end CollatzConjecture.Axis40Witness
