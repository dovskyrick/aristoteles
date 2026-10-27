# Roadmap: 8 Weeks of Hash Exploration (28 Oct – 22 Dec 2026)

**Budget assumptions:**
- About 2 Claude sessions a week on the €20 plan.
- Every experiment capped at **10 CPU-minutes** on the 4-core sandbox.
- Lean statements are committed before their proofs.
- Every result gets a critic pass and a literature check (our house rules).

**Not in scope:** attacking full SHA-2/SHA-3, chasing records, designing a hash for real-world security.

## Main track A: consistent hashing (bridges to DDIA and gossip staleness)

| Week | Work | Deliverable | Done when |
|---|---|---|---|
| **1** | Simulate ring with virtual nodes, rendezvous, jump hash, Maglev and bounded loads. Measure max load, keys moved on join/leave, and speed. | `sim/consistent_hashing.py` with a results table | All 5 methods compared on 10⁴–10⁶ keys |
| **2** | Lean: **rendezvous** (removing a node moves only its keys) and **jump hash** (adding bucket n moves keys only *to* n). Prove both for any random source. | `formal/HashFunctions/Rendezvous.lean`, `Jump.lean` | Both proofs build with standard axioms only |
| **3** | Bounded loads: reproduce the (1+ε) max-load and moves-per-update trade-off, then fit the moves-vs-ε curve. | Plot and note | The simulation matches the SODA 2018 bounds, or we explain why it doesn't |
| **6** | **Bridge to gossip:** a node joins, keys move, replicas are stale until anti-entropy repairs them. Combine "keys moved" with Theorem 1 of the gossip note into a bound on **expected stale-key-rounds per membership change**. | `notes/04-rebalancing-staleness.md` | A proved bound, checked by simulation |

## Track B: open addressing after Krapivin

| Week | Work | Deliverable |
|---|---|---|
| **4** | Implement uniform probing, **elastic hashing** and **funnel hashing**. Reproduce the amortized O(1) and worst-case O(log 1/δ) probe curves as the table fills (δ is the free fraction). | `sim/open_addressing.py` and a plot |
| **5** | Lean: deterministic lemmas from the paper, such as how many slots each batch fills and the per-level capacity bounds. Probability stays on paper, as in the gossip work. | `formal/HashFunctions/Elastic.lean` |

**Gate (end of week 2):** if track A gives clean Lean proofs, keep B as the side track. If A stalls, swap the two.

## Side track C: SAT throughput lab (one week, in week 5 or 7)

- Encode step-reduced SHA-256 in CNF (via `pysat`, solved with CaDiCaL) and as Z3 bit-vectors.
- Find preimages or collisions for 8–24 steps.
- **Goal:** not records, but the **growth curve** of solve time against steps. It's our cleanest data point for `meta/throughput-plan.md` on where computation turns into the age of the universe.
- **Deliverable:** `sat/sha256_reduced.py` and a row per step count in `meta/benchmarks.csv`.

## Week 7 (choose one)

- **ADRS-style:** Claude evolves consistent-hashing variants, scored by the week-1 simulator on max load × keys moved. Same idea as evolving gossip protocols.
- **Algebra:** CICO problem on a *toy* Poseidon (tiny prime, 3–4 rounds) with resultants via `galois`/`sympy`, to see how the Ethereum Foundation's bounty attacks scale.

## Week 8: consolidate

- Update the status table, run the critic pass on every ✅, and do a literature check on any candidate novelty (Bloom-style norms).
- Write a 300-word retrospective: what was cheap, what exploded, and what's worth Q1 2027.

## Checkpoints

| Date | Expected state |
|---|---|
| 10 Nov | Simulator and two Lean proofs (rendezvous, jump) done |
| 24 Nov | Open-addressing curves reproduced |
| 8 Dec | Rebalancing-staleness bound, the first result joining our two explorations |
| 22 Dec | Retrospective and next-quarter decision |
