# targets/KP.md (agent KP, 13 Dec): a "1–2 pincer" lemma for natural points of N?

Everything below was computed with exact integers (GMP / Python) by our own code in `kp/`, plus CY's `cy/cylib.py`, `cy/sym.py`, `cy/shallow.py` and `cy/rotpar.py`, CS's `cs/thr3`, and existing label files read as data. Nothing is Lean-checked. No posts, no Lean, no collatz_status, no part actions.
- **Ops:** about 25 CPU-min in total, ≤ 3 processes, every run under `nice -n 15` with an inner `timeout` ≤ 165 s, foreground only (`xargs -P 3`, no `&`).
- **Stopped early by a permission denial.** The second half of the m5 deep control (129 points, the same command as the first half) was first rejected by the user (a power pause). After the resume it was **denied by the auto-mode classifier**. Per the rules I did not retry or work around it. Every m5 number below therefore covers the first half only.

## Verdict
1. **Exact model: on {1,2} the K-offsets are frozen, and no post-freeze pincer exists (proved).**
   - On a natural's own thread the Lemma W walk is deterministic. Neither entry state of Lemma E can be realised with both values on {1,2}.
   - So the permanent offsets are **all** pairs with I_X ≠ I_Y (IS Lemma I). The "K-parity" on 1–2 is just the phase: at a fixed time, I mod 2 is fixed by the value (1 or 2).
2. **A 1–2 pincer does exist in the sibling sense, but it isolates points of N; it cannot remove them.**
   - **(P₁₂):** one class holds (1, δ) for δ = −4..4 and the other holds (2, δ) for δ = −3..4, i.e. all even I versus all odd I in a 17-wide window. Every sibling then closes within 5 levels, at both phase rotations.
   - Exhaustive search: nothing with ≤ 8 forms (I-window 10) closes within 16 levels.
   - The centre itself is NEVER (its I-sets are disjoint), so (P₁₂) can never certify a natural centre.
3. **What actually repairs naturals is finite closure, or an orbit coalescence before the freeze, never a 1–2 event.**
   - **r11:** the three naturals close at depth 9 (BP), 13 (B4) and 18 (B1), through affine identities on the shared kg2 prefix. The forms are hundreds of bits there, nowhere near {1,2}.
   - **m70's 30 integers close on m70p0, r16s4, m20 and m5.** Every joining I-edge is a coalescence at step 4–447 at a value ≥ 11, never at 1 or 2.
4. **The lemma, in its honest form (Thm KP), uses no integer input.** By density (Prop D), a closed-cylinder certificate that covers the naturals of C covers all of C.
   - Integer input ("orbits reach 1") enters **only** per point, through Thm IS-1. No finite, t-independent pool condition built from affine identities can use it.
   - The parent's proposed condition ("helpers on 1–2 at both K-parities") cannot force equality of I. Its natural reading is (P₁₂), and that only isolates.
5. **Tests.** On 258 deep integers (v2 = 200/300/500):
   - m70: 94 NEVER, the same 94 points IS reported;
   - m70p0: 2 NEVER, both with a lone ρ1 whose comp is a singleton;
   - r16s4: 0 NEVER;
   - m5 (⊇ m70): 0 of the 129 run.

   **Root-comp richness tracks NEVER, but that is a measured correlation, not a theorem.**

## 1. Exact model on {1,2}

**Lemma I (IS).** On {1,2}, I = 2K − N − [v = 2] is invariant. Two forms on the cycle are identified ⟺ they have equal I.
- At first arrival at 1, I = 2(k + o) − n, so I ≡ n(x) (mod 2).

**Lemma F (frozen; proved).** Let X and Y be forms whose values on a given thread are both on {1,2}, written Y = 3^δ X + r. Then the Lemma W state (δ, r) reaches (0, 0) iff it is already (0, 0).
- *Proof.* By Lemma E, (0, 0) is entered only from (1, 1) with X odd, or from (−1, −1/3) with X even.
  - The first case needs X = 1 and Y = 3·1 + 1 = 4 ∉ {1,2}.
  - The second needs X = 2 and Y = (2 − 1)/3 = 1/3 ∉ {1,2}.
  - Since T keeps {1,2} invariant, neither entry occurs, and a nonzero state stays nonzero. ∎
