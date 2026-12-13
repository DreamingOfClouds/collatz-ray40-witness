import Collatz.Community.Ledger.Ray40WitnessData001
import Collatz.Community.Ledger.Ray40WitnessData002
import Collatz.Community.Ledger.Ray40WitnessData003
import Collatz.Community.Ledger.Ray40WitnessFlatData004
import Collatz.Community.Ledger.Ray40WitnessFlatData005
import Collatz.Community.Ledger.Ray40WitnessFlatData006
import Collatz.Community.Ledger.Ray40WitnessFlatData007
import Collatz.Community.Ledger.Ray40WitnessFlatData008
import Collatz.Community.Ledger.Ray40WitnessFlatData009
import Collatz.Community.Ledger.Ray40WitnessFlatData010
import Collatz.Community.Ledger.Ray40WitnessFlatData011
import Collatz.Community.Ledger.Ray40WitnessFlatData012
import Collatz.Community.Ledger.Ray40WitnessFlatData013
import Collatz.Community.Ledger.Ray40WitnessFlatData014
import Collatz.Community.Ledger.Ray40WitnessFlatData015
import Collatz.Community.Ledger.Ray40WitnessFlatData016
import Collatz.Community.Ledger.Ray40WitnessFlatData017
import Collatz.Community.Ledger.Ray40WitnessFlatData018
import Collatz.Community.Ledger.Ray40WitnessFlatData019
import Collatz.Community.Ledger.Ray40WitnessFlatData020
import Collatz.Community.Ledger.Ray40WitnessFlatData021
import Collatz.Community.Ledger.Ray40WitnessFlatData022
import Collatz.Community.Ledger.Ray40WitnessFlatData023
import Collatz.Community.Ledger.Ray40WitnessFlatData024
import Collatz.Community.Ledger.Ray40WitnessFlatData025
import Collatz.Community.Ledger.Ray40WitnessFlatData026
import Collatz.Community.Ledger.Ray40WitnessFlatData027
import Collatz.Community.Ledger.Ray40WitnessFlatData028
import Collatz.Community.Ledger.Ray40WitnessFlatData029
import Collatz.Community.Ledger.Ray40WitnessFlatData030
import Collatz.Community.Ledger.Ray40WitnessFlatData031
import Collatz.Community.Ledger.Ray40WitnessFlatData032
import Collatz.Community.Ledger.Ray40WitnessFlatData033
import Collatz.Community.Ledger.Ray40WitnessFlatData034
import Collatz.Community.Ledger.Ray40WitnessFlatData035
import Collatz.Community.Ledger.Ray40WitnessFlatData036
import Collatz.Community.Ledger.Ray40WitnessFlatData037
import Collatz.Community.Ledger.Ray40WitnessFlatData038
import Collatz.Community.Ledger.Ray40WitnessFlatData039
import Collatz.Community.Ledger.Ray40WitnessFlatData040
import Collatz.Community.Ledger.Ray40WitnessFlatData041
import Collatz.Community.Ledger.Ray40WitnessFlatData042
import Collatz.Community.Ledger.Ray40WitnessFlatData043
import Collatz.Community.Ledger.Ray40WitnessFlatData044
import Collatz.Community.Ledger.Ray40WitnessFlatData045
import Collatz.Community.Ledger.Ray40WitnessFlatData046
import Collatz.Community.Ledger.Ray40WitnessFlatData047
import Collatz.Community.Ledger.Ray40WitnessFlatData048
import Collatz.Community.Ledger.Ray40WitnessFlatData049
import Collatz.Community.Ledger.Ray40WitnessFlatData050
import Collatz.Community.Ledger.Ray40WitnessFlatData051
import Collatz.Community.Ledger.Ray40WitnessFlatData052
import Collatz.Community.Ledger.Ray40WitnessFlatData053
import Collatz.Community.Ledger.Ray40WitnessFlatData054
import Collatz.Community.Ledger.Ray40WitnessFlatData055
import Collatz.Community.Ledger.Ray40WitnessFlatData056
import Collatz.Community.Ledger.Ray40WitnessFlatData057
import Collatz.Community.Ledger.Ray40WitnessFlatData058
import Collatz.Community.Ledger.Ray40WitnessFlatData059
import Collatz.Community.Ledger.Ray40WitnessFlatData060
import Collatz.Community.Ledger.Ray40WitnessFlatData061
import Collatz.Community.Ledger.Ray40WitnessFlatData062
import Collatz.Community.Ledger.Ray40WitnessFlatData063
import Collatz.Community.Ledger.Ray40WitnessFlatData064
import Collatz.Community.Ledger.Ray40WitnessFlatData065
import Collatz.Community.Ledger.Ray40WitnessFlatData066
import Collatz.Community.Ledger.Ray40WitnessFlatData067
import Collatz.Community.Ledger.Ray40WitnessFlatData068
import Collatz.Community.Ledger.Ray40WitnessFlatData069
import Collatz.Community.Ledger.Ray40WitnessFlatData070
import Collatz.Community.Ledger.Ray40WitnessFlatData071
import Collatz.Community.Ledger.Ray40WitnessFlatData072

