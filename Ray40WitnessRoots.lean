import Collatz.Community.Ledger.Ray40WitnessData001
import Collatz.Community.Ledger.Ray40WitnessData002
import Collatz.Community.Ledger.Ray40WitnessData003
import Collatz.Community.Ledger.Ray40WitnessData004
import Collatz.Community.Ledger.Ray40WitnessData005
import Collatz.Community.Ledger.Ray40WitnessData006
import Collatz.Community.Ledger.Ray40WitnessData007
import Collatz.Community.Ledger.Ray40WitnessData008
import Collatz.Community.Ledger.Ray40WitnessData009
import Collatz.Community.Ledger.Ray40WitnessData010
import Collatz.Community.Ledger.Ray40WitnessData011
import Collatz.Community.Ledger.Ray40WitnessData012
import Collatz.Community.Ledger.Ray40WitnessData013
import Collatz.Community.Ledger.Ray40WitnessData014
import Collatz.Community.Ledger.Ray40WitnessData015
import Collatz.Community.Ledger.Ray40WitnessData016
import Collatz.Community.Ledger.Ray40WitnessData017
import Collatz.Community.Ledger.Ray40WitnessData018
import Collatz.Community.Ledger.Ray40WitnessData019
import Collatz.Community.Ledger.Ray40WitnessData020
import Collatz.Community.Ledger.Ray40WitnessData021
import Collatz.Community.Ledger.Ray40WitnessData022
import Collatz.Community.Ledger.Ray40WitnessData023
import Collatz.Community.Ledger.Ray40WitnessData024
import Collatz.Community.Ledger.Ray40WitnessData025
import Collatz.Community.Ledger.Ray40WitnessData026
import Collatz.Community.Ledger.Ray40WitnessData027
import Collatz.Community.Ledger.Ray40WitnessData028
import Collatz.Community.Ledger.Ray40WitnessData029
import Collatz.Community.Ledger.Ray40WitnessData030
import Collatz.Community.Ledger.Ray40WitnessData031
import Collatz.Community.Ledger.Ray40WitnessData032
import Collatz.Community.Ledger.Ray40WitnessData033
import Collatz.Community.Ledger.Ray40WitnessData034
import Collatz.Community.Ledger.Ray40WitnessData035
import Collatz.Community.Ledger.Ray40WitnessData036
import Collatz.Community.Ledger.Ray40WitnessData037
import Collatz.Community.Ledger.Ray40WitnessData038
import Collatz.Community.Ledger.Ray40WitnessData039
import Collatz.Community.Ledger.Ray40WitnessData040
import Collatz.Community.Ledger.Ray40WitnessData041
import Collatz.Community.Ledger.Ray40WitnessData042
import Collatz.Community.Ledger.Ray40WitnessData043
import Collatz.Community.Ledger.Ray40WitnessData044
import Collatz.Community.Ledger.Ray40WitnessData045
import Collatz.Community.Ledger.Ray40WitnessData046
import Collatz.Community.Ledger.Ray40WitnessData047
import Collatz.Community.Ledger.Ray40WitnessData048
import Collatz.Community.Ledger.Ray40WitnessData049
import Collatz.Community.Ledger.Ray40WitnessData050
import Collatz.Community.Ledger.Ray40WitnessData051
import Collatz.Community.Ledger.Ray40WitnessData052
import Collatz.Community.Ledger.Ray40WitnessData053
import Collatz.Community.Ledger.Ray40WitnessData054
import Collatz.Community.Ledger.Ray40WitnessData055
import Collatz.Community.Ledger.Ray40WitnessData056
import Collatz.Community.Ledger.Ray40WitnessData057
import Collatz.Community.Ledger.Ray40WitnessData058
import Collatz.Community.Ledger.Ray40WitnessData059
import Collatz.Community.Ledger.Ray40WitnessData060
import Collatz.Community.Ledger.Ray40WitnessData061
import Collatz.Community.Ledger.Ray40WitnessData062
import Collatz.Community.Ledger.Ray40WitnessData063
import Collatz.Community.Ledger.Ray40WitnessData064
import Collatz.Community.Ledger.Ray40WitnessData065
import Collatz.Community.Ledger.Ray40WitnessData066
import Collatz.Community.Ledger.Ray40WitnessData067
import Collatz.Community.Ledger.Ray40WitnessData068
import Collatz.Community.Ledger.Ray40WitnessData069
import Collatz.Community.Ledger.Ray40WitnessData070
import Collatz.Community.Ledger.Ray40WitnessData071
import Collatz.Community.Ledger.Ray40WitnessData072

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
    Ray40WitnessData004.roots ++
    Ray40WitnessData005.roots ++
    Ray40WitnessData006.roots ++
    Ray40WitnessData007.roots ++
    Ray40WitnessData008.roots ++
    Ray40WitnessData009.roots ++
    Ray40WitnessData010.roots ++
    Ray40WitnessData011.roots ++
    Ray40WitnessData012.roots ++
    Ray40WitnessData013.roots ++
    Ray40WitnessData014.roots ++
    Ray40WitnessData015.roots ++
    Ray40WitnessData016.roots ++
    Ray40WitnessData017.roots ++
    Ray40WitnessData018.roots ++
    Ray40WitnessData019.roots ++
    Ray40WitnessData020.roots ++
    Ray40WitnessData021.roots ++
    Ray40WitnessData022.roots ++
    Ray40WitnessData023.roots ++
    Ray40WitnessData024.roots ++
    Ray40WitnessData025.roots ++
    Ray40WitnessData026.roots ++
    Ray40WitnessData027.roots ++
    Ray40WitnessData028.roots ++
    Ray40WitnessData029.roots ++
    Ray40WitnessData030.roots ++
    Ray40WitnessData031.roots ++
    Ray40WitnessData032.roots ++
    Ray40WitnessData033.roots ++
    Ray40WitnessData034.roots ++
    Ray40WitnessData035.roots ++
    Ray40WitnessData036.roots ++
    Ray40WitnessData037.roots ++
    Ray40WitnessData038.roots ++
    Ray40WitnessData039.roots ++
    Ray40WitnessData040.roots ++
    Ray40WitnessData041.roots ++
    Ray40WitnessData042.roots ++
    Ray40WitnessData043.roots ++
    Ray40WitnessData044.roots ++
    Ray40WitnessData045.roots ++
    Ray40WitnessData046.roots ++
    Ray40WitnessData047.roots ++
    Ray40WitnessData048.roots ++
    Ray40WitnessData049.roots ++
    Ray40WitnessData050.roots ++
    Ray40WitnessData051.roots ++
    Ray40WitnessData052.roots ++
    Ray40WitnessData053.roots ++
    Ray40WitnessData054.roots ++
    Ray40WitnessData055.roots ++
    Ray40WitnessData056.roots ++
    Ray40WitnessData057.roots ++
    Ray40WitnessData058.roots ++
    Ray40WitnessData059.roots ++
    Ray40WitnessData060.roots ++
    Ray40WitnessData061.roots ++
    Ray40WitnessData062.roots ++
    Ray40WitnessData063.roots ++
    Ray40WitnessData064.roots ++
    Ray40WitnessData065.roots ++
    Ray40WitnessData066.roots ++
    Ray40WitnessData067.roots ++
    Ray40WitnessData068.roots ++
    Ray40WitnessData069.roots ++
    Ray40WitnessData070.roots ++
    Ray40WitnessData071.roots ++
    Ray40WitnessData072.roots

