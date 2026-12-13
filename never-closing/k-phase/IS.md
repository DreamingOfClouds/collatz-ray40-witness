# targets/IS.md (agent IS, 13 Dec): are nonnegative integers ever in the NEVER set N of a thinned line-nine pool?

Everything below was computed with exact integers by our own code in `is/`. Nothing is Lean-checked. No posts, no Lean, no collatz_status, no part actions.
- **Pools (read as data):** `ct/w/l9_m70.lab` (12,956 labels, 6,623 comps) and `ct/w/l9_r16s4.lab` (55,773 labels).
- **Ops:** about 60 CPU-min. At most 3 processes, all oracle runs under `nice -n 15` and `timeout` ≤ 160 s.
  - The small point generators (`pts.py`, `vscan.py`, …) ran un-niced for under 1 s each.
  - One call ran cert and ioracle concurrently with `&` … `wait` (2 processes, 3.5 s).
  - One note fetch through `principia.py` hung, was moved to the background by the harness, and was stopped with TaskStop. The notes were then read through MCP `collatz_get_note`.

## Verdict
1. **Refuted: "every rational point of N is negative or has a denominator divisible by 3".** N contains positive integers for m70.
   - **30 integers t < 2^32 are in N** (they are the integers t of the buyers B(t), which are 76–80-bit naturals). Every label value of each reaches 1, so Q is true at all of them.
   - The smallest found is **t = 282,707,969** (near t0 = 1:−68, v2(t − t0) = 23). This is the smallest *in our scan* (v2 ≥ 22 around the 0-group). Integers below 2^20 were checked only at v2 ≥ 12 around the 46 t0.
   - Each of the 30 is NEVER under two independent exact oracles: `nc/evtq` (synchronous stepping with hashing) and `is/ioracle.py` (the 1–2 invariant I, described below). A third oracle, `is/qoracle.py` (cycle-minimum invariant, any world), agrees on the ones it ran.
2. **The mechanism is always a K-phase mismatch on 1–2: one arm's I-value is held by no other label (a "lone I"). It is *forced* near one family of t0: the 7 whose small root class is a single form on the fixed point 0.** These are 0:0, 1:−5, 1:−8, 1:−12, 1:−20, 1:−36, 1:−68: CY's "x = −1" row, part of the 34.
   - **Discriminating data, smallest t per depth.** At v = 32–40 there are 13 NEVER among the 35 0-group cases, against 0 among the 195 other cases (39 t0 × 5 depths).
   - **At v = 200, 300, 500:** 84 of 84 0-group integers are NEVER, against 10 of 174 elsewhere (see 3).
   - There the arm X = ρ0 has a helper-free comp, and it gains no K while on 0. Every other label gains K at least half the time, so on an integer sibling X becomes a small number whose partners all sit at a large K-offset. A slope–size inequality (Lemma B⁺) then forbids every identification.
   - **Theorem N⁺ (below): each of the 7 t0 is a 2-adic accumulation point of infinitely many nonnegative integers in N.** This is uniform in depth and needs no Collatz hypothesis.
3. **Around the other 27 accumulating t0 (arm on −1), plus 0:1 and 1:0, integer points of N also exist, but only at depth and only sometimes.**
   - Shallow: 8,704 integers t < 2^20 with v2(t − t0) ≥ 12 around all 34 t0 close, on m70 and on r16s4 alike. The smallest t at v = 12, …, 40 close too.
   - Deep (mirror control): at v2 = 200, 300, 500 exactly, with 2 integers per t0 and depth, **10 of 174 are NEVER**: 4 at 200, 2 at 300, 4 at 500. They are around 0:−56, 0:−59, 0:−84, 0:−11, 1:−44, 1:−72, 0:−30, 0:−39, 0:−44 and 0:−71.
   - ioracle and qoracle agree on all 10. The lone arm is ρ0 in 8 of them and ρ1 in 2, and its I is usually the maximum.
   - Lemma B⁺ does not certify these, so they are I-coincidence gaps, not a proved mechanism. The rate is about 5% and roughly flat across these three depths.
4. **r16s4 shows no integer point of N.**
   - All 8,704 integers close.
   - Root 0's comp has 3 labels, so ρ0 is never a lone form.
   - All 126 thread points where an arm hits 0 or one of its preimages (depth ≤ 6) close.
   - This is not a proof that N ∩ Z≥0 = ∅ for r16s4.
5. **World control: the obstruction is world-blind, as mali's N1 analysis predicts.**
   - In cylinders v2 ≥ 32 around 14 t0, NEVER occurs in world −1 (5 of 112), in world 5 (5 of 112) and at integers (2 of 12), and, at that depth, **only** around the 0-group in every world. At depth 200–500 the −1 group also gives integer points (verdict 3).
   - At v2 ≥ 12 all controls close (544 world −1, 869 world 5, 464 world 7), although Q is false at 240 and 344 of them.
   - So "orbits reach 1", the integer-specific input, removes the Q-false route but not the K-phase route.

