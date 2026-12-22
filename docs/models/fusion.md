# Score fusion

Every model has blind spots. Fusion combines models and signals that are blind in different places.

<figure class="pb-chart">
<p class="pb-chart__title">Two models, two blind spots</p>
<ul class="pb-keys"><li><i class="is-live"></i>Genuine person</li><li><i class="is-spoof"></i>Attack</li></ul>
<div class="pb-chart__plot">
--8<-- "fusion.svg"
</div>
<figcaption>Simulated. The attacks at the lower right fool model A. Those at the upper left fool model B. Only genuine people get a high score from both, so one line across both scores separates them.</figcaption>
</figure>

It works only if the models fail *differently*. Two copies of the same idea, trained on the same data, share their blind spots.

## Climb one step at a time

<ol class="pb-ladder" markdown>
<li markdown="span"><strong>One model, clear bands</strong>Pass, not sure, refuse. Get logging and testing right first.</li>
<li markdown="span"><strong>Rules</strong>"If the injection signal is strong, stop." Easy to explain and to change.</li>
<li markdown="span"><strong>Fixed weights</strong>A weighted average of calibrated scores. Few numbers, hard to break.</li>
<li markdown="span"><strong>A learned combination</strong>Logistic regression or small decision trees on the scores. Needs clean labels and tests with unseen attacks.</li>
</ol>

Stop at the step that solves your problem. Many good systems stay at step 2 or 3.

## What to combine

| Input | Example | How to use it |
|---|---|---|
| Liveness models | Texture model, wide-crop model, video model | Calibrate, then average or learn |
| Deepfake detection | Face swap score | A separate limit. Do not let a good liveness score cancel it. |
| Injection signals | Virtual camera, failed attestation | A rule that stops or restricts |
| Quality | Blur, light, face size | Decides whether to trust the scores at all |
| Challenge | Done, not done, wrong timing | A rule in the "not sure" band |
| Face match | Similarity | **Not here.** It is a [separate gate](../build/decisions.md#combine-liveness-and-face-match). |

## Four rules

1. **Calibrate first.** Without a [common scale](calibration.md), the loudest model wins.
2. **Let strong alarms win.** An average lets three good scores hide one clear alarm. Give each strong signal its own limit.
3. **Train the combination on images that the models have never seen.** On their own training images the models look better than they are, and the combination trusts them too much.
4. **Test on an attack that was left out.** Train the combination without one attack type, then measure that type. Repeat for each type.

## A first version with rules

```python
def decide(s):
    """Scores run from 0 to 100, higher is more likely live."""
    if s.injection_alarm:      # strong device or stream evidence
        return "refuse"
    if s.quality < 50:         # scores mean little on a poor image
        return "retry"
    if min(s.texture, s.context, s.deepfake) < 25:
        return "refuse"        # one clear alarm is enough
    fused = 0.5 * s.texture + 0.3 * s.context + 0.2 * s.deepfake
    if fused >= 70:
        return "pass"
    return "challenge" if fused >= 40 else "refuse"
```

The numbers are examples. Take yours from [calibration](calibration.md).

## When one input is missing

Decide this before launch, and test it.

| Missing | Safe reaction |
|---|---|
| One of several models | Use the rest with stricter limits, and record it |
| Quality values | Treat the case as "not sure" |
| Injection signals | Stricter limits or another route |
| All models | No decision. Hold the case. |

Never put a middle value such as 50 in place of a missing score.

## Is it worth it?

Compare with the best *single* model, at the same refusal rate for genuine people:

- [ ] The worst attack type improved, not only the average
- [ ] An attack type that was left out improved or stayed the same
- [ ] No phone, channel or group of people became worse
- [ ] The extra time fits your limit
- [ ] You can still explain a single decision from the stored scores

If two of these fail, put the effort into better data.

## Store every part

Keep each input score, its calibration version, the combination version and the final score. Without the parts, nobody can explain a decision or find out which model has drifted.

<div class="pb-next" markdown>
[Calibration](calibration.md)
[Decisions and retries](../build/decisions.md)
[Monitoring](../operations/monitoring.md)
</div>
