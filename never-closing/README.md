# targets/NC.md (agent NC, 13 Dec): do never-closing threads converge to natural numbers or only to 2-adic points?

All numbers were computed with exact integers by our own C/Python code, price e = 30. Nothing is Lean-checked. No posts, no parts, no Lean, no collatz_status.
- Scripts are in `nc/`; work files are in `nc/w/`. Shareable data is in `lr/NC/` (gzipped, no personal paths).
- Inputs were read as data only: SM's fx4 logs (`lr/SM/w/*U11*`), DC2's walks (`dc2/w/walk_r16s4_*`), CT's labels and pools (`ct/w/l9_*`), and mali's n-9e4d13bff4.
- Inputs were regenerated:
  - gate28 r11 B'_all with `bprime_all.py`: 399,946 helpers (= SM's count), 447,340 labels.
  - B'_all⁺ as B'_all ∪ `dc/variant.py el=01` ∪ `offs=2,−2,3,−3,−4,5,−7,−10,−25,−37`: 811,569 helpers (= SM's count), 916,314 labels.
- Ops: about 100 CPU-min, ≤ 3 processes, all under `nice -n 15` and `timeout` ≤ 165 s. The harness moved four commands to the background. Each was stopped with TaskStop, or had already finished inside its own timeout; one fx4 batch had run 3 processes in parallel for 170 s before it was stopped.

## Tools (new)
- **`nc/thr.c`** is the exact fx4 step with 8×64-bit values. There is no 63-bit cap: it reaches depth ≈ 300 on 2-adic bits, and any depth on a zero tail.
  - `dfs LIMIT CAP` explores the full open subtree under a prefix (DFS, bit 0 first).
  - `nat` runs the natural z given by the prefix then 0^∞, until CLOSE, or NEVER (every form value in {1,2}).
  - A fill option replaces the zero tail with 1s or random bits.
  - **Validation:** 12 of 12 of SM's r11 leaves close at their stored depth.
- **`nc/evtq.c`** is CT's evtd generalised to any rational thread ρ_h(t*) = u/q ("world q", with 3-adic denominators tracked).
  - Per point it outputs CLOSE m or NEVER, the cycle each arm ends on (Q), the number of false-helper components, and the **saturated root classes**: their size and purity, with `DUMP=` listing their components.
  - **Validation:** r16s4 ρ1 = −15 gives NEVER (CT). Line nine B'_all gives max depth 19 over 122 points (CT's D* = 19).
- **`nc/effpool.py`** turns a saturated root class into its helper set (the effective pool), with each helper's truth at t0.

## Verdict
1. **The gate28 r11 "31 threads OPEN at 62" cluster is a DFS frontier left by a timeout, not a stuck set. Every one of the 31 subtrees closes by depth 76.**
   - SM's fx4 run had rc = 124.
   - The threads sit at **z ≡ 20 mod 32** (not 0 mod 32). They share z ≡ 380107796 mod 2^29 and form 4 sub-clusters mod 2^46 (16 / 10 / 4 / 1 threads), whose subtrees end at 72 / 76 / 66 / 63.
