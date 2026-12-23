# Calibration and thresholds

A score of 90 from one model can mean something quite different from a 90 of another model. Calibration gives scores a common meaning. Then you choose the limits.

<figure class="pb-chart">
<p class="pb-chart__title">What a score really means, before and after calibration</p>
<ul class="pb-keys"><li><i class="is-muted"></i>Before</li><li><i class="is-series"></i>After</li></ul>
<div class="pb-chart__plot">
--8<-- "calibration.svg"
</div>
<figcaption>Simulated. Before calibration, only about 77% of the sessions with a score of 95 were genuine. After calibration, the points follow the dashed line: the score says what it means.</figcaption>
</figure>

Calibration does not make a model better at telling live from spoof. It makes the number honest. You need it when you

- combine several models
- replace a model and want to keep your rules
- compare channels, such as app and web
- explain a decision to a reviewer.

## Choose a method

| Method | How it works | Use it when |
|---|---|---|
| Logistic (Platt) | Fits one S-shaped curve | You have little data. A good default. |
| Temperature | Stretches or shrinks all scores with one number | A neural network is too sure of itself |
| Isotonic | Fits a free, rising curve | You have thousands of examples |
| Minimum to maximum | Only moves the range | Never for calibration. One odd value changes everything. |

Fit it on the [calibration set](data.md#five-sets-with-five-jobs), never on training data.

!!! warning "A calibrated 90 is not 90% in real life"
    The meaning depends on how many attacks the calibration set contains. If half of it are attacks and one session in a hundred is an attack in production, a score of 90 means *much* more than 90% genuine. Use calibrated scores to compare and combine, and set limits by error rates.

## Set the limits in five steps

1. **Fix the harm you accept.** For example: at most 2% of genuine people refused, and at most 1% of the worst tested attack accepted.
2. **Draw both error rates** for every threshold on the validation set. Try it in the [threshold explorer](../testing/metrics.md#move-the-threshold).
3. **Place two limits, not one.** Above the upper limit nearly no attack arrives. Below the lower limit nearly no genuine person does. Between them, ask for a challenge or a retry.
4. **Check the limits on the test set,** per attack type, channel and group of people.
5. **Watch them in shadow mode** on real traffic before they decide anything. See [rollout](../operations/rollout.md).

If no pair of limits meets step 1, the model is not good enough. Do not hide that behind a compromise limit.

## When the model changes

A new model moves the scores. An old limit of 70 can suddenly be too strict or too weak.

| Do | Do not |
|---|---|
| Find the new limit with the same refusal rate as before | Copy the number 70 |
| Run both models on the same sessions and compare | Compare last month with this month |
| Release the model, its calibration and its limits together | Update them on different days |
| Give the bundle one version name | Change limits without a record |

## Different limits for different cases

| Split by | Allowed? | Why |
|---|---|---|
| Use case | Yes | Account recovery needs more protection than a sign-in |
| Channel | Yes | Webcams and phones give different scores |
| Phone model | Rarely | Fix the capture first |
| Age, gender, skin tone | No | It treats people differently because of protected traits. Improve the model instead. |

<div class="pb-next" markdown>
[Combine several scores](fusion.md)
[Metrics](../testing/metrics.md)
[Decisions and retries](../build/decisions.md)
</div>
