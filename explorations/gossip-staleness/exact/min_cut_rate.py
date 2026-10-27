"""Exact check of Theorem 3 (notes/05-min-cut-tail.md).

For target v with lam = edge connectivity lambda(s, v) and edge-disjoint paths of
lengths d_1..d_lam:
    q^(lam t)  <=  P(T_v > t)  <=  prod_i P(Bin(t, p) < d_i)
so the stale-probability decays at exactly rate lam * log(1/q).

P(T_v > t) is computed exactly by a forward pass over all 2^n informed sets.
Only positive terms are summed, so tiny tails stay accurate. Storm cross-checks
small t, where 1 - P(informed) is not lost to rounding.
Run: python3 min_cut_rate.py
"""
import itertools
import math
import networkx as nx
from scipy.stats import binom
from check_bound import exact_prob


def stale_probs(G, s, v, p, T):
    nodes = list(G.nodes)
    idx = {u: i for i, u in enumerate(nodes)}
    q = 1 - p
    dist = {1 << idx[s]: 1.0}
    out = []
    for _ in range(T):
        new = {}
        for S, pr in dist.items():
            cand, probs = [], []
            for w in nodes:
                if not S >> idx[w] & 1:
                    k = sum(1 for u in G.predecessors(w) if S >> idx[u] & 1)
                    if k:
                        cand.append(idx[w]); probs.append(1 - q ** k)
            for bits in itertools.product((0, 1), repeat=len(cand)):
                P2, S2 = pr, S
                for b, i, pi in zip(bits, cand, probs):
                    P2 *= pi if b else 1 - pi
                    S2 |= b << i
                new[S2] = new.get(S2, 0.0) + P2
        dist = new
        out.append(sum(pr for S, pr in dist.items() if not S >> idx[v] & 1))
    return out  # out[t-1] = P(T_v > t)


def check(name, G, s, v, p, T=60):
    q = 1 - p
    lam = nx.edge_connectivity(G, s, v)
    paths = list(nx.edge_disjoint_paths(G, s, v))
    assert len(paths) == lam
    d = [len(P) - 1 for P in paths]
    exact = stale_probs(G, s, v, p, T)
    # Cross-check against Storm where the complement is still precise.
    for t in (2, 4, 6):
        storm = 1 - exact_prob(G, s, p, f"x{v}", t)
        assert abs(storm - exact[t - 1]) < 1e-9, (t, storm, exact[t - 1])
    for t in range(1, T + 1):
        lo = q ** (lam * t)
        hi = math.prod(binom.cdf(di - 1, t, p) for di in d)
        assert lo <= exact[t - 1] * (1 + 1e-9) and exact[t - 1] <= hi * (1 + 1e-9), t
    a, b = T // 2, T
    slope = -(math.log(exact[b - 1]) - math.log(exact[a - 1])) / (b - a)
    print(f"{name:<34} lambda={lam}  paths={d}  measured rate {slope:.4f}"
          f"  predicted lambda*log(1/q) = {lam * math.log(1 / q):.4f}"
          f"  | P(T_v>{T}) = {exact[-1]:.2e}  in [{q**(lam*T):.1e}, "
          f"{math.prod(binom.cdf(di-1, T, p) for di in d):.1e}]")


if __name__ == "__main__":
    print("Bounds checked at every t = 1..60; Storm agrees at t = 2, 4, 6.\n")
    check("Directed path 0->4", nx.path_graph(5, create_using=nx.DiGraph), 0, 4, 0.7)
    dia = nx.DiGraph([(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (1, 4)])
    check("Diamond, target 3", dia, 0, 3, 0.5)
    rnd = nx.random_regular_graph(3, 8, seed=1).to_directed()
    far = max(nx.single_source_shortest_path_length(rnd, 0).items(), key=lambda x: x[1])[0]
    check(f"Random 3-regular n=8, target {far}", rnd, 0, far, 0.5)
    for r in (3, 4, 5):
        K = nx.complete_graph(r, create_using=nx.DiGraph)
        check(f"Replica group K_{r} (all-to-all)", K, 0, 1, 0.5)
