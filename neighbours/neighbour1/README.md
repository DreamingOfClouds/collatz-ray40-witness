# Neighbour ray 1 of ray 40, whole-ray forest: CLOSED (computational; not landed)

Buyer (mali n-5527af8e25; anton lean-1b0058b71426): nb(1,n) = 27023769890578 + 2^30·3^8·1 + 2^30·3^9·n, n ≥ 0.
Forest coordinate: B(t) = 12934129676050 + 21134460321792·t (S = 2^30·3^9), with nb(1,n) = B(n+1). This is r3x's (3,7,1) ray.
- Price: unmarked on the whole ray (chart class A ≡ 280260370, S ≡ 0 mod 18345885696; Ray40ChartClassSource). At Shield points
  shield_price gives old B = K·2^30·B (e = 30). Off Shield, not_source applies, so no certificate is needed there. The price premise is pointwise
  at Shield points, so the Lean wiring needs a pointwise `hcert_of_shards_fit_at`, not the ∀t BuyerPrice.
- R_24 = 0: 59,440 leaves, max depth 24, max chain 47 hops (limit 63). R_d (open mod 2^d):
  6:63 7:124 8:243 9:475 10:925 11:1778 12:3366 13:6141 14:10327 15:14269 16:12849 17:6104 18:1929 19:560 20:169 21:48 22:5 23:1 24:0
- The forest covers all t ∈ Z_2, so it covers every n and both the 36 Shield classes.
- used_helpers.tsv has 27,527 helpers (I 27,295, D 232), each with its catalogue class and receipt (Interior book + index, or the DirectSupport gate).
  All of them were re-priced against B: 0 < X < 2^30·A, Y ≤ 2^30·S, X ≡ 2098 mod 2304, 2304 | Y, not Raised, and the class and receipt were re-matched in the catalogue.
  used_helpers_closed.tsv has the 27,469 helpers of the edge-closed table (edges_closed.tsv).
- Tables: labels.txt.gz is the full pool table. labels_pruned.txt.gz holds the witness labels (34,567 labels, 14,020 components, max a 74 bits, k ≤ 47).
  labels_closed.txt.gz plus edges_closed.tsv.gz form the edge-closed table (every non-head slot is one helper from an earlier slot).
- Shards (shards.tar.gz): wide format (shardgen_wide.py: 128-bit label word, 14-bit components, 16-bit indices), 5 data modules, PFX Neighbour1Witness.
  sim_cover passed on every root, sim_tiles passed, and the negative control rejects. Not uploaded, no Lean run.
- SHA-256: leaves_rd de8444859987ad9fa068facb0d6419a7df29c2d4448fb065676e21ac569d65fe, labels (pool) 364aca2840ef35f1e74d231e91be7c32bd476980b971269e826bbe42567a1b46, shard manifest b30a20a2edce5dce82c66d87cbfd4833a69b11756d981edf78c94f276aa8fa69.
