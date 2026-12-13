import Collatz.Community.Ledger.Ray40WitnessData001
import Collatz.Community.Ledger.Ray40WitnessData002
import Collatz.Community.Ledger.Ray40WitnessData003
import Collatz.Community.Ledger.Ray40WitnessFastData004
import Collatz.Community.Ledger.Ray40WitnessFastData005
import Collatz.Community.Ledger.Ray40WitnessFastData006
import Collatz.Community.Ledger.Ray40WitnessFastData007
import Collatz.Community.Ledger.Ray40WitnessFastData008
import Collatz.Community.Ledger.Ray40WitnessFastData009
import Collatz.Community.Ledger.Ray40WitnessFastData010
import Collatz.Community.Ledger.Ray40WitnessFastData011
import Collatz.Community.Ledger.Ray40WitnessFastData012
import Collatz.Community.Ledger.Ray40WitnessFastData013
import Collatz.Community.Ledger.Ray40WitnessFastData014
import Collatz.Community.Ledger.Ray40WitnessFastData015
import Collatz.Community.Ledger.Ray40WitnessFastData016
import Collatz.Community.Ledger.Ray40WitnessFastData017
import Collatz.Community.Ledger.Ray40WitnessFastData018
import Collatz.Community.Ledger.Ray40WitnessFastData019
import Collatz.Community.Ledger.Ray40WitnessFastData020
import Collatz.Community.Ledger.Ray40WitnessFastData021
import Collatz.Community.Ledger.Ray40WitnessFastData022
import Collatz.Community.Ledger.Ray40WitnessFastData023
import Collatz.Community.Ledger.Ray40WitnessFastData024
import Collatz.Community.Ledger.Ray40WitnessFastData025
import Collatz.Community.Ledger.Ray40WitnessFastData026
import Collatz.Community.Ledger.Ray40WitnessFastData027
import Collatz.Community.Ledger.Ray40WitnessFastData028
import Collatz.Community.Ledger.Ray40WitnessFastData029
import Collatz.Community.Ledger.Ray40WitnessFastData030
import Collatz.Community.Ledger.Ray40WitnessFastData031
import Collatz.Community.Ledger.Ray40WitnessFastData032
import Collatz.Community.Ledger.Ray40WitnessFastData033
import Collatz.Community.Ledger.Ray40WitnessFastData034
import Collatz.Community.Ledger.Ray40WitnessFastData035
import Collatz.Community.Ledger.Ray40WitnessFastData036
import Collatz.Community.Ledger.Ray40WitnessFastData037
import Collatz.Community.Ledger.Ray40WitnessFastData038
import Collatz.Community.Ledger.Ray40WitnessFastData039
import Collatz.Community.Ledger.Ray40WitnessFastData040
import Collatz.Community.Ledger.Ray40WitnessFastData041
import Collatz.Community.Ledger.Ray40WitnessFastData042
import Collatz.Community.Ledger.Ray40WitnessFastData043
import Collatz.Community.Ledger.Ray40WitnessFastData044
import Collatz.Community.Ledger.Ray40WitnessFastData045
import Collatz.Community.Ledger.Ray40WitnessFastData046
import Collatz.Community.Ledger.Ray40WitnessFastData047
import Collatz.Community.Ledger.Ray40WitnessFastData048
import Collatz.Community.Ledger.Ray40WitnessFastData049
import Collatz.Community.Ledger.Ray40WitnessFastData050
import Collatz.Community.Ledger.Ray40WitnessFastData051
import Collatz.Community.Ledger.Ray40WitnessFastData052
import Collatz.Community.Ledger.Ray40WitnessFastData053
import Collatz.Community.Ledger.Ray40WitnessFastData054
import Collatz.Community.Ledger.Ray40WitnessFastData055
import Collatz.Community.Ledger.Ray40WitnessFastData056
import Collatz.Community.Ledger.Ray40WitnessFastData057
import Collatz.Community.Ledger.Ray40WitnessFastData058
import Collatz.Community.Ledger.Ray40WitnessFastData059
import Collatz.Community.Ledger.Ray40WitnessFastData060
import Collatz.Community.Ledger.Ray40WitnessFastData061
import Collatz.Community.Ledger.Ray40WitnessFastData062
import Collatz.Community.Ledger.Ray40WitnessFastData063
import Collatz.Community.Ledger.Ray40WitnessFastData064
import Collatz.Community.Ledger.Ray40WitnessFastData065
import Collatz.Community.Ledger.Ray40WitnessFastData066
import Collatz.Community.Ledger.Ray40WitnessFastData067
import Collatz.Community.Ledger.Ray40WitnessFastData068
import Collatz.Community.Ledger.Ray40WitnessFastData069
import Collatz.Community.Ledger.Ray40WitnessFastData070
import Collatz.Community.Ledger.Ray40WitnessFastData071
import Collatz.Community.Ledger.Ray40WitnessFastData072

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
    Ray40WitnessFastData004.roots ++
    Ray40WitnessFastData005.roots ++
    Ray40WitnessFastData006.roots ++
    Ray40WitnessFastData007.roots ++
    Ray40WitnessFastData008.roots ++
    Ray40WitnessFastData009.roots ++
    Ray40WitnessFastData010.roots ++
    Ray40WitnessFastData011.roots ++
    Ray40WitnessFastData012.roots ++
    Ray40WitnessFastData013.roots ++
    Ray40WitnessFastData014.roots ++
    Ray40WitnessFastData015.roots ++
    Ray40WitnessFastData016.roots ++
    Ray40WitnessFastData017.roots ++
    Ray40WitnessFastData018.roots ++
    Ray40WitnessFastData019.roots ++
    Ray40WitnessFastData020.roots ++
    Ray40WitnessFastData021.roots ++
    Ray40WitnessFastData022.roots ++
    Ray40WitnessFastData023.roots ++
    Ray40WitnessFastData024.roots ++
    Ray40WitnessFastData025.roots ++
    Ray40WitnessFastData026.roots ++
    Ray40WitnessFastData027.roots ++
    Ray40WitnessFastData028.roots ++
    Ray40WitnessFastData029.roots ++
    Ray40WitnessFastData030.roots ++
    Ray40WitnessFastData031.roots ++
    Ray40WitnessFastData032.roots ++
    Ray40WitnessFastData033.roots ++
    Ray40WitnessFastData034.roots ++
    Ray40WitnessFastData035.roots ++
    Ray40WitnessFastData036.roots ++
    Ray40WitnessFastData037.roots ++
    Ray40WitnessFastData038.roots ++
    Ray40WitnessFastData039.roots ++
    Ray40WitnessFastData040.roots ++
    Ray40WitnessFastData041.roots ++
    Ray40WitnessFastData042.roots ++
    Ray40WitnessFastData043.roots ++
    Ray40WitnessFastData044.roots ++
    Ray40WitnessFastData045.roots ++
    Ray40WitnessFastData046.roots ++
    Ray40WitnessFastData047.roots ++
    Ray40WitnessFastData048.roots ++
    Ray40WitnessFastData049.roots ++
    Ray40WitnessFastData050.roots ++
    Ray40WitnessFastData051.roots ++
    Ray40WitnessFastData052.roots ++
    Ray40WitnessFastData053.roots ++
    Ray40WitnessFastData054.roots ++
    Ray40WitnessFastData055.roots ++
    Ray40WitnessFastData056.roots ++
    Ray40WitnessFastData057.roots ++
    Ray40WitnessFastData058.roots ++
    Ray40WitnessFastData059.roots ++
    Ray40WitnessFastData060.roots ++
    Ray40WitnessFastData061.roots ++
    Ray40WitnessFastData062.roots ++
    Ray40WitnessFastData063.roots ++
    Ray40WitnessFastData064.roots ++
    Ray40WitnessFastData065.roots ++
    Ray40WitnessFastData066.roots ++
    Ray40WitnessFastData067.roots ++
    Ray40WitnessFastData068.roots ++
    Ray40WitnessFastData069.roots ++
    Ray40WitnessFastData070.roots ++
    Ray40WitnessFastData071.roots ++
    Ray40WitnessFastData072.roots

