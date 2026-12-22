#!/usr/bin/env python3
"""Draw the charts in docs/assets/charts/ as inline SVG.

    python tools/draw_charts.py          # rewrite the charts
    python tools/draw_charts.py --check  # exit 1 if a committed chart is out of date

Standard library only. Colours and fonts come from docs/assets/style.css, so one file serves
light and dark mode. Pages include a chart with a snippet line: --8<-- "retries.svg"
Phones show the charts at half size with 20 px text, so leave about 11 px per letter for labels.

Every chart shows a formula or a simulation, never a measured product. The simulation below is
the same one that docs/assets/tools.js uses for the threshold explorer.
"""

from __future__ import annotations

import math
import random
import sys
from pathlib import Path
from statistics import NormalDist

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "charts"
STD = NormalDist()

# Simulated scores: score = 100 * sigmoid(z), z ~ Normal(mean, sd). Keep in step with tools.js.
LIVE = (1.9, 0.9)
ATTACKS = {"Printed photo": (-2.4, 0.9), "Screen replay": (-1.4, 1.0), "Mask": (-0.7, 1.0)}
THRESHOLD = 60


# ------------------------------------------------------------------ helpers


def logit(p: float) -> float:
    return math.log(p / (1 - p))


def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))


def share_below(score: float, dist) -> float:
    mean, sd = dist
    return STD.cdf((logit(score / 100) - mean) / sd)


def density(score: float, dist) -> float:
    mean, sd = dist
    p = score / 100
    return STD.pdf((logit(p) - mean) / sd) / sd / (p * (1 - p))


def wilson(errors: int, n: int, z: float = 1.96):
    p = errors / n
    mid = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return mid - half, mid + half


def n(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def pct(x: float, digits: int = 1) -> str:
    return f"{100 * x:.{digits}f}%"


class Chart:
    def __init__(self, name: str, label: str, width: int = 640, height: int = 260):
        self.name, self.w, self.h = name, width, height
        self.parts = [f'<svg class="pb-svg" viewBox="0 0 {width} {height}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">']

    def add(self, markup: str):
        self.parts.append(markup)

    def line(self, x1, y1, x2, y2, cls="grid"):
        self.add(f'<line class="{cls}" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}"/>')

    def text(self, x, y, value, anchor="start", cls=""):
        c = f' class="{cls}"' if cls else ""
        self.add(f'<text{c} x="{n(x)}" y="{n(y)}" text-anchor="{anchor}">{value}</text>')

    def lines(self, x, y, values, anchor="start"):
        for i, value in enumerate(values):
            self.text(x, y + 20 * i, value, anchor)

    def path(self, points, cls, close=False, extra=""):
        d = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in points) + ("Z" if close else "")
        self.add(f'<path class="{cls}" d="{d}"{extra}/>')

    def bar(self, x, y, w, h, cls, tip):
        """Horizontal bar: square at the baseline, 4 px corners at the data end."""
        r = min(4, w / 2)
        self.add(f'<g class="mark" data-tip="{tip}"><rect class="hit" x="{n(x)}" y="{n(y - 6)}" width="{n(max(w, 24))}" height="{n(h + 12)}"/>'
                 f'<path class="{cls}" d="M{n(x)} {n(y)}H{n(x + w - r)}q{n(r)} 0 {n(r)} {n(r)}V{n(y + h - r)}q0 {n(r)} {n(-r)} {n(r)}H{n(x)}Z"/></g>')

    def dot(self, x, y, cls, tip, r=4.5):
        self.add(f'<g class="mark" data-tip="{tip}"><circle class="hit" cx="{n(x)}" cy="{n(y)}" r="12"/>'
                 f'<circle class="dot {cls}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/></g>')

    def done(self) -> tuple[str, str]:
        return self.name + ".svg", "\n".join(self.parts + ["</svg>"]) + "\n"


# ------------------------------------------------------------------ charts


