# The Independent LLM-Math Community: Size, Methods, What We Adopt

*Researched 2026-10-27. X/Twitter, arXiv and Quanta are all blocked from Claude's sandbox, so this note uses web-search summaries plus Terence Tao's Erdős AI wiki, read directly from GitHub.*

## Is there a population worth studying? Yes, and it is mostly amateurs.

- **Tao's "AI contributions to Erdős problems" wiki** logged **538 attempts** from Oct 2025 to Jun 2026:
  - 336 🟢 full solutions, 207 🟡 partial, 23 🔴 wrong, 43 ⚪ unverified (some problems carry several marks);
  - about **200 named people**, many of them students or hobbyists;
  - 85 entries in April 2026 alone.
- Thomas Bloom, who runs erdosproblems.com, told Quanta that **most new results came from hobbyists and undergraduates using public LLMs**, not from the big labs.
- **Caveat:** Tao estimates only 1–2% of open problems fall to current AI with little human help. Successes cluster on obscure, easier problems.

## Who stands out, and how they work

| Person | Method |
|---|---|
| **Liam Price** (23, amateur) | Fed problem statements to GPT-5.4 Pro, reportedly on a $20/month plan. One prompt cracked Erdős #1196 (primitive sets) with a novel Markov-chain idea. The paper was then written with Tao, Lichtman and others, and the result was verified in Lean. |
| **Kevin Barreto** (AcerFur) | Two stages: GPT-5.2 Pro wrote an informal proof, then Harmonic's **Aristotle** turned it into Lean (#728). When the forum said the wrong version of the problem had been solved, he asked the model to adapt the proof and re-ran Aristotle. |
| **Neel Somani** | Gave GPT-5.2 Pro the problem (#397), got a disproof after about 15 minutes, and formalized it with Aristotle *before* contacting Tao. Keeps a public log of attempts. |
| **Przemek Chojecki** | Volume: 33 wiki entries, the most of anyone. Runs many problems through models, with a public tracker of attempts. |
| **Nat Sothanaphan, Boris Alexeev** | The cleanup layer: they write up and simplify AI proofs and run the formalization. |

## Lessons from the wiki's own advice pages

1. Use reasoning models only.
2. Aim for results you can **check**.
3. Ask a model to **criticize** the proof, because models flatter.
4. Have a person, or a different system, write the **Lean statement**, so the prover cannot solve a misstated problem.
5. Red flags: a proof that is suspiciously short, uses suspiciously elementary methods, or proves more than was asked.
6. **Do a literature review before claiming novelty.**

## What we adopt on a €20/month budget

| Adopt | How, here |
|---|---|
| Informal proof, then formal proof | Already our loop. Claude writes both, Lean checks. |
| Statement written separately from proof | Write each Lean `theorem` statement *first*, commit it with `sorry`, and only then prove it. |
| Critic pass | Before marking anything ✅, run one adversarial "find the bug or misstatement" pass. |
| Public attempt log | `meta/benchmarks.csv` already logs attempts. Add failures, not just wins. |
| Literature check | Our weak spot: the sandbox can't reach arXiv. Do it from your browser, or allowlist `export.arxiv.org` and `api.openalex.org`. |

**Skip:**
- $200/month "Pro" models and agent swarms.
- Brute-force volume across hundreds of problems.

Aristotle has had free access tiers at times; check its current terms before relying on it.

**Sources:** [Tao's AI-contributions wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) · [Getting started](https://github.com/teorth/erdosproblems/wiki/Getting-started-with-using-AI-for-research-mathematics) · [What to do if AI solved one](https://github.com/teorth/erdosproblems/wiki/What-to-do-when-I-think-I-managed-to-get-AI-to-solve-an-Erd%C5%91s-problem%3F) · [Quanta](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/) · [Scientific American](https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/) · [heise on #1196](https://www.heise.de/en/news/Creative-solution-AI-solves-60-year-old-Erd-s-problem-11276442.html) · [#728 write-up](https://arxiv.org/abs/2601.07421) · [the-decoder on Tao and #728](https://the-decoder.com/terence-tao-says-gpt-5-2-pro-cracked-an-erdos-problem-but-warns-the-win-says-more-about-speed-than-difficulty/) · [#1196 paper](https://arxiv.org/abs/2605.00301) · [TechCrunch on #397/#281](https://techcrunch.com/2026/01/14/ai-models-are-starting-to-crack-high-level-math-problems/)
