# targets/NB.md (agent NB, 13 Dec): sibling forests along rational NEVER threads (part m-830658c484e9), plus the natural-excess appendix

Everything here was computed with exact integers by our own C and Python code, at price e = 30. Nothing is Lean-checked. No posts, no Lean submissions, no collatz_status.
- **Pools (read as data):** `ct/w/l9_r16s4.lab` (55,773 labels) and `ct/w/l9_m70.lab` (12,956 labels). Line nine is B = 83382330748690 + 190210142896128·t, with arms ρ0 = 123808502879 + 3^24·t (label 0) and ρ1 = 371425508633 + 3^25·t.
- **We do not redo** jackrichardson's n-47d9a712de: Thm 1 (eventual sibling closure ⇔ t0 isolated in N), Thm 2, and the binary period 2·3^24.
- **We do not decide N for the l9 pools** (part think-90594a994d73).

**Tools:**
- `nb/nb.c` is built from NC's validated `nc/thr.c` with the same fx4 step and identification. The `nb24` build (`nbbig.c`, 24×64-bit) runs past depth 700.
  - Mode `sib` walks the thread and, at every depth d, DFSs the sibling child.
  - `SIB0=` skips forks below that depth.
- `nb/th/sibpy.py`, `sibpy2.py`, `scan.py` and `sibleaf.py` are an independent pure-Python implementation. They take the exact thread values n/Q with Q = 3^k, the map n ↦ n/2 or (3n+Q)/2, and identification by equal (value, K). They then build the sibling forms v + 3^K·w over odd w.
- **Cross-checks:**
  - Python and C agree on the thread's form counts at every depth checked: 55,773, 55,623, 46,379, 27,665, 27,247, 26,829 at d = 0, 1, 40, 83, 84, 85.
  - They agree on every sibling verdict checked: d = 83–90, 100, 120, 150 and 200 on r16s4, and d = 60, 61 and 300 on m70.

**Ops:**
- About 55 CPU-min in total for the whole agent. This part used about 12.
- ≤ 3 processes, with every forest run under `nice -n 15` and `timeout` ≤ 165 s.
- The harness moved two foreground commands to the background. Both finished inside their own timeouts and were not polled.

## Main result
**On the r16s4 point, and on 7 m70 grid points (6 distinct t0), the sibling family is eventually constant.** From depth d1 on, every sibling has the same tree shape and is closed by the same label pair.
- This is the cycle periodicity with L = 1, on the fixed point −1. The rescaling w ↦ 3w is exact for the forms on −1, which are the only ones the closure uses. It is not claimed for the whole sibling forest.
- **Every sibling from depth d1 on closes exactly 2 levels after leaving the thread.** The proof is a 6-line lemma, and the closure needs no new helpers.
- **So t0 is isolated in N.** Every integer t ≥ 0 with t ≡ t0 (mod 2^{d1}) closes at depth v2(qt − u) + 2 ≤ log2(q·t + |u|) + 2.
- **Where it fails, the failure is exact.** Either the opposite class lacks one of the two neighbouring K-phases at −1, or (for the arm on 0 or on the 1–2 cycle) the closing merges run across cycles whose K-offsets drift linearly. In both cases sibling closure stops being uniform.

### Theorem (two-phase −1 lemma; paper proof, hypotheses checked by exact computation)
**Setting.** Let t0 = u/q (q = 3^k, odd) be a point at which the forest of (A, S, H) is followed down its thread. At thread depth d, every label F has the value v_F(d) = F^{(d)}(t0) ∈ Z[1/3] and the slope exponent K_F(d) = k_F + #odd steps.

**Hypothesis (P_d).** Let M_d be the multiset of (K_F(d), class of F) over the forms with v_F(d) = −1. For each parity p ∈ {0, 1}, join the classes present in each block {K, K+1} with K ≡ p mod 2. Then the two root classes are joined, for p = 0 and for p = 1.
- **Simplest case:** one root class holds (−1, K) and the other holds (−1, K−1) and (−1, K+1).

**Claim.** If (P_{d1}) holds, then for every d ≥ d1 the sibling at depth d+1 (t ≡ t0 mod 2^d, t ≢ t0 mod 2^{d+1}) closes at depth d+2, with both of its children leaves. Hence C(t0, d1) ∩ N = {t0}.

