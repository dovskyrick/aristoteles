# SoccerNet 2026: What the State of the Art Can Do

*Researched 2026-11-09 via web search. arXiv, Hugging Face and soccer-net.org are blocked from the sandbox; GitHub is reachable. Check the results paper (arXiv 2607.07320) for exact leaderboards.*

**Scale:** sixth edition, 427 teams, 1,129 submissions, 28 reviewed technical reports.

## The 2026 tasks as capabilities

| Task | What it does | Best reported | Capability unlocked |
|---|---|---|---|
| **Ball Action Anticipation** | Watch 30 s, forecast which of 10 ball actions happen in the next 5 s | top challenge mAP ≈ 24 | *Predict* events before they happen |
| **Player-Centric Ball Action Spotting** | Who did what, and when | Macro-F1 48.6 (baseline) → 58.9 (one report) | Events attributed to *individuals* |
| **Spiideo SynLoc** | Athlete positions in metres from one static 4K camera, **trained on synthetic athletes** | 97.67 mAP-LocSim (SELabSoccer) vs 77.30 baseline | Cheap single-camera **3D localisation**; synthetic data works |
| **Novel View Synthesis** | Render the match from viewpoints no camera saw | Winner: improved 3D Gaussian Splatting + depth guidance + 3-model averaging (DENSER) | **Virtual cameras**, e.g. ground-level or player's eye |
| **Visual Question Answering** | Answer free-form questions about a clip | about 90% on the challenge set (4th place) | **Language** interface to the match |
| **FIFA Skeletal Tracking Light** (guest) | 15-joint 3D skeletons per player from broadcast video | SMART: 0.593 test vs 1.053 baseline (lower is better) | **3D biomechanics** without stadium camera rigs |

Earlier editions still underpin these: game state reconstruction (2024, the `sn-gamestate` pipeline that tracks players and places them on a minimap) and dense captioning (SoccerNet-Caption, 36,894 commentaries).

## The constraint that shapes any business

| Asset | Licence |
|---|---|
| SoccerNet dev kit | MIT |
| `sn-gamestate` / tracklab pipeline | **GPL-3**: shipping it inside a product means releasing your source too |
| Broadcast video datasets | **NDA-gated**, research use |

**Implication:** a startup can reuse *methods* and code (with GPL care), but should not sell weights trained on NDA broadcast data. **Its moat is its own footage plus synthetic data.** SynLoc shows synthetic athletes on real backgrounds reach about 98% localisation accuracy.

**Sources:** [2026 results paper](https://arxiv.org/abs/2607.07320) · [2026 challenges](https://www.soccer-net.org/challenges/2026) · [SoccerNet on Hugging Face](https://huggingface.co/SoccerNet) · [SynLoc paper](https://www.scitepress.org/Papers/2025/131082) · [sskit](https://github.com/Spiideo/sskit) · [SMART skeletal tracking](https://arxiv.org/abs/2605.31551) · [Game state reconstruction](https://arxiv.org/html/2404.11335v1) · [SoccerNet-Caption](https://arxiv.org/pdf/2304.04565) · [Aliyun write-up of 2026 tasks](https://developer.aliyun.com/article/1752526) · [Player-centric spotting report](https://arxiv.org/abs/2606.28389)