/-! # Ray-40 witness shard roots: the 9820 roots of the 72 data modules, concatenated in depth-first order.

`roots_tile`: they tile every residue class of `R` (complete and disjoint, from `(0, 0)`).
`all_ok`: every root has an accepted shard. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
namespace CollatzConjecture.Ray40Witness

def roots : List (Nat × Nat) :=
    Ray40WitnessData001.roots ++
    Ray40WitnessData002.roots ++
    Ray40WitnessData003.roots ++
    Ray40WitnessFlatData004.roots ++
    Ray40WitnessFlatData005.roots ++
    Ray40WitnessFlatData006.roots ++
    Ray40WitnessFlatData007.roots ++
    Ray40WitnessFlatData008.roots ++
    Ray40WitnessFlatData009.roots ++
    Ray40WitnessFlatData010.roots ++
    Ray40WitnessFlatData011.roots ++
    Ray40WitnessFlatData012.roots ++
    Ray40WitnessFlatData013.roots ++
    Ray40WitnessFlatData014.roots ++
    Ray40WitnessFlatData015.roots ++
    Ray40WitnessFlatData016.roots ++
    Ray40WitnessFlatData017.roots ++
    Ray40WitnessFlatData018.roots ++
    Ray40WitnessFlatData019.roots ++
    Ray40WitnessFlatData020.roots ++
    Ray40WitnessFlatData021.roots ++
    Ray40WitnessFlatData022.roots ++
    Ray40WitnessFlatData023.roots ++
    Ray40WitnessFlatData024.roots ++
    Ray40WitnessFlatData025.roots ++
    Ray40WitnessFlatData026.roots ++
    Ray40WitnessFlatData027.roots ++
    Ray40WitnessFlatData028.roots ++
    Ray40WitnessFlatData029.roots ++
    Ray40WitnessFlatData030.roots ++
    Ray40WitnessFlatData031.roots ++
    Ray40WitnessFlatData032.roots ++
    Ray40WitnessFlatData033.roots ++
    Ray40WitnessFlatData034.roots ++
    Ray40WitnessFlatData035.roots ++
    Ray40WitnessFlatData036.roots ++
    Ray40WitnessFlatData037.roots ++
    Ray40WitnessFlatData038.roots ++
    Ray40WitnessFlatData039.roots ++
    Ray40WitnessFlatData040.roots ++
    Ray40WitnessFlatData041.roots ++
    Ray40WitnessFlatData042.roots ++
    Ray40WitnessFlatData043.roots ++
    Ray40WitnessFlatData044.roots ++
    Ray40WitnessFlatData045.roots ++
    Ray40WitnessFlatData046.roots ++
    Ray40WitnessFlatData047.roots ++
    Ray40WitnessFlatData048.roots ++
    Ray40WitnessFlatData049.roots ++
    Ray40WitnessFlatData050.roots ++
    Ray40WitnessFlatData051.roots ++
    Ray40WitnessFlatData052.roots ++
    Ray40WitnessFlatData053.roots ++
    Ray40WitnessFlatData054.roots ++
    Ray40WitnessFlatData055.roots ++
    Ray40WitnessFlatData056.roots ++
    Ray40WitnessFlatData057.roots ++
    Ray40WitnessFlatData058.roots ++
    Ray40WitnessFlatData059.roots ++
    Ray40WitnessFlatData060.roots ++
    Ray40WitnessFlatData061.roots ++
    Ray40WitnessFlatData062.roots ++
    Ray40WitnessFlatData063.roots ++
    Ray40WitnessFlatData064.roots ++
    Ray40WitnessFlatData065.roots ++
    Ray40WitnessFlatData066.roots ++
    Ray40WitnessFlatData067.roots ++
    Ray40WitnessFlatData068.roots ++
    Ray40WitnessFlatData069.roots ++
    Ray40WitnessFlatData070.roots ++
    Ray40WitnessFlatData071.roots ++
    Ray40WitnessFlatData072.roots

theorem roots_tile : tilesOk roots = true := by decide +kernel