**Proof.**
1. **(P_d) persists.** T(−1) = −1 is an odd step, so every form at −1 gains exactly +1 in K per step. The K-differences inside M_d are frozen, and parity classes swap uniformly, so (P) is invariant under d ↦ d+1 (p ↦ 1 − p). Classes only merge, and forms only arrive at −1. So (P_d) holds for all d ≥ d1.
2. **The forms on the sibling.** For t ≡ t0 mod 2^d, every label has the same first d parities as at t0. So F^{(d)}(t) = v_F(d) + 3^{K_F(d)}·s with s = (t − t0)/2^d ∈ Z_2. This is an exact affine identity: the slope after d steps is 3^{K}/2^d. The sibling is exactly s odd.
3. **The step from depth d to d+1.** Take a cross-class block, forms X = −1 + 3^K·s and Y = −1 + 3^{K+1}·s, and put c = 3^K·s, which is odd. X and Y are even, so X' = (c − 1)/2 and Y' = (3c − 1)/2 = 3X' + 1, with slopes K and K+1.
4. **The step from depth d+1 to d+2.**
   - If X' is odd: X'' = (3X' + 1)/2 at slope K+1, and Y' = 3X' + 1 is even, so Y'' = Y'/2 = (3X' + 1)/2 at slope K+1. So X'' = Y'': the forms are identified as affine maps on the cylinder (AC Thm 4).
   - X' is odd iff c ≡ 3 mod 4, i.e. s ≡ (−1)^{K+1} mod 4.
   - So in child σ = s mod 4, every block {K, K+1} with (−1)^{K+1} ≡ σ merges.
   - These are exactly the parity-p blocks of (P), with p fixed by σ. By (P), both children join the roots.
5. **Conclusion.** No helper beyond those already used on the thread prefix up to depth d1 is needed. Every leaf is "thread-prefix certificate + one identification at depth d+2". ∎

**Helpers and price.**
- The helper set behind (P) is fixed, the same for every d ≥ d1. There is no geometric-in-d helper family to re-price.
- **For r16s4** (`nb/th/chain.py`), R1 is the single form label 3 (ρ1), so that side needs no helpers. On the R0 side, label 0 reaches the two partners through identifications (label pair, thread depth) joined by helper components of the pool:
  - **to label 16239:** (14345 ~ 1, d = 57), (14346 ~ 13410, d = 38), (15269 ~ 13410, d = 21), (16240 ~ 15270, d = 86);
  - **to label 32894:** (14345 ~ 1, 57), (14346 ~ 13410, 38), (31009 ~ 13410, 35), (31010 ~ 28218, 63), (28518 ~ 28218, 56), (28519 ~ 20559, 73), (43720 ~ 20559, 80), (46208 ~ 43720, 65), (46207 ~ 32895, 86).
  - Consecutive labels (14345/14346, 31009/31010, …) are the two arms of one l9_r16s4 helper, i.e. one component of the lab file.
  - The latest identification is at depth 86 = d1.
  - The chain is a BFS shortest chain, not necessarily the earliest one.
- **Price.** By AC Lemma 2, ι_{r,d}·Fit(A,S) ⊂ Fit(A+Sr, S·2^d), so every restricted helper stays Fit (e = 30) in every child. Nothing is re-priced.
- **Leaves.** The tiling around t0 is infinite, so the certificate is per integer. Each integer t lies in one closed leaf (depth ≤ m+2) whose pool is Fit, and H_sound is applied to that leaf.

**Corollary (integers).** Let t ≥ 0 be an integer with t ≡ t0 mod 2^{d1}, and put m = v2(t − t0) = v2(qt − u) ≥ d1. This is finite because t0 ∉ Z.
- t closes at depth ≤ m + 2.
- And m + 2 ≤ log2(q·t + |u|) + 2.

This is the part's bound with the constant made explicit, and with every hypothesis decided by finite computation.

### Exact replay

| point (pool, ρ_h = u) | t0 = u'/3^k | (P_d) first holds at d1 | arm form and its two −1 partners (label: K − K_arm) | sibling shape, exact replay | depths replayed |
|---|---|---|---|---|---|
| **r16s4, ρ1 = −15** | −371425508648/3^25 | **86** | label 3 (ρ1, value −15 at t0) on −1; R0 has label 16239 (3342829577714 + 3^27·t, −118 at t0): −1, and label 32894 (1114276525922 + 3^26·t, −22 at t0): +1 | **1 node, both children leaves (closes at d+2), for every d = 85…699** (615 / 615). d ≤ 84 siblings do not close within 40 levels. | C to 699 (input thread length); Python at 85–90, 100, 120, 150, 200 (the joining pair printed at each matches the lemma) |
| m70, ρ0 = −95 | −123808502974/3^24 | 60 | ρ0 on −1; R1 has labels 2606 (−1) and 1497 (+1) | 1 node, closes at d+2, for d = 60…699 | C; Python at 60, 61, 300 |
| m70, ρ0 = −22 (same t0 as ρ1 = −70) | −123808502901/3^24 | 62 | (P) via blocks | closes at d+2 for d = 62…699 (and at d = 53, 56, 59) | C |
| m70, ρ1 = −63 | −371425508696/3^25 | 72 | (P) | closes at d+2 for d = 72…699 | C |
| m70, ρ1 = −71 | −371425508704/3^25 | 100 | (P) | closes at d+2 for d = 99…699 | C |
| m70, ρ1 = −30 | −371425508663/3^25 | 101 | (P) | closes at d+2 for d = 101…699 | C |
| m70, ρ1 = −15 (same t0 as r16s4, other pool) | −371425508648/3^25 | 113 | (P) | closes at d+2 for d = 112…699 | C |