theorem roots_tile : tilesOk roots = true := by decide +kernel

theorem roots_length : roots.length = 9820 := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := fun p hp => by
  simp only [roots, List.mem_append] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · exact Ray40WitnessData001.all_ok p h
  · exact Ray40WitnessData002.all_ok p h
  · exact Ray40WitnessData003.all_ok p h
  · exact Ray40WitnessFastData004.all_ok p h
  · exact Ray40WitnessFastData005.all_ok p h
  · exact Ray40WitnessFastData006.all_ok p h
  · exact Ray40WitnessFastData007.all_ok p h
  · exact Ray40WitnessFastData008.all_ok p h
  · exact Ray40WitnessFastData009.all_ok p h
  · exact Ray40WitnessFastData010.all_ok p h
  · exact Ray40WitnessFastData011.all_ok p h
  · exact Ray40WitnessFastData012.all_ok p h
  · exact Ray40WitnessFastData013.all_ok p h
  · exact Ray40WitnessFastData014.all_ok p h
  · exact Ray40WitnessFastData015.all_ok p h
  · exact Ray40WitnessFastData016.all_ok p h
  · exact Ray40WitnessFastData017.all_ok p h
  · exact Ray40WitnessFastData018.all_ok p h
  · exact Ray40WitnessFastData019.all_ok p h
  · exact Ray40WitnessFastData020.all_ok p h
  · exact Ray40WitnessFastData021.all_ok p h
  · exact Ray40WitnessFastData022.all_ok p h
  · exact Ray40WitnessFastData023.all_ok p h
  · exact Ray40WitnessFastData024.all_ok p h
  · exact Ray40WitnessFastData025.all_ok p h
  · exact Ray40WitnessFastData026.all_ok p h
  · exact Ray40WitnessFastData027.all_ok p h
  · exact Ray40WitnessFastData028.all_ok p h
  · exact Ray40WitnessFastData029.all_ok p h
  · exact Ray40WitnessFastData030.all_ok p h
  · exact Ray40WitnessFastData031.all_ok p h
  · exact Ray40WitnessFastData032.all_ok p h
  · exact Ray40WitnessFastData033.all_ok p h
  · exact Ray40WitnessFastData034.all_ok p h
  · exact Ray40WitnessFastData035.all_ok p h
  · exact Ray40WitnessFastData036.all_ok p h
  · exact Ray40WitnessFastData037.all_ok p h
  · exact Ray40WitnessFastData038.all_ok p h
  · exact Ray40WitnessFastData039.all_ok p h
  · exact Ray40WitnessFastData040.all_ok p h
  · exact Ray40WitnessFastData041.all_ok p h
  · exact Ray40WitnessFastData042.all_ok p h
  · exact Ray40WitnessFastData043.all_ok p h
  · exact Ray40WitnessFastData044.all_ok p h
  · exact Ray40WitnessFastData045.all_ok p h
  · exact Ray40WitnessFastData046.all_ok p h
  · exact Ray40WitnessFastData047.all_ok p h
  · exact Ray40WitnessFastData048.all_ok p h
  · exact Ray40WitnessFastData049.all_ok p h
  · exact Ray40WitnessFastData050.all_ok p h
  · exact Ray40WitnessFastData051.all_ok p h
  · exact Ray40WitnessFastData052.all_ok p h
  · exact Ray40WitnessFastData053.all_ok p h
  · exact Ray40WitnessFastData054.all_ok p h
  · exact Ray40WitnessFastData055.all_ok p h
  · exact Ray40WitnessFastData056.all_ok p h
  · exact Ray40WitnessFastData057.all_ok p h
  · exact Ray40WitnessFastData058.all_ok p h
  · exact Ray40WitnessFastData059.all_ok p h
  · exact Ray40WitnessFastData060.all_ok p h
  · exact Ray40WitnessFastData061.all_ok p h
  · exact Ray40WitnessFastData062.all_ok p h
  · exact Ray40WitnessFastData063.all_ok p h
  · exact Ray40WitnessFastData064.all_ok p h
  · exact Ray40WitnessFastData065.all_ok p h
  · exact Ray40WitnessFastData066.all_ok p h
  · exact Ray40WitnessFastData067.all_ok p h
  · exact Ray40WitnessFastData068.all_ok p h
  · exact Ray40WitnessFastData069.all_ok p h
  · exact Ray40WitnessFastData070.all_ok p h
  · exact Ray40WitnessFastData071.all_ok p h
  · exact Ray40WitnessFastData072.all_ok p h

end CollatzConjecture.Ray40Witness
