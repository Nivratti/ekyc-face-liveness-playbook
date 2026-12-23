# Metrics

Two errors matter: attacks that pass, and genuine people who are refused. Every threshold trades one for the other.

<div class="pb-outcomes pb-outcomes--two" markdown>
<div class="pb-outcome pb-outcome--bad" markdown><div class="pb-outcome__title">APCER: attacks accepted</div><span class="pb-outcome__meta">accepted attacks ÷ all attacks of one type</span><p markdown="span">3 of 150 screen replays pass: 2%. This is your fraud risk.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">BPCER: genuine people refused</div><span class="pb-outcome__meta">refused people ÷ all genuine people</span><p markdown="span">20 of 1,000 customers are refused: 2%. This is lost business and extra support.</p></div>
</div>

## Move the threshold

<div class="pb-tool" data-tool="threshold">
<p class="pb-tool__title">Threshold explorer</p>
<p class="pb-tool__hint">Simulated scores. The filled areas are the errors. Move the slider, then choose a harder attack.</p>
<div class="pb-tool__controls">
<label>Attack
<select name="attack"><option value="print">Printed photo</option><option value="replay" selected>Screen replay</option><option value="mask">Mask</option></select></label>
<label>Threshold <output data-out="threshold">60</output>
<input type="range" name="threshold" min="5" max="95" step="1" value="60"></label>
</div>
<ul class="pb-keys"><li><i class="is-live"></i>Genuine people</li><li><i class="is-spoof"></i>Attacks</li></ul>
<div class="pb-chart__plot">
--8<-- "scores.svg"
</div>
<div class="pb-stats" aria-live="polite">
<div class="pb-stat pb-stat--spoof"><span class="pb-stat__label">Attacks accepted (APCER)</span><span class="pb-stat__value" data-out="apcer">3.6%</span><span class="pb-stat__label" data-out="apcer-count">36 of 1,000 attacks get through</span></div>
<div class="pb-stat pb-stat--live"><span class="pb-stat__label">Genuine people refused (BPCER)</span><span class="pb-stat__value" data-out="bpcer">4.8%</span><span class="pb-stat__label" data-out="bpcer-count">48 of 1,000 genuine people are refused</span></div>
</div>
</div>

No position removes both errors. A better model moves the two curves apart. A threshold only decides who pays for the overlap.

## Report the worst attack

<figure class="pb-chart">
<p class="pb-chart__title">Attacks accepted at threshold 60, by type</p>
<div class="pb-chart__plot">
--8<-- "species.svg"
</div>
<figcaption>Simulated. The average looks harmless. An attacker simply uses the mask.</figcaption>
</figure>

ISO/IEC 30107-3 asks for one APCER per attack type. Attackers choose the type that works, so the highest value is the one that counts.

## All metrics on one page

| Metric | Question | Use it for |
|---|---|---|
| APCER | How often does this attack pass? | Security, per attack type |
| BPCER | How often is a genuine person refused? | Customer effect, per group and phone |
| APNRR, BPNRR | How often is there no answer at all? | Finding hidden failures. Report them next to the errors. |
| IAPAR | How often does an impostor pass *everything*? | The complete system with face match |
| FMR, FNMR | How often is the *face match* wrong? | The face match only |
| Completion rate | How many people finish? | The product, with retries |
| Retry rate | How many need a second attempt? | Capture quality |
| Time | How long does it take? | 95th percentile, not the average |

## Say it in one complete sentence

A single percentage means nothing. This does:

> Version 2026.11 accepts 1 of 150 large-screen replays, its worst tested attack, while it refuses 1.8% of 2,000 genuine people on 25 phone models.

It names the version, the worst attack, the refusal rate at the *same* threshold, the number of tests and the phones.

## Numbers that mislead

| Number | The problem |
|---|---|
| Accuracy | If 1 session in 100 is an attack, a system that accepts everybody is 99% accurate |
| ACER, HTER | The average of both errors. 0% and 10% look the same as 5% and 5%. |
| EER | The error where both rates are equal. Nobody operates at that point. |
| AUC | One number for all thresholds, including the ones you will never use |
| "0% APCER" without a count | 0 of 20 proves almost nothing. See [how many attacks are enough](test-plan.md#how-many-attacks-are-enough). |
| APCER without BPCER | A system that refuses everybody has 0% APCER |

## What is a good value?

There is no single answer, but public limits help to judge a claim:

| Source | Attacks that may pass | Genuine people that may be refused |
|---|---|---|
| iBeta Level 1 | 0% | 15% |
| iBeta Level 2 | 1% | 15% |
| iBeta Level 3 | 5% | 10% |
| NIST SP 800-63A-4 | Below 7%, complete system (IAPAR) | At most 1%, face match only (FNMR) |

These are minimum limits for a formal test. Refusing 15% of your customers would be a failure in production. Set your own target from [your costs](../planning/business-case.md), then test whether you meet it.

[Lab tests](../standards/lab-tests.md) and [NIST](../standards/nist.md) explain these limits and link to the sources.

<div class="pb-next" markdown>
[Plan a test](test-plan.md)
[Choose a threshold](../models/calibration.md)
[Fairness](fairness.md)
</div>
