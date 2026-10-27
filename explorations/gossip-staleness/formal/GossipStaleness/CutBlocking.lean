module

public import GossipStaleness.LossyFlooding

@[expose] public section

/-!
# A closed cut blocks the message

Deterministic half of the lower bound in `notes/05-min-cut-tail.md`. If every
link leaving a set `S` (which contains the source) is down in every round before
`t`, then after `t` rounds only nodes of `S` can be informed.
-/

open Finset

namespace Lossy

variable {n : ℕ} (op : ℕ → Fin n → Fin n → Prop) [∀ t, DecidableRel (op t)] (s : Fin n)

theorem informed_subset_of_cut_closed (S : Finset (Fin n)) (hs : s ∈ S) (t : ℕ)
    (hcut : ∀ r < t, ∀ u ∈ S, ∀ v ∉ S, ¬ op r u v) : informed op s t ⊆ S := by
  induction t with
  | zero => simpa [informed] using hs
  | succ t ih =>
    have ih' := ih (fun r hr => hcut r (by omega))
    intro v hv
    simp only [informed, mem_union, mem_filter, mem_univ, true_and] at hv
    rcases hv with hv | ⟨u, hu, huv⟩
    · exact ih' hv
    · by_contra hvS
      exact hcut t (by omega) u (ih' hu) v hvS huv

end Lossy
