# Exploration: Hash Functions

Which hashing questions can a modest setup (4 CPUs, Lean, SAT/SMT, simulation) explore usefully? It is closest to the gossip work through **consistent hashing**, which decides where replicas live.

| Item | Status | Where |
|---|---|---|
| 2026 state of the art across five areas | ✅ Done | `notes/01-sota-2026.md` |
| 8-week roadmap (28 Oct – 22 Dec 2026) | ✅ Done | `notes/02-roadmap-nov-dec-2026.md` |
| Week 1: consistent-hashing simulator | ⏳ Next | `sim/` |
| Week 2: Lean proofs for rendezvous and jump hash | ⏳ | `formal/HashFunctions/` |

**Folders:** `notes/`, `sim/` (Monte Carlo), `formal/` (Lean), `sat/` (SAT/SMT experiments).
**Tools checked 2026-10-27:** CaDiCaL via `python-sat` and finite fields via `galois` both work in the sandbox.
