"""Beyond sports: where do SoccerNet-2026 capabilities transfer outside sport?

Model v2, built on three lessons from opportunity_model.py:
  * the pipeline is a chain of LAYERS, and transfer cost is per layer;
  * advisory products (a mistake is a suggestion) beat binding ones (a mistake is a decision);
  * the 2026 frontier layers (3D, anticipate, language, re-render) are where incumbents are thin.

FEASIBILITY: each niche lists the layers it needs, each with a transfer factor
  1.0 = reuse a SoccerNet-era model almost as is
  0.6 = same architecture, retrain on new data
  0.3 = largely new modelling (new body type, underwater, ...)
  feasibility = mean transfer factor over the required layers.
PRIZE = sqrt(value x open), where open = 1 - incumbent saturation (evidence in notes/03).
EASE  = geometric mean of (data access, regulatory ease, trust), with
        trust = 1 if errors are advisory, lower as outputs become binding.
ETHICS GATE: 1 ok; 0.5 = only with a privacy-by-design build (pose-only,
  on-device, no identities); 0 = excluded (identifying people in public or for
  marketing, covert worker scoring). Multiplies EASE.

Ranking without weights: the PARETO FRONTIER over (feasibility, prize, ease),
i.e. niches no other niche beats on all three.
Ranking with weights: a weighted geometric mean, with Dirichlet-random weights
10,000 times; reports P(top 5).
Run: python3 beyond_sports_model.py
"""
import numpy as np

LAYERS = ["calib", "track", "ident", "3D", "events", "anticip", "lang", "render"]
FRONTIER = {"3D", "anticip", "lang", "render"}

# name: (layers {layer: transfer}, value, open, data, rules, trust, ethics)
N = {
 "Robot-learning data: 3rd-person demos -> 3D pose + action segments + novel views":
   ({"calib": .6, "track": 1, "3D": .8, "events": .6, "anticip": .6, "render": .7}, .9, .45, .6, .9, .9, 1),
 "Insurance: crash reconstruction from CCTV/dashcam":
   ({"calib": .7, "track": .8, "3D": .6, "events": .6, "render": .8, "lang": .7}, .8, .6, .5, .6, .6, 1),
 "Manual-assembly step verification + error anticipation":
   ({"calib": 1, "track": .8, "3D": .6, "events": .6, "anticip": .7}, .8, .5, .6, .9, .8, .5),
 "Wet-lab protocol verification (video <-> protocol text)":
   ({"calib": .9, "track": .6, "3D": .5, "events": .6, "anticip": .6, "lang": .7}, .8, .8, .4, .8, .8, 1),
 "Emergency-drill debriefs: any-angle replay + timeline":
   ({"calib": .5, "track": .8, "ident": .7, "3D": .7, "events": .6, "render": .8, "lang": .6}, .6, .8, .6, .9, .9, 1),
 "Workplace ergonomics (MSD risk) from video":
   ({"track": .9, "3D": 1, "events": .6}, .6, .4, .7, .8, .8, .5),
 "Performing-arts archive: notation + re-staging views":
   ({"calib": .7, "track": .9, "ident": .8, "3D": .8, "events": .6, "lang": .6, "render": .9}, .3, .9, .7, 1, 1, 1),
 "Concert/theatre streaming: virtual seats (novel views)":
   ({"calib": .8, "track": .8, "render": .9}, .6, .4, .5, .9, 1, 1),
 "Airport apron turnaround events":
   ({"calib": .9, "track": .8, "events": .6, "anticip": .7}, .9, .2, .3, .5, .7, 1),
 "Traffic intersections: near-miss anticipation":
   ({"calib": .8, "track": .9, "events": .6, "anticip": .7}, .7, .2, .6, .6, .7, 1),
 "Container port / yard operations events":
   ({"calib": .7, "track": .7, "events": .5, "anticip": .6}, .8, .5, .3, .6, .7, 1),
 "Construction progress + safety":
   ({"calib": .5, "track": .7, "events": .5}, .8, .3, .5, .7, .7, .5),
 "Dairy lameness / body condition":
   ({"track": .5, "ident": .4, "3D": .3, "events": .3}, .6, .4, .6, .9, .9, 1),
 "Aquaculture feeding behaviour + appetite forecast":
   ({"track": .3, "events": .4, "anticip": .5}, .6, .5, .5, .9, .9, 1),
 "Wildlife behaviour from camera traps / drones":
   ({"track": .6, "ident": .4, "events": .4}, .3, .7, .7, .8, 1, 1),
 "Care-home fall detection + fall-risk":
   ({"track": .9, "3D": .8, "events": .7, "anticip": .6}, .7, .3, .3, .3, .4, .5),
 "Home physiotherapy form feedback":
   ({"3D": .9, "events": .7, "lang": .6}, .7, .3, .6, .4, .6, 1),
 "Surgical OR workflow phase spotting":
   ({"track": .4, "events": .5, "anticip": .5, "lang": .5}, 1, .4, .2, .2, .4, 1),
 "Kitchen / food-safety step compliance":
   ({"calib": .9, "track": .8, "events": .6}, .6, .5, .6, .8, .7, .5),
 "Retail shopper tracking for marketing":
   ({"calib": .8, "track": .9, "ident": .8, "events": .6}, .7, .2, .5, .5, .7, 0),
 "Public-space person re-identification":
   ({"calib": .7, "track": .9, "ident": .9}, .8, .3, .4, .2, .3, 0),
}

