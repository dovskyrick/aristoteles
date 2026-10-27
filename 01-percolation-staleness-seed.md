# Seed: Staleness of Gossip Replication as Percolation

**Question (from DDIA ch. 5):** how stale can a replica get under gossip and anti-entropy when links fail, partition and jitter at random?

**Model:** replicas are vertices. In each round, the directed edge u→v is *open* (delivered within Δ) with probability p_t(u,v). An update spreads only along time-respecting open paths. A replica's staleness is the **first-passage time** from the writer to that replica in this temporal random graph.

**Threads:**
- Push, pull and push-pull as oriented percolation. Baseline: the classic O(log n) rumor-spreading results (Frieze–Grimmett, Karp et al.).
- A partition is a cut with p = 0 for a while. Bound staleness through how well-connected the graph stays over time.
- Jitter means random edge delays, which is first-passage percolation. Look for shape theorems.
- **Target:** a tail bound P(staleness > t) ≤ f(connectivity, fanout, t).
- Simulate before proving.