- **Corollary.** Once both forms of a pair are on the cycle, nothing can join them. Every identification at a natural t happens while at least one of the two forms is still off {1,2}: its value is ≥ 4, or it is the "4 → 2" entry (DC3 vote, value 4 at K − 1).
  - **Data:** on m70p0, r16s4 and m5, none of the 30 × (1–2) repairing edges coalesces at a value ≤ 2 (`kp/coal.py`). The smallest coalescence value is 11, and the steps run from 4 to 447.

**Sibling model (free bit, t = t0 + 2^d·s, s odd; `cy/sym.py 1 14 4`, `cy/shallow.py 1 6`).**
- **No one-step pincer.** That would need c′ = 3c + 1 or 3c + 2 on {1,2}, i.e. one of 4, 5, 7, 8. None is.
- **Shallowest merges:**
  - (1 + σ, 2 + σ), δ = 0: step 3 on σ ≡ 3 mod 8, total measure 0.531 within 14 steps.
  - (1 + σ, 1 + 3^{±1}σ): step 5, measure 0.217.
  - (1, 2 + 3^{−1}σ): step 7, 0.111.
  - Measures fall fast with |δ| (Lemma B: |δ| ≤ steps).
- **The mechanism.** The δ = 0 pair, after its forced first step, sits at (1, 2). There "X odd" keeps (1, 2), and "X even" goes to (1, 1), the entry state.
  - So the walk *waits* at (1, 2) and then fires, unlike −1, where the pincer comes after one step.
  - The mirror pair (2 + σ, 1 + σ) does the same at (−1, −2/3) → (−1, −1/3).

**(P₁₂) patterns (`kp/p12.py`, `kp/p12s.py`, `kp/p12min.py`; closure at both rotations, since L = 2).**

| pattern (I-values; I even ⇔ value 1, δ = I/2; I odd ⇔ value 2, δ = (I+1)/2) | forms | closes within |
|---|---|---|
| class A = even I, class B = odd I, I ∈ [−w, w], w ≤ 7 | ≤ 15 | open |
| same, w = 8 (greedy-minimal: no single form can be dropped) | 17 | 5, 5 |
| class = [I mod 3 ∈ S], any S; I ∈ [−12, 12] | 25 | 5, 5 |
| I mod 4 splits {0,2} / {1,3} | 25 | 5, 5; the other mod-4 splits are open at one rotation |
| CY's δ-parity split, \|δ\| ≤ 3, 4 | 14–18 | rotation 1 closes at 5, rotation 0 open |
| exhaustive: every 2-colouring of ≤ 8 forms with I ∈ [0, 10) | ≤ 8 | none closes within 16 levels (CAP 2,000); n = 9 timed out |

**Thm P₁₂ (isolation at a 1–2 thread; proof as CY Thm R / R′ with L = 2, o = 1).**
- **Hypothesis.** Let t0 be a rational thread. Suppose that at depths d1 and d1 + 1 the forms on {1,2} of the two root classes (or of classes already joined to them) contain the 17-form phase split, up to a common shift of I.
- **Claim.** Then every sibling at depth d ≥ d1 closes within 5 levels, so C(t0, d1) ∩ N ⊆ {t0}.
- *Proof.*
  - On {1,2}, every form gains exactly 1 in K per 2 steps, so the configuration at d + 2 is the one at d under s ↦ 3s. That map is a bijection of cylinders, so it preserves closure depth.
  - The step d ↦ d + 1 is the phase rotation, and both rotations were checked.
  - Forms only arrive and classes only merge, and restricted closure is monotone in both (CY Thm R′). ∎
- **Scope.** At t0 itself the two classes have disjoint I-sets, so t0 ∈ N. **If t0 is a natural number, (P₁₂) certifies a natural point of N, not its absence.**
  - (P₁₂) helps only at non-natural rational centres whose arms freeze on {1,2}. None of CY's 47 t0 is such a point: 0:1 has its small class on −1, and 1:0 has it on 0.
  - So (P₁₂) currently has no target in the data.

## 2. What P (and the richer l9 pools) supply

