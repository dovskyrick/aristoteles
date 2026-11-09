# Exploration: SoccerNet Transfer Opportunities

Where can 2026 open-source soccer video models (anticipation, player-centric spotting, single-camera 3D, novel view synthesis, question answering, skeletal tracking) create a product a small startup can win, outside the crowded media-data market?

| Item | Status | Where |
|---|---|---|
| 2026 state of the art and licence constraints | ✅ | `notes/01-soccernet-2026-sota.md` |
| Opportunity maps: layer chain, feasibility vs prize, weight-robust ranking | ✅ | `notes/02-opportunity-maps.md`, `maps/opportunity_model.py` |
| Top 3 (robust): player's-eye coaching, referee training, audio description | 💡 Hypotheses | needs customer interviews |
| Beyond sports: 21 industries, Pareto frontier, layer-pair white space, ethics gate | ✅ | `notes/03-beyond-sports.md`, `maps/beyond_sports_model.py` |
| Thesis: a "video ↔ written procedure" engine (anticipation + language), first for research labs | 💡 Hypothesis | `notes/03-beyond-sports.md` |

**Run:** `python3 maps/opportunity_model.py` (sports) or `python3 maps/beyond_sports_model.py` (other industries), about 1 s each; edit the scores to test your own beliefs.
