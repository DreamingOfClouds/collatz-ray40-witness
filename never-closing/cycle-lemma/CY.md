# targets/CY.md (agent CY, 13 Dec): the two-phase −1 lemma on the −5 and −17 cycles (part think-66829dc4fdbe)

Every number here was computed with exact integers or rationals (Python `fractions`, run with `python3 -I`), using our own scripts in `cy/`. Nothing is Lean-checked. No posts, no Lean, no collatz_status, no part actions.
- **Inputs, read as data only:** `ct/w/l9_m70.lab`, `ct/w/l9_r16s4.lab`, `ghrepo/never-closing/n1_eff_rational_never.tsv.gz`, and NB's existing sibling logs `nb/w/m70p/*.sib`.
- **Ops:** about 50 CPU-min in total, ≤ 3 processes, everything under `nice -n 15` and `timeout` ≤ 165 s, foreground only.
  - One early census call used a backgrounded subshell `( … &)`. It crashed at once on an argument error and was replaced by `xargs -P 3`.
  - One `rsib … all` run with CAP = 200,000 was killed by the memory watcher (exit 137). Its other half had completed, and it was not rerun.

## Verdict
1. **The merge rule is exact and simple.** Take two sibling forms and write the second as Y = 3^δ·X + r. One T-step is then a walk on the state (δ, r), driven by the parity bit of X, which is a fresh fair bit on the sibling (Lemma W).
   - X and Y are identified exactly when the walk reaches (0, 0).
   - (0, 0) can be entered from only two states: (1, 1) with X odd ("Y = 3X + 1"), or (−1, −1/3) with X even ("X = 3Y + 1").
   - **The −1 lemma is a pincer.** One node holds partners in both entry states, so both children close. On −1 the partners at δ = ±1 reach a pincer after one forced step, because r = c − 3c = 2 there.
   - **No one-step pincer exists on −5 or −17:** 3c + 1 and 3c + 2 are never on the same cycle. Later pincers do exist, since the parity splits of §2 close.
   - Over all K-offsets (a merge within j steps forces |δ| ≤ j, so the search is complete), the shallowest merges are at step 4 on 1/8 of the children (−5) and at step 5 on 1/16 (−17), against step 2 on 1/2 for −1.
2. **(P_c) is well-defined, persistent, and achievable; the smallest pattern found has 24 forms.**
   - **Definition.** (P_c) says that the C-restricted sibling closes at all L phase rotations.
   - **Persistence.** On one cycle the sibling is exactly L-periodic in d, through the map s ↦ 3^o·s (Thm R).
   - **Closure claim.** (P_c) at depths d1, …, d1 + L − 1 gives closure of every sibling at depth ≤ d + m_c for all d ≥ d1. So t0 is isolated, and every integer t ≡ t0 mod 2^{d1} closes at depth ≤ log2(q·t + |u|) + m_c.
   - **Persistence holds from any d1, by monotonicity alone,** as in NB step 1; Thm R gives the equality version for d ≥ N.
   - **Pattern sizes.** On −5 a 24-form greedy-minimised parity split closes with m_c = 6 (a local minimum, not proved minimal). On −17 a 99-form parity split closes with m_c = 11. In the searched windows, no −5 pattern with ≤ 8 forms (|δ| ≤ 2) or ≤ 6 forms (|δ| ≤ 3) closes within 14 levels. That search counts a pattern as non-closing once its BFS passes about 300 open nodes.
3. **Obstruction theorem (pool-independent, finite exact check).** A root class that is a single form on the −5 or −17 cycle is never isolated, whatever the rest of the pool contains: every cycle, every K-offset, any number of forms.
   - For each of the 3 + 11 phases there is an explicit point at which that form is never identified with anything (Thm O, table O).
   - The mechanism is to push X into −1's basin at a small positive σ. X then keeps negative values and gains K at the maximal rate. So partners either fall behind in K (slope balance) or are positive (T preserves sign).
   - Restricted to the −5 cycle, the two-form class {(−10, K), (−7, K)} of m70 (0, −3) also has a never-merging point at the rotation where it sits at (−10, −7), i.e. d ≡ 480 mod 3. So (P_{−5}) fails there.
