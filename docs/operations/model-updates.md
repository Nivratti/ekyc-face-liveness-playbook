# Model updates

A new model changes who gets in. Treat it like a change of policy, and not like a library update.

## One version for the whole bundle

The model is only one part of a decision. These belong together and get one version name:

<div class="pb-layers" markdown>
<div class="pb-layer" markdown>
<span class="pb-layer__name">Before the model</span>

- Capture settings
- Quality rules
- Crop and resizing

</div>
<div class="pb-layer pb-layer--accent" markdown>
<span class="pb-layer__name">The model</span>

- Weights
- Calibration
- Fusion

</div>
<div class="pb-layer" markdown>
<span class="pb-layer__name">After the model</span>

- Limits and bands
- Retry rules
- Messages

</div>
</div>

If one part changes, the bundle gets a new version. Store it with every decision.

## How much to test

| Change | Fixed test set | Real attacks | Fairness | Shadow mode |
|---|---|---|---|---|
| New model | Yes | Yes | Yes | Yes |
| New calibration or limits | Yes | Worst types | Yes | Yes |
| New camera library, compression or crop | Yes | Yes | Yes | Yes |
| New phone system version | Sample | Worst types | | Watch closely |
| New text or layout | | | | A small share of customers |

A camera change deserves the same care as a new model, because it changes every image that the model sees.

## Release steps

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Compare offline</strong>Old and new on the same images, at the same refusal rate</div><div class="pb-exit pb-exit--bad" markdown="span">Worse on any attack type: stop</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Set new limits</strong>From the calibration set, never copied from the old version</div><div class="pb-exit pb-exit--info" markdown="span">[Calibration](../models/calibration.md#when-the-model-changes)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Attack the real app</strong>Known attacks, old findings, the challenge set</div><div class="pb-exit pb-exit--bad" markdown="span">An old hole is open again: stop</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Shadow mode</strong>Real traffic, no decisions. Review the disagreements.</div><div class="pb-exit pb-exit--warn" markdown="span">Surprises: find out why</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Roll out in steps</strong>5%, 25%, 100%, with stop rules</div><div class="pb-exit pb-exit--info" markdown="span">[Rollout](rollout.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Keep the old bundle ready</strong>For at least one month</div><div class="pb-exit pb-exit--ok" markdown="span">One switch brings it back</div></li>
</ol>

## The release note

One page, the same form every time:

```yaml
version: "2026.12"
replaces: "2026.11"
why: large monitors passed in RT-014
changed: [model, calibration, limits]
data: train-2026-11 (+ 1,900 monitor replays), test-2026-06
result:                       # at 2% refused genuine people
  worst_attack: {type: matte print, accepted: "2 of 450"}
  large_monitor: {before: "14 of 450", after: "1 of 450"}
no_worse: [phones, channels, age, skin_tone]
known_limits: [resin masks tested with 60 attempts only]
approved_by: [ml-lead, risk-lead]
way_back: switch bundle to 2026.11
```

## If a vendor supplies the model

- Ask for a notice before every change, and for the right to delay it.
- Pin the version in production. An "always latest" setting means that somebody else changes your risk.
- Run your own fixed test set after every update, even a small one.
- Ask whether the [lab letter](../standards/lab-tests.md) covers the new version. Usually it names one version only.

## Questions you must be able to answer in a year

- [ ] Which bundle made this decision?
- [ ] Which tests did it pass, on which data?
- [ ] Who approved it, and when?
- [ ] What changed compared with the version before?

The people who ask are auditors, regulators and customers who were refused.

<div class="pb-next" markdown>
[Rollout](rollout.md)
[Test plan](../testing/test-plan.md)
[Monitoring](monitoring.md)
</div>
