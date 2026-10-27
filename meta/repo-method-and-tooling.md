# How to Run a Frontier-Math Repo

**Layout:** one folder per problem under `explorations/`, each holding `notes/` (informal ideas), `sim/` (experiments), `exact/` (model checking), `formal/` (Lean) and `README.md` (what is proven, what is only conjectured, what failed). Record failures. In LLM-assisted work, dead ends are the most reusable data you have.

**Text or formal?** Both, in stages. Start with prose and simulation. Once a lemma stabilizes, formalize it in **Lean 4 + Mathlib**. LLMs make confident errors in proofs, and Lean is the referee that catches them. Use a **Lean Blueprint** (`leanblueprint`): a LaTeX document that links each informal lemma to its Lean proof and draws the dependency graph, so progress is visible.

**Tools you may not know:**
- **TLA+ / Apalache / Ivy**: specify and model-check distributed protocols. Well suited to gossip.
- **PRISM / Storm**: probabilistic model checkers that compute *exact* probabilities, such as P(replica stale after t rounds), on small instances.
- **Z3 / cvc5**: SMT solvers that find counterexamples fast.
- **Lean automation** (`aesop`, `omega`, `polyrith`, LeanCopilot, Duper): closes routine goals.
- **SageMath, OEIS**: compute small cases and match them against known integer sequences.
- **AlphaEvolve/FunSearch-style search**: LLMs evolve programs that produce extremal constructions or tighter constants.

Loop: conjecture, simulate, find a counterexample, prove, formalize.

**House rules** (adopted from the independent LLM-math community; see `llm-math-community-and-methods.md`):
1. Commit the Lean *statement* with `sorry` before writing the proof.
2. Run one adversarial critic pass before marking anything ✅.
3. Log failures in `benchmarks.csv`, not just wins.
4. Check the literature before calling anything new.
