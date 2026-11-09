"""Opportunity map for transferring SoccerNet-2026-era video models to new niches.

Each niche gets two kinds of score in [0, 1]:

  STRUCTURE: how much of soccer's problem shape it keeps.
    geometry  known markings or fixed layout (enables camera calibration)
    agents    several people or objects to detect, track and identify
    focal     one key object whose interactions define events (the ball)
    events    a discrete vocabulary of timestamped events
    camera    similar viewpoint (static wide camera or broadcast)
  MARKET: whether a small startup can win there.
    value     willingness to pay
    open      1 - incumbent saturation
    data      can a startup legally get training footage
    rules     regulatory or approval ease

similarity  = weighted mean of the STRUCTURE features (transfer distance = 1 - similarity)
opportunity = geometric mean of (similarity, value, open, data, rules), so one ~0 kills a niche.

All scores are judgement calls, stated openly. robustness() redraws the weights
from a Dirichlet distribution 10,000 times and reports how often each niche
ranks in the top 5, so conclusions don't hinge on one weight choice.
Run: python3 opportunity_model.py
"""
import numpy as np

S = ["geometry", "agents", "focal", "events", "camera"]
M = ["value", "open", "data", "rules"]

# name: (geometry, agents, focal, events, camera, value, open, data, rules, powered_by)
NICHES = {
    "Media/broadcast event data (incumbent)": (1, 1, 1, 1, 1, .9, .05, .3, .8, "all"),
    "Grassroots football auto-analysis":      (1, 1, 1, 1, .7, .5, .2, .7, .9, "GSR, spotting"),
    "Futsal / handball / field hockey":       (.9, .9, 1, .9, .7, .4, .7, .6, .9, "GSR, spotting, SynLoc"),
    "Lower-league 'VAR-lite' review assist":  (1, 1, 1, .8, .6, .6, .7, .5, .3, "SynLoc, skeletal-light"),
    "Disciplinary/appeals video evidence":    (1, 1, .8, .7, .6, .5, .9, .5, .6, "skeletal-light, VQA"),
    "Youth injury-risk biomechanics":         (.8, .6, .4, .5, .6, .7, .7, .4, .4, "skeletal-light"),
    "Audio description for blind fans":       (1, 1, 1, 1, 1, .6, .7, .4, .9, "captioning, VQA, anticipation"),
    "Lower-league betting-integrity signals": (1, 1, 1, 1, .7, .8, .5, .4, .6, "spotting, anticipation"),
    "Scouting in under-covered regions":      (1, 1, 1, 1, .5, .6, .5, .6, .8, "GSR, jersey ID"),
    "Referee training: any-angle replays/VR": (1, 1, 1, .8, .6, .5, .8, .5, .9, "novel view synthesis"),
    "Coaching 'player's-eye view' decisions": (1, 1, 1, .8, .6, .5, .7, .6, .9, "NVS, anticipation"),
    "Airport apron turnaround events":        (.8, .7, .5, .9, .8, .9, .3, .3, .5, "spotting, tracking"),
    "Warehouse safety near-miss spotting":    (.7, .8, .3, .7, .8, .8, .3, .5, .6, "tracking, anticipation"),
    "Livestock behaviour / lameness":         (.6, .8, .1, .6, .8, .6, .6, .6, .8, "tracking, pose (far)"),
    "Gymnastics / martial-arts judging aid":  (.7, .2, .2, .8, .7, .5, .5, .5, .4, "skeletal-light, spotting"),
    "School PE skill assessment":             (.8, .8, .7, .6, .7, .3, .8, .2, .3, "pose, spotting"),
    "Stadium crowd-safety analytics":         (.6, .9, 0, .5, .8, .7, .4, .3, .4, "tracking"),
    "Surgical phase spotting":                (.2, .3, .3, .9, .3, 1, .4, .2, .1, "spotting (far)"),
}

names = list(NICHES)
X = np.array([v[:9] for v in NICHES.values()], dtype=float)
struct, market = X[:, :5], X[:, 5:]
powered = {k: v[9] for k, v in NICHES.items()}


def scores(ws=None):
    ws = np.ones(5) / 5 if ws is None else ws
    sim = struct @ ws
    allf = np.column_stack([sim, market])
    opp = np.exp(np.log(np.clip(allf, 1e-6, 1)).mean(axis=1))
    return sim, opp


def robustness(n=10_000, seed=0):
    rng = np.random.default_rng(seed)
    top = np.zeros(len(names))
    for _ in range(n):
        ws = rng.dirichlet(np.ones(5))
        mw = rng.dirichlet(np.ones(4)) * 4  # market weights, mean 1
        sim = struct @ ws
        f = np.column_stack([sim, market])
        w = np.concatenate([[1.0], mw])
        opp = np.exp((np.log(np.clip(f, 1e-6, 1)) * w).sum(axis=1) / w.sum())
        top[np.argsort(-opp)[:5]] += 1
    return top / n


if __name__ == "__main__":
    sim, opp = scores()
    rob = robustness()
    order = np.argsort(-opp)
    print(f"{'niche':<42}{'sim':>5}{'opp':>6}{'P(top5)':>9}   powered by")
    for i in order:
        print(f"{names[i]:<42}{sim[i]:>5.2f}{opp[i]:>6.2f}{rob[i]:>9.2f}   {powered[names[i]]}")

    # ASCII map: x = similarity (feasibility), y = market openness x value
    print("\nMap: x = structural similarity (feasibility), y = sqrt(value x open) (prize, rescaled min to max)")
    W, H = 56, 14
    grid = [[" "] * W for _ in range(H)]
    labels = []
    for k, i in enumerate(order):
        x = int(sim[i] * (W - 1))
        prize = np.sqrt(market[:, 0] * market[:, 1])
        y = int((prize[i] - prize.min()) / (prize.max() - prize.min()) * (H - 1))
        ch = chr(ord("A") + k)
        grid[H - 1 - y][x] = ch if grid[H - 1 - y][x] == " " else "*"
        labels.append(f"{ch}={names[i]}")
    for r, row in enumerate(grid):
        print(("high |" if r == 0 else "low  |" if r == H - 1 else "     |") + "".join(row))
    print("     +" + "-" * W)
    print("      far from soccer" + " " * (W - 36) + "soccer-like")
    print("  " + "; ".join(labels))
