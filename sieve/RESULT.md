# sieve/RESULT.md (agent SS): Shield sieve for whole-ray gate forests

No posts, no Lean checks, no collatz_status. About 35 CPU-min, at most 2 processes. Two dst runs were moved to the background automatically, each under `timeout`; both finished. Nothing is left running. `feed search Shield` returned nothing (CLI timeout).

## 1. Is Shield a congruence? YES. It is exactly residue-determined, with finite start cutoffs.
- The landed result is `Row314NeighbourShield.gate_iff`: Shield(gate u) <-> CheapSix(header u).
  - gate u = 165393231634 + 2^24·3^8·u and header u = 45426610 + 2^9·3^10·u.
  - Every ray here is a gate ray, B = gate(u0 + m t):

    | ray | u0 | m |
    |---|---|---|
    | k20 | 2 | 4 |
    | k21 | 0 | 8 |
    | k22 | 12 | 16 |
    | k23 | 4 | 32 |
    | k24 | 20 | 64 |
    | odd-u | 1 | 2 |
    | axis40 | 52 | 64 |

- CheapSix is a finite union of progressions c + s·n (n >= 0), all with s = 2^a·3^b:
  - 14 SixImages rays;
  - 8,314 SixDonor forms from the 705 Used lists;
  - 11,155 CarrySix Edge gates;
  - all of them also need header ≡ 946 mod 4608, which holds identically on every gate ray.
- So Shield(B(t)) <-> ∃ form: t ≡ r2 (mod 2^a) ∧ t ≡ r3 (mod 3^b) ∧ t >= tmin.
  - Dropping tmin gives a residue SUPERSET of Shield. That is all an off-Shield proof needs.
- Code: forms.py and hull.py. The form data are r1pay/data.pkl, the reroute mirror; its counts match mali n-6c3d1cf737.
- Exact check (ptcheck.py), per ray: t = 0..99,999 plus 10^5 random 62-bit t, exact integers.
  - The point test CheapSix(header) agrees with the congruence prediction everywhere: 0 mismatches and 0 superset violations, on all 7 rays.
  - Shield share: k20 4.2%, k21 5.7%, k22 4.3–4.5%, k23 6.2%, k24 5.7%, odd-u 0.93–0.94%, axis40 37.6%.
- 2-adic hull = the union of the 2-adic cylinders of the forms with a > 0. This reproduces mali n-63130fc1c1 (masses to 4 digits) and ryansandford n-550434be40 (865/492/397/72/117/105/36 disjoint binary classes, i = 0..6), and live_gate4000 (odd-u 37/4000).
- The 10^5 check uses the same form table on both sides. It validates the CRT reduction, not the mirror against Lean; the independent anchors are the two notes above.
- n-550434be40 lists three periodic false positives on the whole gate (t = 0, 52, 2810). They are irrelevant here because the superset drops starts anyway.
- The tables are in hull_<ray>.tsv: rows `cyl r a` and `three r m tmin form`.

  | ray | hull cylinders | max depth | 2-adic mass | whole 3-adic class (a = 0) | minimal off-hull tiling |
  |---|---|---|---|---|---|
  | k20 | 492 | 24 | 4.184% | none | 4,792 cylinders |
  | k21 | 397 | 25 | 2.082% | t ≡ 0 (27), t >= 14 | 3,612 |
  | k22 | 72 | 22 | 0.661% | t ≡ 6 (27) | 725 |
  | k23 | 117 | 23 | 2.597% | t ≡ 10 (27) | 1,102 |
  | k24 | 105 | 20 | 2.145% | t ≡ 25 (27) | 931 |
  | odd-u | 865 | 28 | 0.948% | none | 8,643 |
  | axis40 | 36 | 21 | 0.725% | t ≡ 0 (3) (ray 40 itself) and t ≡ 11 (27) | 371 |

- **Caveat.** On k21–k24 and axis40, the a = 0 class (SixDonor replace729_10[8], plus SixImages ray11 on axis40) meets EVERY 2-adic cylinder. So the pure 2-adic sieve applies only after splitting that class off as a 3-adic sub-ray forest, A' = A + r*·S, S' = 27·S.
  - That split is cheap: mali's k24 sub-ray t ≡ 25 (27) closed with 4,815 leaves, because of the extra 3-adic helper room.
  - k20 and odd-u have no such class.

## 2. Leverage (leafsieve.py; output in k21_leaves.out and k22_leaves.out)
"Sieved forest" = the forest's leaves that meet the hull, plus the maximal off-hull cylinders not under them. It tiles Z_2 exactly.

