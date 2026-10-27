module

public import Mathlib

public section

/-! Smoke test: confirms Lean + Mathlib work. Replace with real lemmas later. -/

/-- With fanout 2 and no failures, informed nodes double each round. -/
theorem informed_after_rounds (k : ℕ) : 2 ^ k ≥ k + 1 := by
  induction k with
  | zero => simp
  | succ n ih => rw [pow_succ]; omega

/-- A real-analysis fact, so the test uses Mathlib beyond basic arithmetic. -/
example (p : ℝ) (hp : 0 ≤ p) (h1 : p ≤ 1) : (1 - p) ^ 2 ≤ 1 := by
  have : 0 ≤ 1 - p := by linarith
  calc (1 - p) ^ 2 ≤ 1 ^ 2 := by gcongr; linarith
    _ = 1 := by norm_num