theorem roots_length : roots.length = 9820 := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := fun p hp => by
  simp only [roots, List.mem_append] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · exact Ray40WitnessData001.all_ok p h
  · exact Ray40WitnessData002.all_ok p h
  · exact Ray40WitnessData003.all_ok p h
  · exact Ray40WitnessFlatData004.all_ok p h
  · exact Ray40WitnessFlatData005.all_ok p h
  · exact Ray40WitnessFlatData006.all_ok p h
  · exact Ray40WitnessFlatData007.all_ok p h
  · exact Ray40WitnessFlatData008.all_ok p h
  · exact Ray40WitnessFlatData009.all_ok p h
  · exact Ray40WitnessFlatData010.all_ok p h
  · exact Ray40WitnessFlatData011.all_ok p h
  · exact Ray40WitnessFlatData012.all_ok p h
  · exact Ray40WitnessFlatData013.all_ok p h
  · exact Ray40WitnessFlatData014.all_ok p h
  · exact Ray40WitnessFlatData015.all_ok p h
  · exact Ray40WitnessFlatData016.all_ok p h
  · exact Ray40WitnessFlatData017.all_ok p h
  · exact Ray40WitnessFlatData018.all_ok p h
  · exact Ray40WitnessFlatData019.all_ok p h
  · exact Ray40WitnessFlatData020.all_ok p h
  · exact Ray40WitnessFlatData021.all_ok p h
  · exact Ray40WitnessFlatData022.all_ok p h
  · exact Ray40WitnessFlatData023.all_ok p h
  · exact Ray40WitnessFlatData024.all_ok p h
  · exact Ray40WitnessFlatData025.all_ok p h
  · exact Ray40WitnessFlatData026.all_ok p h
  · exact Ray40WitnessFlatData027.all_ok p h
  · exact Ray40WitnessFlatData028.all_ok p h
  · exact Ray40WitnessFlatData029.all_ok p h
  · exact Ray40WitnessFlatData030.all_ok p h
  · exact Ray40WitnessFlatData031.all_ok p h
  · exact Ray40WitnessFlatData032.all_ok p h
  · exact Ray40WitnessFlatData033.all_ok p h
  · exact Ray40WitnessFlatData034.all_ok p h
  · exact Ray40WitnessFlatData035.all_ok p h
  · exact Ray40WitnessFlatData036.all_ok p h
  · exact Ray40WitnessFlatData037.all_ok p h
  · exact Ray40WitnessFlatData038.all_ok p h
  · exact Ray40WitnessFlatData039.all_ok p h
  · exact Ray40WitnessFlatData040.all_ok p h
  · exact Ray40WitnessFlatData041.all_ok p h
  · exact Ray40WitnessFlatData042.all_ok p h
  · exact Ray40WitnessFlatData043.all_ok p h
  · exact Ray40WitnessFlatData044.all_ok p h
  · exact Ray40WitnessFlatData045.all_ok p h
  · exact Ray40WitnessFlatData046.all_ok p h
  · exact Ray40WitnessFlatData047.all_ok p h
  · exact Ray40WitnessFlatData048.all_ok p h
  · exact Ray40WitnessFlatData049.all_ok p h
  · exact Ray40WitnessFlatData050.all_ok p h
  · exact Ray40WitnessFlatData051.all_ok p h
  · exact Ray40WitnessFlatData052.all_ok p h
  · exact Ray40WitnessFlatData053.all_ok p h
  · exact Ray40WitnessFlatData054.all_ok p h
  · exact Ray40WitnessFlatData055.all_ok p h
  · exact Ray40WitnessFlatData056.all_ok p h
  · exact Ray40WitnessFlatData057.all_ok p h
  · exact Ray40WitnessFlatData058.all_ok p h
  · exact Ray40WitnessFlatData059.all_ok p h
  · exact Ray40WitnessFlatData060.all_ok p h
  · exact Ray40WitnessFlatData061.all_ok p h
  · exact Ray40WitnessFlatData062.all_ok p h
  · exact Ray40WitnessFlatData063.all_ok p h
  · exact Ray40WitnessFlatData064.all_ok p h
  · exact Ray40WitnessFlatData065.all_ok p h
  · exact Ray40WitnessFlatData066.all_ok p h
  · exact Ray40WitnessFlatData067.all_ok p h
  · exact Ray40WitnessFlatData068.all_ok p h
  · exact Ray40WitnessFlatData069.all_ok p h
  · exact Ray40WitnessFlatData070.all_ok p h
  · exact Ray40WitnessFlatData071.all_ok p h
  · exact Ray40WitnessFlatData072.all_ok p h

end CollatzConjecture.Ray40Witness
