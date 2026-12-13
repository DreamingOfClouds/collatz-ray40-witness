# First failing incoming families D -> B (row 224 height 3 -> height one). Interim note from HO, 13 Dec

Exact integers from our own Python replay of landed Lean text. Not Lean-checked.

**Rank.** W = Row314RelaySelect.rank true Need J, so W(D) = D for every 224 caller. B's charge is set to the minimum the relay floor allows: need(B) = max(B, 1 + max_c c), where c ranges over the helpers B's actual proof uses. These helpers are all Fixed row-224 helpers, so W(c) = c.

**Caller construction.** Row224HeightThreeDAG nodes in Row224HeightThreePage{A..G}: D(u) = 244 + 576(seed + period·u). The primitive edge gate form is B(u), with B ≡ 82 mod 576.

**B's proof.** We route it as RelaySelect.paid does:
- H b goes to RelayHart.gate.
- Otherwise allE: Row314MoreOwnRowBooks.E (EEven/EOdd), or Row314NearEightyTwo.Ball.

## Family 1 (page A, node 0: seed 15, period 54, clock 7, fee 1572864; first primitive height-one edge)
- D(u) = 8884 + 31104·u.
- B(u) = 2760162706 + 9663676416·u, gate clock 30, forward. B is Outside, so it may be Chosen.
- **Blocked by the floor:** B(u) > D(u) for every u ≥ 0, with sup B/D ≈ 310689. No rank with W(B) ≥ B and W(D) = D can pay this call.
- B's route is EOdd. Its largest helper is c(u) = 114469467746644 + 400771988324352·u, which is 41472·B asymptotically.

## Family 2 (page A, node 39: fee 310697; whole family, no split). The floor holds; a helper blocks.
- D(u) = 147124 + 248832·u.
- B(u) = 49042 + 82944·u = (D(u) + 2)/3. This is the 3B − 2 = D shape of the rank-cycle obstruction n-68e2f3a12b.
- B < D holds, with sup B/D = 1/3 asymptotically.
- B's route is EOdd. **The blocking helper is c(u) = 2033873236 + 3439853568·u**, about 41472·B. So need(B)/D ≈ 13824 > 1.

## Sweep so far
- 1,970 primitive height-one edges, split into 12,957 sub-families.
- The test passes on exactly 1 sub-family: page F, node 895, u ≡ 63 mod 64, with B = D/24 and helper c = 13.5·B (EEven leaf, seed 25, period 32). It holds by count and also by replay at w < 3000.
- By density, the floor B < D holds on 4.7% of the call mass. Where it holds, B's own allE helpers block every sub-family but that one.
- **Actual allE helper ratio:** max c/B = 65536 = 2^16 over all 321 E/Ball leaves, and 512 for the H gate. The allowance needed is 2^16·B + 1, not 2^34·B + 1.
- **303 callers:** no landed 303 certificate (full live ledger scanned by helper forms) uses a height-one helper. The 303 arm is empty.

Files: targets/ho/calls_224h3_to_h1.tsv (families) and targets/ho/subfamilies_224h3_to_h1.tsv (per-class test, with the blocking helper).