| forest | leaves | off hull | sieved leaves | max depth of hull leaves |
|---|---|---|---|---|
| k22 pkg2 (8,711,596; 63,424 open) | 8,711,596 | 8,623,160 (98.99%) | **88,991** = 88,436 + 555 | 45 |
| k22 open cylinders | 63,424 (measure 5.41e-4) | **63,424 (100%)** | 0 needed | – |
| k21 pkg (4,000,068) | 4,000,068 | 3,930,496 (98.26%) | **72,401** = 69,572 + 2,829 | 36 (the deep tail at 37–47 is entirely off hull) |
| axis40 (91,467) | 91,467 | 91,185 (99.69%) | **599** = 282 + 317 | 22 |

So **the 2-adic part of k22 is closed** on Q = Shield ∧ t ≢ 6 (27) by the existing chains: every open cylinder is off the hull.
- The sub-ray t ≡ 6 (27) is NOT built. It carries most of k22's Shield points (1/27 ≈ 3.7% against the hull's 0.66%).
- Sub-ray estimates: own pools (targets/pools/ss_k2Xsub_labels.txt), ds2 on 120 random t, cap 80, 0 open.

  | sub-ray | max d | E[2^d] |
  |---|---|---|
  | k21, t ≡ 0 (27) | 18 | 2^15.5 |
  | k22, t ≡ 6 (27) | 19 | 2^14.5 |
  | k23, t ≡ 10 (27) | 17 | 2^14.0 |

- **axis40 caveat.** z ≡ 0 (3) is entirely Shield (direct_gate), so as one common forest nothing vanishes. The 599 figure applies only when the neighbour thirds are run as their own families. e = 2 also needs the z ≡ 11 (27) sub-ray.

Estimates for new rays: weighted sampling of hull points only (hsamp.py, est.py), full-pool `dst`, cap 62. The estimate is mass·E[2^max(d, a)].
- Calibration on the full pool: k21 est 37k vs 69.6k actual on the pruned pool; k22 est 39k vs 88k. So expect a factor of about 2 for a pruned pool. The tails are heavy: on k22 the samples reached depth 28 while actual hull leaves reach 45. Read the estimates below as lower bounds, likely ×2–3.
- ryansandford is already working on the 865 odd-u progressions (n-fd68fab534: 347/865 paid; n-4def8eb14c).

| ray | samples | open | max d | hull leaves (full pool) | + boundary | + sub-ray |
|---|---|---|---|---|---|---|
| k20 | 1500 | 0 | 26 | 164k (2^17.3) | 4,792 | none |
| k23 | 1500 | 0 | 25 | 23k (2^14.5) | 1,102 | t ≡ 10 (27) forest (k24 analogue: ~5k) |
| odd-u | 1500 | 0 | 30 | 173k (2^17.4), against whole ray ≥ 2^26.8 | 8,643 | none |

## 3. Lean shape (not checked)
- **New theorem, `supports_of_edges_sieved`.** It is supports_of_edges_guarded with hD weakened to
  `∀ p ∈ roots, (∃ D, ok G CS p.1 p.2 D = true) ∨ ∀ R, R % 2^p.1 = p.2 → ¬ Q R`.
  - The proof is supports_at plus one `rcases`; the second branch contradicts `hR : Q R`.
  - tilesOk, tiles_sound, cover and ok are untouched. Off-hull leaves are just extra roots with no shard.
  - About 20 lines, in a new module next to FactoryWitnessPointwise. supports_at cannot be reused as is, because its hD demands a shard for every root, so inline its body.
  - **Root count.** Every off-hull cylinder becomes its own root, so roots grow to about the boundary count plus the shard roots (about 1k for k22, about 17k for odd-u).
  - **Alternative.** An `off` leaf tag inside a forked `cover`, with about 40 lines of new soundness. It keeps roots coarse.
- **Q for the main ray** is `Shield (A+S R) ∧ R % 27 ≠ r*` (k20 and odd-u: `Shield` alone).
  - BuyerPriceAt Q follows from shield_priceAt by monotonicity: Q ⊆ Shield.
- **Sieve lemma, once per ray.** `hull_sound : Shield (A+S R) → R % 27 = r* ∨ ∃ q ∈ hull, R % 2^q.1 = q.2`.
  - Route: gate_iff, then CheapSix(header u), then `cases` on SixImages / Used / Book with a decide per form, following the `eligible`/`apart`/`miss` pattern of Row314NeighbourShield.
  - Same template as shieldinv StageB (deusalter's P2 generator) and jackrichardson's not_foot_of.
  - Kernel cost is the main risk: 705 Used + 867 Book cases. StageB-scale is feasible.
- **Per off-root.** `offOk p hull : Bool`: no hull cylinder is prefix-compatible with p. Checked by `decide` over 555–8,643 roots × 72–865 cylinders.
- **Sub-ray.** Landed supports_of_edges_guarded as is, at A' = A + r*·S, S' = 27·S.
  - The chart class is preserved, since S ≡ 0 mod 18345885696.
  - Combine with the main ray by a case split on R % 27.