**r11 (gate28, z ≡ 9 mod 16).**
- The three naturals of `cs/w/nat_never.pre` share their first 426 bits (the kg2 prefix), so every verdict below holds for all three (`cs/thr3 nat 120`).

| pool | root comps (0 / 1) | verdict |
|---|---|---|
| U11 = B'_all | 79 / 7 | MAX at 120 (CS: NEVER at 3,300–4,200) |
| B1 (+ ρ1 attach) | 79 / 8 | CLOSE 18 |
| B4 | 79 / 8 | CLOSE 13 |
| BP = B'_all ∪ P | 223 / 8 | CLOSE 9 |
| BPm1, BPm4 | – | CLOSE 9 |

- **Chain under BP at depth 9** (`kp/chain9.py`): 7 hops comp 0 → comp 1, with identifications at depths 1, 8, 7, 4, 1, 7 and 9.
  - The last two hops use P-only labels: label 692994 (k = 42) ~ 687427 at depth 7, then label 687428 (k = 44) ~ label 228 (k = 45, comp 1) at depth 9.
- **Chain under B4:** 10 hops. The final link is a P-only label (397733, k = 39, in the 7-label comp holding the 3 B4 helpers) ~ ρ1 (label 79) at depth 4. Root 0 is reached through B'_all labels by depth 13.
- **So P's repair is a finite affine closure of a depth-9 cylinder.** It contains kg2's whole K-gap safe set, the 586-bit natural included. It is not a 1–2 event.

**m70's 30 integers (`kp/ior`, an exact GMP I-oracle that agrees with `is/ioracle.py`; `kp/w/snev_*.txt`).**

| pool | root comps (0 / 1) | 30 integers | joining edge (typical) |
|---|---|---|---|
| m70 | 1 / 1 | 30 NEVER (lone ρ0) | – |
| m70p0 (IS patch) | 3 / 1 | 30 CLOSE | patch label k = 37 or 38 ~ ρ1, directly or through 1 helper comp |
| r16s4 | 3 / 1 | 30 CLOSE | same labels, or ρ0 through a helper comp |
| m20 | 3 / 2 | 30 CLOSE | – |
| m5 (⊇ m70, 93,775 helpers, about 1/5 of the full pool) | 8 / 6 | 30 CLOSE | 28 / 30 are one hop: a ρ0-attach ~ ρ1 or a ρ1-attach (labels 1–3 ~ 8–13) |

- **Full pool:** it contains m5, and closure is monotone in the pool, so **the full line-nine pool repairs all 30.** The repairing helpers are depth-0 attaches to ρ0 (e.g. 592172231190089375 + 3^38·t, 197390743735461428 + 3^37·t) and to ρ1 (e.g. 21932304859233113 + 3^35·t).
- **Coalescence data (`kp/coal.py`).** Each edge is an orbit coalescence with equal K, at the same step for both labels.
  - Steps: m70p0 81–410, r16s4 4–369, m5 44–447.
  - Values: from 11 up to about 10^21. None is on {1,2}.

## 3. The lemma in its honest form

**Prop D (density; proved).** Let C be a cylinder and 𝓛 a finite set of cylinders. If ∪𝓛 ⊇ C ∩ Z≥0, then ∪𝓛 ⊇ C.
- *Proof.* A finite union of cylinders is closed in Z₂, and C ∩ Z≥0 is dense in C. ∎
- **Consequence 1.** A finite forest that closes every natural of C closes all of C. Integrality buys nothing.
- **Consequence 2.** If two forms are identified at every point of C, they are identified at bounded depth there (by compactness). So any hypothesis made of affine identities among node forms (pincer states, NB/CY blocks, helper attaches) proves closure of cylinders, and never uses "orbits reach 1".

**Thm KP (finite certificate for N ∩ C ∩ Z≥0 = ∅).**
- **Hypothesis.** A finite prefix tree covers C. Each leaf is either:
  - (a) closed at finite depth, or
  - (b) an isolation cell C(t0, d1) at a rational thread t0 satisfying NB (P) on −1, CY (P_c) on −5/−17 at L consecutive depths, or (P₁₂) at 2 consecutive depths.
