import Collatz.Community.Ledger.Axis40WitnessChecker
import Collatz.Community.Ledger.Row314CertifiedBudgetRank

/-! # Soundness of the axis-40 witness checker (copy of the landed `Ray40WitnessSound`)

`hcert_of_shards`: the label obligation `LabelsSound G`, the two anchor facts
`labC (lab G 0) = 0`, `labC (lab G 28) = 1`, an accepted root tiling and an accepted shard per root
give ryanflynn's `hcert` for physical ray 40. -/

namespace CollatzConjecture.Axis40Witness

/-- Semantic table obligation (SPEC, verbatim). -/
def LabelsSound (G : Tr) : Prop := ∀ R (P : ℕ → Prop), (∀ n, P n ↔ P (shortcutStep n)) →
  (∀ y, 0 < y → y % 9 = 1 → Row314PrepaidFrontier.old y < Row314PrepaidFrontier.old (27023769890578 + 21134460321792*R) → (P y ↔ P (9*y-1))) →
  (∀ i j, labC (lab G i) = labC (lab G j) → (P (labA (lab G i) + labS (lab G i) * R) ↔ P (labA (lab G j) + labS (lab G j) * R))) ∧
  (P (labA (lab G 0) + labS (lab G 0) * R) ↔ P (27023769890578 + 21134460321792*R)) ∧
  (P (labA (lab G 28) + labS (lab G 28) * R) ↔ P (9*(27023769890578 + 21134460321792*R) - 1))

theorem sc_even (a T : ℕ) (h : a % 2 = 0) : shortcutStep (a + 2 * T) = a / 2 + T := by
  unfold shortcutStep
  rw [if_pos (by rw [Nat.even_iff]; omega)]
  omega

theorem sc_odd (a T : ℕ) (h : a % 2 = 1) : shortcutStep (a + 2 * T) = (3 * a + 1) / 2 + 3 * T := by
  unfold shortcutStep
  rw [if_neg (by rw [Nat.even_iff]; omega)]
  omega