def scores():
    """Live and replay scores with a threshold. tools.js moves the threshold."""
    c = Chart("scores", "Two overlapping score curves. Attacks sit low, genuine people sit high, and the threshold at 60 cuts the overlap.")
    left, right, top, base = 16, 624, 26, 214
    sx = lambda s: left + (right - left) * s / 100
    grid = [0.5 + i * 0.75 for i in range(133)]
    peak = max(max(density(s, LIVE) for s in grid), max(density(s, d) for d in ATTACKS.values() for s in grid if s > 2))
    sy = lambda v: base - (base - top) * min(v / peak, 1.0)
    for s in range(0, 101, 20):
        c.line(sx(s), base, sx(s), base + 4, "axis")
        c.text(sx(s), base + 18, s, "middle")
    c.line(left, base, right, base, "axis")
    attack = ATTACKS["Screen replay"]
    for key, dist, side in (("live", LIVE, "below"), ("spoof", attack, "above")):
        pts = [(s, density(s, dist)) for s in grid]
        tail = [p for p in pts if (p[0] <= THRESHOLD if side == "below" else p[0] >= THRESHOLD)]
        area = [(sx(tail[0][0]), base)] + [(sx(s), sy(v)) for s, v in tail] + [(sx(tail[-1][0]), base)]
        c.path(area, f"fill-{key}", True, f' data-part="{key}-tail" style="opacity:.34"')
        c.path([(sx(s), sy(v)) for s, v in pts], f"line {key}", extra=f' data-part="{key}-line"')
    c.add(f'<line class="ref" data-part="threshold" x1="{n(sx(THRESHOLD))}" y1="{top - 8}" x2="{n(sx(THRESHOLD))}" y2="{base}"/>')
    c.add(f'<text class="strong" data-part="threshold-label" x="{n(sx(THRESHOLD) + 6)}" y="{top}">Threshold {THRESHOLD}</text>')
    c.text(left, base + 38, "Low score: looks like a spoof")
    c.text(right, base + 38, "High score: looks live", "end")
    return c.done()


def species():
    """APCER per attack type at one threshold, and the average that hides the worst one."""
    rates = {k: 1 - share_below(THRESHOLD, d) for k, d in ATTACKS.items()}
    mean = sum(rates.values()) / len(rates)
    c = Chart("species", "Attack acceptance by type at one threshold: " + ", ".join(f"{k} {pct(v)}" for k, v in rates.items()) + f". The average is {pct(mean)}.", height=190)
    left, right, top = 160, 590, 24
    sx = lambda v: left + (right - left) * v / 0.15
    for v in (0, 0.05, 0.10, 0.15):
        c.line(sx(v), top, sx(v), 142)
        c.text(sx(v), 160, pct(v, 0), "middle")
    for i, (name, rate) in enumerate(rates.items()):
        y = top + 12 + i * 38
        c.text(left - 10, y + 15, name, "end", "strong")
        c.bar(left, y, max(sx(rate) - left, 2), 20, "fill-spoof", f"{name}: {pct(rate)} of attacks accepted")
        c.text(max(sx(rate) + 7, left + 9), y + 15, pct(rate), cls="strong")
    c.line(sx(mean), top - 6, sx(mean), 142, "ref")
    c.text(sx(mean) + 6, top + 2, f"Average {pct(mean)}")
    c.text((left + right) / 2, 180, "Attacks accepted", "middle")
    return c.done()


