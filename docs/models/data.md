# Data strategy

Ten thousand photos from one room teach less than one thousand photos from a hundred rooms. Collect variety, not volume.

## Five sets with five jobs

| Set | Used for | Rule |
|---|---|---|
| Training | Teaching the model | Grows all the time |
| Validation | Choosing between versions | Look at it as often as you like |
| Calibration | Setting [scores and limits](calibration.md) | Not used for training |
| Test | The final number | Look at it rarely, never tune on it |
| Challenge | Rare and hard cases, new attacks | Grows with every incident |

## Separate the people

This is the most common mistake in face data. If the same person is in training and in test, the model can recognise the person instead of the spoof.

<figure class="pb-chart">
<p class="pb-chart__title">Two ways to split the same photos</p>
<ul class="pb-keys"><li><i class="is-series"></i>Training</li><li><i class="is-open"></i>Test</li></ul>
<div class="pb-chart__plot">
--8<-- "splits.svg"
</div>
<figcaption>Example with six people and eight photos each. Each square is one photo.</figcaption>
</figure>

Separate more than people:

| Keep apart | Because the model could learn |
|---|---|
| Person | The face |
| Capture session | The room and the clothes |
| Printed photo, mask or screen | This one sheet of paper |
| Some phone models | The camera |
| Whole attack types, in one extra test | How a known attack looks |

Test yourself: hold back one complete attack type, train without it, then measure it. That shows how the model may react to the next new attack.

## What to collect

=== "Genuine people"

    - Age, gender and skin tone as in your market, with enough people in each group to [measure it](../testing/fairness.md)
    - Glasses, beards, head coverings, make-up
    - Daylight, office light, one lamp, dark rooms, light from behind
    - Cheap, average and expensive phones, webcams
    - Close and far, straight and slightly turned
    - The errors of real use: smudged lenses, movement, busy backgrounds

=== "Attacks"

    - Prints and screens first, in many versions: paper, printer, screen, size, distance
    - Replays that are recorded on one phone and shown on another
    - Paper, resin, latex and silicone masks, if they are part of your risk
    - Deepfake videos shown on a screen
    - Injected images and videos, stored with the device signals
    - The same rooms and phones as for the genuine people

## Record these fields from the first day

| Field | Example | Needed for |
|---|---|---|
| `sample_id`, `person_id`, `session_id` | `s-10482`, `p-093`, `c-2211` | Splits, deletion requests |
| `label` | `live`, `spoof` | Training |
| `attack_type`, `instrument_id` | `print_matte`, `print-017` | Error rates per attack |
| `phone_model`, `os_version`, `camera` | `Pixel 9`, `Android 16`, `front` | Differences between phones |
| `channel` | `android`, `ios`, `web` | Different limits per channel |
| `light`, `distance` | `dim_indoor`, `arm_length` | Error analysis |
| `review_status` | `confirmed`, `unsure`, `excluded` | Clean labels |
| `consent_id`, `licence` | `con-0093`, `own` | The right to use it |

Keep these in a table, not in file names.

## Keep the labels clean

- Write one page of rules: what is live, what is a spoof, and what to do when both are true.
- Let two people label a sample of the same images and compare the results.
- Give reviewers an *unsure* option. Forced guesses are noise.
- Leave *unsure* images out of training and out of the main test.
- When a model disagrees strongly with a label, look at the label first.

## Real or artificial

Generated faces and simulated prints are quick to make and help with rare cases. They do not replace real attacks, because they miss the paper, the screen and the camera. Use them in training if they help. Keep the test set real.

## Permission

- Get written consent that names *training* as a purpose. Consent to an identity check is not enough.
- Do not collect faces from the web or social media.
- Do not record children unless your lawyers have agreed to the plan.
- Store `person_id`, so that you can delete everything about a person on request.
- Check the [licence of every public dataset](datasets.md) before commercial use.

## A first plan for a small team

1. Record 100 or more people with ten phones in five kinds of light.
2. Attack each of them with prints and screens in several versions, on the same phones.
3. Split by person before anybody trains anything.
4. Lock the test set.
5. After launch, add every new attack and every reviewed error to the challenge set.

The numbers are a start, not a standard. [How many attacks are enough](../testing/test-plan.md#how-many-attacks-are-enough) shows what they can prove.

<div class="pb-next" markdown>
[Public datasets](datasets.md)
[Train a model](training.md)
[Privacy](../standards/privacy.md)
</div>