## 1. Statements and proofs

**Notation.**
- T(n) = n/2 or (3n+1)/2. For a positive integer x that reaches 1, let n(x) be the number of steps to the first 1 and o(x) the number of odd steps among them.
- Put J(x) := 2·o(x) − n(x) and λ := 2 − log2 3.
- A label is F = a_F + 3^{k_F}·t. Every label has a_F > 0 (checked for all 7 l9 pools), so every value at an integer t ≥ 0 is a positive integer.

**Lemma I (the 1–2 invariant; exact).** On the cycle {1, 2}, a form at value v with slope exponent K at global step N keeps I := 2K − N − [v = 2] fixed. Two forms on the cycle are identified ⟺ they have equal I.
- *Proof.* From 1 the step is odd (K+1, N+1, v = 2); from 2 it is even (K, N+1, v = 1). Both preserve I. Equal I gives the same parity of N + [v = 2], hence the same value, hence the same K. ∎
- For a label reaching 1, I_t(F) = 2(k_F + o(F(t))) − n(F(t)) = 2k_F + J(F(t)).

**Thm IS-1 (integer reduction).** Let t ≥ 0 be an integer at which every label value reaches 1. Then t ∉ N ⟺ comps 0 and 1 are joined in the graph Γ_t, whose vertices are the labels and whose edges are (same helper comp) plus (equal I_t).
- *Proof.* jackrichardson's Thm 2 (n-47d9a712de) gives t closes ⟺ t ∉ N. NC's statement 1 gives t closes ⟺ the thread t·0^∞ closes. By AC Thm 4 at the rational thread t, two labels are identified ⟺ their orbits eventually coincide with equal K. Once every value is on {1, 2}, that is equal I by Lemma I. ∎
- **How integer input enters.** ReachesOne puts every fate on one cycle, so Q is true and the Q-false route of NC (c) disappears. It does **not** give closure: NEVER at an integer is exactly a lone I-class.
- **Verified ranges cover almost nothing here.** finite_test's range (ReachesOne below 2^71) covers no t ≥ 1 for these pools: k_max = 52 for m70 and 56 for r16s4, and 3^52 ≈ 2^82.4.
  - So every t ≥ 1 has some label value above 2^71. ReachesOne for the points in §2 comes from direct orbit computation (every orbit was followed to 1).
  - t = 0 closes (depth 35, both pools).
  - In any case, Thm IS-1 cannot give N ∩ Z≥0 = ∅ (Thm N⁺).

**Lemma B⁺ (slope–size bound; paper proof).** Let x and y be positive integers reaching 1, at slope exponents K and K + δ with δ ≥ 0. If they are ever identified, then
  4^δ · 3^{o(x)} · x ≤ 4^{o(x)} · y.
In particular, if y = c + 3^δ·x then λ·δ ≤ λ·o(x) + log2(1 + c/(3^δ x)). For δ ≤ 0, swap the roles of x and y.
- *Proof.*
  - Write T^n(x) = 1, so 1 = x·3^o/2^n · Π_{odd steps}(1 + 1/(3x_i)), where each factor lies in [1, 4/3].
  - Hence 3^o·x ≤ 2^{n} ≤ 4^o·x, which gives −log2 x ≤ J(x) ≤ λ·o(x) − log2 x.
  - Identification means equal I, i.e. 2δ = J(x) − J(y) ≤ λ·o(x) − log2 x + log2 y. Exponentiate. ∎
- If y never reaches 1 it cannot be identified with x, so the lemma needs no Collatz hypothesis about y.

**Thm N⁺ (integer points of N near a 0-singleton; m70).** Take t0 ∈ {0:0, 1:−5, 1:−8, 1:−12, 1:−20, 1:−36, 1:−68}, and let X = ρ0 = label 0.
- **Finite data (computed by `is/thread0.py` and `nc/evtq`):**
  - (i) comp 0 = {label 0};
  - (ii) at t0 the forest is NEVER and X's saturated class is {X};
  - (iii) at depth 500, X sits on 0 with K_X = 24 (0:0) or 25 (the others), and X is the only label on 0;
  - (iv) Δ := min_{F≠X} (K_F(500) − K_X) = 236, 232, 235, 235, 234, 235, 235 respectively.