2. **But gate28 r11 under B'_all is *not* just short of depth. It has threads open past 276–300 bits, and they are not rational at any testable height.**
   - **Per-cylinder fx4 mod 16:**
     - 12 of 16 cylinders close: 2,206 leaves, max depth 31.
     - z ≡ 5, 9 and 13 mod 16 time out at 150–160 s, with ≥ 10–14k leaves each and 28 / 614 / 609 OPEN at 62.
     - z ≡ 4 mod 16 was not rerun. Its 20 mod 32 part (SM's cluster) closes by 76; its 4 mod 32 half was not checked.
   - **Deep subtrees.** 63 of the 1,251 open-at-62 nodes of 5/9/13 mod 16 were followed (every 20th). **3 of 63 still had open nodes at depth 200** when the 5,000-node cap hit. One of them, at z ≡ 9 mod 16, was followed to **depth 300 with nodes still open** (cap 12,000). The deepest common open prefix is **276 bits**.
   - **That region is supercritical, not narrow.**
     - Exact widths below the 276-bit prefix (from one node at 276) are 1, 2, 4, 6, 11, 17, 27, 40, …, 1,236 (294), 2,636 (296), 5,731 (298), **13,105 (300)**: about ×1.45 per level, with 30% of nodes closing per level. The count at 300 is a lower bound, since the run hit its 40,000-node cap at the end.
     - From 4 open nodes at depth 300, run without any cap to 316: widths 40, **3,997**, 0 (that one closes at 301), and **1,737**. That is ×1.6–1.7 per level.
     - The node form-count there has collapsed to about 1,330, from 447k at the root.
     - **Read: in this cylinder B'_all keeps branching faster than it closes. This is measured over 40 levels, not proved for ever. If it persists, the open set is a Cantor set of dimension ≈ log2 1.5 ≈ 0.6, almost all of it irrational.**
   - Any given open node still closes within 1–8 levels under a 0-, 1- or random tail. That is consistent with a supercritical tree in which about 30% of nodes close per level.
   - **The deep thread is not a small rational.**
     - Rational reconstruction of the 276-bit prefix gives height 2^129, the generic value.
     - No label value a_i + 3^{k_i}·t is small mod 2^276 (best 2^270), and no label value reconstructs below height 2^129. That excludes every CT-type thread ρ_i = c/3^e with |c| ≲ 2^100 and every p/q of height < 2^128.
     - The two other 200-deep subtrees, at 13 mod 16, give the same result at 156 and 177 bits.
   - **Small rational threads all close.** 242 points (ρ_h = u, |u| ≤ 60, both arms) all close by depth ≤ 25, including 96 Q-false points.
   - **B'_all⁺ (811,569 helpers) does not remove the region.**
     - It closes the specific 276-bit thread at depth 257, an extremely deep leaf.
     - But the same depth-62 cylinder under B'_all⁺ still reaches depth 300, with ≥ 16,481 open nodes at 300 (40,000-node cap). B'_all gave ≥ 3,477 under its 12,000-node cap.
   - **So the answer to "missing helpers or depth?" for r11: missing helpers.** No reachable depth closes this cylinder under B'_all or B'_all⁺. It needs helpers aimed at the deep region, or a different family split.
   - **`thr` past 64 bits is validated** on exact rational threads, run as 200–220-bit prefixes: r16s4 ρ1 = −2 → 67, ρ0 = −84 → 77, ρ1 = −63 → 42, ρ0 = −50 → 53, and m20 ρ0 = −96 → **149**. All equal evtq / CT.
3. **No natural z is a never-closing buyer anywhere we looked.**
   - 4,096 / 4,096 z < 2^12 close on the non-closing thinned pool r16s4 (max depth 70).
   - On r11 B'_all, the 31 frontier residues taken as naturals close at 63–71, and 30 random 128-bit z close at 6–18.
   - The depth-110 and depth-300 open nodes close 1–9 levels after their prefix, with any tail.
   - **Truncation test on the 276-bit r11 thread.** The natural z = (first L bits), zero tail, closes at depth L + 3 to L + 32 for L = 62–270 (14 truncations; excess 5, 4, 4, 6, 7, 4, 3, 16, 8, 12, 32, 32, 8, 5). So naturals inside the supercritical region close shortly after their bit-length.
4. **Every known NEVER rational thread has a negative, non-natural limit:** t* = (c − a_h)/3^{k_h} with c < 0 ≤ a_h. For example, r16s4 ρ1 = −15 gives z* = −371425508648/847288609443 (CT's R36 counterexample).
5. **mali's criterion (n-9e4d13bff4), checked independently.**
   - **The "effective pool" version holds on tiny effective pools only, and those are emptier than expected.**
     - On the m70 grid (1,066 points) there are 60 NEVER points. **53 are Q-false.**
     - **47 of the 53 carry an effective-N1 certificate:** one arm's saturated class is fate-pure.
       - In **45 of the 47**, that class is the arm's own component with **zero helpers**. The arm meets no helper label at any depth, so its effective pool is empty.
       - In 1 (ρ1 = −2) the class holds 1 helper, which is true at t0.
       - In 1 (ρ1 = 0) the pure class has 2,005 components. It was not listed helper by helper.
     - **6 of the 53 are Q-false NEVER but not N1.** The smaller root class (2–4 components) contains 1–3 helpers, **all false**. So the falsity reaches that arm's class but still does not connect the arms. N1 cannot see these.
     - **7 of the 60 have Q TRUE:** both arms end on the −1 cycle. These fail by slope-phase (K) mismatch, and the isolated arm's class again has no helpers. No world-false criterion can certify them.
   - **Worlds 5, 7, 11, 13, 17.**
     - m70 and r16s4: no NEVER point in worlds 5 or 7 (|u| ≤ 100).
     - m70, worlds 11, 13, 17 (|u| ≤ 60, 660 points): 2 NEVER points, both in world 11 (ρ0 = −29/11 and ρ1 = −19/11). Both are Q-false and effective-N1, with the isolated arm a single label.
   - **Falsity is usually exported.** r16s4 has 262 Q-false grid points and 261 close. The full line nine B'_all closes all 49 of its Q-false points.
   - **r16s4 ρ1 = −15:** the root-1 class is 2 components holding 1 helper, which is true at t0. So effective N1 holds there (CT's NEVER).
   - **gate28 r11:** N1 has nothing to test, because no rational limit exists at the heights above. This agrees with mali: N1 does not fire on the big pool.
   - **Answer to "if not world-false rationals, what are they?"** On r11 they are long, narrow 2-adic regions around threads that are irrational at every height we can test (≤ 2^129). Inside them, every rational or natural point we placed closes within a few levels.

## Thread table

| source | thread (z, bit 0 first) | extended to | periodic? | limit | natural? | evidence |
|---|---|---|---|---|---|---|
| r11 B'_all, SM's 31 frontier threads | z ≡ 380107796 mod 2^29; sub-clusters mod 2^46: 59205430541332 (16), 15920213261332 (10), 6428872408084 (4), 51852446530580 (1) | all close, max depth 76 | – | none | – | `nc/w/u11_dfs200.txt`; `lr/NC/r11_threads.tsv.gz` |
| r11 B'_all, z ≡ 9 mod 16 deep thread | 276-bit common open prefix (in `lr/NC/r11_threads.tsv.gz`) | open at 300 (DFS cap) | no evidence | no rational of height < 2^128 | no (open nodes close after +1–8 with any tail) | `nc/w/dp1_A.txt`, `labval.py` |
| r11 B'_all, two z ≡ 13 mod 16 deep subtrees | 156- and 177-bit common prefixes | open at 200 | no evidence | generic height | no | `nc/w/o62s_dfs.txt` |
| r16s4, 6 of DC2's greedy threads | `nc/w/r16_open63.txt` | close at 64–78 | – | none | – | `nc/w/r16_dfs200.txt` |
| r16s4, 6 of DC2's greedy threads | `nc/w/r16_capped.txt` | open regions to 106–140; ≥ 100–3,018 open at 110 (capped) | no | generic height (49–55 bits at 110) | the zero tail closes +1–9 | `nc/w/r16_d110*.txt` |
| r16s4 ρ1 = −15 | rational | NEVER | yes | −371425508648/847288609443 | no | effective N1: 1 true helper |
| m70, 60 NEVER points | ρ_h = c ∈ [−100, 1] | NEVER | yes | (c − a_h)/3^{k_h} < 0 | no | `lr/NC/n1_eff_rational_never.tsv.gz` |

**`lr/NC/n1_eff_rational_never.tsv.gz`** has one row per point and effective-pool helper. Columns:
- pool;
- (h, u, q) with ρ_h = u/q;
- t0 in z;
- status;
- the arms' cycle minima;
- Q;
- purity of the root0 / root1 saturated classes;
- the smaller side and its number of components;
- helper X, Y and its truth at t0. The pools have no kind column, so kind is not given.

If the smaller class has more than 50 components, its helpers are not listed.

## Precise statements
1. **(Proved, elementary.)** A natural z closes iff the 2-adic thread z·0^∞ closes. Past bit-length(z) every form is the integer a_F + 3^{k_F}·z ≥ 0.
   - So at a natural point every helper is true and Q is true, assuming Collatz holds for those finitely many values, which NEVER detection checks per z.
   - **So a natural never-closer could only fail by slope-phase mismatch, and no world-false certificate can exist at a natural point.**
2. **(Proved.)** Every NEVER thread ρ_h(t*) = c with c < a_h has t* < 0, so it is never natural.
3. **(Proved; restates mali's L1 per thread.)** At a rational t0, the forest never closes iff the saturated classes of the two arms differ. If one class is fate-pure and the fates differ, that is a finite certificate (effective N1). It covers 47 of the 60 m70 NEVER points and misses 13: 6 Q-false with false helpers present, 7 Q-true.
4. **(Computed.)** r11 B'_all has a cylinder (z ≡ 9 mod 16, 62-bit prefix in `nc/w/dp1.txt`) whose open subtree grows ×1.45–1.7 per level at depths 276–316, under both B'_all and B'_all⁺. The r11 forest is therefore not closable by depth alone at any practical depth: it is missing helpers there.

## Next lever
- **(a) Pin down the r11 requirement: "missing helpers or only depth?"** Take the 276-bit thread and ask which helper slope would close it, using DC's node-aimed templates at the deep node (B'_all ∪ x_node, as DC's x92 did for k22).
  - If one aimed template closes the 300-deep region, the requirement is that template class, and the rule can be extended.
  - If nothing priced at e = 30 closes it, r11 needs a different family split. That is the hard negative.
- **(b) Finish the rest of r11** (z ≡ 4 mod 32, 5 mod 16, and the open-at-62 nodes of 9 and 13 mod 16) to get the full set of deep regions. It is about 1,250 nodes at 62, at roughly 0.1 s per node per level.
- **(c) A sharper characterisation:** NEVER at a rational point ⇔ (Q false and the arms' saturated classes are separate) or (Q true with K-phase mismatch). Both cases are decided exactly by evtq. Irrational deep regions (r11, r16s4) are outside every rational certificate. A finite stopping test has to handle them by a different mechanism, e.g. the counter game of DC2 §6.
