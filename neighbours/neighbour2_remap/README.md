# Neighbour ray 2 of ray 40, remapped to the 96-bit label layout (computational; not landed)

**Provenance.** This is anton's repair in note n-7fa7e9915f of `neighbours/neighbour2` at commit 3c07560c. It was applied here and independently re-verified. The repair deals with one label. In the closed table, slot 17418 (component 4603) had an 80-bit intercept, 678647461276353623233913, which overflowed the 96-bit label layout. The repair:
- drops component 4603: pruned slots 12949–12950 and closed slots 17416–17420, which are one head and four trades;
- replaces the ten leaf chains that visited it with twenty chains. Six of them reroute at the same address. Four subdivide: one into 2 leaves, two into 3 and one into 6.

The data were applied in this order:
1. The REPLACE blocks were applied to wit_pruned and leaves_rd with the original labels_pruned ids, in place and in depth-first order.
2. The pruned slots 12949–12950 were deleted. Ids above 12950 were reduced by 2 and component ids above 4603 by 1.
3. The closed slots 17416–17420 and their five edge rows were deleted. Later slots and parents were reduced by 5.
4. The four helpers of those edges were deleted. The order of used_helpers_closed is unchanged.

Nothing else was regenerated. The pool table (labels.txt) and the pool helper list (used_helpers.tsv) are byte-identical to `neighbour2`.

**Re-verification.** All of the following was done independently of the note.
- **New chains.** Each of the twenty chains was checked against the original labels_pruned:
  - every hop's components;
  - equal `iter` images at the leaf depth d (the Lean checker's `same`);
  - equal images at the stated clock t ≤ d. All 392,413 old hops also satisfy the clock check.
- **Tiling.** Each replaced class r mod 2^d is tiled exactly by its new leaves.
- **Leaf chains.** None of the remaining chains touches 12949, 12950 or 4603, and exactly ten old chains did.
- **verify.py.** It passes on the remapped wit_pruned plus labels_pruned (54,355 leaves, 392,515 hops, R1 = 20), and also on the substituted file with the original ids. A corrupted hop is rejected.
- **chkedges.** The closed table has 39,796 slots, 13,375 heads and 0 bad edges.
- **96-bit layout.** Every closed label fits it: a < 2^76, k < 64 and c < 2^14. The largest a has 76 bits and the largest k is 48. The shard generator now asserts this: params key `LAYOUT96`, plus a `check96` mode run on labels_closed.
- **anton's SHA256 prefixes.** All five match on the uncompressed files:
  - leaves_rd 4b152ede5ff748d4
  - wit_pruned 03434dc2dad36087
  - labels_closed af0fd47d58ebd0fe
  - edges_closed 6ee677019cb2ed61
  - used_helpers_closed dc16754078734d0f

**Result.**
- R_28 = 0: 54,355 leaves, max depth 28, max chain 33.
- R_d: 6:63 7:123 8:239 9:466 10:904 11:1739 12:3276 13:5915 14:9817 15:13045 16:10878 17:4962 18:1673 19:603 20:306 21:157 22:77 23:30 24:12 25:3 26:2 27:1 28:0.
- Pruned table: 32,802 labels and 13,375 components.
- Closed table: 39,796 labels, 13,375 components and 26,421 helpers (26,193 I + 228 D, where D is the DirectSupport gate). No helper was added.
- `nodes_cyl_sum` in forest.json refers to the original fx2 search and was not recomputed. `wit_sha` is the sha of the remapped wit_pruned.txt.

**Shards** (shards.tar.gz).
- They were made by the same generator as `neighbour2` (shardgen_wide.py: 128-bit word, 14-bit components, 16-bit indices) with PFX Neighbour2Witness: 415 roots and 5 data modules, at most 200 leaves per root.
- sim_cover passed on every root and sim_tiles passed. The corrupted shard control is rejected.
- Before the remap, the edited generator reproduced the original manifest sha 2abff846…. The Checker module is unchanged (dce1625d…).
- Not submitted to Lean.

Price and buyer are as in `neighbour2/README.md`: nb(2,n) = B(n+1), B(t) = 19978949783314 + 21134460321792·t, with e = 30 at Shield points. The checksums are in SHA256SUMS.
