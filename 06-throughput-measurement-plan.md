# Plan: Predicting What Is Worth Exploring

**Log every attempt.** Each attempt gets one CSV row: date, problem, proof lines, lemmas, compile attempts, check time, total elapsed time, and outcome (proved, stuck or false).

**Measure proof size properly.** Line counts are crude. Better measures are lemma count, the size of the proof term Lean produces, and how many Mathlib facts the proof uses.

**Separate three costs:**
1. **Thinking:** writing proof text.
2. **Checking:** Lean compile time.
3. **Computing:** `decide`, simulations, model checking.

Only computing explodes, so time it on small inputs and fit the growth curve before scaling up.

**Calibrate weekly** on one known theorem of rising difficulty.

**Rule of thumb:** prefer problems whose small cases simulate in seconds.
