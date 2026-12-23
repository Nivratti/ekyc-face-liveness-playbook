# Face Liveness Playbook

How to check that a real person is in front of the camera: attacks, capture, models, testing, standards and daily operation for eKYC, in plain English.

**Read it here: <https://nivratti.github.io/ekyc-face-liveness-playbook/>**

| Section | Answers |
|---|---|
| [Basics](https://nivratti.github.io/ekyc-face-liveness-playbook/basics/what-is-liveness/) | What is liveness, where does it fit, which method? |
| [Attacks](https://nivratti.github.io/ekyc-face-liveness-playbook/attacks/attack-map/) | How do attackers get through, and which control stops them? |
| [Build](https://nivratti.github.io/ekyc-face-liveness-playbook/build/architecture/) | Architecture, capture, devices, API, decisions, security |
| [Models](https://nivratti.github.io/ekyc-face-liveness-playbook/models/training/) | Training, data, public datasets, calibration, fusion |
| [Testing](https://nivratti.github.io/ekyc-face-liveness-playbook/testing/metrics/) | Metrics, test plan, red team, fairness, error analysis |
| [Operations](https://nivratti.github.io/ekyc-face-liveness-playbook/operations/rollout/) | Rollout, go-live, monitoring, updates, incidents |
| [Standards](https://nivratti.github.io/ekyc-face-liveness-playbook/standards/standards-map/) | ISO/IEC 30107, lab letters, injection testing, NIST, regulations, privacy |
| [Planning](https://nivratti.github.io/ekyc-face-liveness-playbook/planning/use-cases/) | Use cases, build or buy, vendors, business case |

## Preview

Needs Python 3.11 or newer.

```bash
python -m pip install -r requirements.txt
zensical serve
```

Open <http://localhost:8000>. The page reloads when you save a file.

## Check before you push

```bash
python tools/draw_charts.py --check   # charts match their source
zensical build --clean --strict       # no broken Markdown links
python tools/check_site.py            # links in HTML, sections, redirects, images
```

The same three checks run on every push and pull request. A push to `main` publishes the site to the `gh-pages` branch.

## Change something

| To change | Edit |
|---|---|
| A page | The file in `docs/`. Its place in the top bar and side menu is set in `mkdocs.yml`. |
| A new page | Copy [`templates/page.md`](templates/page.md), which shows every building block |
| A chart | `tools/draw_charts.py`, then run it without `--check` |
| A calculator | `docs/assets/tools.js` |
| Colours and components | `docs/assets/style.css`. The first part is shared with the other docs sites. |
| An address | Add the old one under `redirects` in `mkdocs.yml` |

## Writing rules

- Short sentences and common words. Explain a term the first time, and add it to the [key terms](docs/basics/glossary.md).
- Start with the answer. One idea for each section.
- Scores run from 0 to 100, and higher means more likely live. On every page.
- Link the source of every fact about a standard, a law or an incident, and update "Checked in".
- Never invent numbers. Mark examples as examples and simulations as *simulated*.
- This repository is public: no customer names, internal model names or real scores.
