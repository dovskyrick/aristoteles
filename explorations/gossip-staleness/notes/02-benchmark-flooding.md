# Benchmark 1: Flooding Reaches Everyone in n − 1 Rounds

**Result** (`formal/GossipStaleness/Flooding.lean`, 73 lines, 7 lemmas, no `sorry`): on a directed network where every node is reachable from the source, loss-free flooding informs all n nodes within n − 1 rounds. The proof is tight; the directed path needs every round. It is the zero-failure baseline for gossip staleness.

| Step | Time |
|---|---|
| `import Mathlib`, cold / warm | 38 s / 8 s |
| Checking the proof (beyond import) | ~1.3 s, first try |
| Brute-force `decide`, path n = 16 / 24 / 32 | +1.6 / +4.2 / +10.3 s (~n³) |
| `decide`, n = 48 | fails (recursion limit) |
| Total, idea to verified | ~3.5 min |

**Lesson:** checking is cheap. Writing the proof is the bottleneck.