- **Claim.** Let v ≥ 500 and let t ≥ 0 be an integer with v2(t − t0) = v. Put σ_t := 3^{K_X}(t − t0)/2^v, an odd positive integer. If o(σ_t) ≤ Δ − 1, then t ∈ N.
- *Proof.*
  1. **Depth-v values.** For t ≡ t0 mod 2^v every label has the thread's first v parities, so its depth-v value at t is c_F(v) + 3^{K_F(v)}(t − t0)/2^v exactly (NB step 2). For X this is σ_t.
  2. **No identification before depth v.** Suppose X and F were identified at a depth j ≤ v at t. They are affine maps on C(t, j) with equal slope and equal value at t, so they agree on C(t, j) ∋ t0. That contradicts (ii).
  3. **Partners after depth v.** Every F ≠ X has y_F = c_F + 3^{δ_F}·σ_t.
     - δ_F = K_F(v) − K_X ≥ Δ, because K_F only grows and X's K is frozen on 0.
     - c_F is a cycle point, or for one transit form of 1:−68 the negative value −9,988.
     - If y_F ≤ 0, F is never identified with X > 0 (sign).
     - If c_F ≤ 0 < y_F, then y_F < 3^{δ}σ, and Lemma B⁺ fails since (4/3)^{δ} > (4/3)^{o}.
     - If c_F ∈ {1, 2}, then (4/3)^{δ−o} ≥ 4/3 > 1 + 2/3^{δ} ≥ y_F/(3^δσ).
  4. **Conclusion.** No label shares I with X, so X's class stays {X} ∌ comp 1. ∎
- **Corollary (infinitely many, in every deep sibling).** The integers in the sibling S_{v+1} are exactly the σ ≡ r_v (mod 3^{K_X}) with σ odd and positive, where r_v ≡ −3^{K_X−k}·p·2^{−v} for t0 = p/3^k.
  - Since 2 is a primitive root mod 3^m for every m, j ↦ (4^j − 1)/3 hits every residue mod 3^{K_X}, along a full class of j mod 3^{K_X}.
  - Each σ = (4^j − 1)/3 is odd with o(σ) = 1.
  - **So for every v ≥ 500, S_{v+1} contains infinitely many nonnegative integers in N.** Hence t0 is an accumulation point of N ∩ Z≥0.
  - These integers are astronomically large. The small ones in §2 come from I-coincidence gaps at moderate v, not from the bound.
- **Heuristic scope (corrected by the mirror control).**
  - J is typically O(√log x). An I-match between the arm and a partner whose K-offset drifts linearly in v therefore needs a large deviation, so at depth only same-cycle partners with frozen δ matter.
  - **Arm on 0:** σ stays bounded, no frozen partners exist (only X is on 0), and Lemma B⁺ turns this into a proof (Thm N⁺).
  - **Arm on −1 (or 1–2, −5, −17):** σ grows like 3^{ρv}, and each frozen same-cycle partner matches with probability of order 1/√v. NEVER is then a probabilistic gap, consistent with the observed rate of about 5%. Lemma B⁺ is too weak to certify it, since o(y) grows faster than the drift.

## 2. Computations (all m70 unless stated)

| test | points | result | oracle(s) |
|---|---|---|---|
| integers t < 2^20, v2(t − t0) ≥ 12, 34 accumulating t0 | 8,704 | all CLOSE | evtq |
| same, r16s4 | 8,704 | all CLOSE | evtq |
| integers t < 2^20, v2 ≥ 12, the other 12 t0 (isolated, undecided, 0:1, 1:0) | 3,072 | all CLOSE | evtq |
| smallest t with v2 ≥ v, v = 12, 14, …, 40, all 46 t0 | 690 | **13 NEVER, all in 0-group cylinders at v ≥ 32**; none elsewhere | ioracle |
| integers t < 2^32, v2 ≥ 22, 7 zero-group t0 | 7,168 | **30 NEVER**, 7,026 CLOSE, 112 OVF in evtq (all 112 CLOSE by ioracle) | evtq + ioracle (30/30 agree) |
| v2 = 200, 300, 500 exactly, 4 integers each, 7 zero-group t0 | 84 | **84 NEVER** | ioracle; 62 also certified by Lemma B⁺ (`cert.py`): 12/28 at v = 200, 22/28 at 300, 28/28 at 500 |
| controls v2 ≥ 12 (world −1: t < 0 integer; world 5: t = j/5 > 0; world 7) | 544 / 869 / 464 | all CLOSE (Q false at 240 / 344 / 0) | evtq |
| controls v2 ≥ 32, 7 zero-group + 7 −1-group t0 (world −1 / world 5 / integers) | 112 / 112 / 12 | 5 / 5 / 2 NEVER, **all around 0-group t0**; world −1: 2 Q-false, 3 Q-true; world 5: 4 Q-false, 1 Q-true | qoracle; integers cross-checked by ioracle (12/12) |
| r16s4: thread points where ρ_h ∈ {preimages of 0, depth ≤ 6} | 126 | all CLOSE | evtq |
| mirror control: v2 = 200, 300, 500 exactly, 2 integers each, the 27 −1-group t0 + 0:1 + 1:0 | 174 | **10 NEVER** (6 at 200/300, 4 at 500), lone ρ0 (8) or ρ1 (2) | ioracle + qoracle (10/10 agree) |
| t = 0 | 1 per pool | CLOSE at 35, m70 and r16s4 | evtq |