- **Claim.** N ∩ C ⊆ {centres t0}. Hence N ∩ C ∩ Z≥0 = ∅ iff no centre is a natural NEVER point.
- *Proof.* (a) is trivial. In (b), every t ≠ t0 lies in the sibling at depth v2(t − t0) ≥ d1 (the depth where t leaves t0's thread), which closes by the cell's lemma. ∎
- **Where integer input enters.** Deciding a natural centre is a finite orbit computation, and if it closes, its cell is a finite leaf. So **Thm KP needs no ReachesOne hypothesis.**
- **The only place integer input enters is per point:** Thm IS-1 (ReachesOne(t) ⇒ [t ∉ N ⟺ Γ_t connected]). A finite t-independent pool condition implying Γ_t connected for **all** naturals, beyond Thm KP, would assert I-equality across infinitely many unbounded-depth coalescences: a Collatz-type identity, not finite data.
- **Answer to task item 3:** no local 1–2 condition kills the mismatch at t itself (Lemma F). Before the freeze, the repair is either ordinary closure (Prop D) or a t-specific coalescence (§2).

**Necessary side (known, not new).**
- IS Thm N⁺: a helper-free root comp whose thread enters 0 gives infinitely many naturals in N.
- CS: a K-gap node gives a perfect never-set, which contains a natural on kg2.
- **Control:** r16s4 and m70p0 both have a singleton ρ1 comp. r16s4 shows no NEVER on 288 integers, while m70p0 shows 2. So "singleton root comp" is not by itself decisive; N⁺ also needs the 0-thread. Whether ρ1 has one on r16s4 was not checked.

## 4. Tests: conditions × pools

| pool | (P₁₂) needed? | finite forest on the family? | root comps (0 / 1) | 30 ints NEVER | deep 258 NEVER (174 mirror + 84 zero-group) |
|---|---|---|---|---|---|
| m70 | – | no (Thm N⁺) | 1 / 1 | 30 | **94** (= IS: 84 zero-group + 10 mirror) |
| m70p0 | – | no | 3 / 1 | 0 | **2** (0:−56 and 0:−84 at v = 200; lone ρ1, cls1 = 1) |
| r16s4 | – | not shown | 3 / 1 | 0 | **0** (IS's unrun mirror control, now done) |
| m5 | – | not shown | 8 / 6 | 0 | 0 of the 129 run (rest denied) |
| r11 U11 | – | no (SC) | 79 / 7 | – | 3 r11 naturals NEVER (CS) |
| r11 BP / B4 / B1 | no: finite forest | yes (VS: 4,322 leaves at depth 45 for BP; 17,364 leaves at depth 58 for B4) | – | – | 3 naturals CLOSE 9 / 13 / 18 |

**Item 4 (gate rays k20–k24, (2,24) under FactoryWitness.Fit).** These already close in finite depth, so Prop D says they need no integer input and no 1–2 condition. **Not rerun** (no CPU spent).

## Files (`kp/`, `python3 -I`)
- `ior.c` / `ior`: GMP I-oracle with BFS path output.
- `coal.py`: where joining orbits coalesce.
- `chain9.py`: depth-D identification chain, marking P-only labels.
- `p12.py`, `p12s.py`, `p12min.py`: (P₁₂) pattern searches.

`kp/w/`: `snev_{l9_m70,m70p0,l9_r16s4,l9_m5,l9_m20}.txt`, `deep_{l9_m70,m70p0,r16}.txt`, `dpm.00–02.m5` (m5, first half).

## Next lever
1. **Lean.** Lemma F (two lines on top of Lemma E), Prop D (topology), and Thm KP's bookkeeping are all small.
2. **Rule-level.** The data say "rich root comps": depth-0 attaches on both arms, as in m5 and r16s4. That is a heuristic, not a lemma.
   - The test to run is a deep mirror on r16s4 at v = 1000. With 0 / 258 at v ≤ 500, a positive rate there would show that even rich pools leak naturals.
3. **(P₁₂) target.** Look for non-natural rational threads whose arm freezes on {1,2}, i.e. 3-power-denominator t0 with ρ_h(t0) = 1. Only there can Thm P₁₂ add a cell to Thm KP.
