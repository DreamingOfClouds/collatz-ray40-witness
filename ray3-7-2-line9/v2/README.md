# v2 (current): (3,7,2) line n ≡ 2 mod 9 — supersedes the files one level up

Helper pool restricted to forms whose normal-form constants fit the 96-bit label slot (a < 2^77): 839,823 helpers.
Forest still closes: 5,568 leaves, depth 17. Edge table = one spanning helper per non-head label: 10,817 labels − 3,310 components = 7,507.
- helpers7507.tsv: row k (0-based, header excluded) = Row314LineNineHelpers.X k / Y k, with catalogue receipt. 7,501 of them are in the v1 7,520 list.
- Interface: Ready := ∀ k < 7507, ∀ R, FactoryWitness.Fit A S 30 R (X k + Y k * R); anchors labels 0 and 35 (LabelsSoundFit A S 30 35 G).
- Lean: FactoryWitnessSound (generic soundness), Row314LineNineHelpers, ...Labels, ...Edges, ...Data001, ...Roots, ...Witness. Not landed yet.
