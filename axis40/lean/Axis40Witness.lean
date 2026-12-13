import Collatz.Community.Ledger.Axis40WitnessRoots
import Collatz.Community.Ledger.Axis40WitnessEdges
import Collatz.Community.Ledger.Axis40FactoryWitness
import Collatz.Community.Ledger.FactoryWitnessPointwise

/-! # Axis 40: ray 40 and both 3-adic neighbours at the Shield points, original price (DRAFT)

`B z = 5889309568786 + 7044820107264*z` (`S = 2^30*3^8`; ray 40 and its neighbours e = 1, 2 are the three 3-adic thirds).
anton's common forest (axis40.zip, export n-38a5096c2a; 91467 leaves, depth <= 25, 691476 joins),
encoded over `Axis40WitnessChecker`: the edge table (`Es_ok`) over the 34934-label closed table and the 22883 helpers
of anton's landed `Axis40Helpers` (row `k` = line `k+2` of `used_helpers_closed.tsv`), the root tiling and 690 shards. The price is pointwise: `shield_priceAt` on the chart class
`280260370 mod 18345885696`; the helper premise is needed only at Shield points (`supports_of_edges_guarded`). -/

namespace CollatzConjecture.Axis40Witness
open Row314TwoFamilyIndependentFootprints (Shield)

/-- Anchor: label 0 (`T^30(B)`) lies in component 0. -/
theorem G_lab0_comp : labC (lab G 0) = 0 := by decide +kernel

/-- Anchor: label 20 (`T^30(9B-1)`) lies in component 1. -/
theorem G_lab20_comp : labC (lab G 20) = 1 := by decide +kernel

/-- The label table has uniform depth 12 (`2^16` slots). -/
theorem G_dep : Axis40FactoryWitness.treeDep G 12 = true := by decide +kernel

/-- Label 0 is the 30-step normal form of `B`. -/
theorem G_form0 : Axis40FactoryWitness.formEq (iter 30 0 5889309568786 6561) (lab G 0) = true := by decide +kernel

/-- Label 20 is the 30-step normal form of `9B-1`. -/
theorem G_form20 : Axis40FactoryWitness.formEq (iter 30 0 (9 * 5889309568786 - 1) (9 * 6561)) (lab G 20) = true := by
  decide +kernel

/-- **Axis-40 support at the Shield points**, from the helper premise at the Shield points. -/
theorem supports (hR : ∀ k, k < 22883 → ∀ z, Shield (5889309568786 + 7044820107264*z) →
    FactoryWitness.Fit 5889309568786 7044820107264 30 z (Axis40Helpers.X k + 2^(Axis40Helpers.E k) * 3^(Axis40Helpers.J k) * z)) :
    ∀ z, Shield (5889309568786 + 7044820107264*z) → Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old (5889309568786 + 7044820107264*z)
      (Row314PrepaidFrontier.old (5889309568786 + 7044820107264*z)) :=
  Axis40FactoryWitness.supports_of_edges_guarded (Q := fun z => Shield (5889309568786 + 7044820107264*z)) (s := 6561) (v := 30)
    (i1 := 20) (D := 12) G CS roots (FactoryWitness.shield_priceAt fun t => by omega) (by norm_num) (by norm_num)
    G_dep Es_ok Es_length G_form0 G_form20 hR G_lab0_comp G_lab20_comp roots_tile all_ok

/-- `supports` from anton's unguarded helper premise `Axis40Helpers.Ready` (e.g. `Axis40Ready.ready`):
`Ready` holds at every `R`, so in particular at the Shield points; `Y k = 2^(E k) * 3^(J k)` by definition. -/
theorem supports_of_ready (hR : Axis40Helpers.Ready) :
    ∀ z, Shield (5889309568786 + 7044820107264*z) → Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old (5889309568786 + 7044820107264*z)
      (Row314PrepaidFrontier.old (5889309568786 + 7044820107264*z)) :=
  supports fun k hk z _ => by
    have h := hR k hk z
    unfold Axis40Helpers.Y at h
    exact h

end CollatzConjecture.Axis40Witness

#print axioms CollatzConjecture.Axis40Witness.supports
#print axioms CollatzConjecture.Axis40Witness.supports_of_ready