4. **Test on all 61 table points (47 distinct t0).**
   - **In every NEVER point, the arm that ends on −5 or −17 sits in the big root class.** The small class is one form on −1 (or on 0), plus at most 1–3 forms on −5/−17 at four t0. So (P_{−5}) and (P_{−17}) fail at every point, and the isolating mechanism is always the −1 lemma when it exists.
   - **7 of the 47 t0 are isolated:** NB's 6 m70 t0 (7 grid points) plus r16s4 1:−15. On m70 the full forest closes at d+2 at D = 480 for every probe.
   - **34 t0 have explicit never-closing points in every sibling at every depth d ≥ D0** (D0 = 480, or 600 for 3 points), proved uniformly in d by Thm O′. So they are not isolated, and this is exact.
   - **The 4 t0 whose small class carries −5/−17 forms** (0:−88, 1:−84, 0:−32, 0:−3) have exact failure witnesses only at sampled depths: d = 480 for all four, and also 481 and 483 for two of them. **Their isolation is undecided.** One witness only shows that the sibling at that depth does not close, and their small class mixes −1 with −5/−17, so its offsets drift and Thm R does not apply. (P_c) fails provably for each (Thm O, and the pair version for 0:−3).
   - **Split of the 47 t0:** 7 isolated, 34 not isolated (uniform in d), 4 undecided with sampled witnesses, 2 unresolved.
   - **2 t0 are unresolved:** 0:1 and 1:0, the arms on 0 or 1–2 (NB's last row).
5. **Mixed hypothesis: confirmed as an obstruction, not refuted.**
   - A merge needs |δ| ≤ number of steps (Lemma B). Cross-cycle offsets drift linearly: −1/−5 by 1 per 3 steps, −1/−17 by 4 per 11, −5/−17 by 1 per 33, 0/−1 by 1 per step, 1–2/−1 by 1 per 2.
   - So a cross-cycle pair can contribute only on a bounded window of d, and that pair cannot give eventually uniform closure. A finite family of such pairs gives at most finitely many windows.
   - At the witness points, the drift provably pushes every cross-cycle partner out of the slope-balance window (the "settled" step of `wit.py`). So cross-cycle forms cannot rescue isolation for singleton classes.
   - Mixed classes whose links are all same-cycle should stay periodic in d; the period was never computed or tested here. They are not excluded, but no data point has one.

## 1. Cycles (verified, `cy/cyc.py`)
T(n) = n/2 (n even), (3n+1)/2 (n odd).

| cycle | orbit | L | odd steps o | odd density |
|---|---|---|---|---|
| −1 | −1 | 1 | 1 | 1 |
| −5 | −5, −7, −10 | 3 | 2 | 2/3 |
| −17 | −17, −25, −37, −55, −82, −41, −61, −91, −136, −68, −34 | 11 | 7 | 7/11 |

The other cycles in the data are 0 (density 0) and 1–2 (density 1/2). At D0 every form value of every point lies on one of these five cycles; this was checked, not assumed.

## 2. Symbolic part
**Setting** (as in NB step 2).
- At thread depth d ≥ N (the snapshot), every form on the sibling t = t0 + 2^d·s (s odd) is F = c_F + 3^{K_F}·s, with c_F on a cycle.
- This is an exact affine identity, and identification means equal (value, K) as affine maps on a cylinder (AC Thm 4).
- Classes are final for d ≥ N (DC4 Thm S).

**Lemma W (pair walk; exact).** Let X and Y be forms with Y = 3^δ·X + r as affine maps, with r ∈ Z[1/3] and parity taken as the 2-adic parity of r. The parity of Y is the parity of X + r. Let b be the parity of X: on a sibling it is a fresh bit at every step, since X = A + 3^K·w with w free. One T-step maps (δ, r) to:
- if r is even and b = 0: (δ, r/2);
- if r is even and b = 1: (δ, (3r + 1 − 3^δ)/2);
- if r is odd and b = 1 (X odd, Y even): (δ − 1, (r − 3^{δ−1})/2);
- if r is odd and b = 0 (X even, Y odd): (δ + 1, (3r + 1)/2).

X and Y are identified iff the state is (0, 0).
- *Proof.* Substitute into T. Identity of affine maps means slope and constant agree, i.e. δ = 0 and r = 0. ∎
- `cy/walk.py check` reproduces `cy/sym.py`'s direct form DFS measures exactly (e.g. −5/−7 at δ = 0: 0.367676; −5/−5 at δ = ±1: 0.136719, within 14 steps).

**Lemma E (entries).** (0, 0) is entered only from (1, 1) with X odd, or from (−1, −1/3) with X even.
- From (0, r) the state stays at δ = 0, with r = 0 iff it was already 0.

**Lemma P (pincer; the abstract forced identity).** Suppose at some node X has partners Y⁺ = 3X + 1 and Y⁻ with X = 3Y⁻ + 1, as affine maps. Then X is identified with Y⁺ on the child where X is odd and with Y⁻ on the child where X is even. If Y⁺ and Y⁻ lie in classes other than X's and are joined to the other root, both children close one step later.
- *Proof.* If X is odd: T(X) = (3X + 1)/2 = Y⁺/2 = T(Y⁺). If X is even: Y⁻ = (X − 1)/3 is odd, and T(Y⁻) = (3Y⁻ + 1)/2 = X/2 = T(X). ∎

**−1 recovered.**
- X = −1 + σ (σ = 3^K·s odd), with partners at δ = ±1. The start states are (1, 2) and (−1, −2/3). X is even, so the first step is forced, and gives (1, 1) and (−1, −1/3): a pincer.
- The children are σ ≡ 3 mod 4 (partner +1) and σ ≡ 1 mod 4 (partner −1), in X's own coordinate (`cy/shallow.py`). This is NB's lemma.
- **Why only −1 works this way.** A one-step-to-pincer start needs r ∈ {1, 2} at δ = 1, i.e. c_j = 3c_i + 1 or 3c_i + 2 on the same cycle.
  - On −1: 3(−1) + 2 = −1. ✓
  - On −5: none of −14, −13, −20, −19, −29, −28.
  - On −17: none of the 22 values 3c + 1, 3c + 2.

**General rule (which blocks merge on which children).** Pair (c_i + σ, c_j + 3^δ·σ) merges exactly on the bit paths of X along which the Lemma W walk from (δ, c_j − 3^δ·c_i) reaches (0, 0). Lemma B (below) forces |δ| ≤ number of steps. `cy/shallow.py C S` lists every merge within S steps, as cylinders σ_X mod 2^j.

The shallowest merges are these. Each covers 1/2^{j−1} of the children.
- The list is complete over all δ: `sym.py −5 4 4` and `sym.py −17 5 5` search every |δ| ≤ j.
- Every other pair merges only at step ≥ 5 (−5) or ≥ 6 (−17).

| cycle | pair (X, Y) | δ | step | child σ_X | common image |
|---|---|---|---|---|---|
| −5 | (−5, −7) | 0 | 4 | 15 mod 16 | 2 + 3w |
| −5 | (−5, −7) | 1 | 4 | 13 mod 16 | 2 + 3w |
| −5 | (−7, −5) | −1 | 4 | 7 mod 16 | 2 + 3w |
| −17 | (−25, −68) | 1 | 5 | 19 mod 32 | — |
| −17 | (−37, −41) | 0 | 5 | 25 mod 32 | −1 + 3w |
| −17 | (−41, −37) | 0 | 5 | 25 mod 32 | — |
| −17 | (−68, −25) | −1 | 5 | 25 mod 32 | — |

For comparison, −1 merges at step 2 on 1/2 of the children.
- **Pair measures saturate below 1.** For example −5/−7 at δ = 0 reaches 0.368 within 14 steps. A single pair never covers a sibling.

**(P_c), the analogue of (P).**
- *Definition.* For d ≥ N let S_C(d) be the multiset of (phase, K − K_min, class) of the forms on cycle C. The C-restricted sibling at depth d is the sibling forest of these forms alone. (P_c)(d) holds if it closes on every child within m levels. That is a finite union-find computation (`cy/rsib.py`, or `cy/cylib.sib` on a synthetic S).
- *Monotone.* Dropping forms only removes identifications, so restricted closure implies full closure.

**Thm R (persistence; proved).** For d ≥ N, S_C(d + L) = S_C(d) with every K raised by o, and the classes are unchanged.
- So the C-restricted sibling at d + L is the one at d under s ↦ 3^o·s. That map is a bijection of the odd 2-adics, and it maps cylinders mod 2^j onto cylinders mod 2^j, so the closure depth is preserved cylinder by cylinder.
- *Proof.*
  - Every C-form stays on C, its phase advances by one per step, and K gains [c odd].
  - Over one turn every C-form gains exactly o, so the δ's are frozen.
  - Classes are final after N (Thm S), and no form enters C after N.
  - The forms in the s-variable at d + L are c + 3^{K+o}·s, which equal the forms at d evaluated at 3^o·s. ∎
- Hence (P_c) needs checking only at L consecutive depths: 3 for −5, 11 for −17. Note the d ↦ d+1 rotation: c ↦ T(c), δ ↦ δ + [c odd] − [c_ref odd].
- **Thm R′ (any d1; monotone).** The requirement d ≥ N is not needed for persistence.
  - Forms on C at d stay on C with frozen relative K. Classes only merge, and forms only arrive.
  - So the C-configuration at d + L contains the configuration at d rescaled by s ↦ 3^o·s, with coarser classes.
  - Restricted closure is monotone in forms and in class merges.
  - So (P_c)(d1), …, (P_c)(d1 + L − 1) give closure within m_c at every d ≥ d1, by induction on d. This is NB's step 1, transported. The per-point Lean certificate is then the thread prefix to d1 plus the C-forms present at d1, …, d1 + L − 1.

**Closure claim.**
- If (P_c)(d1 + r) holds for r = 0, …, L − 1 with depths m_r, put m_c = max m_r. Then by Thm R every sibling at depth d ≥ d1 closes by depth d + m_c, and by Thm 1 (n-47d9a712de) C(t0, d1) ∩ N = {t0}.
- Corollary (integers): every integer t ≡ t0 mod 2^{d1} closes at depth ≤ v2(qt − u) + m_c ≤ log2(q·t + |u|) + m_c. This uses the same leaf / Fit / H_sound argument as NB.
- Here m_c is O(L), not 2: m_{−5} = 6 and m_{−17} = 11 for the patterns below.

**Existence and size of (P_c) patterns (synthetic, `cy/rotpar.py`, `cy/minimize.py`, `cy/minpat.py`).**

| cycle | pattern | forms | closes at every rotation within |
|---|---|---|---|
| −5 | parity split: class A = all (phase, δ) with δ even, class B = δ odd, \|δ\| ≤ 6 | 39 | 5 |
| −5 | greedy-minimised parity split (\|δ\| ≤ 4) | 24 | 6, 6, 5 |
| −17 | parity split, \|δ\| ≤ 4 | 99 | 7, 7, 7, 7, 7, 8, 7, 11, 8, 6, 8 |

The greedy-minimised −5 pattern is:
- **A:** (−10, −2), (−10, 0), (−10, 2), (−10, 4), (−7, −4), (−7, −2), (−7, 0), (−7, 2), (−7, 4), (−5, −4), (−5, −2), (−5, 0);
- **B:** (−10, ±1), (−10, ±3), (−7, ±1), (−7, ±3), (−5, ±1), (−5, ±3).

- **Exhaustive negative search (−5, closure within 14 levels at all 3 rotations):** 0 patterns with k = 4 forms (|δ| ≤ 3), k = 5, 6, 7, 8 (|δ| ≤ 2), or k = 6 (|δ| ≤ 3).
- **Phase splits do not close.** Class A = all forms at one phase, class B = the other phases: two rotations close at 5, and the third, with A at −10, does not close within 16 levels.
- **Validation.** The same search on −1 finds exactly one 3-form pattern: A = {(−1, 0), (−1, 2)}, B = {(−1, 1)}, closing at 2. That is NB's lemma.

## 3. The obstruction (singleton classes)
**Lemma S (sign).** n < 0 ⇒ T(n) < 0, n > 0 ⇒ T(n) > 0, and T(0) = 0.

**Lemma B (slope balance).** If X (slope K) and Y (slope K + δ) are identified at step j, then δ = o_X(j) − o_Y(j). Equivalently δ = e_Y(j) − e_X(j) with e = number of even steps.
- So |δ| ≤ j.
- If X's orbit reaches −1 after e_X even steps, then δ ≥ −e_X.

**Lemma Z (size).** For negative integers, |T(n)| ≥ |n| when n is odd, so |T^j(y)| ≥ |y|/2^{e_y(j)}.
- So identification at a step where |X| ≤ X_max needs |y| ≤ X_max·2^{δ+e_X}.

**Thm O (pool-independent).** Let C ∈ {−5, −17} and let c be any phase of C. Take x and σ = x − c (odd) from table O; then x < 0 and the orbit of x reaches −1. Let c′ be on any of the five cycles and δ any integer, with (c′, δ) ≠ (c, 0). Then the forms X = c + σ (slope K) and Y = c′ + 3^δ·σ (slope K + δ) are never identified.
- *Proof.*
  - δ < −e_x is excluded by Lemma B.
  - If σ > 0 and δ is so large that y = c′ + 3^δ·σ > 0, the pair is excluded by Lemma S, since x's orbit is negative.
  - Every remaining (c′, δ), from 0 to 51 per phase, was decided by exact orbit comparison until both orbits are periodic (`meets()`, `cy/avoid.py` / `cy/wit.py pool`): no identification. ∎

Table O (`python3 -I cy/wit.py pool`). The −5 rows have σ = 3, 5, 9 and the −17 rows σ = 15, 23, 35, 53, 81, 39, 59, 89, 135, 67, 33.

| cycle | phase c | x | e_x | partners checked | merging partners B |
|---|---|---|---|---|---|
| −5 | −5 | −2 | 1 | 51 | ∅ |
| −5 | −7 | −2 | 1 | 44 | ∅ |
| −5 | −10 | −1 | 0 | 23 | ∅ |
| −17 | −17 | −2 | 1 | 30 | ∅ |
| −17 | −25 | −2 | 1 | 24 | ∅ |
| −17 | −37 | −2 | 1 | 19 | ∅ |
| −17 | −55 | −2 | 1 | 15 | ∅ |
| −17 | −82 | −1 | 0 | 2 | ∅ |
| −17 | −41 | −2 | 1 | 18 | ∅ |
| −17 | −61 | −2 | 1 | 14 | ∅ |
| −17 | −91 | −2 | 1 | 10 | ∅ |
| −17 | −136 | −1 | 0 | 0 | ∅ |
| −17 | −68 | −1 | 0 | 3 | ∅ |
| −17 | −34 | −1 | 0 | 9 | ∅ |

`cy/avoid.py` found a second, independent set of points (−17 phases e.g. x = −4, −8, −16, …).

**Corollary.** Suppose that after the snapshot N one root class is a single form X on −5 or −17. Then for every d ≥ N the sibling at depth d contains the never-closing point t*_d = t0 + 2^d·3^{−K_X(d)}·σ_{phase(d)}. So t0 is not isolated, and no (P_c) and no mixed configuration can isolate it.
- The R0 class stays {X} at t*_d, because X is never identified with any form.
- Every form at t*_d is c′ + 3^{δ}·σ with c′ on a known cycle.

**The same machinery for −1 and 0 singletons (Thm O′, per point).** B(c, x), the set of (c′, δ) identified with X at x, is finite for any c, by Lemmas B, S and Z.
- For −1: x = −6 gives B = {(−1, +1)}, and x = −2 gives a set containing (−1, +1).
- For 0: x = −1 gives B = {(1, 1)}.
- `cy/wit.py LAB D0 points` then shows, for every d ≥ D0, that the partners present avoid B(c, x) for some x:
  - partners on X's own cycle have frozen δ and are checked at every phase;
  - drifting partners are followed until they leave B's δ-window on the side they drift to, for good.
- That gives explicit never-closing points in every sibling, uniformly in d.
- The −1 singletons that resist every x up to −29 are exactly NB's (P)-points, plus 0:1 (§4).

**Two-form class (0:−3, restricted to −5).** Take σ = −131: X1 = −10 + σ = −141 and X2 = −7 + σ = −138, both reaching −1. Neither is identified with any −5-cycle form outside the class, at any K-offset (`cy/pairwit.py only-5`).
- This covers the rotation where the pair sits at (−10, −7), i.e. d ≡ 480 mod 3. There the −5-restricted sibling never closes, so (P_{−5}) fails.
- The other two rotations were not checked.
- Against all five cycles, no common σ with |σ| < 200 works.

**Exact obstruction statement (answer to "if no finite pattern can cover all children").**
- Finite covering patterns do exist on −5 and −17 (§2). They need both classes to carry several forms of the cycle. Every class with one form on the cycle fails, for every M and every environment (Thm O).
- The data never provide more than one form (−17) or two forms at the same K (−5) in the small class.

## 4. Test: replay table (m70, plus r16s4 1:−15)
Points are written h:u, meaning ρ_h(t0) = u; table aliases are given in brackets.
- **D0:** 480 (all periodic), except 600 for 0:−16, 0:−71 and 1:−68.
- **"fullw"** means the full forest at t* = t0 + 2^D·3^{−K_X}·(x − c_X) is followed exactly until every value is periodic (snapshot, DC4 Thm S). NEVER is therefore an exact certificate that t* ∈ N, independent of every lemma here.
- **Arms on −5/−17:** 29 of the 61 table points have an arm on −5 and 17 have an arm on −17. In each, the census at D0 (`cy/census.py`) puts that arm in the big root class.

| class | t0 (h:u, [aliases]) | small root class at D0 | result | evidence |
|---|---|---|---|---|
| **isolated** (−1 lemma; d1 from NB) | 0:−95 (d1 60); 0:−22 [1:−70] (62); 1:−63 (72); 1:−71 (100); 1:−30 (101); 1:−15 (113; r16s4 86) | one form on −1, with opposite partners at δ = ±1 | every sibling closes at d+2 | fullw on m70: all 7–12 probes x close at +2 at D = 480; r16s4 checked by wit.py only, at D0 = 520; rsib −1 at 480 and 481: closes at rel 2, widths [1, 0]; wit: no witness; NB's C replay to 699 |
| **not isolated, uniform in d** (Thm O′) | x = −2 (24 t0): 0:−1 [1:−7], 0:−8 [1:−28], 0:−12 [1:−40], 0:−16 [1:−52], 0:−28 [1:−88], 0:−29 [1:−91], 0:−30 [1:−94], 0:−39, 0:−43, 0:−44, 0:−53, 0:−56, 0:−59, 0:−60, 0:−64, 0:−71, 0:−84, 0:−96, 1:−2, 1:−9, 1:−21, 1:−24, 1:−44, 1:−72 | one form on −1 | t*_d with x = −2 is in N for **every** d ≥ D0 | wit.py; fullw NEVER at D = 480, and at 700 and 701 for 0:−96 and 0:−56 |
| | x = −4 (3 t0): 0:−4 [1:−16], 0:−11 [1:−37], 1:−14 | one form on −1, partner at δ = +1 | t*_d with x = −4 is in N for every d ≥ D0 | wit.py; fullw NEVER at 480, and at 700 and 701 for 0:−4 and 0:−11 |
| | x = −1 (7 t0): 0:0 [1:−4], 1:−5, 1:−8, 1:−12, 1:−20, 1:−36, 1:−68 | one form on 0 | t*_d with x = −1 is in N for every d ≥ D0 | fullw NEVER at 480, and at 700 and 701 for 1:−12 and 1:−5 |
| **small class with −5/−17 forms; isolation undecided (sampled witnesses only)** | 0:−88 | {−1, −17 form (−34; δ = −167)} | NEVER at D = 480 for x = −9 (anchor −17 form); none found at 481–483 among 41 probes | fullw; −17-restricted sibling: Thm O; rsib −17 at 480 and 481 open to rel 16 and 17, widths ×1.88 per level; NB: no closure at d = 200–231 within 31 levels |
| | 1:−84 | {−1, −17 form (−41)} | NEVER at 480 for x = 14 (anchor −17); none found at 481–483 among 46 probes | fullw; −17-restricted: Thm O; rsib all at 480 open to 17 |
| | 0:−32 [1:−100] | {−1, −5 form (−5)} | NEVER at 480 for x = −8, −10, −14, −20, −22, −28, −34; at 481 for x = −10; at 483 for x = −8 | fullw; −5-restricted: Thm O; rsib −5 open to 16 |
| | 0:−3 [1:−13] | {−1, −17 (−91), −5 (−10, −7)} | NEVER at 480 for x = −125 and x = 19; at 483 for x = 37 (anchor −5) | fullw; −5-restricted: pair theorem (σ = −131); −17-restricted: Thm O; rsib −5 / −17 / both / all open to rel 16–18 |
| **unresolved** | 0:1 [1:−1] | one form on −1; partners at δ = ±1 lie in *other* classes (not R0) | no witness among about 80 probes at D = 480; every probe closes at +9…+28 | NB: 5-node shape on the window d = 282–300, break at 301 |
| | 1:0 | 116 forms on 1–2 (type T) | no witness among about 55 probes at 480 | NB: window to 301 |

Probes where fullw found no witness at 481–483 (0:−88, 1:−84) or at 482 (0:−32, 0:−3) are open questions about that depth only; they do not mean closure.

**Integer bound, where it applies:** the isolated rows inherit NB's corollary (closure at ≤ log2(q·t + |u|) + 2). No row here gains a new isolation.

## 5. Mixed hypothesis
**Lemma B and drift settle it.**
- A pair with K-offset δ needs ≥ |δ| steps.
- The offset between forms on cycles of densities ρ1 ≠ ρ2 changes by (ρ1 − ρ2) per step on average: 1/3 for −1/−5, 4/11 for −1/−17, 1/33 for −5/−17.
- So a cross-cycle link closes a sibling within m levels only while |δ(d)| ≤ m, a window of about m/|ρ1 − ρ2| depths.
- An eventually uniform closure therefore uses only same-cycle links. Same-cycle links in mixed classes stay periodic, and are allowed.

**At witness points the drift is decisive.**
- For a −1 singleton every non-−1 partner falls below −e_x, and then cannot be identified with X (Lemma B).
- For a 0 singleton every non-0 partner rises above B's window.
- For −5/−17 singletons Thm O excludes every partner outright.

So the NB note is confirmed: cross-cycle merges drift, and they cannot give the periodic certificate. The task's example of forms on −1 and on −5 in the two classes is covered by this.

## 6. Lean-ready statements (integer arithmetic on c + 3^K·s, s odd)
Write T(n) = if n % 2 = 0 then n/2 else (3n+1)/2 on ℤ.
1. **Concrete forced identities** (each is ∀ w : ℤ; checked for |w| < 5000, and each image has exactly one odd step on both sides, so the slopes agree):
   - **−1:** T^[2](2 + 4w) = T^[2](8 + 12w) = 2 + 3w. This is X = −1 + σ and Y = −1 + 3σ at σ = 3 + 4w.
   - **−5:** T^[4](10 + 16w) = T^[4](8 + 16w) = 2 + 3w. This is X = −5 + σ and Y = −7 + σ at σ = 15 + 16w; in form terms, c ∈ {−5, −7} and 3^K·s = 15 + 16w.
   - **−17:** T^[5](−12 + 32w) = T^[5](−16 + 32w) = −1 + 3w. This is X = −37 + σ and Y = −41 + σ at σ = 25 + 32w.
2. **Pincer (Lemma P).** ∀ X Y⁺ Y⁻ : ℤ, Y⁺ = 3X + 1 → X = 3Y⁻ + 1 → (X % 2 = 1 → T X = T Y⁺) ∧ (X % 2 = 0 → T X = T Y⁻).
3. **Walk (Lemma W).** For X, Y ∈ ℤ and δ ≥ 0 with Y = 3^δ·X + r, the four transition identities above. For δ < 0, state it in ℤ[1/3], or scale both forms by 3^{|δ|}.
4. **Sign / balance / size (Lemmas S, B, Z):**
   - n < 0 → T n < 0, and n > 0 → T n > 0;
   - for n < 0 odd, |T n| ≥ |n|;
   - the slope of T^j(c + 3^K·s) on its cylinder is 3^{K + o(j)}/2^j.
5. **Thm O.** For each of the 14 rows of table O: for all c′ ∈ {−1, 0, 1, 2, −5, −7, −10, −17, …, −34} and all δ ∈ ℤ with (c′, δ) ≠ (c, 0), there is no j with T^j(x) = T^j(c′ + 3^δ·(x − c)) ∧ o_x(j) = δ + o_y(j).
   - Lemmas S and B reduce this to a finite list of (c′, δ), at most 51 per phase.
   - Each is a finite orbit computation that ends in periodic orbits: decidable by `decide`/`norm_num` on explicit integers, or by Lean `native_decide`.

## 7. Files
`cy/` (all `python3 -I`, read pools as data):
- **`cylib.py`:** thread, classes and the form-level sibling BFS.
- **`cyc.py`:** cycles.
- **`sym.py`, `shallow.py`:** direct pair DFS and the shallow-merge table.
- **`walk.py`:** Lemma W, and the saturated singleton test.
- **`synth.py`, `rotpar.py`, `minimize.py`, `minpat.py`:** synthetic patterns.
- **`rsib.py`:** C-restricted sibling at real points.
- **`census.py`:** small-class content.
- **`avoid.py`, `wit.py`, `pairwit.py`:** Thm O / O′.
- **`fullw.py`:** exact full-forest witnesses.

`cy/w/` holds the outputs (`census.txt`, `wit480.txt`, `fullw_*.txt`). `snap.py` and `snapN.py` are superseded scratch and are not shared.

**Shareable copy:** `ghrepo/never-closing/cycle-lemma/`, holding this file and the scripts above, without personal paths. Not committed.

## Next lever
1. **Lean.** Items 1, 2 and 5 of §6 are small. Thm O plus Thm S together give "no singleton root class on −5/−17 is ever isolated", which can be stated with no pool at all.
2. **0:−88, 1:−84, 0:−32, 0:−3: uniform witnesses.** Fix X2 (the −5/−17 form) at a table-O point, which makes it inert. Then X1 = −1 + 3^{m}σ2 is a large positive number, and only its positive-orbit merges with the frozen −1 partners in the variable 3^m·σ2 remain. That is the −1 analysis again, and could make these four uniform.
3. **0:1 and 1:0.** The −1 lemma joins X to *other* classes on both children, so the question is whether those classes reach R0. That needs the multi-class (P) with 0 / 1–2 links, which drift. This is NB's open row.