- **Agreement.** In every row the observed onset of uniform closure is at most d1, and from d1 on the computed shape is the lemma's.
- **Joining pairs.** `sibpy2.py` prints the root-joining identification in each child. On r16s4 it is labels 3 ~ 16239 in one child and 3 ~ 32894 in the other, alternating with the parity of d, at d = 85–90, 120 and 200. On m70 ρ0 = −95 it is 0 ~ 2606 and 0 ~ 1497 at d = 60, 61 and 300.
- **Integer statement, r16s4.** Every integer t ≥ 0 with t ≡ t0 mod 2^86 closes at depth ≤ log2(3^25·t + 371425508648) + 2 under the l9_r16s4 pool. That cylinder is C(t0, 86); its residue is u·q^{−1} mod 2^86.
- **Trust.** The hypothesis (P_86) and the closure of S_86 are finite exact computations, and the remainder is the lemma.

### Where it breaks (exact witnesses)
We scanned all 60 m70 NEVER points (`th/scan_m70.txt`; siblings at d = 200–231 in `w/m70p/*.sib`).
- 50 of the 60 have no sibling at d = 200–231 closing within 30 levels / 3,000 nodes. That count covers the one-sided and the no-neighbour rows together.
- 7 follow the lemma, and 3 (ρ0 = 1, ρ1 = −1, ρ1 = 0) are in the 0 / 1–2 row.

| class | points | what happens | exact reason |
|---|---|---|---|
| **(P) holds** | 7 grid points (6 distinct t0) | uniform closure at d+2 | the lemma |
| **One-sided at −1** | e.g. ρ0 = −4: R1 is a single form (−1, K); the opposite class has −1 forms only at offset +1 (ρ0) | p = 0 blocks join the roots, p = 1 blocks do not. **Half of every sibling stays open.** | In the failing child, after one step the pair is (D, b) = (2, 2) and drifts. S_301 is open at 330, with widths 1,…,1, 2, 4, 8, …, **1,487,870** at depth 330 (about ×1.98 per level from 310). t0 is not shown isolated, and is very likely not isolated. |
| **No ±1 neighbours** | e.g. ρ0 = −96: opposite-class −1 forms only at offsets −3 and −2 (and ≤ −69) | neither parity joins | the siblings at d = 200–231 do not close within 30 levels / 3,000 nodes |
| **Arm on 0 or on the 1–2 cycle** | ρ1 = 0; ρ0 = 1 (same t0 as ρ1 = −1) | siblings at d = 40–77 already exceed the cap; a 5-node shape (closes at d+4) holds on a window, d = 282–300 for ρ0 = 1 and up to 301 for ρ1 = 0 | **First break: d = 301 (ρ0 = 1) and d = 302 (ρ1 = 0).** After that the sibling size grows: rel. depth 9 at d ≈ 305, past the cap of 15 by d ≈ 330. There is no stable regime at any range. Inferred, not measured: the merges that join the roots pair forms on different cycles (1–2: +1/2 K per step; −1: +1), or forms still in transit (values 29, 23, 8, −43 at d = 200). Their K-offset drifts, so no w ↦ 3^m·w periodicity is available. |

**What exactly makes the periodicity work.** The rescaling w ↦ 3^m·w maps cylinders to cylinders, so it preserves closure. Heuristically, two siblings are isomorphic under it when every form that matters gains the same number of odd steps per cycle turn.
- On −1 (L = 1, density 1) this is automatic for forms on −1.
- Across cycles of different odd-density (−1: 1, −5: 2/3, −17: 7/11, 1–2: 1/2) it fails.
- So the general sufficient condition is: (P) for the arm's cycle, using only forms on that same cycle. We proved it for c = −1, where the closing takes 2 steps.
- For −5 and −17, the analogue of steps 3–4 has to be redone at each of the L phases. None of the 60 m70 points has an isolating configuration there that we could find within 30 levels; this was not proved either way.

