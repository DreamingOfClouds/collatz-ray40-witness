import Collatz.Basic
import Collatz.Community.Ledger.Ray40HelperPrice
import Collatz.Community.Ledger.Row314CertifiedBudgetRank

/-! # Factory witness soundness, generic in the buyer family `B R = A + S*R` (agent X, scratch)

The ray-40 witness checker defs (frozen, `B`-independent, inlined) and the ray-40 soundness proof
(`Ray40WitnessSound`, green 1d91e2aa) with `A`, `S` and the anchor label index `i1` as parameters.
The price premise `BuyerPrice A S e` (`old (A+S*t) = K*(2^e*(A+S*t))`, as `Ray40HelperPrice.old_buyer`)
is an explicit hypothesis. -/

namespace CollatzConjecture.FactoryWitness

open Row314LocalizedFootprints (LowDonors)
open RayFortyClass1841 (cost stock Mark floor_stock)
open private Extra from Collatz.Community.Ledger.Row314CrossedFloorBatchCriterion


/-- A binary lookup tree, routed by the low bit of the index. -/
inductive Tr where
  | L (x : Nat)
  | N (a b : Tr)

def Tr.get : Tr → Nat → Nat
  | .L x, _ => x
  | .N a b, i => cond (Nat.beq (i % 2) 0) (a.get (i / 2)) (b.get (i / 2))

/-- Label `i` of the table. -/
def lab (G : Tr) (i : Nat) : Nat := G.get (i / 16) / 2 ^ (96 * (i % 16)) % 2 ^ 96

def labC (x : Nat) : Nat := x % 4096
def labS (x : Nat) : Nat := 3 ^ (x / 4096 % 128)
def labA (x : Nat) : Nat := x / 524288

/-- Component entry `start + 2^14*w`. -/
def cent (CS : Tr) (c : Nat) : Nat := CS.get (c / 16) / 2 ^ (24 * (c % 16)) % 2 ^ 24

/-- `n` shortcut steps on the class `R = r + 2^n*R'` of the form `a + s*R`. -/
def iter : Nat → Nat → Nat → Nat → Nat × Nat
  | 0, _, a, s => (a, s)
  | n+1, r, a, s =>
    cond (Nat.beq ((a + r % 2 * s) % 2) 1)
      (iter n (r / 2) ((3 * (a + r % 2 * s) + 1) / 2) (3 * s))
      (iter n (r / 2) ((a + r % 2 * s) / 2) s)

/-- The labels `x`, `y` have the same form after `d` steps on the class `res mod 2^d`. -/
def same (d res x y : Nat) : Bool :=
  match iter d res (labA x) (labS x), iter d res (labA y) (labS y) with
  | (a, s), (b, t) => Nat.beq a b && Nat.beq s t

/-- One collision: `v`, `u` given as labels. -/
def hop (d res cur v u : Nat) : Bool := Nat.beq (labC v) cur && same d res v u

def chain (G CS : Tr) (res d : Nat) : Nat → Nat → Nat → Bool
  | 0, _, cur => Nat.beq cur 0
  | n+1, x, cur =>
    hop d res cur (lab G (cent CS cur % 16384 + x % 2 ^ (cent CS cur / 16384)))
        (lab G (x / 2 ^ (cent CS cur / 16384) % 16384)) &&
      chain G CS res d n (x / 2 ^ (cent CS cur / 16384) / 16384)
        (labC (lab G (x / 2 ^ (cent CS cur / 16384) % 16384)))

/-- Leaf record check at depth `d`, residue `res`. -/
def leaf (G CS : Tr) (res d x : Nat) : Bool := chain G CS res d (x / 64 % 64) (x / 4096) 1

def cover (G CS : Tr) : Nat → Nat → Nat → List Nat → Option (List Nat)
  | 0, _, _, _ => none
  | _, _, _, [] => none
  | f+1, dep, res, x :: xs =>
    cond (Nat.beq (x % 64) dep)
      (cond (leaf G CS res dep x) (some xs) none)
      (match cover G CS f (dep+1) res (x :: xs) with
       | some ys => cover G CS f (dep+1) (res + 2 ^ dep) ys
       | none => none)

def ok (G CS : Tr) (dep res : Nat) (D : List Nat) : Bool :=
  match cover G CS 48 dep res D with
  | some [] => true
  | _ => false

