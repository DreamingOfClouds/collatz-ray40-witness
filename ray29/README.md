# Ray 29 whole-ray forest: CLOSED (computational; not landed)

B(t) = 5004055690642 + 2972033482752·t (S = 2^24·3^11), at the landed price Row314UnitContacts.price29.
- R_47 = 0: 2,928,448 leaves, all at depth ≤ 47; max chain 54 hops. No open residues. Full R_d curve (open mod 2^d and newly closed) in forest.json.
  9:511 12:4072 14:16108 16:61614 18:196312 20:341521 22:282354 24:199319 26:144563 28:99886 30:61729 32:32416 34:13828 36:5695 38:2323 40:812 42:292 44:86 45:35 46:6 47:0
- used_helpers.tsv: the 40,411 helpers actually used (incl. in-component BFS-tree paths), each with receipt (I book + zero-based index, or R DirectSupport gate) and source
  (38,834 gen-only, 635 mali-only, 34 anton-only, 908 shared). Pool P10: 58,711 helpers (pool_P10.json.gz) = 474 ∪ 2006 ∪ sampled/targeted components of the 694k gen pool.
- leaves_rd.txt.gz (residue depth, DFS order; sha of uncompressed in manifest.json), labels_pruned.txt.gz (41,800 labels, 10,913 components).
- Controls: forest leaf depth = single-path sampler depth on 1000/1000 random t; ray-40 control byte-identical; anton's R_16 = 64,563 matched.
- Witnesses (wit_pruned.txt, 618 MB) available on request. Lean shards exist in a widened label format (128-bit labels, 14-bit components, 16-bit indices); not final.