theorem roots_tile : tilesOk roots = true := by decide +kernel

theorem roots_length : roots.length = 9820 := by decide +kernel

theorem all_ok : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true := fun p hp => by
  simp only [roots, List.mem_append] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · exact Ray40WitnessData001.all_ok p h
  · exact Ray40WitnessData002.all_ok p h
  · exact Ray40WitnessData003.all_ok p h
  · exact Ray40WitnessData004.all_ok p h
  · exact Ray40WitnessData005.all_ok p h
  · exact Ray40WitnessData006.all_ok p h
  · exact Ray40WitnessData007.all_ok p h
  · exact Ray40WitnessData008.all_ok p h
  · exact Ray40WitnessData009.all_ok p h
  · exact Ray40WitnessData010.all_ok p h
  · exact Ray40WitnessData011.all_ok p h
  · exact Ray40WitnessData012.all_ok p h
  · exact Ray40WitnessData013.all_ok p h
  · exact Ray40WitnessData014.all_ok p h
  · exact Ray40WitnessData015.all_ok p h
  · exact Ray40WitnessData016.all_ok p h
  · exact Ray40WitnessData017.all_ok p h
  · exact Ray40WitnessData018.all_ok p h
  · exact Ray40WitnessData019.all_ok p h
  · exact Ray40WitnessData020.all_ok p h
  · exact Ray40WitnessData021.all_ok p h
  · exact Ray40WitnessData022.all_ok p h
  · exact Ray40WitnessData023.all_ok p h
  · exact Ray40WitnessData024.all_ok p h
  · exact Ray40WitnessData025.all_ok p h
  · exact Ray40WitnessData026.all_ok p h
  · exact Ray40WitnessData027.all_ok p h
  · exact Ray40WitnessData028.all_ok p h
  · exact Ray40WitnessData029.all_ok p h
  · exact Ray40WitnessData030.all_ok p h
  · exact Ray40WitnessData031.all_ok p h
  · exact Ray40WitnessData032.all_ok p h
  · exact Ray40WitnessData033.all_ok p h
  · exact Ray40WitnessData034.all_ok p h
  · exact Ray40WitnessData035.all_ok p h
  · exact Ray40WitnessData036.all_ok p h
  · exact Ray40WitnessData037.all_ok p h
  · exact Ray40WitnessData038.all_ok p h
  · exact Ray40WitnessData039.all_ok p h
  · exact Ray40WitnessData040.all_ok p h
  · exact Ray40WitnessData041.all_ok p h
  · exact Ray40WitnessData042.all_ok p h
  · exact Ray40WitnessData043.all_ok p h
  · exact Ray40WitnessData044.all_ok p h
  · exact Ray40WitnessData045.all_ok p h
  · exact Ray40WitnessData046.all_ok p h
  · exact Ray40WitnessData047.all_ok p h
  · exact Ray40WitnessData048.all_ok p h
  · exact Ray40WitnessData049.all_ok p h
  · exact Ray40WitnessData050.all_ok p h
  · exact Ray40WitnessData051.all_ok p h
  · exact Ray40WitnessData052.all_ok p h
  · exact Ray40WitnessData053.all_ok p h
  · exact Ray40WitnessData054.all_ok p h
  · exact Ray40WitnessData055.all_ok p h
  · exact Ray40WitnessData056.all_ok p h
  · exact Ray40WitnessData057.all_ok p h
  · exact Ray40WitnessData058.all_ok p h
  · exact Ray40WitnessData059.all_ok p h
  · exact Ray40WitnessData060.all_ok p h
  · exact Ray40WitnessData061.all_ok p h
  · exact Ray40WitnessData062.all_ok p h
  · exact Ray40WitnessData063.all_ok p h
  · exact Ray40WitnessData064.all_ok p h
  · exact Ray40WitnessData065.all_ok p h
  · exact Ray40WitnessData066.all_ok p h
  · exact Ray40WitnessData067.all_ok p h
  · exact Ray40WitnessData068.all_ok p h
  · exact Ray40WitnessData069.all_ok p h
  · exact Ray40WitnessData070.all_ok p h
  · exact Ray40WitnessData071.all_ok p h
  · exact Ray40WitnessData072.all_ok p h

end CollatzConjecture.Ray40Witness
