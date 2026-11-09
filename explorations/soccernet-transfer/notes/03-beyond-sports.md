# Beyond Sports: Where SoccerNet-2026 Capabilities Transfer

*Researched 2026-11-09. Model: `maps/beyond_sports_model.py`, output in `maps/beyond_sports_output.txt`.*

## The model, upgraded from note 02

Three lessons from the sports map became structure:

1. **Transfer cost is per layer.** Each industry lists the layers it needs (calibrate, track, identify, 3D, events, anticipate, language, re-render), each scored 1.0 (reuse), 0.6 (retrain) or 0.3 (largely new). Feasibility = mean over required layers.
2. **Trust is an axis.** Ease = geometric mean of data access, regulatory ease and trust, where trust falls as outputs move from *advisory* to *binding*.
3. **Ethics gate.** Identifying people in public or tracking shoppers for marketing is **excluded** (gate 0). Worker-facing uses only count with a privacy-by-design build such as pose-only processing on the device (gate 0.5).

**No-weights ranking:** the **Pareto frontier** over (feasibility, prize, ease), i.e. niches nothing else beats on all three. **Weighted ranking:** a geometric mean with 10,000 random Dirichlet weightings, reporting P(top 5).

## Results (21 industries)

| Niche | Feas. | Prize | Ease | P(top 5) | Pareto | Evidence on incumbents |
|---|---|---|---|---|---|---|
| **Robot-learning data:** 3rd-person demos → 3D pose + action segments + new viewpoints | .72 | .64 | .79 | **0.98** | ★ | Hot and funded: Mecka AI $60M (Sequoia, Oct 2026), XDOF in talks at $1.2B, Maxinsights $30M seed, about $47B into physical AI in H1 2026. Almost all **egocentric**: third-person plus novel-view augmentation is thinner. |
| **Emergency-drill debriefs:** any-angle replay + event timeline | .67 | .69 | .79 | **0.92** | ★ | Fragmented: AR simulators (Avrio), video search (Coram), forms (Blue Card). No 3D replay of *real* drills found. |
| **Performing-arts archive:** notation + re-staging views | .76 | .52 | .89 | 0.81 | ★ | Research only (PREMIERE project, ballet notation theses). Open but low value: grants and institutions. |
| **Wet-lab protocol verification** (video ↔ protocol text) | .65 | **.80** | .63 | 0.69 | ★ | Prototypes (Stanford LabOS, Rochester) and Roboflow's aseptic monitoring. Draft EU GMP Annex 22 keeps generative AI out of *critical* GMP, so start in research labs. |
| **Concert / theatre virtual seats** (novel views) | .83 | .49 | .77 | 0.64 | ★ | Canon does it with about 100 cameras. The gap is **sparse-camera** novel views, which is what the 2026 NVS winner solved. |
| **Insurance crash reconstruction** from CCTV / dashcam | .70 | .69 | .56 | 0.39 | ★ | Nexar (pilot with Mitsui Sumitomo), Assist (Korean university spinout, pilots with insurers), Liabilix (€1.2M). Early, but evidence-grade trust is hard. |
| Assembly step verification + error anticipation | .74 | .63 | .38 | 0.09 | ★ | Retrocausal; Drishti reportedly bought by Apple (2023). Held back by worker-privacy design. |
| Airport apron turnaround | .75 | .42 | .47 | 0.00 | | Assaia dominant: 450k turnarounds analysed, $26.6M Series B. |
| Dairy lameness, aquaculture | ≈.40 | ≈.5 | ≈.77 | ≈0 | | Nedap SmartSight, CattleEye, Aquabyte. Also far from soccer: new body types, underwater. |
| Care-home falls, surgery, physio | | | low | 0 | | Medical regulation plus binding errors. |
| Shopper tracking, public re-ID | | | 0 | — | excluded | Ethics gate. |

## Map: layer-pair white space

Mean prize of the (ethics-ok) industries needing both layers:

```
           calib  track  ident    3D  events anticip  lang  render
anticip     .58    .57     .    .63    .57     .     .72    .64
   lang     .68    .67    .61   .63    .63    .72     .     .64
 render     .61    .61    .61   .64    .64    .64    .64     .
```

**The best-paid unserved combination is anticipation + language (0.72)**, then calibration + language and tracking + language. Outside sport, the valuable new capability isn't seeing better. It's **connecting video to text**: protocols, plans, reports.

