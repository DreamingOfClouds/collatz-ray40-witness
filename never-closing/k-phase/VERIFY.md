# targets/VI.md (verifier VI, 13 Dec): adversarial check of targets/IS.md, plus the CS.md addendum

Everything here was computed with exact Python integers by our own code in `vi/`, run as `python3 -I` under `nice -n 15`. Nothing is Lean-checked. No posts, no Lean, no collatz_status, no part actions.
- **Independence.** No code is shared with evtq.c, `is/*`, `cs/*`, `sc/*` or factory.py. Labels are rebuilt from the helper TSVs by our own normal form T(X, Y) (shortcut steps while the slope is even) and deduped by (a, k). Each helper gives the edge T(X, Y)–T(9X−1, 9Y). The roots are T(A, S) and T(9A−1, 9S).
- **Oracle `vi/orc.py`.** Synchronous exact stepping at an integer t. Labels are identified iff they have equal (value, K) at the same step (AC Thm 4), using union-find over the helper comps.
  - CLOSE n means the roots are joined at step n.
  - NEVER means every value is in {1, 2} with the roots still apart. This is a proof, not a cutoff (see 1c).
- **Ops.**
  - About 35 CPU-min in total.
  - One call ran 3 niced processes with `&` … `wait` (165 s cap); that is a background use, disclosed here.
  - One serial 4-chunk call passed 170 s and the harness moved it to the background. It finished on its own (each chunk ran under `timeout` 160 s) and was not polled.
  - The tiny residue check and a pool-subset check ran un-niced, under 1 s each.
  - There were no permission denials. One tool call was rejected by the user during a power pause; it had written nothing, and I resumed afterwards.

