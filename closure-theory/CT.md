# targets/CT.md (agent CT, 13 Dec): a finite stopping test around cycle threads?

All numbers were computed with exact integers by our own code (`python3 -I`, plus small C helpers), price e = 30. Nothing is Lean-checked. No posts, no parts, no Lean submissions.
Scripts are in `ct/` (scratchpad/collatz/ct). Work files are in `ct/w/`.
Inputs were read as data only: AC's labels and code, PR's pools and leaf files (`targets/pr/*/BA.tsv.gz`, `F_BA/l_*.txt.gz`), and `ghrepo/bprime-all/bprime_all.py` for fresh pools.
Ops: about 65 CPU-min, at most 1 process at a time, everything under `timeout`. The harness moved two commands to the background (at 120 s and 180 s). Both were stopped with TaskStop at once and rerun in pieces under 170 s.

## Verdict
- **Part 1 is partial: proved for k ≥ D*, sampled for k < D*, with no uniform bound.**
  - A cycle thread is harmless once we know its exact closing depth D*. Cylinders that agree with it to k ≥ D* bits close at depth D*.
  - D* is now computed exactly, with no depth cap. It equals the time at which explicit integers merge in their Collatz orbits.
  - Off-thread siblings at large k (k ≳ 11 on line nine, ≳ 22 on k20) closed within 3–4 levels of leaving the thread. That is exact for line nine, and a sample of 4–6 threads per k elsewhere.
  - There is no uniform bound on E(k) or on D*.
- **Part 2 fails as posed.**
  - The deepest leaves of (2,24) and of the k22 sub-ray are strongly **clustered**: k22's 151 leaves of depth ≥ 22 fall in 12 classes mod 256. But no listed rational thread explains the clusters.
  - The 36 cycle threads and the integer threads with |c| ≤ 20 come no closer to the deep leaves than the best of 40 random threads: median agreement 5 bits for each.
  - Small-integer threads land inside the deep leaves only at the rate that leaf measure predicts.
