# Exploration: Gossip Staleness

How stale can a replica get when updates spread by gossip over an unreliable network? (The idea came from *Designing Data-Intensive Applications*, ch. 5.)

| Item | Status | Where |
|---|---|---|
| Loss-free flooding informs everyone in ≤ n − 1 rounds | ✅ Lean-verified | `formal/GossipStaleness/Flooding.lean` |
| Lossy flooding: deterministic coupling core | ✅ Lean-verified | `formal/GossipStaleness/LossyFlooding.lean` |
| Lossy flooding tail bound (Theorem 1) | ✅ Paper proof, exact check with Storm | `notes/03-lossy-flooding.md`, `exact/` |
| Lossy flooding = first-passage percolation (Theorem 2) | ✅ Paper argument, simulation agrees | `sim/fpp_check.py` |
| Theorem 3: staleness tail decays at rate λ(s,v)·log(1/q), min cut × log(1/q) | ✅ Lean (cut lemma) + paper + exact check to t = 60 | `notes/05-min-cut-tail.md`, `exact/min_cut_rate.py` |
| Flat edge: staleness ≈ distance when p ≳ 0.65 on grids | 🔎 Matches a known theorem numerically | `notes/03-lossy-flooding.md` |
| Disjoint-path sharpening, partitions, fanout gossip | ⏳ Next | `notes/03-lossy-flooding.md` |
| Evolve gossip strategies with the simulator as judge (ADRS-style) | 💡 Idea | `notes/04-who-to-follow-and-what-to-borrow.md` |

**Folders:** `notes/` (ideas and write-ups), `formal/` (Lean, built from the repo root), `exact/` (Storm/PRISM), `sim/` (Monte Carlo).

**Run:** `lake build` from the repo root; `python3 exact/check_bound.py`; `python3 sim/lossy_flooding.py`; `python3 sim/fpp_check.py`.
