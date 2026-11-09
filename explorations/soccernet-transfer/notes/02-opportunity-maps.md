# Opportunity Maps: Where SoccerNet Models Transfer, and Who Isn't There Yet

## Map 1: The pipeline as a chain of layers

Every SoccerNet product is a composition of layers:

**calibrate → detect → track → identify → lift to 3D → spot events → anticipate → describe (language) | re-render (novel view synthesis)**

Moving to a new niche replaces some layers and keeps others. **Transfer cost ≈ the number of layers that must be retrained, plus new layers to build.** Media data companies use the left half (as far as spotting events). The 2026 additions (anticipation, novel view synthesis, question answering, skeletal 3D) are the right half, and **few products use them yet**. That's where an opening for a small startup is most likely.

| Niche | calibrate | detect/track | identify | 3D | events | anticipate | language | re-render |
|---|---|---|---|---|---|---|---|---|
| Audio description for blind fans | ✓ | ✓ | ✓ | | ✓ | **key** | **key** | |
| Coaching "player's-eye view" | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | | **key** |
| Referee training replays / VR | ✓ | ✓ | | ✓ | ✓ | | | **key** |
| Futsal / handball / hockey | retrain | ✓ | retrain | ✓ | retrain | | | |
| Scouting in under-covered regions | ✓ | ✓ | **key** | | ✓ | | | |
| Disciplinary video evidence | ✓ | ✓ | ✓ | **key** | ✓ | | ✓ | |
| Livestock lameness | new | retrain | new | new | new | | | |

(✓ = reuse as is; *retrain* = same architecture, new data; *new* = must build; **key** = the layer that creates the value.)

## Map 2: Feasibility vs prize (`maps/opportunity_model.py`)

- **Structural similarity to soccer** = mean of 5 features: known geometry, several agents, one focal object, a discrete event vocabulary, a similar camera. Transfer distance = 1 − similarity.
- **Opportunity** = geometric mean of similarity, value, market openness, data access and regulatory ease. A geometric mean means any near-zero factor (no data, no regulatory path) sinks the niche.
- All inputs are stated judgement calls. To test them, the model **redraws the weights 10,000 times** (Dirichlet) and counts how often each niche lands in the top 5.

| Rank | Niche | Opportunity | P(top 5) | 2026 capability that powers it |
|---|---|---|---|---|
| 1 | **Coaching "player's-eye view" decision training** | 0.70 | **0.89** | novel view synthesis + anticipation |
| 2 | **Referee training: any-angle replays / VR** | 0.69 | **0.80** | novel view synthesis |
| 3 | **Audio description for blind fans** | 0.69 | **0.72** | captioning + question answering + anticipation |
| 4 | Futsal / handball / field hockey analytics | 0.67 | 0.64 | game state, spotting, SynLoc |
| 5 | Scouting in under-covered regions | 0.66 | 0.59 | game state + jersey ID |
| … | Grassroots football auto-analysis | 0.57 | 0.24 | crowded (Veo, Hudl, Trace) |
| … | Media / broadcast event data | 0.40 | 0.08 | the incumbents' home ground |

On the ASCII map (see `maps/latest_output.txt`), media data sits **bottom right**: easiest technically, worst prize for a newcomer. The top three sit **top right**: almost no transfer distance and nobody there yet. **Livestock** is the best far-from-soccer niche (0.63), held back only by how much has to be rebuilt.

## Map 3: Why the top three fit a small startup

1. **Player's-eye view coaching.**
   - Novel view synthesis re-renders a moment from a player's head position; anticipation scores whether they picked the right pass.
   - Buyer: academies and coaching-licence courses.
   - Data comes from the club's own footage, so the NDA isn't a problem.
2. **Referee training.**
   - Federations need volume training for thousands of grassroots referees, and VAR-grade replay rigs don't exist at that level.
   - Any-angle replays and VR built from one or two static cameras fill the gap.
   - Low regulatory risk: it's training, not live decisions. Live officiating (VAR-lite) scored low on rules.
3. **Audio description.**
   - Demand is proven but supplied by humans: FIFA described every 2026 World Cup match, and clubs like Brøndby use a trained commentator.
   - The EU's audiovisual media rules (AVMSD Art. 7) are under revision from the end of 2026, with disability groups pushing for mandatory access services. That would make it a compliance purchase.
   - Language plus anticipation lets AI describe what's *about* to matter, which human describers also try to do.
   - Competitor: Touch2See (AI description plus tactile boards).
   - Opportunity: lower-league and multilingual matches no human describer will ever cover.

## Map 4: The cross-niche pattern

- **Layers left → right** (perceive → understand → generate) is the axis of *competition*. Incumbents crowd the left; the new 2026 right-half capabilities have no products yet.
- **Rewards follow trust, not accuracy.** Niches where errors are *advisory* (training, accessibility, scouting) beat niches where errors are *binding* (officiating, betting, medicine), even at the same technical level.
- **Data moat = synthetic + own footage.** It doesn't come from SoccerNet itself (NDA).

## Next steps (if this becomes a product)

1. Fit a prototype: novel view synthesis on 1–2 static camera views of a 5-a-side pitch (3DGS runs on a laptop GPU, not on our CPU sandbox).
2. Interview 3 referee educators and 3 academy coaches to replace the guessed `value` scores with real ones.
3. Track the AVMSD revision; that's the decision point for the audio-description niche.

**Sources:** [AVMSD position paper, EDF 2026](https://www.edf-feph.org/content/uploads/2026/04/AVMSD_EDF-Position-Paper_2026.pdf) · [Joint call on AVMSD revision](https://www.edf-feph.org/?p=30904) · [EBU response, Dec 2025](https://www.euroblind.org/sites/default/files/documents/EBU%20response%20to%20EU%20call%20for%20evidence%20on%20AVMSD-Dec2025.pdf) · [FIFA World Cup 2026 audio description](https://qna.org.qa/en/News-Area/News/2026-6/27/world-cup-2026-fifa-provides-special-services-for-visually-impaired-fans) · [Brøndby audio description](https://sigma.world/news/brondby-if-launches-audio-description-football-accessibility/) · [Touch2See](https://www.trendhunter.com/trends/touch2see) · [MCAD research](https://aitopics.org/doc/arxivorg:B21A9C9A) · [Veo](https://techcrunch.com/?p=1880415) · [Trace $47M](https://frontofficesports.com/sports-video-tech-company-trace-closes-47m-funding-round) · [SportAI](https://www.pulse.bot/venture-capital/news/sportai-raises-3m-in-funding-2bd7d0da-a1d3-4cc0-8b27-0ff7e4aaa793/) · [JuniStat](https://www.vcbacked.co/company/junistat)
