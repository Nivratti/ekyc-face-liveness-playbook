# Test plan

A test answers one question about your product, your attacks and your phones. Start with the question, not with the data you happen to have.

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>Question</strong>Can we release this version for onboarding on Android?</li>
<li markdown="span"><strong>Targets</strong>Write the limits down before the first test</li>
<li markdown="span"><strong>Attacks and people</strong>Choose types, phones, light and numbers</li>
<li class="pb-flow__accent" markdown="span"><strong>Run</strong>Same app, same settings as in production</li>
<li markdown="span"><strong>Decide</strong>Release, improve or test more</li>
</ol>

## How many attacks are enough

If no attack passes, the true rate is still not zero. A small test simply cannot see a small problem.

<figure class="pb-chart">
<p class="pb-chart__title">No attack accepted. How high can the true rate still be?</p>
<div class="pb-chart__plot">
--8<-- "samples.svg"
</div>
<figcaption>Calculated with the exact binomial limit, 95% confidence, one-sided: 1 − 0.05^(1/n).</figcaption>
</figure>

<div class="pb-tool" data-tool="certainty">
<p class="pb-tool__title">How sure is my result?</p>
<p class="pb-tool__hint">Enter one attack type. The same maths works for refused genuine people.</p>
<div class="pb-tool__controls">
<label>Attacks tested
<input type="number" name="tested" min="1" max="1000000" step="1" value="150" inputmode="numeric"></label>
<label>Attacks accepted
<input type="number" name="accepted" min="0" max="1000000" step="1" value="0" inputmode="numeric"></label>
</div>
<div class="pb-stats" aria-live="polite">
<div class="pb-stat pb-stat--series"><span class="pb-stat__label">Measured</span><span class="pb-stat__value" data-out="measured">0%</span></div>
<div class="pb-stat pb-stat--spoof"><span class="pb-stat__label">Could still be up to</span><span class="pb-stat__value" data-out="limit">2.0%</span></div>
</div>
<p class="pb-tool__sentence" data-out="sentence">The test measured 0%. With 95% confidence, the true rate is at most 2.0%.</p>
</div>

A quick rule: to show that a rate is below 1 in *N*, you need about 3 × *N* attacks without a single success.

!!! warning "150 photos of one person are not 150 tests"
    The maths expects independent attempts. Use many people, printed photos, phones and places. Ten people with fifteen attempts each tell you far less than 150 different people.

## Read the result with its limit

An example with invented numbers. The target is *at most 3% for each attack type*.

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Attack | Tested | Accepted | Measured | Could be up to | Target met? |
|---|---|---|---|---|---|
| Office paper print | 150 | 0 | 0% | 2.0% | Yes { .pb-c-ok } |
| Phone replay | 150 | 0 | 0% | 2.0% | Yes { .pb-c-ok } |
| Matte photo print | 150 | 1 | 0.7% | 3.1% | Not shown yet, test more { .pb-c-warn } |
| Large monitor replay | 150 | 3 | 2.0% | 5.1% | Not shown, look at the three cases { .pb-c-warn } |
| Paper mask | 150 | 12 | 8.0% | 12.6% | No { .pb-c-bad } |

</div>

## Test genuine people with the same care

If 6 of 300 people are refused, you measured 2%. The true value lies somewhere between about 0.9% and 4.3%. With 2,000 people the range shrinks to 1.5% to 2.7%.

- Use people who have never seen the app. Your colleagues hold the phone too well.
- Let them do it alone, in their own light, on their own phone.
- Count every person who gives up as a failure of the flow.

## What to vary

| Vary | At least |
|---|---|
| Attack types | Every type in your [attack map](../attacks/attack-map.md), several versions each |
| Phones | The models that cover [80% of your traffic](../build/devices.md#choose-the-test-phones-from-your-own-traffic), and the cheapest |
| Light | Bright, office, dim, one side only, from behind |
| People | Groups large enough to [compare](fairness.md) |
| Channel | Each channel on its own: app, mobile web, desktop web |
| Network | Fast, slow, interrupted |

## Do not forget these cases

- Two people in the picture, or a portrait on the wall behind the person
- Strong glasses, a new beard, a head covering, a plaster on the face
- A person lying in bed or sitting in a moving car
- A phone held upside down or with a cracked, dirty lens
- A cut-off session, a double tap, a second session on the same phone
- An attack in the first attempt and a genuine person in the second

## Five levels of testing

| Level | Finds | When |
|---|---|---|
| Automated tests | Broken code, changed scores for fixed images | Every change |
| Offline test set | Weaker models | Every model |
| Attack test with real phones | Weak points of the complete app | Every release that touches capture, model or limits |
| [Red team](red-team.md) | Attacks you did not think of | Every quarter |
| [Pilot](../operations/rollout.md) | Reality | Every launch |

Test the complete system at least once: quality check, liveness, injection checks, face match, retries and fallback together. An attacker gets all attempts that your rules allow.

## Example release rule

- [ ] Every attack type tested with 300 or more attempts from 30 or more people
- [ ] No type above 1% measured, and none above 3% including the uncertainty
- [ ] At most 2% of 1,000 genuine people refused after the allowed retries
- [ ] No group, phone or channel far above the average
- [ ] Every accepted attack reviewed by a person
- [ ] Results, versions and settings stored

Replace the numbers with your own before you start. Changing them afterwards is how weak versions get released.

<div class="pb-next" markdown>
[Red team](red-team.md)
[Fairness](fairness.md)
[Error analysis](error-analysis.md)
</div>
