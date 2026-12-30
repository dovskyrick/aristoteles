# Aristoteles

Personal mathematical exploration, done with Claude and machine-checked where possible. The main spirit is exploration; a useful algorithm or product is a bonus.

## Layout

- **`explorations/`**: one folder per topic, each self-contained (notes, Lean, model checking, simulation).
  - [`gossip-staleness/`](explorations/gossip-staleness/README.md): staleness of gossip replication as percolation.
  - [`soccernet-transfer/`](explorations/soccernet-transfer/README.md): where 2026 soccer video models transfer, as opportunity maps for a small startup.
  - [`hash-functions/`](explorations/hash-functions/README.md): 2026 state of the art and an 8-week roadmap (consistent hashing, open addressing, SAT throughput).
  - [`astrodynamics/`](explorations/astrodynamics/README.md): reading guide to Wakker's *Fundamentals of Astrodynamics*, 75 topics of ~30 words in 5 notes.
- **`meta/`**: how we work: method, toolkit, what runs in Claude's sandbox, throughput, benchmarks, the LLM-math community, latent-space gap finding.
- **`scripts/setup.sh`**: installs every tool on a fresh machine (about 3 min the first time, 15 s after).
- **`lakefile.toml`**: one shared Lean + Mathlib workspace. Each exploration registers its `formal/` folder as a library.

## Quick start

```bash
bash scripts/setup.sh
lake build            # checks every Lean proof
```
