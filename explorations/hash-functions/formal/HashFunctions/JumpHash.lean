module

public import Mathlib

@[expose] public section

/-!
# Jump consistent hash (Lamping–Veach), abstracted

For one key, jump hash's random number stream picks a set `J` of "jump points"
(always `J 0`). With `n` buckets it returns the last jump point below `n`. In
the real algorithm each `j ≥ 1` is a jump point independently with probability
`1/(j+1)`.
-/

namespace JumpHash

open Finset

/-- The bucket for this key when there are `n` buckets. -/
def bucket (J : ℕ → Prop) [DecidablePred J] (n : ℕ) : ℕ := Nat.findGreatest J (n - 1)

variable (J : ℕ → Prop) [DecidablePred J]

/-- The answer is a valid bucket. -/
theorem bucket_lt {n : ℕ} (hn : 0 < n) : bucket J n < n := by
  have := Nat.findGreatest_le (P := J) (n - 1)
  unfold bucket; omega

/-- The answer is a jump point. -/
theorem bucket_jump (h0 : J 0) (n : ℕ) : J (bucket J n) :=
  Nat.findGreatest_spec (Nat.zero_le _) h0

/-- **Minimal disruption.** Going from `n` to `n + 1` buckets, the key moves
only if `n` is a jump point, and then only to the new bucket `n`. -/
theorem bucket_succ {n : ℕ} (hn : 0 < n) :
    bucket J (n + 1) = if J n then n else bucket J n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  simp only [bucket, Nat.add_sub_cancel]
  exact Nat.findGreatest_succ m

theorem stays_or_moves_to_new {n : ℕ} (hn : 0 < n) :
    bucket J (n + 1) = bucket J n ∨ bucket J (n + 1) = n := by
  rw [bucket_succ J hn]; split_ifs <;> simp

/-- **Uniformity, the arithmetic core.** With jump probability `1/(j+1)`,
P(bucket = b) = P(b is a jump) · ∏_{b<j<n} P(j is not) = 1/n for every b < n. -/
theorem uniform (b n : ℕ) (hb : b < n) :
    (1 / (b + 1 : ℚ)) * ∏ j ∈ Ico (b + 1) n, (1 - 1 / (j + 1 : ℚ)) = 1 / n := by
  induction n, hb using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    rw [prod_Ico_succ_top hn, ← mul_assoc, ih]
    have : (n : ℚ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
    push_cast
    field_simp
    ring

end JumpHash
