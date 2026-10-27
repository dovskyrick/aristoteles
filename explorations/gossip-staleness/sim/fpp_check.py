"""Lossy flooding = first-passage percolation (FPP) with Geometric(p) link delays.

An informed node retries each outgoing link every round, so link e delivers
G_e ~ Geometric(p) rounds after its tail is informed, independently of
everything else (fresh coins each round, memoryless). Hence
    T_v = min over paths s -> v of the sum of G_e,
the FPP distance. Part 1 checks this against the round-by-round simulation.
Part 2 tests the Durrett–Liggett flat edge: on the oriented square lattice,
if p = P(G_e = 1) exceeds the oriented bond percolation threshold (~0.6447),
diagonal passage time / distance -> 1.
Run: python3 fpp_check.py
"""
import time
import networkx as nx
import numpy as np
from lossy_flooding import simulate

rng = np.random.default_rng(1)


def fpp_times(G, s, p, trials):
    out = []
    for _ in range(trials):
        for u, v in G.edges:
            G[u][v]["w"] = rng.geometric(p)
        out.append(max(nx.single_source_dijkstra_path_length(G, s, weight="w").values()))
    return np.array(out)


if __name__ == "__main__":
    print("Part 1: round-by-round simulation vs FPP shortest paths (grid 20x20)")
    G = nx.grid_2d_graph(20, 20).to_directed()
    for p in (0.9, 0.5, 0.2):
        a, b = simulate(G, (0, 0), p, trials=1000), fpp_times(G, (0, 0), p, 300)
        print(f"  p={p}: flooding mean {a.mean():6.1f} sd {a.std():4.1f} | "
              f"FPP mean {b.mean():6.1f} sd {b.std():4.1f}")

    print("\nPart 2: corner-to-corner time / distance on an L x L grid")
    print(f"  {'p':>5}" + "".join(f"{f'L={L}':>9}" for L in (20, 50, 100)) + "   (1/p = single-path speed)")
    for p in (0.95, 0.8, 0.7, 0.6, 0.5, 0.3):
        row = []
        for L in (20, 50, 100):
            H = nx.grid_2d_graph(L, L).to_directed()
            ratios = []
            for _ in range(30):
                for u, v in H.edges:
                    H[u][v]["w"] = rng.geometric(p)
                ratios.append(nx.dijkstra_path_length(H, (0, 0), (L - 1, L - 1), weight="w")
                              / (2 * (L - 1)))
            row.append(np.mean(ratios))
        print(f"  {p:>5}" + "".join(f"{r:>9.3f}" for r in row) + f"   ({1/p:.2f})")
