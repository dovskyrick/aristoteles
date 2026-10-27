module

public import Mathlib

@[expose] public section

/-!
# Lossy flooding: the deterministic core

Each round, every link `u → v` either delivers (`op t u v`) or drops. This file
proves the facts about one fixed failure pattern that the probabilistic bound in
`notes/03-lossy-flooding.md` relies on:

* track a message along one chosen path `s = path 0 → path 1 → ⋯ → path d`;
* it advances one hop in round `t` exactly when the current hop's link is up;
* when it has made `d` hops, the target `path d` is informed.

Each hop uses a different (link, round) pair, so with independent link failures
the number of hops is a sum of independent coin flips. That probabilistic step is
argued on paper; this file checks everything else.
-/

open Finset

namespace Lossy

variable {n : ℕ} (op : ℕ → Fin n → Fin n → Prop) [∀ t, DecidableRel (op t)] (s : Fin n)

/-- Nodes informed after `t` rounds, from source `s`, under failure pattern `op`. -/
def informed : ℕ → Finset (Fin n)
  | 0 => {s}
  | t + 1 => informed t ∪ univ.filter (fun v => ∃ u ∈ informed t, op t u v)

lemma informed_succ_sup (t : ℕ) : informed op s t ⊆ informed op s (t + 1) := by
  intro v hv; simp only [informed, mem_union]; exact Or.inl hv

/-- Once informed, always informed. -/
lemma informed_mono {a b : ℕ} (h : a ≤ b) : informed op s a ⊆ informed op s b := by
  induction h with
  | refl => exact subset_rfl
  | step _ ih => exact ih.trans (informed_succ_sup op s _)

variable (path : ℕ → Fin n) (d : ℕ)

/-- Hops completed along `path` after `t` rounds (capped at `d`). -/
def progress : ℕ → ℕ
  | 0 => 0
  | t + 1 =>
    if progress t < d ∧ op t (path (progress t)) (path (progress t + 1)) then
      progress t + 1
    else progress t

lemma progress_le (t : ℕ) : progress op path d t ≤ d := by
  induction t with
  | zero => simp [progress]
  | succ t ih => simp only [progress]; split_ifs with h <;> omega

lemma progress_mono_succ (t : ℕ) : progress op path d t ≤ progress op path d (t + 1) := by
  simp only [progress]; split_ifs <;> omega

/-- The tracked copy of the message is always at an informed node. -/
lemma progress_mem (h0 : path 0 = s) (t : ℕ) :
    path (progress op path d t) ∈ informed op s t := by
  induction t with
  | zero => simp [progress, informed, h0]
  | succ t ih =>
    simp only [progress]
    split_ifs with h
    · simp only [informed, mem_union, mem_filter, mem_univ, true_and]
      exact Or.inr ⟨_, ih, h.2⟩
    · exact informed_succ_sup op s t ih

/-- **Coupling lemma.** Once `d` hops are done, the target is informed, and stays so. -/
theorem target_informed (h0 : path 0 = s) {t t' : ℕ} (hd : progress op path d t = d)
    (ht : t ≤ t') : path d ∈ informed op s t' :=
  informed_mono op s ht (hd ▸ progress_mem op s path d h0 t)

/-- Sanity check: with no failures on the path, the message makes one hop per round. -/
theorem progress_no_failures (hup : ∀ t i, i < d → op t (path i) (path (i + 1))) (t : ℕ) :
    progress op path d t = min t d := by
  induction t with
  | zero => simp [progress]
  | succ t ih =>
    simp only [progress, ih]
    split_ifs with h
    · omega
    · have : ¬ min t d < d := fun hlt => h ⟨hlt, hup t _ hlt⟩
      omega

/-- Recovers the loss-free bound: the target is informed by round `d`. -/
theorem informed_by_distance (h0 : path 0 = s)
    (hup : ∀ t i, i < d → op t (path i) (path (i + 1))) :
    path d ∈ informed op s d :=
  target_informed op s path d h0 (by rw [progress_no_failures op path d hup]; simp) le_rfl

end Lossy
