# Fairness

A system that refuses some people more often than others locks them out of a bank account. It is a quality problem first, and often a legal one too.

<figure class="pb-chart">
<p class="pb-chart__title">Genuine people refused, by group</p>
<div class="pb-chart__plot">
--8<-- "fairness.svg"
</div>
<figcaption>Simulated. The dot is the measured rate, the line is the 95% interval. The limit is the overall rate of 2.2% plus a quarter.</figcaption>
</figure>

How to read it:

- **Group D needs work.** The whole interval lies above the limit.
- **Group E is unknown.** With 120 people the true rate can be anywhere between 0.8% and 7.1%. Test more people before you say "no problem".
- **Groups A to C show no problem.** Their rates are below the limit, and small differences are normal.

## Which limit to use

NIST's rule for face matching in identity proofing is a good starting point: no group may be more than 25% worse than the overall population, and the system must use one fixed threshold for everybody. If 2.2% of all people are refused, no group should be above 2.8%.

Source: [NIST SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html), requirements for biometrics.

## How to measure it

1. **Choose the groups** that matter in your market: age, gender, skin tone, and conditions such as glasses, head coverings or disabilities.
2. **Ask, do not guess.** Let people in your test describe themselves, with their consent. Do not estimate skin tone or gender from customer photos.
3. **Collect enough.** A few hundred people per group for a first look, more than a thousand for a firm statement.
4. **Use one threshold** and the complete flow, with retries.
5. **Show intervals,** not only rates.
6. **Look at both errors.** If attacks on one group pass more easily, attackers will choose their victims there.

## Causes and fixes

| What you see | Likely cause | Fix |
|---|---|---|
| Darker skin refused in dim rooms | The camera sets the light for the bright background | Measure light on the face, guide to better light, more training data |
| Older people refused | Shaking hands, difficult challenges, small text | Automatic capture, no challenge, larger text |
| Women with make-up or head coverings refused | Too few examples in training | Collect them, check the crop |
| One region refused more often | Other phones, not other people | Compare the same phone across regions |
| People with a disability give up | The challenge assumes movement, sight or hearing | An alternative of the same strength |

Look at the phone before you blame the model. Income, region and age often decide which camera somebody owns.

## What not to do

- Do not set a different threshold per group. It is unfair to somebody in any case, and often illegal.
- Do not publish only the average.
- Do not drop a small group from the report. Write "too few people to judge".
- Do not solve it with the fallback. A slower route for one group is still unequal.

## Accessibility is part of it

- [ ] The flow works with a screen reader and without sound
- [ ] No step depends on colour alone
- [ ] No time pressure, and a way to ask for help
- [ ] No flashing light above three flashes per second
- [ ] An alternative for people who cannot move, see, hear or speak
- [ ] People with disabilities took part in the test, and were paid for it

## Repeat it

Run the comparison for every new model, after every change of capture or limits, and at least once a year with fresh data. Keep the results. Banks, auditors and regulators will ask for them.

<div class="pb-next" markdown>
[Capture and quality](../build/capture.md#people-who-need-more-room)
[Test plan](test-plan.md)
[Regulations](../standards/regulations.md)
</div>
