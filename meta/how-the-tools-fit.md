# How the Tools Fit Together

**Roles.** I propose ideas and write the proofs. The tools check my work, because I can be fluent and still wrong.

**The loop, one cycle:**
1. **Guess:** state a conjecture in plain text (`notes.md`).
2. **Simulate:** Python/NetworkX runs thousands of random networks in seconds. If the guess fails here, it dies cheaply.
3. **Compute exactly:** PRISM/Storm give exact probabilities on small networks, and the patterns suggest formulas.
4. **Hunt for counterexamples:** Z3 and TLA+ search systematically for a case that breaks the claim.
5. **Prove:** I write a Lean proof, and Mathlib plus Lean's checker accept or reject it in seconds.

**Frontier strategy.** Start from solved results like the flooding proof, then add one twist at a time: link loss, delays, partitions. Each twist is a small, checkable step, and we keep a log of what fails.
