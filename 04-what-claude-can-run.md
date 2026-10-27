# What Claude Can Run in Its Cloud Sandbox

Tested on 2026-10-27 in this repo's cloud session (4 CPUs, 15 GB RAM, Linux x86-64). Each tool was installed and run on a toy gossip example, not just looked up.

| Tool | Status | Notes |
|---|---|---|
| Python 3.13 + NetworkX + NumPy/SciPy | ✅ Runs | `pip install`. Simulated a 1000-node random directed graph. |
| Z3 / cvc5 (SMT) | ✅ Runs | `pip install z3-solver cvc5`. Both solved test queries. |
| PRISM 4.8.1 | ✅ Runs | Linux release from GitHub (needs Java, which is present). |
| Storm (via `stormpy`) | ✅ Runs | `pip install stormpy`. Gave the same answer as PRISM: P(reached by round 5) = 0.96922. |
| TLA+ (TLC model checker) | ✅ Runs | `tla2tools.jar` from GitHub plus Java. Checked a gossip spec. |
| Lean 4 core | ⚠️ Workaround | Lean's installer is blocked because `release.lean-lang.org` is not on the network allowlist. Installing the GitHub release archive by hand works, and `simp`/`omega` proofs check. |
| Mathlib | ❌ Not set up yet | Cloning Mathlib and fetching its prebuilt cache was blocked by this session's permission check. Building without the cache takes hours. |
| LaTeX (`pdflatex`) | ❌ Missing | Not in the package mirror. Pandoc is installed, and Markdown with `$math$` works now. |
| Docker | ✅ Present | Fallback for tools that ship as images (if the registry is reachable). |

## Not Android SDK-level trouble

Every tool in `03-toolkit.md` is a Linux command-line tool. None needs a GUI, emulator or special hardware, so Claude can run all of them, with two catches:

1. **Mathlib needs setup once.** Add `release.lean-lang.org` and the Mathlib cache host to the environment's allowed domains (environment settings → Network access), or allow `lake exe cache get` when prompted.
2. **The sandbox is ephemeral.** Installs vanish between sessions. Next step: a `scripts/setup.sh` (or a session-start hook) that reinstalls everything above automatically.

Out of reach in any case: Mathematica/Maple (licensed), GPU-heavy model training, and huge model-checking runs (15 GB RAM caps the state space).