## Summary
| item | verdict |
|---|---|
| 1. NEVER at t = 282,707,969 and others, mechanism, permanence | **CONFIRMED** (all 30; exact count 30 in IS's scan) |
| 1′. "smallest is 282,707,969" | **PARTIAL**: smallest *within IS's scan* (v2 ≥ 22 around 7 t0, t < 2^32), not proved smallest in N ∩ Z≥0 |
| 2. Meaning t ↦ n = A + S·t | **CONFIRMED**; t is in range. NEVER means m70 has no chain for n. It says nothing about n's orbit, which reaches 1. |
| 3. Full pool | **The full pool closes all 30** (depth 11–13). The negative is only about thinning. Live relevance is **zero**. |
| 4. Thm N⁺ paper proof (7 t0, accumulation) | **CONFIRMED**: proof read with no gap; finite data (i)–(iv) recomputed for **all 7 t0** (Δ matches IS); 21 of 21 Claim points at v = 500 are NEVER. The literal (4^j−1)/3 witnesses cannot be spot-checked (size). |
| CS-a. 3 naturals NEVER on r11 under B'_all; depth 9 under B'_all ∪ P | **CONFIRMED** (all 3, both parts) |
| CS-b. K-gap lemma ⇒ N uncountable, dim ≥ 1/(m+1) | **CONFIRMED** (proof read, no gap). The kg2 K-gap node was reproduced independently. |

## 1. NEVER verdicts (IS item 1)
- **Labels.** The labels rebuilt from `ct/w/l9_m70.tsv` are 12,956 labels in 6,623 comps, with the **identical label set and partition** to `l9_m70.lab`.
  - ρ0 = 123808502879 + 3^24·t and ρ1 = 3ρ0 − 4 (exact).
  - **comp(ρ0) = {ρ0}**: no helper form equals ρ0.
- **Calibration.** t = 0 gives CLOSE at 35, as in IS/evtq.
- **All 30 integers in `is/s_never.txt` are NEVER** (`vi/never30.txt`). They freeze at steps 691–909. In every case:
  - **ρ0's class is a lone point on {1, 2}.** It holds 1 label (3 labels at 1,584,720,225). So IS's wording "ρ0 is the only label with its I" should read "no label outside ρ0's class has its I". **All 12,955 (or 12,953) other labels lie in ρ1's class.** At 3 points one extra small class is present.
  - ρ1's class occupies 19–32 distinct I values, where I = 2K − N − [v = 2] (IS Lemma I). ρ0's I is never among them.
  - **Example, t = 282,707,969** (1:−68, v2(ρ1(t) + 68) = 23): NEVER at 739. ρ0's I is 9; ρ1's class has 26 points with I ∈ [−3, 158] and does not contain 9. The nearest same-value K-offset is 1, i.e. I differs by 2.
  - **Two more:** 462,424,769 (0:0) has I0 = 7 against [10, 149]. 3,566,678,454 (1:−5, even t) has I0 = −10 against [2, 198].
- **Exact rescan of IS's whole scan.** All 7,168 integers t < 2^32 with v2(t − t0) ≥ 22 around the 7 zero-group t0 (`vi/scan.py`).
  - **30 NEVER, the same set as IS's**; 7,138 CLOSE, max close depth 270.
  - My oracle has no overflow, so IS's 112 evtq OVF points are included here, and all close.
- **Controls from the same 1:−68 cylinder.** t = 1,689,601 gives CLOSE at 67; t = 5,883,905 gives CLOSE at 79.
- **(1c) Permanence is a proof, not a cutoff.** On {1, 2} one step maps (1, K) → (2, K+1) and (2, K) → (1, K). This is injective on {1, 2} × Z.
  - Two entries that differ when all values are on {1, 2} therefore differ forever.
  - Over 2 steps every form gains exactly one odd step, so every K-offset is frozen.
  - Identifications already made persist, because the map is deterministic. The partition at the freeze step is therefore final.
  - Every label's orbit was followed to {1, 2}, so ReachesOne holds at all 30 points and Q is true.

## 2. Meaning (IS item 2)
- S = 2^30·3^11.
- T^30(A + S·t) = 123808502879 + 3^24·t, with 13 odd steps. This is the literal arm ρ0 in the *same* t, so **the buyer is n = A + S·t**, with A = 83,382,330,748,690 and S = 190,210,142,896,128 (line nine, `targets/fams.tsv` L72).
- For t = 282,707,969, n = 53,773,923,264,746,455,592,722 (76 bits), and n reaches 1 in 201 shortcut steps.
- `LineNine b := ∃ m : ℕ, b = A + S·m`, and m70 is a pool for the whole line, so every t ≥ 0 is inside the region m70 is meant to cover.
- **NEVER here means "the m70 forest has no finite chain for buyer n".** It is a failure of the proof method, not a Collatz statement.

## 3. Thinning, full pool, live relevance (IS item 3)
- **How m70 was thinned.** m70 = `BA[69::70]`, every 70th helper (offset 69) of the full line-nine B'_all pool `targets/pr/L9/BA.tsv.gz` (468,877 helpers → 6,698). CT.md calls it "m-th"; r16s4 is also a subset of BA.
  - CT built m70 as a deliberately non-closing pool: it already had 11 NEVER cycle threads.
- **The full pool closes all 30** (`vi/full.py`, `vi/full30.txt`).
  - Labels rebuilt from BA: 613,401 labels in 193,988 comps, equal to the `BA.lab` header counts. Set and partition equality was checked for m70 only.
  - The 30 close at depth 11 (5 points), 12 (2) and 13 (23). Each depth equals the depth of the forest leaf containing t in PR's `F_BA`.
  - I replayed only 32 points (the 30, plus t = 0 at 13). The claim that *every* t ∈ Z_2 closes by depth 21 is PR's forest result (bprime-all README: CLOSED, 8,907 leaves, depth 21). My check Σ 2^−d = 1 is consistent with it but does not test disjointness.
  - **The negative is only about thinning.**
- **Live relevance: zero.**
  - Line nine is closed in Lean, hypothesis-free: `Row314LineNineClosed.supports : ∀ m, Supports old (A + S·m) (old …)` landed d9e95d7e (PLAN.md).
  - The WALL.md addendum shows every line-nine buyer is ¬Live, using the `Ray40SourceAudit.wall` pattern with helper c(m) = 55026001279 + 125524238436·m (replayed, not Lean-checked). So line nine is not in live Remaining, and the removal file is a restatement.
  - A grep of `validity/` and `notes/` for `line nine|L72|83382330748690|LineNine|line9|3,7,2|Ray40SourceAudit` finds nothing. Some notes match the bare word `wall`, but none of them is about line nine.

## 4. Thm N⁺ (IS item 4)
**The proof was read step by step. No gap was found, given data (i)–(iv).**
- **Lemma B⁺** is correct. It uses 3^o·x ≤ 2^n ≤ 4^o·x from the product formula. Since identification ⇒ equal I, we get 2δ = J(x) − J(y) ≤ λ·o(x) − log2 x + log2 y.
- **Step 1** (depth-v affine values) holds: T^v is affine on residue classes mod 2^v.
- **Step 2** is sound: equal value and equal K at depth j ≤ v means equal affine maps on C(t, j), which contains t0.
- **Step 3's case list** (y ≤ 0 / c ≤ 0 < y / c ∈ {1, 2}) is complete, provided no positive c_F lies off {1, 2}. That is checked below.
- **Corollary.** The fact used should read "4 = 2² generates the residues ≡ 1 mod 3 in (Z/3^{m+1})^×", rather than "2 is a primitive root mod 3^m". It is true. Brute force for m = 1–9: (4^j − 1)/3 hits every residue mod 3^m.
- **Implicit hypothesis.** o(σ) presupposes that σ reaches 1. That holds for (4^j − 1)/3, and for every σ tested.
- **Data recomputed** (`vi/thread.py`, exact Z[1/3] replay to depth 500, `vi/thr_*.txt`):

  | t0 | comp0 | ρ0 class at t0 (labels) | X at 500 | Δ | others on 0 | positive off {1,2} | transit |
  |---|---|---|---|---|---|---|---|
  | 0:0 | {ρ0} | 1 | (0, K = 24) | 236 | none | none | none |
  | 1:−12 | {ρ0} | 1 | (0, 25) | 235 | none | none | none |
  | 1:−68 | {ρ0} | 1 | (0, 25) | 235 | none | none | (−9988, K = 345) |

  - All of this matches IS.
  - **Persistence for v > 500:** the cycles are invariant, T preserves sign, and negatives never reach 0. So the case list holds for every v ≥ 500, and (ii) holds at all depths.
- **The other 4 t0** (1:−5, 1:−8, 1:−20, 1:−36) give the same picture: comp0 = {ρ0}, ρ0 alone on 0 at K = 25, Δ = 232, 235, 234, 235 (as IS states), no positive value off {1, 2}, and no transit.
- **Spot-checks** (the Claim at v = 500). For each of the 7 t0 I took the 3 smallest odd σ ≡ r_v (mod 3^{K_X}).
  - Each has o(σ) ≤ 145 ≤ Δ − 1 and v2(t − t0) = 500 exactly; t has about 500 bits.
  - **21 of 21 are NEVER** in my oracle (freeze at steps 4,285–5,300).
  - At every point ρ0's class is one label with I ∈ [−476, −425], **strictly below every ρ1-class I** (min −51). That ordering is what Lemma B⁺ forces.
- **Not checkable.** The corollary's witnesses σ = (4^j − 1)/3 need j in a fixed class mod 3^{K_X}, so t has up to about 10^12 bits. The spot-checks above test the Claim, which covers them.
- **Scope.** Thm N⁺ covers only v ≥ 500. **It does not explain the 30 small integers.** Those are lone-I coincidence gaps at v2(t − t0) = 22–33, certified only computationally (§1).

## CS addendum (gate28 r11, z ≡ 9 mod 16, B'_all)
- **Inputs.** A = 3262650918149458 + 11·4874877920083968 and S = 2^26·3^19 (from `sc/st.py`). The coordinate is B = A + S·z.
  - `nc/w/U11.tsv` has 399,946 helpers, which is NC's regenerated B'_all count. Labels rebuilt from it: 447,340 labels in 101,482 comps, equal to the U11.lab header counts.
  - Labels rebuilt from U11.tsv ∪ `sc/w/BP.tsv`: 784,632 in 277,356, equal to the BP.lab header counts.
  - Note: `BP.tsv` alone is P only (191,971 helpers, disjoint from U11). The "B'_all ∪ P" pool is the union.
- **(a) CONFIRMED.** The three naturals of `cs/w/nat_never.txt` (`vi/csrun.py`):

  | z bits | z mod 16 | B'_all (own oracle) | ρ0 class I values | ρ1 class | B'_all ∪ P |
  |---|---|---|---|---|---|
  | 505 | 9 | NEVER at 3,271 | {−38, 24, 103, 190} | 1 point, I = 220 | CLOSE at 9 |
  | 586 | 9 | NEVER at 4,167 | {−51, 2, 10, 90, 124, 198} | 1 point, I = 352 | CLOSE at 9 |
  | 666 | 9 | NEVER at 3,965 | {32, 186} | 1 point, I = 198 | CLOSE at 9 |

  - In each case the ρ1 class is a single point whose I exceeds every ρ0 I (it holds 23 labels for the 505-bit z; not counted for the others). That is CS's frozen 1–2 K-gap. For the 666-bit z, CS's K values (2083 vs 2077 and 2000) give exactly I = 198 vs 186 and 32.
  - Our NEVER steps are slightly earlier than natind's (3,328 / 4,224 / 3,968), because natind tests only every 64 steps.
- **(b) The K-gap lemma: read, no gap.**
  - *Lemma K.* (a) holds because k_H rises by 1 and every other form by ≤ 1. (b) holds because a D-form reaches k_H iff it is odd under the H-even bit. (c) holds because the hi class grows only by an identification of H, which needs equal k.
  - *Lemma B′.* On the H-odd ray, D only shrinks: forms below k_H − 1 cannot enter it. A non-branching ray node is exactly one where some D-form is even under the H-odd bit, i.e. leaves D. So there are at most |D| ≤ m such nodes per ray segment.
  - After an H-even branch D can refill, but |D| ≤ m always holds, because the form count never increases. The m + 1 spacing used in Theorem P therefore stands.
  - *Theorem P.* Mass distribution with ≥ ⌊n/(m+1)⌋ splits per depth-n cylinder gives dim ≥ 1/(m+1). A perfect set is uncountable.
  - **The nodes exist.** The kg2 node (426-bit prefix) was reproduced by our own fx4 node stepper (`vi/kgnode.py`): open, 1 hi form with k_H = 315, 100 non-singleton lo forms with max k = 314 (K-gap: True). This equals CS's 101 forms.
  - The measured dimension ≈ 0.95 is a measurement only (CS says so).
- **Significance.** B'_all alone was already known not to close r11: SC found rational NEVER threads there. B'_all ∪ P closes all of r11 (4,322 leaves at depth 45, VS-confirmed per PLAN.md). So the CS naturals are a proof-method fact about B'_all. The live cost is likely none, but P's prices were checked only by `kinds.py`.

## Significance (precise)
- IS refutes "every rational point of N is negative or has 3 | denominator" for the thinned pool m70. The 30 integers are genuine, exactly counted in IS's scan, and certified exactly. Thm N⁺ (v ≥ 500, 0-singleton t0) is a correct paper proof given recomputable finite data.
- **Nothing here touches the live rank.** The full B'_all closes every t on line nine by depth 21, line nine is Lean-closed and ¬Live, and m70 was a deliberately broken pool.
- What carries over:
  - Integer never-closers exist, on a thinned pool (IS) and on B'_all for r11 (CS). At an integer they can only arise by a {1, 2} K-phase freeze.
  - IS's pool-design rule ("never leave a root comp helper-free when its thread reaches 0") is IS's suggestion. I did not test it.

## Not verified by VI
- **IS:**
  - verdicts 3–5 (the mirror control at v = 200/300/500 with 10 of 174, the r16s4 claims, the world controls);
  - the table rows at v = 12–40 and the 84 0-group integers at v = 200/300/500;
  - the m70p0 patch (§3.1);
  - the 2^20 scans.
- **CS:**
  - the DFS widths, survival probes and +500 survivors;
  - the 614 naturals below 2^62;
  - the kg0 and kg1 nodes (only kg2 was reproduced);
  - the safe-tree BFS;
  - the structure theorem's "not equality" data;
  - whether the 586-bit tail obeys the safe rule.