- **Conjecture R36 is refuted.** R36 says: "all 36 cycle threads close ⇒ the forest closes."
  - **Counterexample:** a Fit sub-pool of line nine's B'_all on which every one of the 36 cycle threads closes (max D* = 72), while the preimage thread ρ1(t*) = −15 **provably never closes**. Three independent implementations agree.
  - The 36-thread evt test (AC's Conjecture T check) is therefore **not** a stopping test for general pools.
- **Part 3:** the candidate test asked for ("36 rational threads plus a depth bound away from them") does not exist in that form. §5 gives the corrected candidate and the exact gap.

## 0. New tool: an exact closure-depth oracle on a dense set of threads (`ct/evtd.c`, `ct/evtd2.c`)
**Setting.** Fix a thread with ρ_h(t*) = c, where c is **any** integer, not only a cycle point. Then t* ∈ Z_(2), and every label value x_F = F(t*) lies in Z[1/3].

**What the oracle does.** It runs the shortcut map on all label values at once, using exact __int128 arithmetic with 3-power denominators.
- At step n, labels with equal (value, slope exponent K) are identified. This is the criterion of AC Thm 4 / Lemma 3.
- The output is either the first n at which the root components connect, or **NEVER**. NEVER is printed once every value sits on one of the five known 3x+1 cycles and 66 more steps pass with no change. On a cycle no new merge is possible, because points are distinct per phase and the K-difference is frozen.
- Overflow is reported as OVF, never as NEVER.

**Integer threads are dense in Z_2**, so this samples the depth function exactly with no depth cap. The one caveat: an integer thread with |c| < 2^B behaves generically only up to about depth B.

**Validation:**

| check | result |
|---|---|
| 36 cycle threads, line nine, vs AC's fx4 thread depths | 36/36 equal |
| 36 cycle threads, k20, vs AC's fx4 thread depths | 36/36 equal, including 59 on (0,1) |
| max over the 36 threads, 7 further class families, vs AC's `cyc_fams.txt` | all equal (34, 44, 24, 26, 29, 22, 21) |
| 300 random 40-bit integer threads, line nine, vs the depth of the containing leaf of PR's closed forest | 300/300 equal |
| pure-Python `Fraction` brute force (`ct/brute.py`) on 3 threads | equal (54, 49, never-connects) |

## 1. Cycle threads (Part 1)
**Lemma 1 (peel; proved).**
- Let a thread t* close at depth D*. Every t ≡ t* (mod 2^D*) has the same node sequence as t* down to depth D*. That holds because the fx4 node at depth n depends only on t mod 2^n.
- So every such t closes at depth ≤ D*.
- Hence near t* only the D* off-thread siblings S_k (t ≡ t* mod 2^k, with bit k flipped) for k < D* need separate closure. "The agreement length is bounded" holds trivially, with bound D*.

**Lemma 2 (exact D*; proved, and computed by evtd).**
- Along a Z[1/3]-thread, labels F and G become identified at the first step m_FG at which T^m x_F = T^m x_G with equal K.
- m_FG ≤ max(τ_F, τ_G) whenever the pair is identified at all. Here τ is the time at which the value enters a cycle: first clear the 3-denominator (one odd step per factor of 3), then follow the integer Collatz orbit.
- D* = min over root-connecting paths (helper edges plus identifications) of the largest m_FG on the path.
- So **closure of a cycle thread is an explicit finite computation over finitely many integer Collatz orbits.** All of them were observed to reach the known cycles.

**Why k20's thread needs 59** (`ct/why.py`).
- The bottleneck identification joins label 8375, value −17179699 (an integer), with label 781, value −5988085/81.
- Both reach −25 on the −17 cycle with equal K. The first enters the cycle at **step 59**.
- So D* = 59 is simply the negative-Collatz entry time of −17179699 ≈ −2^34. That is why AC found it independent of S and unchanged under renormalization.
- On line nine (D* = 19) the bottleneck is a merge before the cycle: −707 → −1060 ← −2120.

**Funnel profiles: excess E(k) = depth(S_k) − k.**

| thread | source | E(k) |
|---|---|---|
| line nine (0,1), D* = 19 | PR's closed forest leaves (`ct/funleaf.py`) | 19,16,15,14,13,11,12,10,9,7,8 for k = 0–10; **≤ 4 for k = 11–18**; forest depth 21 = D* + 2 |
| k20 (0,1), D* = 59 | oracle, 4 threads per k (`ct/funnel2.py`) | median 20 → 14 → 8 → 6 for k = 0–20; **3–4 for k = 22–50** |
| m30 (0,1), a NEVER thread | oracle, 6 threads per k | median ≈ 25–30 for k ≤ 36; 16–31 for k = 40–48; **4–8 (max 16–20) for k = 52–60** |

**Gadget.**
- Past the time N at which every label value on the thread has entered its cycle, the node at depth k along a 1-cycle thread carries forms c_F(k) + 3^{K_F(k)}·w.
  - c_F(k) is periodic in k.
  - K_F(k) is affine in k, with slope 0, 1/2, 1, 2/3 or 7/11 according to the cycle 0, {1,2}, −1, −5 or −17.
  - The relative exponents K_F − K_root are periodic (period 2) for labels in the root's own cycle. Labels in the other cycles drift linearly.
  - So the gadget is **not literally fixed**: 3^K mod 2^m changes with K.
- Empirically the sibling excess is small and roughly constant (3–4) at large k. That includes the neighbourhood of a never-closing thread, so the funnel around a cycle thread is thin.
- **Not proved:** a uniform bound on E(k).

**Consequence (sampled, not a bound).** Near a cycle thread, depth ≤ max(D*, k + E(k)). For large k this was ≈ D* + 4 in the three sampled profiles. For small k, E(k) is just the bulk forest depth: up to 19–20.

**Preimage threads are often deeper than cycle threads.** These are threads where a root value is a small integer, so a child's cycle thread.

| family / pool | max over the 36 cycle threads | deepest small-integer thread |
|---|---|---|
| gate_all | 34 | 61 (ρ1 = −6) |
| k19_oddu | 44 | 45 |
| m20 thinned line nine | 74 | 149 (ρ0 = −96 → … → −1 in 8 steps) |
| k20 | 59 | 59 (ρ1 = −4) |

So the 36 cycle threads do not bound the depth of rational threads.

## 2. Generic deep leaves (Part 2)
**Cycle threads.** The exact D* over all 36 cycle threads (`ct/evtd.py`):

| target | max D* | forest depth |
|---|---|---|
| (2,24) | 15 | 18 |
| k22 sub-ray | 17 | 24 |

No deep leaf of these targets is in a cycle-thread funnel.

**Clustering of deep leaves** (`ct/clus.py`). Deep means depth ≥ 22 for k22 and ≥ 17 for (2,24).

| target | deep leaves | classes mod 2^8 | classes mod 2^12 | largest clusters |
|---|---|---|---|---|
| k22 sub-ray | 151 | 12 | 25 | 53 leaves ≡ 92 mod 256; 27 ≡ 2908 mod 4096 |
| (2,24) | 119 | 19 | 37 | 72 ≡ 16 mod 32 |

**Do the clusters sit on listed threads?** For each thread, measure its 2-adic agreement with every deep leaf, and take the median over the leaves. The table shows the best thread in each list.

| target | 36 cycle threads | integer threads, |c| ≤ 20, both arms | 40 random threads (control) |
|---|---|---|---|
| k22 sub-ray | (0,1): median 5, max 11 | ρ0 = −15: median 4, max 8 | median 5, max 6 |
| (2,24) | (1,−34): median 5, max 7 | ρ1 = −2: median 5, max 18 | median 5, max 9 |

**So the clusters are not funnels of these threads.** The one exception is the single depth-18 leaf of (2,24) that contains ρ1 = −2, whose exact depth is 18.

**The deepest spine of k22** is the greedy path to the depth-24 leaf 6082743. Sibling max depths along it, for k = 0–23:
23 23 20 21 22 19 19 18 22 21 20 21 23 20 18 19 17 22 21 20 21 23 23 24.
- The deep mass is spread along the path: siblings reach depth 23 at k = 0, 1, 12, 21 and 22.
- This is not the funnel profile of one thread, whose sibling depth would be about k + 4.

**Fixed-in-advance preimage list** (`ct/leafpre.py`): ρ_h(t*) = c for |c| ≤ 3000 and h ∈ {0,1}, 12,002 threads. Each count below is list threads inside leaves of that depth / count expected from leaf measure.

| target | counts by depth |
|---|---|
| (2,24) | 16: 86/87, 17: 12/8.5, 18: 3/1.2 |
| k22 sub-ray | 19: 36/27.8, 20: 4/6.5, 21–24: 0/1.6 |

- This tests containment, i.e. agreement to all d bits. Funnel siblings would not show up in it. The agreement table above covers that case.
- **Verdict:** the deep leaves sit in a few depth-5 to depth-12 cylinders. The cause is **unexplained**: it is neither a cycle-thread funnel nor a small-preimage funnel. PR's open-node counts per level decay by a ratio ≈ 0.4–0.46 for k22 (d = 17–21) with no flattening, whereas line nine's flattening is the signature of its D* = 19 thread.

**Conjecture "every never-closing thread is rational".** Deep leaves of closing forests cannot test it, so it was tested on non-closing (thinned) pools. Each thinned pool below takes every m-th helper (m-th) or keeps each helper with probability 1/rate and the given seed (rN sK).

| pool | 36 cycle threads | NEVER found among |c| ≤ 300–2000 (both arms) and random 60-bit threads |
|---|---|---|
| m5 | all close, max 40 | 0 of 600 random |
| m20 | all close, max 74 | 0 of 1000 random + 1001 small |
| r16 s4 | **all close, max 72** | **ρ1 = −15 NEVER** (ρ0 side: 0 of 601 small; 0 of 100 random) |
| m30 | (0,1) = (1,−1) NEVER | none beyond (|c| ≤ 30) |
| r22 s2 | 3 NEVER | 13 small NEVER |
| r22 s3 | 2 NEVER | 11 small NEVER |
| r25 s1 | (1,0) NEVER | ρ1 ∈ {−3, −2, 0} |
| m50 | 8 NEVER | not tested |
| m70 | 11 NEVER | not tested |

- In every non-closing pool where we looked, a rational (integer) never-closing thread was found.
- **r16 s4 is the R36 counterexample.**
  - ρ1(t*) = −15 never connects: evtd2 and AC's `ac/evt.py` both say NEVER, and `ct/brute.py` shows all 55,773 values on known cycles at step 480 with the roots still apart.
  - Its orbit is −15 → −22 → −11 → −16 → −8 → −4 → −2 → −1, so it is the −1-cycle thread of the depth-7 child.
  - The pool is in Fit (a subset of B'_all), so Lemma 2 of AC.md applies.
  - Pool: `ct/w/l9_r16s4.tsv`, labels `ct/w/l9_r16s4.lab`.
- No irrational-only never-closing set was found. Random sampling cannot see a measure-zero one, though. A beam search (`ct/dive.py`) on m70 found threads up to depth 181 that are 8 bits from any cycle thread and are not NEVER. This is inconclusive.

## 3. B'_all itself (fresh pools): no NEVER anywhere

| buyer | log2 S | max over the 36 cycle threads | small integers (both arms), max depth | NEVER |
|---|---|---|---|---|
| line nine | 47.4 | 19 | |c| ≤ 20: 16 | 0 |
| (2,24) | 47.4 | 15 | |c| ≤ 60: 18 | 0 |
| k22 sub-ray | 45.4 | 17 | ρ0, |c| ≤ 150: 19 | 0 |
| gate_all | 36.7 | 34 | 61 | 0 |
| k19_oddu | 37.7 | 44 | 45 | 0 |
| k20 | 38.7 | 59 | |c| ≤ 60: 59 | 0 |
| k21 | 39.7 | 24 | 30 | 0 |
| k22 | 40.7 | 26 | 26 | 0 |
| k23 | 41.7 | 29 | 26 | 0 |
| k24 | 42.7 | 22 | 21 | 0 |
| axis | 42.7 | 21 | 27 | 0 |
| random seed 28 | 40.3 | 39 | 34 | 0 (also 100 random threads: max 22) |
| random seed 11 | 59.2 | 4 | 4 | 0 |

- The first three are closed forests, so this row is a consistency check.
- Unless marked, the small-integer range is |c| ≤ 20 for the families and |c| ≤ 40 for random seed 11.

## 4. Strongest precise statements
1. **Theorem (exact rational-thread depth).** For any (A,S), any Fit pool and any thread with ρ_h(t*) ∈ Z (more generally, all label values in Z[1/3]), the closure depth is exactly computable with no cap. It equals the min-max merge time of Lemma 2, or NEVER, which is a certificate of non-closure. Validated against 3 independent methods.
2. **Theorem (peel).** A thread that closes at D* closes its whole 2^−D* neighbourhood at depth ≤ D*.
3. **Refutation of R36.** There is a Fit pool, a sub-pool of line nine's B'_all, on which all 36 cycle threads close but the forest provably never closes.
4. **Empirical.**
   - Off-thread excess E(k) was about 3–4 at large k, near both closing and never-closing cycle threads. This is exact on line nine and sampled elsewhere.
   - Deep leaves of the B'_all forests for (2,24) and the k22 sub-ray are clustered, but not in funnels of cycle or small-preimage threads.

## 5. Corrected candidate test, and the exact gap
**Candidate (decision procedure, no depth bound needed).**
1. Run the oracle on the preimage list P_M = {ρ_h(t*) = c : |c| ≤ M, h ∈ {0,1}}. P_M contains the 36 cycle threads.
2. If any thread is NEVER, the pool provably fails.
3. Otherwise run fx4 until it closes.

This terminates on every input **iff Conjecture P(M)** holds: "if some thread never closes, some thread of P_M never closes."

**Evidence (weak, partly circular).**
- Every pool called non-closing above was identified as such by a P_M NEVER thread. So "every non-closing pool has a P_300 NEVER" is true by construction.
- The pools with no P_M NEVER (m5 and m20) are **undecided**: their depth is over 63, beyond fx4.
- The m70 dive ran on a pool that already had NEVER threads.
- The real support is that random 60-bit threads never gave NEVER in any pool (2,300 samples).

**Gap, located.**
- **(a) The size of M.** The counterexample needed c = −15 at preimage depth 7, and nothing bounds the preimage depth a priori. By renormalization, P_M of a child is a set of preimage threads of the parent, so a bound must come from a type recurrence. AC's obstacle (a) is unchanged.
- **(b) Irrational-only never-closing sets.** None was seen. Excluding them needs the parity-coded never-closing set to be sofic, i.e. a finite type quotient. Then it would contain an eventually periodic thread, which is rational.
- **(c) A depth bound for the cost of step 3.** The deepest leaves of (2,24) and k22 cluster in a few cylinders that no listed rational thread explains (§2). So "a depth bound away from the rational threads" has no basis yet. The trend ds max ≈ 80 − 1.34·log2 S stays a trend.
- **Not run:** k21 sub-ray, k23 sub-ray, ray 29, and the k24 sieved hull (budget).
