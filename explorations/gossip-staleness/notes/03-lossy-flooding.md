# Lossy Flooding: Staleness Bounds and the Percolation Connection

## Model

A directed network with n nodes and source s. Each round, every informed node sends on all its outgoing links, and each (link, round) delivery succeeds independently with probability p. T_v is the round in which v is first informed; T = max over v of T_v. Let d_v = dist(s, v) and D = max over v of d_v.

## Theorem 1 (staleness tail bound)

1. For each node, P(T_v > t) ≤ P(Bin(t, p) < d_v), with equality on a directed path.
2. For the whole network, P(T > t) ≤ Σ_v P(Bin(t, p) < d_v) ≤ n · P(Bin(t, p) < D).
3. If t ≥ max(2D, 8(c+1) ln n) / p, then P(T > t) ≤ n^(−c).

**Proof.**
- **Part 1.** Fix a shortest path s = v₀ → ⋯ → v_d = v. Track one copy of the message along it: in each round it advances one hop if the current hop's link delivers. Lean checks that the tracked copy always sits at an informed node, so v is informed once d hops are done (`Lossy.target_informed`). Each round uses a different (link, round) pair, so the hop attempts are independent Bernoulli(p) coins. The hops completed by round t are therefore min(d, Bin(t, p)), which gives the inequality. On a path this is the only route, so the bound is exact.
- **Part 2.** A union bound over all nodes.
- **Part 3.** Chernoff's lower tail: P(X ≤ μ/2) ≤ e^(−μ/8). Here μ = tp ≥ 2D, so P(Bin(t, p) < D) ≤ n^(−(c+1)). The union over n nodes gives n^(−c). ∎

**What is machine-checked:** Lean checks the deterministic core (`formal/GossipStaleness/LossyFlooding.lean`). The independence and probability steps are on paper only, but Storm confirms them exactly on small networks.

## Evidence

- **Exact** (`exact/check_bound.py`, Storm): on the directed path, the bound equals the exact miss probability to 6 digits at every t. On networks with several routes, the bound holds but is loose. At t = 12 on a random 8-node graph, the exact miss probability is 3·10⁻⁶ and the bound is 0.03.
- **Simulation** (`sim/lossy_flooding.py`, 2000 runs each):

| network | p | D | 99% of runs done by | bound (1%) | closed form |
|---|---|---|---|---|---|
| path, n = 50 | 0.5 | 49 | 124 | 127 | 196 |
| grid 20×20 | 0.5 | 38 | 49 | 104 | 192 |
| random 4-regular, n = 1000 | 0.2 | 8 | 36 | 106 | 553 |

The bound is tight on paths and about 3× too pessimistic on networks with many routes. The closed form is a further 2–5× looser.

## Theorem 2 (reduction, with simulation check): lossy flooding is first-passage percolation

An informed node retries each link every round, and coins are fresh and memoryless. So link e delivers G_e ~ Geometric(p) rounds after its tail is informed, independently of everything else. Hence T_v = min over paths of Σ G_e, the **first-passage percolation (FPP)** distance with Geometric(p) link delays. `sim/fpp_check.py` confirms this: the two methods agree in mean and standard deviation, for example 43.7 ± 2.0 vs 43.9 ± 1.9 at p = 0.5.

This links staleness to a mature theory: shape theorems, time constants, and the **Durrett–Liggett flat edge** (1981). If P(G_e = 1) = p exceeds the oriented bond percolation threshold on Z² (about 0.6447), the passage time in diagonal directions equals graph distance to first order. Corner-to-corner time ÷ distance on an L × L grid (30 runs each):

| p | L = 20 | L = 50 | L = 100 | single path (1/p) |
|---|---|---|---|---|
| 0.8 | 1.001 | 1.002 | 1.000 | 1.25 |
| 0.7 | 1.011 | 1.008 | 1.003 | 1.43 |
| 0.6 | 1.057 | 1.030 | 1.024 | 1.67 |
| 0.5 | 1.140 | 1.104 | 1.097 | 2.00 |

**Meaning for distributed systems:** on mesh-like networks with links working at least about 65% of the time, flooding loses essentially nothing to message loss, because redundant routes absorb it. Below that, staleness grows by a factor far smaller than the 1/p a single route would cost.

## Next twists
1. **Sharper bound:** replace the single-path argument with k disjoint paths (Menger's theorem). It should give P(T_v > t) ≤ P(Bin(t, p) < d)^k.
2. **Partitions:** a cut that is down for a window. Model the window as a delay added to every path that crosses the cut.
3. **Gossip with fanout f** (send to f random neighbours, not all) is also FPP but with dependent link delays. Find out how much the dependence costs.
4. **Lean:** formalize the independence step with Mathlib's `PMF`, or the Chernoff step in isolation.
