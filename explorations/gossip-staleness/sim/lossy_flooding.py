"""Monte Carlo: how long lossy flooding takes vs. the proven bound.

Each round, every link delivers independently with probability p.
T = first round when all nodes are informed.
Proven (notes/03): P(T > t) <= sum_v P(Bin(t, p) < d_v), and so
T <= max(2D, 8(c+1) ln n) / p with probability >= 1 - n^-c.
Run: python3 lossy_flooding.py
"""
import math
import time
import networkx as nx
import numpy as np
from scipy import sparse
from scipy.stats import binom

rng = np.random.default_rng(0)


def simulate(G, s, p, trials=2000, max_rounds=10_000):
    n = G.number_of_nodes()
    idx = {v: i for i, v in enumerate(G.nodes)}
    U = np.array([idx[u] for u, _ in G.edges])
    V = np.array([idx[v] for _, v in G.edges])
    into = sparse.csr_matrix((np.ones(len(V)), (np.arange(len(V)), V)), shape=(len(V), n))
    X = np.zeros((trials, n), bool)
    X[:, idx[s]] = True
    T = np.full(trials, -1)
    for t in range(1, max_rounds + 1):
        live = T < 0
        if not live.any():
            break
        Xl = X[live]
        deliver = Xl[:, U] & (rng.random((Xl.shape[0], len(U))) < p)
        Xl = Xl | (into.T @ deliver.T.astype(np.float32)).T.astype(bool)
        X[live] = Xl
        done = np.flatnonzero(live)[Xl.all(axis=1)]
        T[done] = t
    return T


def bound_round(G, s, p, eps):
    """Smallest t where the proven sum bound drops below eps."""
    d = np.array([dd for v, dd in nx.single_source_shortest_path_length(G, s).items() if v != s])
    t = int(d.max())
    while binom.cdf(d - 1, t, p).sum() > eps:
        t += 1
    return t


def closed_form(n, D, p, c=1):
    return math.ceil(max(2 * D, 8 * (c + 1) * math.log(n)) / p)


if __name__ == "__main__":
    side = 20
    grid = nx.grid_2d_graph(side, side).to_directed()
    nets = {
        "path n=50": (nx.path_graph(50, create_using=nx.DiGraph), 0),
        "grid 20x20": (grid, (0, 0)),
        "random 4-regular n=1000": (nx.random_regular_graph(4, 1000, seed=2).to_directed(), 0),
    }
    print(f"{'network':<26}{'p':>5}{'D':>5}{'median T':>10}{'99% T':>8}"
          f"{'bound@1%':>10}{'closed form':>13}{'secs':>7}")
    for name, (G, s) in nets.items():
        D = max(nx.single_source_shortest_path_length(G, s).values())
        for p in (0.9, 0.5, 0.2):
            t0 = time.time()
            T = simulate(G, s, p)
            secs = time.time() - t0
            print(f"{name:<26}{p:>5}{D:>5}{np.median(T):>10.0f}{np.quantile(T, .99):>8.0f}"
                  f"{bound_round(G, s, p, 0.01):>10}{closed_form(G.number_of_nodes(), D, p):>13}{secs:>7.1f}")