def samples():
    """Upper 95% bound on the true rate after N attacks with none accepted: 1 - 0.05 ** (1/N)."""
    counts = (50, 100, 150, 300, 500, 1000, 3000)
    bound = {k: 1 - 0.05 ** (1 / k) for k in counts}
    c = Chart("samples", "Highest true acceptance rate that still fits a test with no accepted attacks: " + ", ".join(f"{k} attacks {pct(v)}" for k, v in bound.items()) + ".", height=300)
    left, right, top = 158, 590, 12
    sx = lambda v: left + (right - left) * v / 0.06
    for v in (0, 0.02, 0.04, 0.06):
        c.line(sx(v), top, sx(v), 254)
        c.text(sx(v), 271, pct(v, 0), "middle")
    for i, (k, v) in enumerate(bound.items()):
        y = top + 8 + i * 34
        c.text(left - 10, y + 14, f"{k:,} attacks", "end", "strong")
        c.bar(left, y, max(sx(v) - left, 3), 18, "fill-series", f"0 of {k:,} accepted: the true rate can still be {pct(v)}")
        c.text(sx(v) + 7, y + 14, pct(v), cls="strong")
    c.text((left + right) / 2, 291, "True rate that is still possible (95% confidence)", "middle")
    return c.done()


def retries():
    """Chance that at least one of k attempts passes: 1 - (1 - p) ** k."""
    rates = (0.03, 0.01, 0.005)
    c = Chart("retries", "The chance that an attacker passes at least once grows with every attempt. With 3% per attempt it reaches 26% after ten attempts.")
    left, right, top, base = 52, 470, 14, 210
    sx = lambda k: left + (right - left) * (k - 1) / 9
    sy = lambda v: base - (base - top) * v / 0.30
    for v in (0, 0.10, 0.20, 0.30):
        c.line(left, sy(v), right, sy(v), "axis" if v == 0 else "grid")
        c.text(left - 8, sy(v) + 4, pct(v, 0), "end")
    for k in range(1, 11):
        c.text(sx(k), base + 18, k, "middle")
    for p in rates:
        pts = [(k, 1 - (1 - p) ** k) for k in range(1, 11)]
        c.path([(sx(k), sy(v)) for k, v in pts], "line series")
        for k, v in pts:
            if k in (1, 3, 10):
                c.dot(sx(k), sy(v), "fill-series", f"{pct(p)} per attempt, {k} attempt{'s' if k > 1 else ''}: {pct(v)}")
        c.text(right + 12, sy(pts[-1][1]) + 4, f"{pct(p)} each: {pct(pts[-1][1], 0)}", cls="strong")
    c.text((left + right) / 2, base + 38, "Attempts allowed", "middle")
    return c.done()


def calibration():
    """Reliability of overconfident scores before and after calibration (simulated)."""
    rng = random.Random(5)
    c = Chart("calibration", "Before calibration, a score of 95 means about 77 genuine people in 100. After calibration, scores match the observed share.", 640, 320)
    left, right, top, base = 210, 470, 14, 274
    sx = lambda s: left + (right - left) * s / 100
    sy = lambda v: base - (base - top) * v
    for s in range(0, 101, 25):
        c.line(left, sy(s / 100), right, sy(s / 100), "axis" if s == 0 else "grid")
        c.text(left - 8, sy(s / 100) + 4, f"{s}%", "end")
        c.text(sx(s), base + 18, s, "middle")
    c.line(sx(0), sy(0), sx(100), sy(1), "ref")
    before = [(s, sigmoid(0.42 * logit(s / 100) - 0.05)) for s in range(5, 100, 10)]
    after = [(s, min(max(s / 100 + rng.uniform(-0.022, 0.022), 0.01), 0.99)) for s in range(5, 100, 10)]
    for pts, cls, name in ((before, "muted", "Before"), (after, "series", "After")):
        c.path([(sx(s), sy(v)) for s, v in pts], f"line {cls}")
        for s, v in pts:
            c.dot(sx(s), sy(v), f"fill-{cls}", f"{name}: score {s} means {pct(v, 0)} genuine")
    c.text(right + 14, sy(before[-1][1]) + 4, "Before", cls="strong")
    c.text(right + 14, sy(after[-1][1]) + 4, "After", cls="strong")
    c.text((left + right) / 2, base + 38, "Score", "middle")
    c.lines(left - 70, top + 8, ("Genuine", "people at", "this score"), "end")
    return c.done()


