# Theorem 3: The Staleness Tail Decays at Min-Cut Speed

Same model as note 03: each (link, round) delivers independently with probability p, and q = 1 − p.

**Theorem 3.** For a target v, let λ = λ(s, v) be the edge connectivity from s to v: the size of a minimum edge cut, or equivalently (Menger) the maximum number of edge-disjoint s→v paths. Take λ such paths, with lengths d₁, …, d_λ. Then for all t:

  **q^(λt) ≤ P(T_v > t) ≤ ∏ᵢ P(Bin(t, p) < dᵢ)**

so **−(1/t) log P(T_v > t) → λ · log(1/q)**. For the whole network, the rate is min over v of λ(s, v) · log(1/q).

**Proof.**
- **Lower bound:** take a minimum cut S (with s ∈ S, v ∉ S). If its λ links fail in all t rounds, no message leaves S. Lean proves this deterministic step (`Lossy.informed_subset_of_cut_closed`). That event has probability q^(λt).
- **Upper bound:** track one copy of the message along each disjoint path (note 03's coupling lemma, `Lossy.target_informed`). The paths share no links, so their coins are disjoint and the copies are independent. T_v > t requires every copy to be unfinished.
- **Rate:** P(Bin(t, p) < d) ≤ d · t^(d−1) · q^(t−d+1), so the upper bound is poly(t) · q^(λt).
- The independence and rate steps are on paper; the two deterministic steps are Lean-checked. ∎

**Exact check** (`exact/min_cut_rate.py`, a 1.9 s exact solver, with Storm agreeing at small t): both bounds hold at every t = 1..60 on six networks. The measured rate over t ∈ [30, 60] matches λ log(1/q) once the t^(Σ(dᵢ−1)) prefactor is accounted for. For the path, the prediction is 1.204 − 3·ln2/30 = 1.135 and the measured rate is 1.134.

| network | λ | measured rate | λ log(1/q) |
|---|---|---|---|
| path, p = 0.7 | 1 | 1.134 | 1.204 |
| diamond, p = 0.5 | 2 | 1.341 | 1.386 |
| random 3-regular, p = 0.5 | 3 | 2.007 | 2.079 |
| K₄ replica group | 3 | 2.056 | 2.079 |
| K₅ replica group | 4 | 2.749 | 2.773 |

**Meaning:**
- Path length controls the *typical* staleness (Theorem 2: first-passage percolation).
- The *min cut* alone controls the far tail.
- Doubling a bottleneck's redundancy squares the far-tail probability. Making paths shorter does not change the rate.

**Most likely known:** this is folklore-level in network reliability. A literature check is needed before calling it new (house rule 4).

**Used by:** `explorations/hash-functions/notes/03-jump-hash-and-replica-staleness.md`, where replica groups are complete graphs with λ = r − 1.

## Critic pass (house rule 2)
- *Could the tracked copies along different paths share coins?* Only if the paths share a link. Edge-disjoint paths make the coin sets disjoint, even when paths share nodes. ✔
- *Is the lower bound's event well defined when a cut link's tail is not yet informed?* Yes: coins exist for every (link, round), used or not, and the Lean lemma assumes only that all of them fail. ✔
- *Rate for the whole network:* P(T > t) lies between max_v and Σ_v of P(T_v > t), so the rate is min_v λ(s, v) · log(1/q). ✔
- *Weak point:* independence across rounds and links is a modelling assumption. Real networks have correlated outages (partitions), which is next twist 2 in note 03.
