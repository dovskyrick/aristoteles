module

public import Mathlib

public section

/-!
# Flooding reaches everyone in at most n − 1 rounds

The deterministic baseline for gossip staleness: no message loss, every node
forwards to all out-neighbours each round. If every node is reachable from the
source `s`, all `n` nodes are informed after `n - 1` rounds.
-/

open Finset

variable {n : ℕ} (adj : Fin n → Fin n → Prop) [DecidableRel adj] (s : Fin n)

/-- Nodes informed after `k` rounds of flooding from `s`. -/
def informed : ℕ → Finset (Fin n)
  | 0 => {s}
  | k + 1 => informed k ∪ univ.filter (fun v => ∃ u ∈ informed k, adj u v)

lemma informed_succ_sup (k : ℕ) : informed adj s k ⊆ informed adj s (k + 1) := by
  intro v hv; simp only [informed, mem_union]; exact Or.inl hv

lemma informed_mono {j k : ℕ} (h : j ≤ k) : informed adj s j ⊆ informed adj s k := by
  induction h with
  | refl => exact subset_rfl
  | step _ ih => exact ih.trans (informed_succ_sup adj s _)

lemma source_mem (k : ℕ) : s ∈ informed adj s k :=
  informed_mono adj s (Nat.zero_le k) (by simp [informed])

lemma step_mem {k : ℕ} {u v : Fin n} (hu : u ∈ informed adj s k) (huv : adj u v) :
    v ∈ informed adj s (k + 1) := by
  simp only [informed, mem_union, mem_filter, mem_univ, true_and]
  exact Or.inr ⟨u, hu, huv⟩

/-- If a round adds nobody, everyone reachable is already informed. -/
lemma stable_eq_univ (hreach : ∀ v, Relation.ReflTransGen adj s v) {k : ℕ}
    (hst : informed adj s (k + 1) = informed adj s k) : informed adj s k = univ := by
  apply eq_univ_of_forall
  intro v
  induction hreach v with
  | refl => exact source_mem adj s k
  | tail _ huv ih => rw [← hst]; exact step_mem adj s ih huv

/-- Each round either finishes the job or informs at least one new node. -/
lemma card_or_univ (hreach : ∀ v, Relation.ReflTransGen adj s v) (k : ℕ) :
    informed adj s k = univ ∨ k + 1 ≤ (informed adj s k).card := by
  induction k with
  | zero => right; simp [informed]
  | succ k ih =>
    rcases ih with h | h
    · left; exact eq_univ_of_forall fun v => informed_succ_sup adj s k (h ▸ mem_univ v)
    · by_cases hst : informed adj s (k + 1) = informed adj s k
      · left; rw [hst]; exact stable_eq_univ adj s hreach hst
      · right
        have hss : informed adj s k ⊂ informed adj s (k + 1) :=
          ssubset_of_subset_of_ne (informed_succ_sup adj s k) (Ne.symm hst)
        have := card_lt_card hss
        omega

/-- **Main theorem.** Flooding informs all `n` nodes within `n - 1` rounds. -/
theorem flooding_complete (hreach : ∀ v, Relation.ReflTransGen adj s v) :
    informed adj s (n - 1) = univ := by
  have hn : 0 < n := Fin.pos s
  rcases card_or_univ adj s hreach (n - 1) with h | h
  · exact h
  · apply eq_univ_of_card
    have := card_le_univ (informed adj s (n - 1))
    simp only [Fintype.card_fin] at this ⊢
    omega

/-- The bound is tight: on the directed path 0 → 1 → ⋯ → n−1, round n−2 misses the last node. -/
example : informed (fun (i j : Fin 4) => j.val = i.val + 1) 0 2 ≠ univ := by decide