def tiles : Nat → Nat → Nat → List (Nat × Nat) → Option (List (Nat × Nat))
  | 0, _, _, _ => none
  | _, _, _, [] => none
  | f+1, dep, res, p :: ps =>
    cond (Nat.beq p.1 dep && Nat.beq p.2 res) (some ps)
      (match tiles f (dep+1) res (p :: ps) with
       | some qs => tiles f (dep+1) (res + 2 ^ dep) qs
       | none => none)

def tilesOk (S : List (Nat × Nat)) : Bool :=
  match tiles 48 0 0 S with
  | some [] => true
  | _ => false


/-- Semantic table obligation for the family `B R = A + S*R` (ray-40 SPEC with `B` and the anchor index `i1` as parameters). -/
def LabelsSound (A S i1 : ℕ) (G : Tr) : Prop := ∀ R (P : ℕ → Prop), (∀ n, P n ↔ P (shortcutStep n)) →
  (∀ y, 0 < y → y % 9 = 1 → Row314PrepaidFrontier.old y < Row314PrepaidFrontier.old (A + S*R) → (P y ↔ P (9*y-1))) →
  (∀ i j, labC (lab G i) = labC (lab G j) → (P (labA (lab G i) + labS (lab G i) * R) ↔ P (labA (lab G j) + labS (lab G j) * R))) ∧
  (P (labA (lab G 0) + labS (lab G 0) * R) ↔ P (A + S*R)) ∧
  (P (labA (lab G i1) + labS (lab G i1) * R) ↔ P (9*(A + S*R) - 1))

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
theorem leaf_sound {A S i1 : ℕ} (G CS : Tr) (h0 : labC (lab G 0) = 0) (h1 : labC (lab G i1) = 1)
    (hLS : LabelsSound A S i1 G) {res d x R : ℕ} (hl : leaf G CS res d x = true) (hR : R % 2 ^ d = res) :
    Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (A + S * R)
      (Row314PrepaidFrontier.old (A + S * R)) := by
  intro P inv below
  obtain ⟨hC, hB0, hBi1⟩ := hLS R P inv below
  unfold leaf at hl
  obtain ⟨i, hi, hp⟩ := chain_sound G CS inv hR hC _ _ _ _ hl ⟨i1, h1, hBi1⟩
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
theorem shard_sound {A S i1 : ℕ} (G CS : Tr) (h0 : labC (lab G 0) = 0) (h1 : labC (lab G i1) = 1)
    {dep res : ℕ} {D : List ℕ} (hok : ok G CS dep res D = true) (hLS : LabelsSound A S i1 G) :
    ∀ R, R % 2 ^ dep = res →
      Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
        (A + S * R)
        (Row314PrepaidFrontier.old (A + S * R)) := by
  intro R hR
  unfold ok at hok
  split at hok
  · rename_i h
    obtain ⟨d, r, x, hl, hr⟩ := cover_sound G CS 48 dep res D [] h R hR
    exact leaf_sound G CS h0 h1 hLS hl hr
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
theorem assembly {A S : ℕ} (roots : List (ℕ × ℕ)) (ht : tilesOk roots = true)
    (hs : ∀ p ∈ roots, ∀ R, R % 2 ^ p.1 = p.2 →
      Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
        (A + S * R)
        (Row314PrepaidFrontier.old (A + S * R))) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (A + S * R)
      (Row314PrepaidFrontier.old (A + S * R)) := by
  intro R
  unfold tilesOk at ht
  split at ht
  · rename_i h
    obtain ⟨p, hp, hpR⟩ := (tiles_sound 48 0 0 roots [] h).2 R (by rw [Nat.pow_zero, Nat.mod_one])
    exact hs p hp R hpR
  · simp at ht

