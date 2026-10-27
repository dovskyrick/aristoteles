"""Exact check of the lossy-flooding bound with the Storm model checker.

Each round, every link delivers independently with probability p.
Per-node bound:  P(v not informed by t) <= P(Binomial(t, p) < dist(s, v)).
Network bound:   P(not all informed by t) <= sum over v of the above.
Run: python3 check_bound.py
"""
import os
import tempfile
import networkx as nx
import stormpy
from scipy.stats import binom


def prism_model(G, s, p):
    q = 1 - p
    lines = ["dtmc", f"const double q = {q};"]
    for v in G.nodes:
        preds = list(G.predecessors(v))
        k = " + ".join(f"(x{u} ? 1 : 0)" for u in preds) or "0"
        lines += [
            f"module m{v}",
            f"  x{v} : bool init {'true' if v == s else 'false'};",
            f"  [step] x{v} -> 1 : (x{v}' = true);",
            f"  [step] !x{v} -> (1 - pow(q, {k})) : (x{v}' = true) + pow(q, {k}) : (x{v}' = false);",
            "endmodule",
        ]
    return "\n".join(lines)


def exact_prob(G, s, p, goal, t):
    with tempfile.NamedTemporaryFile("w", suffix=".pm", delete=False) as f:
        f.write(prism_model(G, s, p))
    prog = stormpy.parse_prism_program(f.name)
    os.unlink(f.name)
    props = stormpy.parse_properties(f"P=? [ F<={t} ({goal}) ]", prog)
    m = stormpy.build_model(prog, props)
    return stormpy.model_checking(m, props[0]).get_value(m.initial_states[0])


def check(name, G, s, p, ts, target=None):
    dist = nx.single_source_shortest_path_length(G, s)
    if target is not None:
        goal, nodes = f"x{target}", [target]
    else:
        goal, nodes = " & ".join(f"x{v}" for v in G.nodes), list(G.nodes)
    worst = 0.0
    print(f"\n{name}  (n={G.number_of_nodes()}, p={p}, target={'all' if target is None else target})")
    print(f"{'t':>3} {'exact P(miss)':>14} {'bound':>10}")
    for t in ts:
        miss = 1 - exact_prob(G, s, p, goal, t)
        bound = sum(binom.cdf(dist[v] - 1, t, p) for v in nodes if v != s)
        assert miss <= bound + 1e-9, f"BOUND VIOLATED at t={t}: {miss} > {bound}"
        print(f"{t:>3} {miss:>14.6f} {min(bound, 1):>10.6f}")
        worst = max(worst, miss / bound if bound > 0 else 0)
    print(f"tightness (max exact/bound): {worst:.3f}   bound holds at every t")


if __name__ == "__main__":
    path = nx.path_graph(5, create_using=nx.DiGraph)          # 0 -> 1 -> 2 -> 3 -> 4
    check("Directed path", path, 0, 0.7, range(4, 13, 2), target=4)

    diamond = nx.DiGraph([(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (1, 4)])
    check("Diamond (two routes)", diamond, 0, 0.5, range(2, 15, 2))

    rnd = nx.random_regular_graph(3, 8, seed=1).to_directed()  # 8 nodes, links both ways
    check("Random 3-regular, 8 nodes", rnd, 0, 0.5, range(2, 15, 2))