names = list(N)
feas = np.array([np.mean(list(v[0].values())) for v in N.values()])
frontier_share = np.array([len(set(v[0]) & FRONTIER) / len(v[0]) for v in N.values()])
value, open_, data, rules, trust, ethics = (np.array([v[i] for v in N.values()]) for i in range(1, 7))
prize = np.sqrt(value * open_)
ease = np.cbrt(data * rules * trust) * ethics


def pareto(points):
    keep = []
    for i, p in enumerate(points):
        if not any(np.all(q >= p) and np.any(q > p) for j, q in enumerate(points) if j != i):
            keep.append(i)
    return keep


def robust(n=10_000, seed=1):
    rng = np.random.default_rng(seed)
    F = np.clip(np.column_stack([feas, prize, ease]), 1e-6, 1)
    top = np.zeros(len(names))
    for _ in range(n):
        w = rng.dirichlet(np.ones(3))
        s = np.exp(np.log(F) @ w)
        top[np.argsort(-s)[:5]] += 1
    return top / n


if __name__ == "__main__":
    F = np.column_stack([feas, prize, ease])
    base = np.exp(np.log(np.clip(F, 1e-6, 1)).mean(axis=1))
    rob = robust()
    pf = set(pareto(F))
    order = np.argsort(-base)
    print(f"{'niche':<84}{'feas':>5}{'prize':>6}{'ease':>5}{'score':>6}{'P(top5)':>8}{'frontier':>9}  pareto")
    for i in order:
        flag = "EXCLUDED" if ethics[i] == 0 else ("*" if i in pf else "")
        print(f"{names[i]:<84}{feas[i]:>5.2f}{prize[i]:>6.2f}{ease[i]:>5.2f}{base[i]:>6.2f}"
              f"{rob[i]:>8.2f}{frontier_share[i]:>9.0%}  {flag}")
    r = np.corrcoef(frontier_share[ethics > 0], open_[ethics > 0])[0, 1]
    # White-space map: for each pair of layers, the mean prize of the
    # ethics-ok niches that need both. High = an under-served capability combination.
    ok = ethics > 0
    print("\nLayer-pair white space (mean prize of niches needing both layers; '.' = no niche):")
    print("        " + "".join(f"{l:>8}" for l in LAYERS))
    for a in LAYERS:
        row = []
        for b in LAYERS:
            idx = [i for i, v in enumerate(N.values()) if ok[i] and a in v[0] and b in v[0]]
            row.append(f"{np.mean(prize[idx]):>8.2f}" if idx and a != b else f"{'.':>8}")
        print(f"{a:>8}" + "".join(row))
    print(f"\nCorrelation between frontier-layer share and market openness (ethics-ok niches): {r:+.2f}")
