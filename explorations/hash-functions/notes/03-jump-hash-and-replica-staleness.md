# Jump Hash in Lean, and the Staleness Cost of Rebalancing

## 1. Jump consistent hash: verified (roadmap week 2, done early)

`formal/HashFunctions/JumpHash.lean` models Lamping–Veach jump hash as "the last jump point below n" and proves:

| Theorem | Statement |
|---|---|
| `bucket_lt`, `bucket_jump` | The answer is a valid bucket, and it's a jump point. |
| `bucket_succ` | **Minimal disruption.** Going from n to n+1 buckets, a key moves only if n is a jump point, and then only *to* bucket n. |
| `uniform` | The arithmetic behind uniformity: (1/(b+1)) · ∏_{b<j<n} (1 − 1/(j+1)) = 1/n, a telescoping product. So each bucket gets exactly 1/n of keys. |

The key insight that made the Lean proof short: the jump points don't depend on n. Growing the cluster just reveals one more possible jump point, and Mathlib's `Nat.findGreatest_succ` *is* the minimal-disruption property.

`sim/replica_groups.py` runs the real 64-bit algorithm on 200k keys:
- 9.10% of keys move at 10→11 (theory 9.09%), and 1.00% at 100→101 (theory 0.99%);
- **zero keys** move anywhere other than the new bucket, matching the Lean theorem.

## 2. Theorem 4 (the bridge): staleness cost of a node joining

**Setting:**
- n nodes and K keys;
- each key stored on its top-r nodes by **rendezvous (HRW) hashing**;
- replicas repair by lossy anti-entropy, where each peer delivers with probability p per round.

Jump hash can't do this setting: it only grows or shrinks at the end, and it gives one bucket per key, not a replica set. That's why rendezvous hashing is used here.

**Theorem 4.** When one node joins:
1. Each key's replica set changes with probability **r/(n+1)**, and when it does, **exactly one member** changes: the newcomer replaces the old r-th.
2. The new replica is stale for T rounds with **P(T > t) = q^((r−1)t)**, which is Theorem 3 with min cut λ = r − 1 in the complete graph K_r.
3. Expected total stale key-rounds per join = **K · r/(n+1) · 1/(1 − q^(r−1))**.

**Proof:**
- **Part 1:** inserting one score into a ranking changes the top r only if it lands in the top r, which by symmetry has probability r/(n+1) for independent scores. It then displaces just the r-th.
- **Part 2:** the r − 1 current replicas each deliver independently per round.
- **Part 3:** linearity of expectation over keys. ∎

| Check (simulation) | Result | Theory |
|---|---|---|
| Replica set changed, n = 20, r = 3 | 0.1447 | 0.1429 |
| Replica set changed, n = 50, r = 3 | 0.0579 | 0.0588 |
| Members swapped per change | always 1 | 1 |
| P(T > 2), r = 3, p = 0.5 | 0.0627 | 0.0625 |
| E[T], r = 5, p = 0.5 | 1.069 | 1.067 |

**Example:** 10⁶ keys, 20 nodes, 3 replicas, links at 50%: one join costs about **190k stale key-rounds**. Adding replicas trades more keys touched (∝ r) for exponentially shorter staleness (q^((r−1)t)).

## 3. How the two explorations inspired each other

- **Gossip → hashing:** Theorem 3 says only the min cut matters for the far tail. A replica group is a complete graph, so its staleness tail is exactly q^((r−1)t): a closed-form SLO rule. P(stale after t) ≤ ε needs (r − 1) · t · log(1/q) ≥ log(1/ε).
- **Hashing → gossip:** the "exactly one member changes" property of rendezvous hashing turns rebalancing staleness from a network-wide problem into a single-node one with an exact answer. Ring consistent hashing with virtual nodes has no such clean property; that comparison is the next step.

**Next:**
- prove the rendezvous "one member changes" property in Lean (it's deterministic);
- compare ring hashing, Maglev and bounded loads on stale key-rounds per join (roadmap weeks 1 and 3);
- handle a node *leaving*: the key loses a replica and must re-replicate from r − 1 peers, which by the same formula should behave like the join.

## Critic pass (house rule 2)
- *r/(n+1) needs independent, tie-free scores and n + 1 ≥ r.* A 64-bit blake2b score makes ties negligible. ✔
- *Theorem 4 assumes the other r − 1 replicas are current and stay up during repair.* If one is itself repairing, λ drops and so does the rate. This is a stated assumption, not a gap.
- *What "stale key-rounds" counts:* rounds until the new replica holds the key. Transfer cost and the displaced r-th replica deleting its copy are ignored.
- *Novelty:* part 1 is the standard HRW argument, and part 2 is a geometric distribution. What's new here is only the packaging plus the min-cut viewpoint. No novelty claim until a literature check.
