**STOPPED: part taken by mali (13 Dec).** Partial results. Open caveats:
- (i) "unforced" means there is no contact in the landed certificate chain. The direct scan for other affine D-B contacts was not completed.
- (ii) §3, node 39 row: "which D never induces" is wrong. D-orientation 1 does induce B-orientation 1, and there B -> c4 is forced with p = 4, while c2 and c3 are unforced. What is missing in that orientation is the D -> B time relation.
- (iii) 597 is the sub-family count of all 60 whole calls, not only the 56 first-edge calls.
- (iv) Φ(c) = 0 holds for row-224 helpers only.

# targets/TF.md (agent TF, 13 Dec): do the height-one calls D -> B drop in the time-first rank, in both orientations?

This is the computation for queue part m-cc2fcdd37e28. We do not hold the part, so the lead posts.
- **Labels:** **Computed** means exact-integer replay by our own stdlib Python (`python3 -I`). **Paper** means a short argument given here. **Nothing here is Lean-checked.**
- **Inputs:** landed Lean text (Row224HeightThreeDAG, Row224HeightThreePage{A..G}, Row314MoreOwnRowBooks, Row314OwnRowBooks, Row314NearEightyTwo, RelayHart gate), parsed as data by HO's parser. Also n-587ae2061b (@anton) and n-012143bd77 (@mali).
- **Scripts:** `collatz/tf/` (`tf.py`, `detail.py`, `whole.py`).
- **Data:**
  - `targets/tf/results.tsv`: one row per sub-family, 12,957 rows;
  - `targets/tf/whole60.tsv`: the 60 whole calls D = 3B − 2.

## Answer
**No.**
- **None of the 1,970 calls is forced to drop in both orientations, so none of the 12,957 sub-families pays in both.** This holds for every choice of the Φ bit.
- **Reason (Paper + Computed): the certificates are gate chains, not single contacts.** The chain ties D to B only when B is the first edge (orientation 0) or the last edge (orientation 1).
  - No DAG node with a height-one edge has exactly one edge (the minimum is 2).
  - So no call has a contact identity with D in both orientations.
- **Node 0:** the call is unforced in both orientations.
- **Node 39 and the 56 first-edge whole calls:** the call is forced only in orientation 0, and there it **rises** by one odd step (p = −1, dh = 0).
  - In 271 of their 597 sub-families, B's forced helper in that orientation is D itself, which is a 2-cycle.
  - Orientation 1 has no contact identity.

## 1. The rank and "drop" (from n-587ae2061b, transposed to Q-units)
- **Unit:** Q(b) = (b, 9b − 1).
- **At a disagreement:** g is the arm that reaches 1, i ∈ {0, 1} is its index, and o and h are g's odd steps and steps to the first 1.
- **Rank:** K = (o + 2i + Φ, Φ, h, b), ordered lexicographically.
- **Φ is not defined on Q-units.** anton defines it on S-inputs (x, 9x + 2), and mali found no forced identification of these Bottom classes with S. So every verdict is given three ways:
  - **phi0:** Φ ≡ 0, i.e. the rank (o + 2i, h, b);
  - **lit:** anton's formula applied to the integers. Φ(D) = 0 since D ≡ 4 mod 8. Φ(B) = 1 since B ≡ 2 mod 4. Φ(c) = 0 since c ≡ 4 mod 8.
  - **any:** a drop for all four bit pairs.
- **Forced link (Paper).** src → tgt is forced in orientation σ iff a landed contact identity T^a(src arm σ) = T^b(tgt arm τ) holds as an affine identity, with every prefix value > 2. Then, if src's arm σ succeeds and tgt disagrees, tgt's arm τ succeeds with:
  - o_tgt + 2τ = o_src + 2σ − p, where p := (odd_a(src arm σ) + 2σ) − (odd_b(tgt arm τ) + 2τ), a constant of the family;
  - h_tgt = h_src − dh, where dh := a − b.
