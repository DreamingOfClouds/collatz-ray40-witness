import Collatz.Community.Ledger.Ray29KelvinData001
import Collatz.Community.Ledger.Ray29KelvinData002
import Collatz.Community.Ledger.Ray29KelvinData003
import Collatz.Community.Ledger.Ray29KelvinData004
import Collatz.Community.Ledger.Ray29KelvinData005
import Collatz.Community.Ledger.Ray29KelvinData006
import Collatz.Community.Ledger.Ray29KelvinData007
import Collatz.Community.Ledger.Ray29KelvinData008
import Collatz.Community.Ledger.Ray29KelvinData009
import Collatz.Community.Ledger.Ray29KelvinData010
import Collatz.Community.Ledger.Ray29KelvinData011
import Collatz.Community.Ledger.Ray29KelvinData012
import Collatz.Community.Ledger.Ray29KelvinData013
import Collatz.Community.Ledger.Ray29KelvinData014
import Collatz.Community.Ledger.Ray29KelvinData015
import Collatz.Community.Ledger.Ray29KelvinData016
import Collatz.Community.Ledger.Ray29KelvinData017
import Collatz.Community.Ledger.Ray29KelvinData018
import Collatz.Community.Ledger.Ray29KelvinData019
import Collatz.Community.Ledger.Ray29KelvinData020
import Collatz.Community.Ledger.Ray29KelvinData021
import Collatz.Community.Ledger.Ray29KelvinData022
import Collatz.Community.Ledger.Ray29KelvinData023
import Collatz.Community.Ledger.Ray29KelvinData024
import Collatz.Community.Ledger.Ray29KelvinData025
import Collatz.Community.Ledger.Ray29KelvinData026
import Collatz.Community.Ledger.Ray29KelvinData027
import Collatz.Community.Ledger.Ray29KelvinData028
import Collatz.Community.Ledger.Ray29KelvinData029
import Collatz.Community.Ledger.Ray29KelvinData030
import Collatz.Community.Ledger.Ray29KelvinData031
import Collatz.Community.Ledger.Ray29KelvinData032
import Collatz.Community.Ledger.Ray29KelvinData033
import Collatz.Community.Ledger.Ray29KelvinData034
import Collatz.Community.Ledger.Ray29KelvinData035
import Collatz.Community.Ledger.Ray29KelvinData036
import Collatz.Community.Ledger.Ray29KelvinData037
import Collatz.Community.Ledger.Ray29KelvinData038
import Collatz.Community.Ledger.Ray29KelvinData039

/-! # Ray-29 (kelvinleung forest) witness shard roots: the 3432 roots of the 39 data modules, concatenated in depth-first order.

`roots_tile`: they tile every residue class of `R` (complete and disjoint, from `(0, 0)`).
`all_ok`: every root has an accepted shard. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace CollatzConjecture.Ray29Kelvin

def roots : List (Nat × Nat) :=
    Ray29KelvinData001.roots ++
    Ray29KelvinData002.roots ++
    Ray29KelvinData003.roots ++
    Ray29KelvinData004.roots ++
    Ray29KelvinData005.roots ++
    Ray29KelvinData006.roots ++
    Ray29KelvinData007.roots ++
    Ray29KelvinData008.roots ++
    Ray29KelvinData009.roots ++
    Ray29KelvinData010.roots ++
    Ray29KelvinData011.roots ++
    Ray29KelvinData012.roots ++
    Ray29KelvinData013.roots ++
    Ray29KelvinData014.roots ++
    Ray29KelvinData015.roots ++
    Ray29KelvinData016.roots ++
    Ray29KelvinData017.roots ++
    Ray29KelvinData018.roots ++
    Ray29KelvinData019.roots ++
    Ray29KelvinData020.roots ++
    Ray29KelvinData021.roots ++
    Ray29KelvinData022.roots ++
    Ray29KelvinData023.roots ++
    Ray29KelvinData024.roots ++
    Ray29KelvinData025.roots ++
    Ray29KelvinData026.roots ++
    Ray29KelvinData027.roots ++
    Ray29KelvinData028.roots ++
    Ray29KelvinData029.roots ++
    Ray29KelvinData030.roots ++
    Ray29KelvinData031.roots ++
    Ray29KelvinData032.roots ++
    Ray29KelvinData033.roots ++
    Ray29KelvinData034.roots ++
    Ray29KelvinData035.roots ++
    Ray29KelvinData036.roots ++
    Ray29KelvinData037.roots ++
    Ray29KelvinData038.roots ++
    Ray29KelvinData039.roots

theorem roots_tile : tilesOk roots = true := by decide +kernel

theorem roots_length : roots.length = 3432 := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := fun p hp => by
  simp only [roots, List.mem_append] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · exact Ray29KelvinData001.all_ok p h
  · exact Ray29KelvinData002.all_ok p h
  · exact Ray29KelvinData003.all_ok p h
  · exact Ray29KelvinData004.all_ok p h
  · exact Ray29KelvinData005.all_ok p h
  · exact Ray29KelvinData006.all_ok p h
  · exact Ray29KelvinData007.all_ok p h
  · exact Ray29KelvinData008.all_ok p h
  · exact Ray29KelvinData009.all_ok p h
  · exact Ray29KelvinData010.all_ok p h
  · exact Ray29KelvinData011.all_ok p h
  · exact Ray29KelvinData012.all_ok p h
  · exact Ray29KelvinData013.all_ok p h
  · exact Ray29KelvinData014.all_ok p h
  · exact Ray29KelvinData015.all_ok p h
  · exact Ray29KelvinData016.all_ok p h
  · exact Ray29KelvinData017.all_ok p h
  · exact Ray29KelvinData018.all_ok p h
  · exact Ray29KelvinData019.all_ok p h
  · exact Ray29KelvinData020.all_ok p h
  · exact Ray29KelvinData021.all_ok p h
  · exact Ray29KelvinData022.all_ok p h
  · exact Ray29KelvinData023.all_ok p h
  · exact Ray29KelvinData024.all_ok p h
  · exact Ray29KelvinData025.all_ok p h
  · exact Ray29KelvinData026.all_ok p h
  · exact Ray29KelvinData027.all_ok p h
  · exact Ray29KelvinData028.all_ok p h
  · exact Ray29KelvinData029.all_ok p h
  · exact Ray29KelvinData030.all_ok p h
  · exact Ray29KelvinData031.all_ok p h
  · exact Ray29KelvinData032.all_ok p h
  · exact Ray29KelvinData033.all_ok p h
  · exact Ray29KelvinData034.all_ok p h
  · exact Ray29KelvinData035.all_ok p h
  · exact Ray29KelvinData036.all_ok p h
  · exact Ray29KelvinData037.all_ok p h
  · exact Ray29KelvinData038.all_ok p h
  · exact Ray29KelvinData039.all_ok p h

end CollatzConjecture.Ray29Kelvin
