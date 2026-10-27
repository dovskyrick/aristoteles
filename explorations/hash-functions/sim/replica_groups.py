"""Jump hash and rendezvous replica groups, plus staleness after a node joins.

Part 1: the real Lamping-Veach jump hash satisfies what formal/JumpHash.lean
        proves (stay, or move to the new bucket; uniform buckets).
Part 2: rendezvous (HRW) with r replicas. When a node joins, a key's replica set
        changes with probability r/(n+1), and exactly one member changes.
Part 3: the new replica copies the key from its r-1 peers by lossy anti-entropy
        (each peer delivers with probability p per round). Stale time T has
        P(T > t) = q^((r-1) t), the K_r min-cut rate from the gossip work.
        Expected stale key-rounds per join = K * r/(n+1) / (1 - q^(r-1)).
Run: python3 replica_groups.py
"""
import hashlib
import time
import numpy as np

rng = np.random.default_rng(3)
M64 = (1 << 64) - 1


def jump_hash(key: int, n: int) -> int:
    """Lamping & Veach (2014), 'A Fast, Minimal Memory, Consistent Hash Algorithm'."""
    b, j = -1, 0
    while j < n:
        b = j
        key = (key * 2862933555777941757 + 1) & M64
        j = int((b + 1) * (float(1 << 31) / float((key >> 33) + 1)))
    return b


def hrw_top(key: int, nodes, r: int):
    scores = sorted(
        ((int.from_bytes(hashlib.blake2b(f"{key}:{x}".encode(), digest_size=8).digest(), "big"), x)
         for x in nodes), reverse=True)
    return {x for _, x in scores[:r]}


if __name__ == "__main__":
    t0 = time.time()
    print("Part 1: jump hash, 200k keys")
    keys = rng.integers(0, 2**63, 200_000).tolist()
    for n in (10, 100):
        before = [jump_hash(k, n) for k in keys]
        after = [jump_hash(k, n + 1) for k in keys]
        moved = sum(a != b for a, b in zip(after, before))
        bad = sum(a != b and a != n for a, b in zip(after, before))
        counts = np.bincount(after, minlength=n + 1)
        print(f"  n={n:>3}->{n+1}: moved {moved/len(keys):.4f} (theory 1/(n+1) = {1/(n+1):.4f}), "
              f"moved somewhere other than bucket n: {bad}, "
              f"bucket loads max/mean {counts.max()/counts.mean():.3f}")

    print("\nPart 2: rendezvous replica groups, 50k keys")
    K = 50_000
    for n, r in ((20, 3), (20, 5), (50, 3)):
        old, new = list(range(n)), list(range(n + 1))
        changed, members = 0, []
        for k in range(K):
            a, b = hrw_top(k, old, r), hrw_top(k, new, r)
            if a != b:
                changed += 1
                members.append(len(a - b))
        print(f"  n={n}, r={r}: replica set changed for {changed/K:.4f} of keys "
              f"(theory r/(n+1) = {r/(n+1):.4f}); members swapped per change: {set(members)}")

    print("\nPart 3: staleness of the new replica (lossy anti-entropy from r-1 peers)")
    for r, p in ((2, 0.5), (3, 0.5), (3, 0.9), (5, 0.5)):
        q = 1 - p
        # Each round, each of the r-1 peers delivers with probability p.
        trials, t, alive, Ts = 200_000, 0, np.ones(200_000, bool), np.zeros(200_000, int)
        while alive.any():
            t += 1
            got = (rng.random((alive.sum(), r - 1)) < p).any(axis=1)
            idx = np.flatnonzero(alive)[got]
            Ts[idx] = t
            alive[idx] = False
        emp = [(Ts > s).mean() for s in (1, 2, 3)]
        thy = [q ** ((r - 1) * s) for s in (1, 2, 3)]
        print(f"  r={r}, p={p}: P(T>1,2,3) sim {[f'{e:.4f}' for e in emp]} "
              f"theory {[f'{x:.4f}' for x in thy]}; E[T] sim {Ts.mean():.3f} "
              f"theory {1/(1-q**(r-1)):.3f}")
    n, r, p, K = 20, 3, 0.5, 1_000_000
    print(f"\n  Example: K={K:,} keys, n={n}, r={r}, p={p}: one join costs about "
          f"{K*r/(n+1)/(1-(1-p)**(r-1)):,.0f} stale key-rounds")
    print(f"\nruntime {time.time()-t0:.1f} s")
