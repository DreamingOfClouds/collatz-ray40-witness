import Collatz.Community.Ledger.Row314LineNineWitnessRoots
import Collatz.Community.Ledger.Row314LineNineWitnessEdges

/-! # Line (3,7,2) n = 2 mod 9: whole-line support at the original price

`B m = 83382330748690 + 190210142896128*m` (`= 27023769890578 + 2^33*3^8 + 2^30*3^11*m`; n-5527af8e25's open line,
n-0ad55df9a4's `z = 11 mod 27`). From the kernel-checked label edge table (`Es_ok`), the 7507 helpers'
premise `Row314LineNineHelpers.Ready`, the root tiling and the 39 shards (5568 leaves, depth <= 17), with the
buyer price `FactoryWitness.BuyerPrice A S 30` as a hypothesis (to be supplied by the line's price lemma). -/

namespace CollatzConjecture.Row314LineNineWitness
open CollatzConjecture.Ray40Witness

/-- The label obligation, from the edge table and the helper premise. Label 35 is `T^30(9B-1)`. -/
theorem labelsSoundFit_of_ready (hR : Row314LineNineHelpers.Ready) :
    FactoryWitness.LabelsSoundFit 83382330748690 190210142896128 30 35 G :=
  FactoryWitness.labelsSoundFit_of_edges (s := 177147) (v := 30) (D := 10) (by norm_num) (by norm_num) G_dep
    Es_ok Es_length (by decide +kernel) (by decide +kernel) (fun k hk R => hR k hk R)

/-- **Whole-line support** at the original price. -/
theorem supports (hp : FactoryWitness.BuyerPrice 83382330748690 190210142896128 30) (hR : Row314LineNineHelpers.Ready) :
    ∀ m, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old (83382330748690 + 190210142896128 * m)
      (Row314PrepaidFrontier.old (83382330748690 + 190210142896128 * m)) :=
  FactoryWitness.hcert_of_shards_fit G CS roots hp G_lab0_comp G_lab35_comp (labelsSoundFit_of_ready hR)
    roots_tile all_ok

end CollatzConjecture.Row314LineNineWitness

#print axioms CollatzConjecture.Row314LineNineWitness.labelsSoundFit_of_ready
#print axioms CollatzConjecture.Row314LineNineWitness.supports
