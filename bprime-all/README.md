# B'_all: a portable helper pool for original-price forests (price e = 30)

`bprime_all.py` builds the helper pool for an affine buyer family B(t) = A + S·t from (A, S) and three landed ledger
files only. The full rule is in the script's docstring, summarized here:

1. **Arms.** T(a, S) halves out the 2-part of S (a odd → (3a+1, 3S); then a//=2, S//=2). Arms: h=0 is T(A, S), h=1 is T(9A−1, 9S).
2. **Classes.** The catalogue is every receipt ⟨⟨a,m⟩,…⟩ of an interior book that has a `PathData` in Row314JointInteriorCore (start 0), plus every `gate i : Donors (a + m*t)` of Row314DirectSupport (start a). Each class (x mod y) is intersected with X ≡ 2098 mod 2304.
3. **Slopes.** Y = y·2^u·3^w with 2^20·9 | Y and Y ≤ 2^30·S.
4. **Templates.** h ∈ {0,1}, d ∈ {0, 1, −1, −5, −17}. The target is X* = Y(a_h − d)/s_h. Take the class element truly nearest X* (ties go to the lower one), chosen before filtering.
5. **Prefilter.** st ≤ X, 0 < X < 2^30·A, X ≡ x (mod y), X ≡ 2098 (mod 2304), and X avoids the Raised classes (1522,2304), (370,4608), (2674,9216), (6010930,9437184) mod gcd(Y,P). If the nearest element fails, that key gives nothing.
   - Every helper a forest actually uses was re-priced with the full `FactoryWitness.Fit` at e = 30: 0 failures.

Run: `python3 -I bprime_all.py <ledger>/Collatz/Community/Ledger A S > helpers.tsv` (about 3 s).

| target | A | S | pool | forest | max depth | leaves |
|---|---|---|---|---|---|---|
| line nine | 83382330748690 | 190210142896128 | 468,877 | CLOSED | 21 | 8,907 |
| (2,24) t≡25 mod 27 | 178487402196754 | 190210142896128 | 542,538 | CLOSED | 18 | 7,611 |
| k22 sub-ray t≡6 mod 27 | 12053527162642 | 47552535724032 | 419,249 | CLOSED | 24 | 29,998 |
| k24 Shield hull (105 cylinders) | 2366899515154 | 7044820107264 | 448,421 | CLOSED per cylinder | 28 | 8,286 |

Pools for the first two targets were re-generated with this script and are byte-identical to the ones the forests were built from.

**Data (`forests/`).**
- `used.tsv.gz`: the used helpers, with provenance (class and receipt).
- `l_c.txt.gz`: leaves as "residue 2^d" for shard c (R ≡ c mod #shards).
- `w_c.txt.gz`: witness chains (fx4 format: L = leaf, C = chain step).
- K24 lists only the hull cylinders (`cyls.txt`: depth residue), the per-cylinder return codes (`rc.txt`) and the used helpers.

**Status.** Computed in our own code, exact integers; nothing is Lean-checked. No depth bound was found: forest depth runs
1–7 levels above the sampled ds maximum, so this is a recipe that has always closed so far, not a finite stopping test.
