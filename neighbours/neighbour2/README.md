# Neighbour ray 2 of ray 40, whole-ray forest: CLOSED (computational; not landed)

Buyer (mali n-5527af8e25; anton lean-1b0058b71426): nb(2,n) = 27023769890578 + 2^30·3^8·2 + 2^30·3^9·n, n ≥ 0.
Forest coordinate: B(t) = 19978949783314 + 21134460321792·t (S = 2^30·3^9), with nb(2,n) = B(n+1). This is r3x's (3,7,2) ray.
- Price: unmarked on the whole ray (chart class A ≡ 280260370, S ≡ 0 mod 18345885696; Ray40ChartClassSource). At Shield points
  shield_price gives old B = K·2^30·B (e = 30). Off Shield, not_source applies, so no certificate is needed there. The price premise is pointwise
  at Shield points, so the Lean wiring needs a pointwise `hcert_of_shards_fit_at`, not the ∀t BuyerPrice.
- R_28 = 0: 54,345 leaves, max depth 28, max chain 33 hops (limit 63). R_d (open mod 2^d):
  6:63 7:123 8:239 9:466 10:904 11:1739 12:3276 13:5915 14:9817 15:13045 16:10876 17:4958 18:1670 19:602 20:306 21:157 22:77 23:30 24:12 25:3 26:2 27:1 28:0
- The forest covers all t ∈ Z_2, so it covers every n and both the 36 Shield classes and the line n ≡ 2 mod 9.
- used_helpers.tsv has 26,484 helpers (I 26,255, D 229), each with its catalogue class and receipt (Interior book + index, or the DirectSupport gate).
  All of them were re-priced against B: 0 < X < 2^30·A, Y ≤ 2^30·S, X ≡ 2098 mod 2304, 2304 | Y, not Raised, and the class and receipt were re-matched in the catalogue.
  used_helpers_closed.tsv has the 26,425 helpers of the edge-closed table (edges_closed.tsv).
- Tables: labels.txt.gz is the full pool table. labels_pruned.txt.gz holds the witness labels (32,804 labels, 13,376 components, max a 75 bits, k ≤ 47).
  labels_closed.txt.gz plus edges_closed.tsv.gz form the edge-closed table (every non-head slot is one helper from an earlier slot).
- Shards (shards.tar.gz): wide format (shardgen_wide.py: 128-bit label word, 14-bit components, 16-bit indices), 5 data modules, PFX Neighbour2Witness.
  sim_cover passed on every root, sim_tiles passed, and the negative control rejects. Not uploaded, no Lean run.
- SHA-256: leaves_rd eb2e2f47d391e2e00818357ad8340d9300a8c74e3fc0b4c8a0a7ca55c4a8a051, labels (pool) d2a483a595b683e25b4a92afb86a29f93f53a5c77707f248bc48463b7acd40a2, shard manifest 2abff846f63b5a5c4bd74e1ffc5802135cb804cf734e4494fe9751c18cd40a0a.