**The first 10 integers in N (m70):**
- 282707969 (1:−68)
- 320456705 (1:−68)
- 462424769 (0:0)
- 473229665 (1:−36)
- 671250961 (1:−20)
- 680528577 (0:0)
- 701055593 (1:−12)
- 850175637 (1:−8)
- 902382185 (1:−12)
- 981629457 (1:−20)

The full list is in `is/s_never.txt`.

In every 0-group NEVER case, ioracle reports that X = ρ0 is the **only** label with its I. The lone value is often the minimum of all I's, but not always: at v ≈ 32 it can fall in a gap.

**Validation.**
- ioracle, qoracle and evtq agree on every point run by more than one of them: 2 CLOSE, 5 NEVER at int32 (evtq/ioracle), 12/12 integers (qoracle/ioracle), and 30 + 112 below 2^32.
- `cert.py` also checks the affine identity y_F = c_F + 3^{K_F}(t − t0)/2^v against an exact rational thread replay. On 12 sampled CLOSE integers (11 from the < 2^32 run plus t = 2753) it certifies nothing, as soundness requires. Every point it certifies is NEVER under ioracle.

**CY's unresolved 0:1 and 1:0.**
- **0:1** (ρ0 = 1, ρ1 = −1). The small class is ρ1 alone, on −1, at the maximal K-rate. Integers near it close at every v tested (12–40).
- **1:0.** ρ1 is on 0, but its saturated class at t0 already holds 2,005 comps (3,939 labels, evtq), joined at finite thread depth. CY counts 116 forms on 1–2 in that class; we did not recount them. Integer siblings inherit identifications made by depth v (step 2 of the proof), so ρ1 is not lone. All integers tested close: v = 12–40 by smallest t, and 6 integers at v = 200/300/500 in the mirror control.
- So neither point is a 0-singleton, and Thm N⁺ does not apply. Their isolation in N stays open.

## 3. Next lever
1. **r16s4's root-0 comp cures five of the seven.** Add the 2 extra labels of that comp (197390743735323608 + 3^37·t and 592172231190089375 + 3^38·t; plausibly one helper, not verified) to m70's comp 0. The effects:
   - 1:−5, 1:−8, 1:−20, 1:−36, 1:−68 and 1:0 now CLOSE.
   - 0:0 and 1:−12 stay NEVER, but now through a ρ1 singleton on −1, which is not a 0-class.
   - The 6 integer N-points tested all close.
   - **Concrete pool rule:** never leave a root comp helper-free when that root has a 2-adic thread into 0. Test: evtq on the preimage tree of 0 for each root (`is/zpre.txt`).
2. **The 0-class test is necessary but not sufficient.** A root class on 0 gives *forced* integer points of N, so a pool with one cannot have N ∩ Z≥0 = ∅. Test: evtq on the preimages of 0 for each root; r16s4 passes to depth 6.
   - But the mirror control shows lone-I gaps at depth around −1-group t0 as well, about 5% of integers at v = 200–500 on m70.
   - So "integer points of N need a class on 0" is false for m70.
   - Whether a rich pool (r16s4, full B'_all) has such gaps at depth is open. Next run: the mirror control on r16s4 at v = 200–500, about 25 CPU-min.
   - If gaps appear there too, closure at integers needs a different input from the pool, e.g. frozen same-cycle partners at many K-offsets, so that some I always matches.
3. **Lean.** Lemma I, Lemma B⁺ (an inequality on ℕ), and Thm N⁺ given the depth-500 data are all small. Together they give the pool-free part: "a helper-free root comp whose thread enters 0 makes N ∩ Z≥0 infinite".

## Files (`is/`, run with `python3 -I`)
- **Oracles:** `ioracle.py` (integer, I-invariant), `qoracle.py` (any world q, cycle-min invariant), `cert.py` (Lemma B⁺ certificate plus affine check).
- **Thread data:** `thread0.py` (depth-D thread data: forms on 0, min δ per cycle).
- **Point generators:** `pts.py`, `vscan.py`, `exactv.py`, `ctlpts.py`.
- **Runners:** `run3.sh`, `par3.sh`.
- **Outputs:** `w_*` and `s_never.txt`. The patched pool is `m70p0.lab`.
