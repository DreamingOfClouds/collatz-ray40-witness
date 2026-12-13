# targets/AC.md (agent AC, 13 Dec): can we prove B'_all ALWAYS closes?

All numbers were computed with exact integers in our own code (`python3 -I`, plus one small C helper), price e = 30. Nothing is Lean-checked. No posts, no parts.
Scripts and raw outputs are in `ac/` (scratchpad/collatz/ac). Total use: about 75 CPU-min, at most 3 processes, all under `timeout`.
Ops disclosure: two foreground commands ran past 180 s and the harness moved them to the background (the line-nine chain run and the j0 line-nine run). Both were under `timeout` and were waited on. One short `sleep 20` was used. No other background processes were started.

**Verdict.**
- **No proof, and the requested route fails as stated.** The base case "log2 S ≥ L ⇒ B'_all closes at depth ≤ 1" is **false for every L ≤ 72.7**. An explicit chart-class buyer is in §6.
- **What we have: three exact reductions and one finite decision procedure.**
  - Renormalization: §1.
  - Inheritance, which makes adaptive per-cylinder pools sound: §2.
  - z-coordinates, a type reduction: §4.
  - An exact test for any rational 2-adic thread, with no depth limit: §5.
- **One source of depth is identified: Collatz-cycle threads.** It is not the only source.
  - On line nine the deepest leaves sit on the 2-adic thread where the buyer root ρ0(t) = 1, matched to 18–19 bits. The forest depth is 21 and the thread itself closes at 19.
  - The deep leaves of (2,24) and the two depth-24 k22 leaves are **not** near any small 2-adic rational (§3).
  - On k20's ρ0 = 1 thread, recomputing the pool fresh does not shorten the thread: the total depth stays at 58–59 for d = 0, 26, 34 and 44. On line nine's thread it does shorten, from 19 to 17 at d = 17.
  - The ds trend 80 − 1.34·log2 S therefore cannot become a stopping test. These threads have measure zero, so ds never samples them.
- **No counterexample.** All 36 cycle threads close eventually, checked exactly with no depth cap, on 23 class buyers: the 9 families plus 14 random buyers. The random buyers were checked with evt only.

## 0. Definitions and hypotheses
- **Chart class 𝒞:** A ≡ 280260370 and S ≡ 0 mod 2^23·3^7, S = 2^v·3^j, the class asserted by gate/bin/recheck.py. All four PR targets are in 𝒞, and so are the 9 class families of targets/fams.tsv.
- **Fit(A,S):** the recheck.py conditions. A helper (X, Y) has a catalogue class (x, y, st) and satisfies:
  - 0 < X < 2^30·A, 0 < Y ≤ 2^30·S, X + Y < 2^30·(A + S);
  - X ≡ 2098 (mod 2304), 2304 | Y, y | Y;
  - X ≡ x (mod y), X ≥ st;
  - X is not Raised.
- **B'_all(A,S):** as in bprime_all.py. It is a subset of Fit, using slopes with 2^20·9 | Y.
- **Normal form T(X,Y):** take u = v2(Y) forced shortcut steps; the result is a + 3^k·t. The roots are ρ0 = T(A,S) = a0 + 3^k0·t and ρ1 = T(9A−1, 9S).
- **Label graph:** forms are vertices. Each helper gives an edge T(H)—T(9H−1). Equal forms are identified. J(A,S,H) means "ρ0 ~ ρ1 at depth 0".
- **Restriction:** ι_{r,d}(X,Y) = (X + Y·r, Y·2^d). The child of cylinder t ≡ r mod 2^d is (A + S·r, S·2^d).
- **Hypothesis H_sound (not checked here):** the FactoryWitness soundness theorem applies to every (A,S) ∈ 𝒞 with Fit as its price premise, and a family is closed if both of its halves t ≡ 0 and t ≡ 1 mod 2 are closed. The k24 hull result ("closed per cylinder") already relies on this.

## 1. Renormalization lemma (proved; checked exactly)
**Lemma 1.** For any pool H, the fx4 node t ≡ r mod 2^d of the forest of (A,S,H) has the same label partition as the depth-0 label graph of the child (A+Sr, S·2^d) with the pool ι_{r,d}H. The subtree under that node is the child's forest.

