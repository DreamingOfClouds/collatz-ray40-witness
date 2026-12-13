import Collatz.Community.Ledger.Axis40WitnessEdges1
import Collatz.Community.Ledger.Axis40WitnessEdges2

/-! # Axis-40 label edge table: all `2^16` records (`Es_ok`, `Es_length`). -/

namespace CollatzConjecture.Axis40Witness
open CollatzConjecture.Axis40FactoryWitness (edgesOk edgesOk_append)
open CollatzConjecture.Axis40Helpers (X E J)

/-- All records. -/
def Es : List ℕ := Es1 ++ (Es2)

theorem Es_length : Es.length = 2 ^ (12 + 4) := by
  simp only [Es, List.length_append, Es1_length, Es2_length]
  norm_num

theorem Es_ok : edgesOk G CS 22883 X E J 0 Es = true :=
  edgesOk_append _ _ 0 32768 (by rw [Es1_length]) Es1_ok (Es2_ok)

end CollatzConjecture.Axis40Witness
