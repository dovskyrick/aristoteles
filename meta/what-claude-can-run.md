# What Claude Can Run in Its Cloud Sandbox

Tested on 2026-10-27 in this repo's cloud session (4 CPUs, 15 GB RAM, Linux x86-64). Each tool was installed and run on a toy gossip example, not just looked up.

| Tool | Status | Notes |
|---|---|---|
| Python 3.13 + NetworkX + NumPy/SciPy | ✅ Runs | `pip install`. Simulated a 1000-node random directed graph. |
| Z3 / cvc5 (SMT) | ✅ Runs | `pip install z3-solver cvc5`. Both solved test queries. |
| PRISM 4.8.1 | ✅ Runs | Linux release from GitHub (needs Java, which is present). |
| Storm (via `stormpy`) | ✅ Runs | `pip install stormpy`. Gave the same answer as PRISM: P(reached by round 5) = 0.96922. |
| TLA+ (TLC model checker) | ✅ Runs | `tla2tools.jar` from GitHub plus Java. Checked a gossip spec. |
| Lean 4 (v4.35.0) | ✅ Runs | Installed by `scripts/setup.sh`. Lean's download host `releases.lean-lang.org` is still blocked, so the script fetches the same release from GitHub. |
| Mathlib (v4.35.0) | ✅ Runs | `cache.mathlib.org` is now allowed. The prebuilt cache downloads in about 2 minutes, and the Lean workspace builds with its test proofs. |
| LaTeX (`pdflatex`) | ❌ Missing | Not in the package mirror. Pandoc is installed, and Markdown with `$math$` works now. |
| Docker | ✅ Present | Fallback for tools that ship as images (if the registry is reachable). |

**Update (same day):** after `release.lean-lang.org` and `cache.mathlib.org` were allowed, `bash scripts/setup.sh` installs everything in the table except LaTeX. The first run takes about 3 minutes and later runs about 15 seconds.

## Not Android SDK-level trouble

Every tool in `toolkit.md` is a Linux command-line tool. None needs a GUI, emulator or special hardware, so Claude can run all of them, with two catches:

1. **Network allowlist (done):** `release.lean-lang.org` and `cache.mathlib.org` are allowed. Adding `releases.lean-lang.org` as well would let the script skip its GitHub fallback.
2. **The sandbox is ephemeral (handled):** installs vanish between sessions, so run `bash scripts/setup.sh` at the start of each one. You can also put that command in the environment's setup script.

Out of reach in any case: Mathematica/Maple (licensed), GPU-heavy model training, and huge model-checking runs (15 GB RAM caps the state space).
