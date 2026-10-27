# Can Vector Embeddings Find Unexplored Math Near Gossip Staleness?

## Short answer

The data structure is useful, but mostly for **checking novelty**, not for **generating ideas**. Building a vector database is not worth it yet. A cheaper version of the idea is.

## How it would work

1. Collect abstracts near our area: arXiv `math.PR` (percolation, first-passage percolation, rumor spreading) and `cs.DC` (gossip, anti-entropy, replication).
2. Embed each abstract with a small local model, which runs fine on our 4 CPUs.
3. Cluster the vectors and look for **bridges that are missing**: two dense clusters, for example "first-passage percolation" and "anti-entropy protocols", with almost no papers between them.

This is literature-based discovery. Krenn and colleagues' Science4Cast and SciMuse work predicted future research topics from concept-pair networks with some success.

## Why empty space is weak evidence

- **Most empty regions are empty for a reason.** The combination is meaningless, trivial, or folded into a paper that uses different words.
- **Embeddings measure topic, not tractability.** Two areas sitting close in latent space says nothing about whether a proof exists or is within reach.
- **Vocabulary splits hide overlap.** Probabilists say "first-passage time"; systems people say "staleness" or "convergence time". An embedding gap can be a naming gap, not a math gap. That is a finding in its own right, but not a theorem.

## Doesn't Claude already do this implicitly?

Partly, yes. Connecting lossy flooding to first-passage percolation and the Durrett–Liggett flat edge (note 03) was exactly such a bridge, found from my training knowledge with no database. My blind spots are different:
- **Recall bias:** I remember famous results better than obscure ones.
- **Training cutoff:** I can miss recent papers.
- **I can't prove something is absent.** "I don't recall a paper on X" is not "no paper on X exists".

Novelty is precisely what Tao's wiki says AI-assisted amateurs most often get wrong.

## Recommendation

| Do | Skip |
|---|---|
| Before claiming a result is new, search titles and abstracts for **concept pairs** like `"first passage" AND gossip`, `"flat edge" AND replication`. Plain keyword counts, no vectors. | A full vector database plus clustering pipeline, until we have about 10 candidate results needing novelty checks. |
| Use me for idea generation (bridges between areas) and the paper search for novelty checking. | Treating empty latent space as a research agenda. |

**Blocker:** the sandbox cannot reach OpenAlex, Semantic Scholar, arXiv or Hugging Face (all tested 2026-10-27). For the cheap version, allowlist `api.openalex.org`; it's free and has abstracts. For embeddings later, also allowlist `huggingface.co`.