## What the maths says

1. **One engine, many buyers.** Several frontier niches share a core: *align a video with a written procedure, flag where they diverge, and anticipate the next deviation.* That's SoccerNet's VQA + dense captioning + anticipation, with the playbook replaced by a protocol. Sell it first to **research labs** (high prize, few incumbents, advisory). Then reuse it for **drill debriefs**, **assembly instructions** and **insurance reports**.
2. **A hypothesis that failed:** "frontier layers ⇒ open market" held in sports but outside sports the correlation is only **+0.10**. Openness there is driven by *who already owns the camera* (Assaia, Canon, Nexar), not by technical novelty.
3. **A hypothesis that held:** every Pareto niche has trust ≥ 0.6. Advisory beats binding outside sport too.
4. **Robot-learning data is the most robust pick (0.98)**, but it's a crowded gold rush. A small team's wedge is *third-person + synthetic novel views* (SynLoc's lesson: synthetic data works) to multiply each recorded demonstration into many training viewpoints.

## Next steps

1. **Cheapest test of the "video ↔ procedure" engine:** record one short bench protocol (pipetting, gel loading), write its steps as text, and measure step-alignment accuracy with an open video-language model. This needs a GPU, not our CPU sandbox.
2. Talk to 3 lab managers and 2 fire-training officers to replace the guessed `value` scores.
3. Robot data: find out whether buyers pay more for third-person multi-view than for egocentric data.

**Sources:**
- Robot data: [Mecka AI $60M](https://techcrunch.com/2026/10/07/robot-data-startup-mecka-ai-nabs-60m-from-sequoia/) · [Forbes on robot data](https://www.forbes.com/sites/johnkoetsier/2026/10/22/theres-not-enough-robot-training-data-this-startup-plans-to-fix-that/) · [Robot training data landscape](https://www.dreamvu.ai/blog/robot-training-data-companies-2026)
- Crash reconstruction: [Assist](https://www.mt.co.kr/en/future/2026/10/16/2026101208164517332) · [Nexar](https://data.getnexar.com/blog/nexar-releases-first-ever-ai-vision-technology-to-reconstruct-car-accident-scenes) · [3D-GS accident scenes](https://link.springer.com/doi/10.1007/s40747-024-01693-9)
- Assembly: [Retrocausal](https://www.edge-ai-vision.com/2022/03/retrocausal-raises-3-4-million-to-increase-manufacturers-assembly-line-quality-efficiency-and-first-time-yield/) · [Drishti](https://www.cbinsights.com/company/drishti-technologies)
- Labs: [LabOS](https://www.arxiv.org/pdf/2510.14861) · [Rochester wet-lab assistant](https://hajim.rochester.edu/dsc/research/wet-lab-assistant.html) · [Roboflow aseptic monitoring](https://roboflow.com/ai/aseptic-process-monitoring) · [GMP AI validation, AAPS 2026](https://www.pharmtech.com/view/ai-validation-demands-version-control-aaps-pharmsci-360-2026)
- Airports: [Assaia 2026 report](https://www.nst.com.my/amp/business/corporate/2026/08/1508683/ai-helps-asian-airports-squeeze-more-existing-capacity) · [Assaia Series B](https://vestbee.com/blog/articles/assaia-raises-26-6-m)
- Agriculture: [Nedap SmartSight](https://nedap-livestockmanagement.com/knowledge-base/igniting-the-era-of-ai-powered-vision-technology-with-smartsight/) · [Aquabyte](https://wellfound.com/company/aquabyte)
- Care: [Care-home falls (D-Link)](https://www.dlink.com/en/press-centre/press-releases/2026/july/06/d-link-brings-advanced-ai-fall-detection)
- Ergonomics: [Ergonomics AI accuracy](https://iea.cc/?p=143920)
- Performing arts: [Dance archives and computer vision](https://arxiv.org/html/2505.07249v1)
- Free viewpoint: [Canon volumetric live stream](https://global.canon/en/news/2026/20261015-2.html) · [Volumetric capture in events](https://eventtechnology.org/2026/03/25/volumetric-capture-in-events-recording-and-replaying-experiences-in-3d)
- Drill debriefs: [Avrio Forge](https://www.firehouse.com/tech-comm/press-release/21246835/avrio-analytics-launches-augmented-realitybased-training-system) · [Coram](https://www.coram.ai/customer-success/facility-x)
