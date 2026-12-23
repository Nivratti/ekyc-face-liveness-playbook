# Business case

Every threshold costs money on two sides: attacks that pass, and genuine people who are sent away. Put your own numbers in and look at both.

<div class="pb-tool" data-tool="impact">
<p class="pb-tool__title">Monthly effect of a check</p>
<p class="pb-tool__hint">All start values are invented. Replace them with yours. Use one currency for both amounts.</p>
<div class="pb-tool__controls">
<label>Sessions per month
<input type="number" name="sessions" min="0" max="1000000000" step="1000" value="50000" inputmode="numeric"></label>
<label>Share that are attacks (%)
<input type="number" name="share" min="0" max="100" step="0.1" value="1" inputmode="decimal"></label>
<label>Attacks accepted (%)
<input type="number" name="apcer" min="0" max="100" step="0.1" value="2" inputmode="decimal"></label>
<label>Genuine people refused (%)
<input type="number" name="bpcer" min="0" max="100" step="0.1" value="2" inputmode="decimal"></label>
<label>Loss for each accepted attack
<input type="number" name="loss" min="0" max="1000000000" step="10" value="800" inputmode="decimal"></label>
<label>Cost for each refused person
<input type="number" name="cost" min="0" max="1000000000" step="1" value="12" inputmode="decimal"></label>
</div>
<div class="pb-stats pb-stats--two" aria-live="polite">
<div class="pb-stat pb-stat--spoof"><span class="pb-stat__label">Attacks that pass</span><span class="pb-stat__value" data-out="passed">10</span><span class="pb-stat__label">of <span data-out="attacks">500</span> attacks. Loss: <span data-out="loss">8,000</span></span></div>
<div class="pb-stat pb-stat--live"><span class="pb-stat__label">Genuine people refused</span><span class="pb-stat__value" data-out="refused">990</span><span class="pb-stat__label">Cost: <span data-out="support">11,880</span></span></div>
<div class="pb-stat pb-stat--series"><span class="pb-stat__label">Refusals that hit a genuine person</span><span class="pb-stat__value" data-out="share">66.9%</span><span class="pb-stat__label">Attacks stopped: <span data-out="stopped">490</span></span></div>
<div class="pb-stat"><span class="pb-stat__label">Loss and cost per month</span><span class="pb-stat__value" data-out="total">19,880</span></div>
</div>
</div>

## What the example shows

**Most refused people are genuine.** With 1% attacks and only 2% wrong refusals, two of three refused people are innocent. This is why messages must stay friendly and a good second route is worth its money.

**Both sides are real costs.** Try 0.5% accepted attacks with 8% refused people. Fraud falls, and the total rises.

**The share of attacks is the most uncertain number.** Try 0.1% and 5%. If the decision changes, measure this value first, in [shadow mode](../operations/rollout.md#what-shadow-mode-can-tell-you).

## Where to find your numbers

| Number | Where to look |
|---|---|
| Sessions | Your analytics, including retries |
| Share of attacks | Confirmed cases, shadow mode, a reviewed sample |
| Attacks accepted | [Your own test](../testing/test-plan.md), worst attack type, all allowed attempts |
| Genuine people refused | Your own test or pilot, after retries |
| Loss per attack | Fraud team: money lost, work, fees, fines |
| Cost per refused person | Support time, plus the value of customers who do not come back |

## What else belongs in the calculation

| Costs | Benefits |
|---|---|
| Price per check, including failed attempts | Fraud that no longer happens |
| Integration, apps, tests | Fewer visits to a branch and less manual work |
| Reviewers and support | Customers who can start at any time |
| Lab tests and red team | Access to markets that ask for such a check |
| Running it: monitoring, updates, audits | |

Count a benefit only if you can name the person who will confirm it.

## Present it honestly

1. Show a range: careful, expected and good. One number without a range is only a guess.
2. Compare with the real alternative: branch, video call or the check you have today. "No check at all" is seldom an option.
3. Separate what you measured from what you assumed.
4. Say what would change your mind, for example a refusal rate above 4% in the pilot.
5. Look again 90 days after launch with real numbers.

!!! warning "Be careful with figures from the internet"
    Global fraud losses and "80 times return on investment" look good on slides and rarely survive a question. A small number of your own convinces more.

<div class="pb-next" markdown>
[Use cases](use-cases.md)
[Choose a threshold](../models/calibration.md)
[Metrics](../testing/metrics.md)
</div>