/-- **Key lemma.** `n` shortcut steps on the class `R = r mod 2^n` of the form `a + s*R`. -/
theorem iter_spec : ∀ (n r a s R' : ℕ),
    shortcutStep^[n] (a + s * (r % 2 ^ n + 2 ^ n * R')) = (iter n r a s).1 + (iter n r a s).2 * R'
  | 0, r, a, s, R' => by
    show a + s * (r % 2 ^ 0 + 2 ^ 0 * R') = a + s * R'
    rw [Nat.pow_zero, Nat.mod_one, Nat.one_mul, Nat.zero_add]
  | n+1, r, a, s, R' => by
    have hr : r % 2 ^ (n+1) = r % 2 + 2 * (r / 2 % 2 ^ n) := by
      rw [pow_succ, mul_comm (2 ^ n) 2, Nat.mod_mul]
    have hv : a + s * (r % 2 ^ (n+1) + 2 ^ (n+1) * R') =
        (a + r % 2 * s) + 2 * (s * (r / 2 % 2 ^ n + 2 ^ n * R')) := by
      rw [hr, pow_succ]; ring
    rw [Function.iterate_succ_apply, hv]
    simp only [iter]
    rcases Nat.mod_two_eq_zero_or_one (a + r % 2 * s) with h | h
    · have hb : Nat.beq ((a + r % 2 * s) % 2) 1 = false := by rw [h] <;> rfl
      rw [hb, Bool.cond_false, sc_even _ _ h]
      exact iter_spec n (r / 2) _ s R'
    · have hb : Nat.beq ((a + r % 2 * s) % 2) 1 = true := by rw [h] <;> rfl
      rw [hb, Bool.cond_true, sc_odd _ _ h, ← mul_assoc]
      exact iter_spec n (r / 2) _ (3 * s) R'

theorem inv_iter {P : ℕ → Prop} (inv : ∀ n, P n ↔ P (shortcutStep n)) :
    ∀ (k m : ℕ), P m ↔ P (shortcutStep^[k] m)
  | 0, m => Iff.rfl
  | k+1, m => by
    rw [Function.iterate_succ_apply']
    exact (inv_iter inv k m).trans (inv _)

theorem same_spec {d res x y : ℕ} (h : same d res x y = true) :
    iter d res (labA x) (labS x) = iter d res (labA y) (labS y) := by
  unfold same at h
  generalize iter d res (labA x) (labS x) = p at h ⊢
  generalize iter d res (labA y) (labS y) = q at h ⊢
  obtain ⟨a, s⟩ := p
  obtain ⟨b, t⟩ := q
  dsimp only at h
  rw [Bool.and_eq_true] at h
  rw [Nat.eq_of_beq_eq_true h.1, Nat.eq_of_beq_eq_true h.2]

/-- Equal `iter d res` images give `P`-equivalent values on the class `R mod 2^d = res`. -/
theorem same_P {P : ℕ → Prop} (inv : ∀ n, P n ↔ P (shortcutStep n)) {d res x y R : ℕ}
    (h : same d res x y = true) (hR : R % 2 ^ d = res) :
    P (labA x + labS x * R) ↔ P (labA y + labS y * R) := by
  have e : R = res % 2 ^ d + 2 ^ d * (R / 2 ^ d) := by
    rw [← hR, Nat.mod_mod]; exact (Nat.mod_add_div R _).symm
  have ex := iter_spec d res (labA x) (labS x) (R / 2 ^ d)
  have ey := iter_spec d res (labA y) (labS y) (R / 2 ^ d)
  rw [← e] at ex ey
  rw [inv_iter inv d, inv_iter inv d (labA y + labS y * R), ex, ey, same_spec h]

theorem chain_sound (G CS : Tr) {res d R : ℕ} {P : ℕ → Prop} (inv : ∀ n, P n ↔ P (shortcutStep n))
    (hR : R % 2 ^ d = res)
    (hC : ∀ i j, labC (lab G i) = labC (lab G j) →
      (P (labA (lab G i) + labS (lab G i) * R) ↔ P (labA (lab G j) + labS (lab G j) * R)))
    (T : ℕ) : ∀ (n x cur : ℕ), chain G CS res d n x cur = true →
      (∃ i, labC (lab G i) = cur ∧ (P (labA (lab G i) + labS (lab G i) * R) ↔ P T)) →
      ∃ i, labC (lab G i) = 0 ∧ (P (labA (lab G i) + labS (lab G i) * R) ↔ P T)
  | 0, x, cur, h, ⟨i, hi, hp⟩ => by
    simp only [chain] at h
    exact ⟨i, by rw [hi, Nat.eq_of_beq_eq_true h], hp⟩
  | n+1, x, cur, h, ⟨i, hi, hp⟩ => by
    simp only [chain, Bool.and_eq_true] at h
    obtain ⟨h1, h2⟩ := h
    unfold hop at h1
    rw [Bool.and_eq_true] at h1
    obtain ⟨hc, hs⟩ := h1
    refine chain_sound G CS inv hR hC T n _ _ h2 ⟨_, rfl, ?_⟩
    exact (same_P inv hs hR).symm.trans
      ((hC _ i (by rw [Nat.eq_of_beq_eq_true hc, hi])).trans hp)

/-- A passing leaf at `(d, res)` gives whole support on the class `R mod 2^d = res`. -/
theorem leaf_sound (G CS : Tr) (h0 : labC (lab G 0) = 0) (h28 : labC (lab G 28) = 1)
    (hLS : LabelsSound G) {res d x R : ℕ} (hl : leaf G CS res d x = true) (hR : R % 2 ^ d = res) :
    Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (27023769890578 + 21134460321792 * R)
      (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R)) := by
  intro P inv below
  obtain ⟨hC, hB0, hB28⟩ := hLS R P inv below
  unfold leaf at hl
  obtain ⟨i, hi, hp⟩ := chain_sound G CS inv hR hC _ _ _ _ hl ⟨28, h28, hB28⟩
  exact hB0.symm.trans ((hC 0 i (by rw [h0, hi])).trans hp)

theorem mod_succ_cases {R dep res : ℕ} (hR : R % 2 ^ dep = res) :
    R % 2 ^ (dep+1) = res ∨ R % 2 ^ (dep+1) = res + 2 ^ dep := by
  rw [pow_succ, Nat.mod_mul, hR]
  rcases Nat.mod_two_eq_zero_or_one (R / 2 ^ dep) with h | h <;> rw [h] <;> simp

/-- `cover` (any fuel): every `R` in the node `(dep, res)` lies in a passing leaf. -/
theorem cover_sound (G CS : Tr) : ∀ (f dep res : ℕ) (D ys : List ℕ),
    cover G CS f dep res D = some ys → ∀ R, R % 2 ^ dep = res →
      ∃ d r x, leaf G CS r d x = true ∧ R % 2 ^ d = r
  | 0, dep, res, D, ys, h, R, hR => by simp [cover] at h
  | f+1, dep, res, [], ys, h, R, hR => by simp [cover] at h
  | f+1, dep, res, x :: xs, ys, h, R, hR => by
    simp only [cover] at h
    cases hb : Nat.beq (x % 64) dep
    · rw [hb, Bool.cond_false] at h
      split at h
      · rename_i ys' h1
        rcases mod_succ_cases hR with h2 | h2
        · exact cover_sound G CS f (dep+1) res _ _ h1 R h2
        · exact cover_sound G CS f (dep+1) (res + 2 ^ dep) _ _ h R h2
      · simp at h
    · rw [hb, Bool.cond_true] at h
      cases hl : leaf G CS res dep x
      · rw [hl] at h; simp at h
      · exact ⟨dep, res, x, hl, hR⟩

/-- **Shard soundness.** -/
theorem shard_sound (G CS : Tr) (h0 : labC (lab G 0) = 0) (h28 : labC (lab G 28) = 1)
    {dep res : ℕ} {D : List ℕ} (hok : ok G CS dep res D = true) (hLS : LabelsSound G) :
    ∀ R, R % 2 ^ dep = res →
      Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
        (27023769890578 + 21134460321792 * R)
        (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R)) := by
  intro R hR
  unfold ok at hok
  split at hok
  · rename_i h
    obtain ⟨d, r, x, hl, hr⟩ := cover_sound G CS 48 dep res D [] h R hR
    exact leaf_sound G CS h0 h28 hLS hl hr
  · simp at hok

theorem tiles_sound : ∀ (f dep res : ℕ) (S qs : List (ℕ × ℕ)), tiles f dep res S = some qs →
    (∀ q ∈ qs, q ∈ S) ∧ ∀ R, R % 2 ^ dep = res → ∃ p ∈ S, R % 2 ^ p.1 = p.2
  | 0, dep, res, S, qs, h => by simp [tiles] at h
  | f+1, dep, res, [], qs, h => by simp [tiles] at h
  | f+1, dep, res, p :: ps, qs, h => by
    simp only [tiles] at h
    cases hb : (Nat.beq p.1 dep && Nat.beq p.2 res)
    · rw [hb, Bool.cond_false] at h
      split at h
      · rename_i qs1 h1
        obtain ⟨s1, c1⟩ := tiles_sound f (dep+1) res _ _ h1
        obtain ⟨s2, c2⟩ := tiles_sound f (dep+1) (res + 2 ^ dep) _ _ h
        refine ⟨fun q hq => s1 q (s2 q hq), fun R hR => ?_⟩
        rcases mod_succ_cases hR with h2 | h2
        · exact c1 R h2
        · obtain ⟨q, hq, hq'⟩ := c2 R h2
          exact ⟨q, s1 q hq, hq'⟩
      · simp at h
    · rw [hb, Bool.cond_true] at h
      cases h
      rw [Bool.and_eq_true] at hb
      refine ⟨fun q hq => List.mem_cons_of_mem _ hq, fun R hR => ⟨p, List.mem_cons_self .., ?_⟩⟩
      rw [Nat.eq_of_beq_eq_true hb.1, Nat.eq_of_beq_eq_true hb.2]
      exact hR

/-- **Assembly**: an accepted root tiling plus per-root support gives ryanflynn's `hcert`. -/
theorem assembly (roots : List (ℕ × ℕ)) (ht : tilesOk roots = true)
    (hs : ∀ p ∈ roots, ∀ R, R % 2 ^ p.1 = p.2 →
      Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
        (27023769890578 + 21134460321792 * R)
        (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R))) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (27023769890578 + 21134460321792 * R)
      (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R)) := by
  intro R
  unfold tilesOk at ht
  split at ht
  · rename_i h
    obtain ⟨p, hp, hpR⟩ := (tiles_sound 48 0 0 roots [] h).2 R (by rw [Nat.pow_zero, Nat.mod_one])
    exact hs p hp R hpR
  · simp at ht

/-- **hcert from the data**: `LabelsSound`, the two anchor facts, the root tiling and one accepted
shard per root. -/
theorem hcert_of_shards (G CS : Tr) (roots : List (ℕ × ℕ)) (h0 : labC (lab G 0) = 0)
    (h28 : labC (lab G 28) = 1) (hLS : LabelsSound G) (ht : tilesOk roots = true)
    (hD : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (27023769890578 + 21134460321792 * R)
      (Row314PrepaidFrontier.old (27023769890578 + 21134460321792 * R)) :=
  assembly roots ht fun p hp => by
    obtain ⟨D, hok⟩ := hD p hp
    exact shard_sound G CS h0 h28 hok hLS

#print axioms iter_spec
#print axioms leaf_sound
#print axioms cover_sound
#print axioms shard_sound
#print axioms assembly
#print axioms hcert_of_shards

end CollatzConjecture.Axis40Witness
