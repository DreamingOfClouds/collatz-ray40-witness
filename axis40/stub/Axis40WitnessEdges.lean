import Collatz.Community.Ledger.Axis40WitnessLabels
import Collatz.Community.Ledger.Axis40FactoryWitness
import Collatz.Community.Ledger.Axis40Helpers
-- LOCAL STUB (wiring test only): statements of the generated Edges module, proofs sorried
namespace CollatzConjecture.Axis40Witness
open CollatzConjecture.Axis40Helpers (X E J)
def Es : List ℕ := []
theorem Es_length : Es.length = 2 ^ (12 + 4) := sorry
theorem Es_ok : Axis40FactoryWitness.edgesOk G CS 22883 X E J 0 Es = true := sorry
end CollatzConjecture.Axis40Witness