def fusion():
    """Two models with different blind spots (simulated scatter)."""
    rng = random.Random(12)
    c = Chart("fusion", "Scatter of two model scores. Genuine people score high on both. One attack type fools model A only, another fools model B only.", 640, 330)
    left, right, top, base = 190, 470, 18, 284
    sx = lambda s: left + (right - left) * s / 100
    sy = lambda s: base - (base - top) * s / 100
    for s in range(0, 101, 25):
        c.line(left, sy(s), right, sy(s), "axis" if s == 0 else "grid")
        c.text(left - 8, sy(s) + 4, s, "end")
        c.text(sx(s), base + 18, s, "middle")
    draw = lambda mean, sd: 100 * sigmoid(rng.gauss(mean, sd))
    groups = (
        (56, "live", (2.1, 0.55), (2.0, 0.55), "Genuine person"),
        (30, "spoof", (1.6, 0.5), (-1.7, 0.55), "Replay that fools model A"),
        (30, "spoof", (-1.7, 0.55), (1.5, 0.5), "Mask that fools model B"),
        (18, "spoof", (-1.9, 0.6), (-1.9, 0.6), "Printed photo"),
    )
    for count, cls, a, b, name in groups:
        for _ in range(count):
            x, y = draw(*a), draw(*b)
            c.add(f'<g class="mark" data-tip="{name}: A {x:.0f}, B {y:.0f}"><circle class="hit" cx="{n(sx(x))}" cy="{n(sy(y))}" r="9"/>'
                  f'<circle class="dot fill-{cls}" style="stroke-width:1" cx="{n(sx(x))}" cy="{n(sy(y))}" r="4"/></g>')
    c.add(f'<line class="ref" x1="{n(sx(44))}" y1="{n(sy(100))}" x2="{n(sx(100))}" y2="{n(sy(44))}"/>')
    c.text(right + 12, sy(46) + 4, "Fused rule", cls="strong")
    c.text(right + 12, sy(80), "Genuine people")
    c.lines(right + 12, sy(18), ("Fools model", "A only"))
    c.lines(left - 44, sy(84), ("Fools model", "B only"), "end")
    c.text((left + right) / 2, base + 38, "Model A score", "middle")
    c.text(left - 44, sy(50) + 4, "Model B score", "end")
    return c.done()


def drift():
    """Retry rate per day with a release that broke capture guidance (simulated)."""
    rng = random.Random(4)
    days = list(range(1, 29))
    base_rate, limit = 0.06, 0.075
    values = [(base_rate if d < 16 else 0.112) + rng.uniform(-0.006, 0.006) for d in days]
    c = Chart("drift", "Daily retry rate. It stays near 6% for fifteen days, then jumps to about 11% after an app release and crosses the alert line at 7.5%.")
    left, right, top, base = 58, 592, 18, 206
    sx = lambda d: left + (right - left) * (d - 1) / 27
    sy = lambda v: base - (base - top) * v / 0.15
    for v in (0, 0.05, 0.10, 0.15):
        c.line(left, sy(v), right, sy(v), "axis" if v == 0 else "grid")
        c.text(left - 8, sy(v) + 4, pct(v, 0), "end")
    for d in (1, 7, 14, 21, 28):
        c.text(sx(d), base + 24, f"Day {d}", "middle")
    c.line(left, sy(limit), right, sy(limit), "ref")
    c.text(left + 6, sy(limit) - 7, "Alert at 7.5%")
    c.line(sx(15.5), top, sx(15.5), base, "axis")
    c.text(sx(15.5) - 7, top + 10, "App release", "end", "strong")
    c.path([(sx(d), sy(v)) for d, v in zip(days, values)], "line series")
    for d, v in zip(days, values):
        c.add(f'<g class="mark" data-tip="Day {d}: {pct(v)} of sessions retried"><rect class="hit" x="{n(sx(d) - 10)}" y="{top}" width="20" height="{base - top}"/></g>')
    c.add(f'<circle class="dot fill-series" cx="{n(sx(28))}" cy="{n(sy(values[-1]))}" r="4.5"/>')
    c.text(sx(28), sy(values[-1]) - 12, pct(values[-1], 0), "end", "strong")
    c.text((left + right) / 2, base + 46, "Share of sessions that needed a retry", "middle")
    return c.done()