/-- **hcert from the data**: `LabelsSound`, the two anchor facts, the root tiling and one accepted
shard per root. -/
theorem hcert_of_shards {A S i1 : ℕ} (G CS : Tr) (roots : List (ℕ × ℕ)) (h0 : labC (lab G 0) = 0)
    (h1 : labC (lab G i1) = 1) (hLS : LabelsSound A S i1 G) (ht : tilesOk roots = true)
    (hD : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (A + S * R)
      (Row314PrepaidFrontier.old (A + S * R)) :=
  assembly roots ht fun p hp => by
    obtain ⟨D, hok⟩ := hD p hp
    exact shard_sound G CS h0 h1 hok hLS


/-! ## Price premise (explicit hypothesis), as `Ray40HelperPrice.old_buyer` / `old_priced` with `B t = A + S*t` -/

/-- The buyer's closed-form original price on the whole family (ray 40: `Ray40HelperPrice.old_buyer`, `e = 30`). -/
def BuyerPrice (A S e : ℕ) : Prop :=
  ∀ t, Row314PrepaidFrontier.old (A+S*t) = Row314CostedPointed.K*(2^e*(A+S*t))

/-- The four price premises of one helper at the buyer `A + S*t` (ray 40: `Ray40HelperPrice.Fit`, `e = 30`). -/
def Fit (A S e t c : ℕ) : Prop :=
  Row314StratifiedPrice.Floor LowDonors c ∧ c%2304=2098 ∧
    ¬Row314OwnThreeFourFive.Raised c ∧ c<2^e*(A+S*t)

/-- Copy of `Ray40HelperPrice.priced`, with the buyer price as the hypothesis `hp`. -/
theorem old_priced {A S e : ℕ} (hp : BuyerPrice A S e) {t c : ℕ} (fit : Fit A S e t c) :
    0<c ∧ c%9=1 ∧ Row314PrepaidFrontier.old c<Row314PrepaidFrontier.old (A+S*t) := by
  classical
  obtain ⟨fl,five,nr,lt⟩ := fit
  refine ⟨by omega,by omega,?_⟩
  have k : 0<Row314CostedPointed.K := Nat.succ_pos _
  rw [hp t]
  show cost Extra c < _
  by_cases marked : Mark Extra c
  · rw [show cost Extra c=c from Row314CostlyTerminalLift.at_discount marked]
    exact lt.trans_le (Nat.le_mul_of_pos_left _ k)
  rw [show cost Extra c=Row314CostedPointed.K*stock c from
      Row314CostlyTerminalLift.at_retained marked, floor_stock five nr fl]
  exact Nat.mul_lt_mul_of_pos_left lt k

/-- `LabelsSound` with the helper premise stated through `Fit` (what a label table built from priced
helpers provides) instead of the wallet comparison. -/
def LabelsSoundFit (A S e i1 : ℕ) (G : Tr) : Prop := ∀ R (P : ℕ → Prop), (∀ n, P n ↔ P (shortcutStep n)) →
  (∀ y, Fit A S e R y → (P y ↔ P (9*y-1))) →
  (∀ i j, labC (lab G i) = labC (lab G j) → (P (labA (lab G i) + labS (lab G i) * R) ↔ P (labA (lab G j) + labS (lab G j) * R))) ∧
  (P (labA (lab G 0) + labS (lab G 0) * R) ↔ P (A + S*R)) ∧
  (P (labA (lab G i1) + labS (lab G i1) * R) ↔ P (9*(A + S*R) - 1))

theorem labelsSound_of_fit {A S e i1 : ℕ} {G : Tr} (hp : BuyerPrice A S e) (h : LabelsSoundFit A S e i1 G) :
    LabelsSound A S i1 G := fun R P inv below =>
  h R P inv fun y fit => by
    obtain ⟨pos, nine, lt⟩ := old_priced hp fit
    exact below y pos nine lt

/-- **Factory soundness**: price premise + `LabelsSoundFit` + anchors + root tiling + one accepted shard per
root give `∀ R, Supports old (A+S*R) (old (A+S*R))` for the family `B R = A + S*R`. -/
theorem hcert_of_shards_fit {A S e i1 : ℕ} (G CS : Tr) (roots : List (ℕ × ℕ)) (hp : BuyerPrice A S e)
    (h0 : labC (lab G 0) = 0) (h1 : labC (lab G i1) = 1) (hLS : LabelsSoundFit A S e i1 G)
    (ht : tilesOk roots = true) (hD : ∀ p ∈ roots, ∃ D, ok G CS p.1 p.2 D = true) :
    ∀ R, Row314CertifiedBudgetRank.Supports Row314PrepaidFrontier.old
      (A + S * R) (Row314PrepaidFrontier.old (A + S * R)) :=
  hcert_of_shards G CS roots h0 h1 (labelsSound_of_fit hp hLS) ht hD

#print axioms iter_spec
#print axioms leaf_sound
#print axioms cover_sound
#print axioms shard_sound
#print axioms assembly
#print axioms hcert_of_shards
#print axioms old_priced
#print axioms labelsSound_of_fit
#print axioms hcert_of_shards_fit

end CollatzConjecture.FactoryWitness
