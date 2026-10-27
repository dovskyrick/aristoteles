# Who to Follow Near Gossip Staleness, and What to Borrow

*Researched 2026-10-27. X itself is unreachable from the sandbox, so the handles below are from memory and their work from web search. Check the handles in your browser.*

## Four accounts

| Account | Why | What we borrow or vary |
|---|---|---|
| **Marc Brooker** (AWS), X: `@MarcJBrooker`, blog brooker.co.za | Argues that model checking answers safety and liveness questions, but "what latency can customers expect" needs **simulation**. Staleness is exactly such a latency question. | Our split of TLA+ for "can it go wrong?" and Monte Carlo or Storm for "how long?" matches his. **Variation:** put real latency distributions (heavy tails, not coin flips) into `sim/` and check whether Theorem 2's percolation picture survives. |
| **Ion Stoica** and the ADRS team (Berkeley), X: `@istoica` | "AI-Driven Research for Systems": an LLM evolves algorithms (OpenEvolve, ShinkaEvolve, GEPA) and a **simulator scores them**. Found a 13× faster load balancer and 35% cheaper spot-instance scheduling. | **Variation:** evolve *gossip strategies* (whom to send to, when to pull) scored by our simulator on staleness per message sent. A search turned up **no AI-evolved results on gossip or percolation**, so this looks open. |
| **A. Jesse Jiryu Davis** (MongoDB), X: `@jessejiryudavis`, blog emptysqua.re | Reviews LLMs writing TLA+ (SysMoBench, Specula). Finding: AI specs parse fine but **drift from the real system**. A Claude-written etcd Raft spec matched the textbook, not etcd's code. | Our Lean statements are subject to the same risk. Adopt **trace checking**: export simulator runs and check them against the TLA+ or Lean model, so model and code can't silently diverge. |
| **Thomas Bloom** (erdosproblems.com), X: `@thomasfbloom` | Hub for public AI-math results and their verification norms. Many Erdős problems are combinatorics or random graphs, close to percolation. | Borrow the **norms**: Lean certificate, honest status labels (🟢🟡🔴⚪), literature check before claims. Our exploration `README.md` status table already copies this. |

Terence Tao posts on **Mathstodon** (`@tao@mathstodon.xyz`), not X. He is the best single feed on AI-math norms.

## The most promising variation for us

**Evolve gossip protocols with a staleness simulator as the judge.** Then prove bounds for the winners using our Lean and FPP tools. Why it fits:
- The simulator already exists and runs in seconds.
- A full ADRS-style loop is affordable: Claude proposes code and the simulator scores it, with no expensive Pro models.
- Any winner gives a concrete theorem to aim for.

**Sources:** [Brooker on formal methods vs simulation](https://brooker.co.za/blog/2022/06/02/formal/) · [ADRS on SIGOPS](https://www.sigops.org/2026/let-the-barbarians-in-how-ai-can-accelerate-systems-performance-research/) · [ADRS paper](https://arxiv.org/abs/2512.14806v1) · [Can LLMs model real systems in TLA+? (SIGOPS)](https://sigops.org/2026/can-llms-model-real-world-systems-in-tla) · [SysMoBench](https://github.com/specula-org/SysMoBench) · [Davis's review](https://emptysqua.re/blog/review-sysmobench/) · [NL-to-TLA+ study (8.6% semantic accuracy)](https://ai4fm.cs.luc.edu/papers/tla-prover/)