def fairness():
    """Refusal rate per group with 95% intervals (simulated counts)."""
    groups = {"Group A": (54, 3000), "Group B": (33, 1600), "Group C": (47, 2200), "Group D": (37, 900), "Group E": (3, 120)}
    total = sum(e for e, _ in groups.values()) / sum(k for _, k in groups.values())
    limit = 1.25 * total
    c = Chart("fairness", f"Genuine people refused per group with 95% intervals. The overall rate is {pct(total)}. Group D is clearly above the limit; group E has too few people to judge.", height=312)
    left, right, top = 150, 600, 26
    sx = lambda v: left + (right - left) * v / 0.08
    for v in (0, 0.02, 0.04, 0.06, 0.08):
        c.line(sx(v), top, sx(v), 262)
        c.text(sx(v), 280, pct(v, 0), "middle")
    c.line(sx(limit), top - 8, sx(limit), 262, "ref")
    c.text(sx(limit) + 6, top - 2, f"Limit {pct(limit)}")
    for i, (name, (errors, k)) in enumerate(groups.items()):
        y = top + 26 + i * 46
        lo, hi = wilson(errors, k)
        c.text(left - 10, y - 2, name, "end", "strong")
        c.text(left - 10, y + 18, f"{k:,} people", "end")
        c.line(sx(lo), y, sx(hi), y, "line series")
        c.dot(sx(errors / k), y, "fill-series", f"{name}: {pct(errors / k)} refused, interval {pct(lo)} to {pct(hi)}")
    c.text((left + right) / 2, 303, "Genuine people refused", "middle")
    return c.done()


def splits():
    """Photos of six people in training and test: shuffled photos against separated people."""
    rng = random.Random(3)
    c = Chart("splits", "Two ways to split photos of six people. With shuffled photos every person is in training and in test. With separated people each person is in one set only.", height=228)
    size, step, rows, cols = 17, 25, 6, 8
    shuffled = [[rng.random() < 0.3 for _ in range(cols)] for _ in range(rows)]
    for i, row in enumerate(shuffled):          # every person appears in both sets, as shuffling does
        if not any(row):
            row[(i * 3) % cols] = True
    separated = [[i >= 4] * cols for i in range(rows)]
    for x0, name, grid in ((96, "Photos shuffled", shuffled), (430, "People separated", separated)):
        c.text(x0, 19, name, cls="strong")
        for i, row in enumerate(grid):
            y = 36 + i * step
            c.text(x0 - 12, y + 13, f"Person {i + 1}", "end")
            for j, test in enumerate(row):
                box = f'x="{x0 + j * step}" y="{y}" width="{size}" height="{size}" rx="4"'
                c.add(f'<rect class="open series" {box}/>' if test else f'<rect class="fill-series" {box}/>')
        both = sum(1 for row in grid if any(row) and not all(row))
        c.text(x0, 36 + rows * step + 18, f"{both} of {rows} in both sets")
    return c.done()


CHARTS = (scores, species, samples, retries, calibration, fusion, drift, fairness, splits)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for draw in CHARTS:
        name, svg = draw()
        path = OUT / name
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != svg:
                stale.append(name)
        else:
            path.write_text(svg, encoding="utf-8")
    if stale:
        print("Out of date: " + ", ".join(stale) + ". Run python tools/draw_charts.py")
        return 1
    print(f"{len(CHARTS)} charts {'match' if '--check' in sys.argv else 'written'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