*Proof.*
- An fx4 level substitutes t = 2t' + b into a form and applies one shortcut step to the resulting progression.
- T applied to a progression with slope 2^m·(odd) performs exactly m forced steps.
- Restricting to t = r + 2^d·t' multiplies the slope by 2^d. So T(F(r + 2^d·)) is the u forced steps of T(F), restricted (shortcut steps commute with taking a sub-progression), followed by the d steps that fx4 takes along r.
- If two forms are equal at some level ≤ d, they stay equal, because the map is deterministic. Conversely, the child identifies exactly the forms that are equal at depth d.
- Helper edges and the two roots correspond one to one. ∎

*Check.* On line nine, node 38370 mod 2^16 run as a child with the restricted pool gives depth 5 and leaves 2:2, 3:3, 5:4. The original forest's leaves under that node are 18:2, 19:3, 21:4. This is an exact match (`ac/renorm.py`).

## 2. Inheritance (proved), and where B'_all is NOT equivariant
**Lemma 2.** ι_{r,d}·Fit(A,S) ⊂ Fit(A+Sr, S·2^d), and 𝒞 is closed under taking children.

*Proof.* Let X' = X + Yr and Y' = Y·2^d.
- **Inequalities.** X' < 2^30·A + 2^30·S·r = 2^30·A'. Y' ≤ 2^30·S·2^d = 2^30·S'. X' + Y' ≤ X + Y(r + 2^d) < 2^30·(A' + S'), using X + Y < 2^30(A+S) and Y ≤ 2^30·S.
- **Congruences.** Y is divisible by 2304 and by y, so X' keeps both congruences, and X' ≥ X ≥ st.
- **Raised.** Every Raised modulus P divides 2^20·9, which divides Y. So gcd(Y', P) = gcd(Y, P) = P, and X' ≡ X (mod P).
- **Class.** A' ≡ A (mod S), and 2^23·3^7 | S, so A' stays in 𝒞. ∎

**Corollary (assuming H_sound).** For any finite tiling into cylinders, if each cylinder closes with any pool inside its own Fit, the family is closed. This covers the restricted pool, the fresh pool B'_all(child), or their union. So an adaptive B'_all forest is a legitimate certificate. It proves "adaptive B'_all closes", which is a different statement from "B'_all(A,S) closes".

**What carries over and what does not.**

| Item | Carries over to the child? | Why |
|---|---|---|
| 2098 mod 2304, Raised classes, catalogue class and st | yes | Y is divisible by every modulus involved |
| X < 2^30·A and the fixed price, coefficientwise | yes | the inequalities above |
| slope bound Y ≤ 2^30·S | yes, monotone in the right direction | the restricted slopes form a subset of the fresh slope set |
| nearest-element choice | **no** | see below |
| template offsets | **no** | see below |

- **Template offsets.** In child coordinates a restricted template has offset φ_r(d0) = (3^j·d0 + c_r)/2^d, the affine branch of r applied to d0. That value is in {0, ±1, −5, −17} only when the parity path of d0 matches r.
- **Neither pool contains the other** (`ac/chain_l9.txt`):

  | d | restricted pool | fresh pool | intersection |
  |---|---|---|---|
  | 4 | 468,877 | 548,666 | 307,831 |
  | 8 | 468,877 | 636,199 | 312,555 |
  | 12 | 468,877 | 742,709 | 291,801 |
  | 16 | 468,877 | 870,820 | 279,768 |
  | 20 | 468,877 | 1,091,093 | 283,229 |

- **Depth along the deepest line-nine thread** (431586 mod 2^d), as levels still needed below the node:

  | d | restricted | fresh | union |
  |---|---|---|---|
  | 8 | 13 | 14 | 13 |
  | 12 | 9 | 9 | 9 |
  | 16 | 5 | 6 | 5 |
  | 19 | 2 | **0** (depth-0 join) | 0 |
  | 20 | 1 | **0** | 0 |

  At d = 4 both fresh and union hit the 150 s cap (fresh: 13 open at limit 12; union: 6 open at limit 13). Fresh is never shallower than restricted before d = 19. The union is never worse than restricted, since it contains it.

## 3. The deepest leaves sit on Collatz-cycle threads (`ac/zthread.py`, `ac/cyc.py`)
**Where the deep leaves are.**
- Line nine: all four depth-21 leaves have ρ0(t) ≡ 1 to 18 bits and ρ1(t) ≡ −1 to 18 bits. Here ρ1 = 3ρ0 − 4 exactly, so 1 ↦ −1, and both are cycle points.
  - Six of the eight depth-19 leaves agree with 1 to 15–19 bits.
  - Negative control: 5 random leaves of depth ≤ 13 agree with their nearest cycle point to only 5–6 bits.
- k22 sub-ray: here ρ1 = ρ0 − 1. Eight of the ten deepest leaves (depth 23) have ρ0 ≈ 1 to 8–11 bits.
- (2,24): not explained. Its deepest leaves agree with a cycle point to only 4–7 bits.
- **2-adic rational reconstruction** (`ac/ratrec.py`): find the smallest height max(|p|, q), q odd, with p/q ≡ ρ0(t) mod 2^d.

  | leaves | best height | generic height 2^(d/2) |
  |---|---|---|
  | (2,24), depth 18 | 281–467 | 512 |
  | k22, depth 23–24 | 1203–3978 | 2896–4096 |
  | random shallow leaves (control) | 15–783 | 90 |

  These deep leaves therefore lie on generic (irrational-looking) threads. Cycle threads explain line nine's deepest leaves, not every deep leaf.

**Closing depth along each cycle thread.** For each arm h and each point c of the cycles 0, {1,2}, −1, {−5,−7,−10} and the −17 cycle (36 threads per buyer), take t* with ρ_h(t*) = c and run fx4 restricted to that single thread.

| family | log2 S | max thread depth (B'_all) | (h,c) = (0,1) | (h,c) = (1,−1) | PR ds max (k20–k24: sieved hull; line nine: unsieved) |
|---|---|---|---|---|---|
| gate_all | 36.7 | 34 | 25 | 28 | – |
| k19_oddu | 37.7 | 44 | 23 | 27 | – |
| k20 | 38.7 | **59** | **59** | 39 | 27 (sieved) |
| k21 | 39.7 | 24 | 23 | 23 | 24 |
| k22 | 40.7 | 26 | 26 | 19 | 29 |
| k23 | 41.7 | 29 | 23 | 21 | 25 |
| k24 | 42.7 | 22 | 20 | 18 | 21 |
| axis | 42.7 | 21 | 21 | 21 | – |
| line nine | 47.4 | 19 | 19 | 19 | 15 (forest 21) |

These are full 2-adic families, not the sieved hulls. The single thread at depth 59 in k20 is invisible to any sampler.

## 4. z-coordinates: an exact type reduction (proved; 800/800 numeric checks)
**Lemma 3.** Let ρ = a + 3^k·t be any odd-slope form and H = X + Y·t with Y = 2^u·3^w. Put δ := X − Y·a/3^k ∈ Z[1/3] ⊂ Z_2. Then
  T(H) = 3^{j_u(δ) + w − k}·ρ + T^u(δ),
where T is the 2-adic shortcut map and j_u counts the odd steps among the first u.

*Proof.*
- H = 2^u·(3^{w−k}ρ) + δ.
- T^u is affine on δ + 2^u·Z_2, with T^u(δ + 2^u·y) = T^u(δ) + 3^{j_u(δ)}·y.
- After u steps the slope is 3^{j+w}, which is odd, so T stops after exactly u steps. ∎

*Check:* `ac/zlemma.py`, 400 random line-nine helpers × {H, 9H−1}: 800 of 800 match.
- Discriminating controls: using u − 1 steps matches 0 of 50; using δ + 2^(u−1) matches 0 of 50.
- Shifting a0 by 1 matches 50 of 50. That is expected, since the identity holds for any base form.
- A first attempt with δ + 1 matched 50 of 50 because δ and δ + 1 coalesce, so it is not a usable control.

**Consequence (type τ).** Take ρ = ρ0 and z = ρ0(t). The map t ↦ z is a bijection of Z_2 that preserves cylinder depth, because s0 is odd.
- Every vertex becomes a pair (J, β), meaning the function 3^J·z + β.
- The root ρ0 is (0, 0).
- ρ1 = (q, g), with q = j_v(9δ_B − 1) + 2 − j and g = T^v(9δ_B − 1).
- Each helper gives the edge (j_u(δ) + w − k0, T^u(δ)) — (j_u(9δ−1) + w + 2 − k0, T^u(9δ−1)).
- **So the whole forest (closure, depth, leaf histogram) depends only on τ(A,S,H) = (edge multiset E, q, g).**
- (A,S) enters only through δ = (nearest-element residual) − 2^u·3^{w−k0}·d0. That residual depends on the class residue x and on a0 mod 3^{k0−w}, through the fractional part of 2^{u'}(a0 − d0)/3^{k0−w}. The β values are small (for example −71, −1405999 and −3074925929 on a 4-hop depth-0 join path; `ac/joinz.py`).
- **Forest step:** at node (r, d), a vertex maps to (J − j_r + j_d(β + 3^J·π), T^d(β + 3^J·π)), where π ∈ Z[1/3] is the point with T^d(π) = 0 along r.
- **Literal types never recur under renormalization**, because k0 and the slope range grow. A finite type graph therefore needs a scale-free quotient of E. None was found; that is part of the gap in §7.

## 5. Exact decision procedure for rational threads (proved; implemented in `ac/evt.py` + `ac/evt.c`)
**Theorem 4.** Take a thread t* with ρ_h(t*) = c, where c is a cycle point. More generally, any t* making every label value rational works.
- Every label form F = a + 3^k·t takes the value x_F = F(t*) ∈ Z[1/3] on the thread.
- At depth n, F and G are identified on the thread iff T^n(x_F) = T^n(x_G) and k_F + j_n(x_F) = k_G + j_n(x_G). This is equality of the restricted forms, by the identity of Lemma 3.
- Each odd step removes one factor of 3 from the denominator, so x_F becomes an integer after finitely many steps. Its integer orbit is computed until it hits one of the five known cycles; the code reports any orbit that does not.
- On a cycle T is injective. Once every value is periodic, the identifications are exactly the classes with equal invariant (C, τ mod p, p·K − j_C·τ), and identifications made earlier persist.
- **So the forest closes along t* ⟺ the roots are connected by helper components plus equal-invariant identifications. This needs no depth cap.**
- If they are not connected, the thread is open at every depth, so the family **provably never closes** with that pool. This is a certified counterexample format.

**Controls against fx4 at limit 60, line nine** (36 threads each):

| pool | both close | evt CLOSES, fx4 open at 60 | evt NEVER, fx4 open at 60 | contradictions |
|---|---|---|---|---|
| full | 36 | 0 | 0 | 0 |
| every 2nd helper | 36 (fx4 depth ≤ 31) | 0 | 0 | 0 |
| every 3rd row dropped (evt only) | evt: 36 CLOSES | – | – | – |
| every 20th helper | 30 | 6 (closure deeper than 60) | 0 | 0 |
| every 100th helper | 11 | 13 | **12** | 0 |

Cost is about 10 s per buyer for all 36 threads.

**Scan.** Every one of the 36 cycle threads closes with B'_all, on:
- the 9 class families, line nine (L72) included. These are also confirmed by fx4 thread runs (§3).
- 14 random class buyers (S = 2^v·3^j, v ∈ [23,40], j ∈ [7,14], log2 S from 36.7 to 60.2). These were checked with evt only.

There is **no counterexample on cycle threads** among these 23 buyers (`ac/scan*.txt`, `ac/cyc_fams.txt`).

## 6. The base case for large S is false as stated (counterexample)
**Generic children** (`ac/j0*.txt`): the fresh B'_all pool usually joins at depth 0 once S is large.
- Line nine, random r:

  | d | log2 S' | depth-0 joins |
  |---|---|---|
  | 8 | 55.4 | 2/2 |
  | 11 | 58.4 | 1/2 |
  | 14 | 61.4 | 2/2 |
  | 16–24 | 63.4–71.4 | 18/18 |

- k20, random r:

  | d | log2 S' | depth-0 joins |
  |---|---|---|
  | 20 | 58.7 | 0/3 |
  | 26 | 64.7 | 3/3 |

**On the k20 cycle thread** (ρ0 = 1), the fresh pool does not join at depth 0 at d = 26, 30 or 34 (log2 S' = 64.7, 68.7, 72.7).
- **Explicit buyer:** A = 2703959621067768885010, S = 7564317991725523009536 = 2^60·3^8. It is in 𝒞, and log2 S = 72.7.
  - **The pool is not truncated.** bprime_all caps u < 90 and w < 60. The smallest catalogue modulus is y = 746496 = 2^10·3^6, so the largest exponents needed are u ≤ 83.2 and w ≤ 52.5.
  - Its own fresh B'_all forest has the cycle thread closing only at **depth 24**. The other 35 threads close at depth 3–7.
  - So "log2 S ≥ L ⇒ depth ≤ 1" fails for every L ≤ 72.7. The cross-target trend predicts a negative depth here.
- **Total depth along cycle threads** (node depth d plus the levels the fresh pool still needs on the thread):

  | thread | root pool | fresh pools at depth d |
  |---|---|---|
  | k20, ρ0 = 1 | 59 | d=26: 26+32 = 58; d=34: 34+24 = 58; d=44: 44+14 = 58* |
  | line nine, ρ0 = 1 | 19 | d=8: 8+12 = 20; d=12: 12+8 = 20; d=17, 18, 19, 20: depth-0 join, so total = d |

  \*At d = 44 the u < 90 cap binds for the smallest-y classes. That pool is truncated, so 14 is an upper bound.
  - **On k20 the thread closes at an absolute 2-adic depth.** That depth is plausibly set by how long the bridging values T^u(δ) take to coalesce into the cycles; their size is bounded by the catalogue modulus, not by S. Renormalizing does not shorten it, while the cross-target trend predicts a fall of 0.34 per level, to about 44 at d = 44.
  - **On line nine renormalizing helps only a little:** the total goes from 19 to 17 at d = 17.
  - So the claim "thread depth does not depend on S" is shown only for k20's thread.
- The two k20 children have identical depth profiles on all other 35 threads (3, 4, 4, 4, 4, 6, …). This hints at a type recurrence along the thread, but the cycle thread itself shifts by exactly the change in d.

## 7. Strongest precise statements and the remaining gap
1. **Theorem (§1, §2, §4).**
   - The B'_all forest of any (A,S) ∈ 𝒞 is determined by τ = (E, q, g).
   - Its subtrees are the forests of the children with restricted pools, and those pools are Fit-admissible for the children.
   - Under H_sound, any finite cylinder tiling whose cells close with per-cell Fit pools is a certificate.
2. **Theorem 4.** Closure along any rational thread is decidable exactly, with no depth cap. "NEVER" is a proof that the given pool fails for that family.
3. **Conjecture T (finite check per family).** For every (A,S) ∈ 𝒞, B'_all closes every cycle thread.
   - Check: `python3 -I ac/evt.py A S fresh`, all 36 threads CLOSES.
   - Evidence: 23 buyers (the 9 families, line nine included, plus 14 random buyers) × 36 threads, 0 failures.
   - Gap: Conjecture T covers only rational threads, which have measure zero, so it is necessary for closure but not sufficient.
4. **Refuted:** the uniform base case (§6). Also refuted on k20's cycle thread: the hope that renormalization shrinks the depth of hard threads. On line nine it shrinks only from 19 to 17.

**Remaining gap to a finite stopping test.**
- By König's lemma, the forest fails to close ⟺ some thread t ∈ Z_2 stays open forever. So we need a **regularity lemma**: if some thread stays open, then some eventually-periodic (rational) thread from a computable finite list also stays open.
  - Then Theorem 4 run over that finite list would be a finite stopping test.
  - The evidence for such a lemma is **mixed**. Line nine's deepest threads are rational (ρ0 = 1). The deep leaves of (2,24) and the two depth-24 k22 leaves reconstruct to no small rational (§3), so generic threads also produce depth.
  - No proof was found. Two concrete obstacles:
    - (a) The scale-free quotient of E that would make children's types recur. §6 shows recurrence everywhere except a shift along the thread itself.
    - (b) Generic threads, whose label values are irrational 2-adics. There, coalescence is a z-dependent event, and Theorem 4 does not apply.
- **Next step.** Characterize the open set near a closing rational thread. Measure depth(t) − D(t*) as a function of the agreement v2(ρ0(t) − c); line nine suggests depth ≈ D* + 2 at 18 bits. Then try to prove that every open node of depth > max_c D_c + O(1) lies within that agreement of some cycle thread. Together with Theorem 4, that would give the finite test.