### What remains for gate28 r11, z ≡ 9 mod 16
**The lemma needs a rational thread whose arm sits on a cycle with both neighbouring K-phases in the other class.** The r11 deep thread has no rational limit of height < 2^128 (NC), and its open set grows about ×1.5 per level.
- So there is no cycle to anchor S_{d+L} ≅ S_d, and Thm 1 makes sibling closure fail wherever the thread point is not isolated, which is generic in such a set.
- The usable residue of this part for r11 is the mechanism, not the theorem. Closure on a whole sibling comes from a cross-class pair (X, Y = 3X + 2) frozen on a cycle.
- The r11 analogue would be a helper aimed to place an R0 form at the neighbouring K-phase of the ρ1 class's form along the deep region. On the deepest r11 path that class shrinks to 2 forms and then 1 (appendix A1).
- That is a concrete helper target. It is not a proof.

## Appendix A: natural-number excess under r11 B'_all (the earlier brief; kept short per the critic's steer)
- **(NB) "every natural closes by bitlen + C" is false as a constant bound.**
  - z = 3808532215615195296709259679039991311767460045767406630789932851866999124020115659530991945 (bit-length 301, z ≡ 9 mod 16, extends NC's 276-bit deep prefix) closes at depth 472. NC's unmodified `thr nat` reproduces this.
  - Max E over z < 2^22 in 5/9/13 mod 16 is 12/16/20.
  - In the 276-prefix cylinder (full DFS to 304), the record-setters are L:E = 290:41, 294:59, 300:98, 301:171 (bits in `nb/w/zd276.txt`, BIGE lines).
  - The 13 mod 16 deep prefix (177 bits) gives E = 72 at L = 202, and the 156-bit prefix gives 23. From a depth-300 node, E is ≤ 18 to L = 320.
  - **Read:** C ≤ 170 is refuted, but in one region only. "Unbounded" is conditional on the supercritical growth persisting.
- **A1.** The E = 171 path runs through a ρ1 class of 3 → 2 → 1 forms (depths 260–472). The geometric model (q ≈ 0.78) predicts max E ≈ 45 for 76k naturals, so 171 is a non-geometric tail tied to that tiny class.
- **A2.** Zero tails are not special: the zero-, ones- and random-tail excess laws agree to 3 decimals, and 0- and 1-children are open equally often.
  - **(Proved.)** E(z) ≤ C for all z ⇔ no open node below the prefix has the form v1·0^C.
- **A3.** Large E goes with the 9B−1 arm's integer orbit not descending after the bit-length: among E ≥ 40, 80% have D ≥ E − 10, against 19% with D shuffled.
  - This holds in one direction only: about 90% of naturals close before the arm descends (P(E > D) = 0.099).

## Appendix B: mali's W criterion (n-1ed7945285 §4)
- **Definition** as in the note; our code reproduces his 276-bit row (−3.4, min −6.0).
- **Recall at 62:** on the 1,251 DFS-reached open nodes, min_{n≤62} W ≥ −0.77 in every case. That sample is a timed-out, prefix-clustered frontier, not the full open set.
- **Precision:** **0 of 360** uniform samples with min W ≥ −1 or W(62) ≥ −1 are open at 62. They close at median depth 11–15. So precision is < 1%.
- **Deep region:** P(open child | W) rises only from about 0.5 to 0.85 across W ∈ [−11, +6], and open nodes reach min W ≈ −8.5. So no small constant c works at depth.
- **Verdict:** "open ⇔ W ≥ −c" is false. Non-descent of 9B−1 is close to necessary but far from sufficient, and W does not predict E.

## Next lever
1. **Lean.** The lemma is small and fully parametric in K: two forced steps on −1 + 3^K·s with s odd.
   - The per-point hypothesis is a finite certificate: the thread prefix to d1 plus membership of the three −1 forms. For r16s4 that is 86 levels with labels 3, 16239 and 32894.
   - Together they give "every integer t ≡ t0 mod 2^86 closes", with the explicit depth bound. This is the infinite-leaf certificate with a finite description that the part asked for.
2. **Extend the lemma to the −5 and −17 cycles** (L = 3 and 11): a cross-class pair on the same cycle, with the right K-phase pattern over the L phases. Then test it on the world −1 never points whose arms end there.
3. **For one-sided points (e.g. ρ0 = −4),** the missing piece is a single helper placing a form at (−1, K_arm − 1) in the other class. Adding it would make that t0 isolated by the lemma. This is a cheap, aimed augmentation test.