- **Cross-check (Paper, verified on every link):** p = v₃(slope tgt) − v₃(slope src) in the common parameter. Endpoint slopes are 3^o·s·9^i / 2^clock, and they are equal at contact.
- **Drop rule:** compare (Φ_s, then −p + Φ_t), then Φ, then dh > 0, then tgt < src for every w.
  - p ≥ 2 drops for every bit; p ≤ −2 fails for every bit.
  - p = −1 drops only if (Φ_src, Φ_tgt) = (1, 0).
  - p = 1 fails only if (Φ_src, Φ_tgt) = (0, 1).

## 2. Chain lemma (Paper)
- `Node.Valid` is `connects (T^clock D) [gates] (T^clock(9D − 1))`. That is: T^clock D = entry₁, exit_k ~ entry_{k+1}, and exit_last = T^clock(9D − 1). Each `Edge.sound` gives Q(B_k).
- **Orientation 0 (D's lower arm succeeds).** The disagreeing edge is the first k with ¬Q(B_k). Its entry arm succeeds.
  - It is tied to D only if k = 1.
  - For k > 1, it is tied to the exit arm of B_{k−1}, a unit with both arms reaching 1. That imposes no relation between their odd counts, so K(B_k) vs K(D) is not a constant of the family.
- **Orientation 1:** symmetric, with only the last edge tied.
- **The same holds for B's own leaf chains (`Leaf.Valid`):** only the first or last helper is forced. A route pays in both orientations only if its chain has one gate (1 EEven leaf and 3 Ball leaves).
- **Hence a node step D pays in an orientation only if D has a single edge.** No DAG node with a height-one call has one, so even the "one orientation" passes below do not discharge a node.
- **Numerical illustration (Computed, actual orbits), node 0, call at edge 1, u < 300:** the would-be p, i.e. (o(D lower)) − (o(B entry arm) + 2·back), takes 77 different values in [−181, 40]. The orientation-1 analogue takes 75 values in [−162, 86].

## 3. Named families (Computed)
| call | position | orientation 0 | orientation 1 | verdict |
|---|---|---|---|---|
| A node 0: D = 8884 + 31104u, B = 2760162706 + 9663676416u (clock 7, gclock 30, forward) | edge 1 of 9 | unforced: B's entry arm meets the exit arm of edge 0, c = 345020338 + 1207959552u, at clock 27 | unforced: B's exit arm meets edge 2, 13973323762 + 48922361856u (backward), at clock 26 | no drop in either orientation |
| A node 39: D = 147124 + 248832u, B = 49042 + 82944u | edge 0 of 7 | T^10(D) = T^10(B) = 11639 + 19683u; odd counts 4 vs 5; **p = −1**, dh = 0, B < D | unforced: B's exit arm meets 1765522 + 2985984u (backward) | **fails** under phi0 and lit; would need Φ(D) = 1, Φ(B) = 0 |
| A node 39, B → c | B's EOdd chain (4 gates): [D itself, 1606987540 + 2717908992u, 50219092 + 84934656u, **2033873236 + 3439853568u**] | the induced B-orientation is 0. The forced helper is c₁ = **D** with p = +1, so D ⇄ B is a 2-cycle in K. The blocking helper c₄ is unforced here | c₄ is forced only in B-orientation 1 (p = 4, dh = −9: drops), which D never induces | no rank can drop on both D → B and B → D |
| C node 373, edge 7: D = 608500 + 746496u, B = 3080530 + 3779136u | edge 7 of 8 | unforced | T^10(9D − 1) = T^6(B) = 3898799 + 4782969u; **p = 4**, dh = 4 | the only call that drops for every bit, in one orientation only |

**The 60 whole calls D = 3B − 2 (Computed; table `targets/tf/whole60.tsv`).**
- **56 are edge 0, forward, with gclock = clock.** All 56 have p = −1, dh = 0 and B < D in orientation 0, and no contact in orientation 1.
- **The other 4 are mid edges,** unforced in both orientations.
- **2-cycle:** in 271 of the 597 sub-families, B's forced first helper is D itself.

## 4. Call level (Computed)
**Position of B in D's chain:** first 187, last 213, mid 1,570; both first and last: **0**.

| orientation | forced calls | p distribution | phi0 drop | lit drop | drop for every bit |
|---|---|---|---|---|---|
| 0 | 187 | −6:7, −5:43, −4:44, −3:9, −1:56, +1:28 | 28 | 0 | 0 |
| 1 | 213 | −5:33, −4:67, −3:46, −2:35, −1:23, 0:5, +1:3, +4:1 | 4 | 1 | 1 |

## 5. Sweep of the 12,957 sub-families (Computed)
- **Mass** is Σ 2^−j per call, with total exactly 1970, the same as HO.
- **"Strict"** requires D → B forced with a drop **and** every helper of B's route forced with a drop in the induced orientation, i.e. a one-gate route. **"End-helper"** checks only B's forced end helper.

| convention | both | one (strict): count, mass | one (end-helper): count, mass | none (strict) |
|---|---|---|---|---|
| phi0 | **0** | 75, 1946157143/2^32 | 5126, 92999892811/2^32 | 12882 |
| lit | **0** | 4, 16777217/2^30 | 331, 1 | 12953 |
| any bit | **0** | 3, 67108867/2^32 | 97, 1078030467/2^32 | 12954 |

- **Failure reasons per orientation** are in the `why0_*` and `why1_*` columns of results.tsv.
- **Counts under phi0:**
  - orientation 0: DB-unforced 4426, DB-rise 587, B-mid-unforced 4848, B-end-rise 3024, pay 72;
  - orientation 1: DB-unforced 12414, DB-rise 209, B-mid-unforced 203, B-end-rise 128, pay 3.

**First witness of each kind** (page, node, edge, r, j):
- **unforced D → B:** A, 0, edge 1, the whole family. This is node 0.
- **forced and rising, orientation 0:** A, 14, edge 0, u = 1 + 2w; D = 202420 + 248832w, B = 67474 + 82944w; p = −1.
- **forced and rising, orientation 1:** A, 5, edge 7 of 8; D = 18676 + 31104u, B = 90663058 + 150994944u; p = −3, dh = −17.
- **B's helpers unforced, phi0:**
  - orientation 0: B, 142, edge 0, r = 575, j = 10;
  - orientation 1: A, 129, edge 4, whole family.
- **B's end helper rising, phi0:**
  - orientation 0: B, 142, edge 0, r = 127, j = 7;
  - orientation 1: C, 373, edge 7, r = 223, j = 8.
- **one-orientation payers, any bit:** only C, 373, edge 7, orientation 1, with r = 14 (j = 6) and r ∈ {1527721372 (j = 31), 2601463196 (j = 32)}. These are single-gate EEven/Ball routes. Under lit there is a 4th, r = 453979548 (j = 32).

## 6. Controls (Computed)
- **anton's S rows through our p code:**
  - row x = 25 + 64t → y = 14 + 36t (6 vs 2 steps): p = 2 on both arms, as stated;
  - copy 32q + 8 → q: p = 0, dh = 5, as stated.
- **Node 39, actual orbits, u < 400:** o_D − o_B = −1 and h_D − h_B = 0 for every u (0 failures).
- **Negative control:** shifting B by one slope step (u → u + 1 on the B side only) breaks the node-39 contact.
- **Every forced link** passes the exact affine contact check, the prefix-values > 2 check and the v₃ cross-check.
- **Every B route** re-connects exactly on its sub-family.
- **Unforced links** take non-constant would-be p on actual orbits (node 0 above; node 39 in orientation 1 ranges over [−189, 122], u < 300).

## 7. What this means
- The time-first rank does not rescue the D → B calls. Its first coordinate transfers only across an end-of-chain contact. The DAG nodes and B's leaves are multi-edge chains, so every call is unforced in at least one orientation.
- The whole calls D = 3B − 2 are worse: forced, but rising by one, and 2-cyclic with B's leaf, which uses D as its first helper.
- A positive route would need a single-contact Q(D) certificate for these D (a one-edge chain into B, with p ≥ 2 or a favourable Φ), together with a one-gate Q(B) route. None exists in the landed pages.
