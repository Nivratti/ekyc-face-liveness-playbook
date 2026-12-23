# Error analysis

An error rate tells you how often the system fails. The failures themselves tell you why, and what to fix first.

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>Collect</strong>All accepted attacks, a sample of refused people</li>
<li markdown="span"><strong>Group</strong>By phone, channel, light, version, attack</li>
<li class="pb-flow__accent" markdown="span"><strong>Look</strong>At the images, one by one</li>
<li markdown="span"><strong>Name the cause</strong>One main cause per case</li>
<li markdown="span"><strong>Fix and check</strong>One owner, one date, one new test</li>
</ol>

## Two questions for every case

=== "An attack was accepted"

    1. Should the *model* have stopped it, or another control?
    2. Which attack type and version was it? New or known?
    3. What did each score and each signal say?
    4. Was the image good, or did a quality rule let a poor one through?
    5. Which attempt was it? The first or the seventh?
    6. Are there similar sessions that nobody noticed?

=== "A genuine person was refused"

    1. Was the image usable? If not, why did the person not get better guidance?
    2. Which score or rule refused them?
    3. Which phone, app version and light?
    4. Did they pass later? What was different?
    5. Would one better instruction have solved it?
    6. Do other people with this phone have the same problem?

## Name the cause

| Cause | Typical sign | Who fixes it |
|---|---|---|
| Capture | Dark, blurred or cropped images | App team |
| Limits | Many cases just below the threshold | Risk team |
| Model | Clear images, wrong scores | Machine learning team |
| Data | One attack, phone or group always fails | Machine learning team |
| Security | A clean video with odd device signals | Security team |
| Process | Approved by hand, or through the fallback | Operations |
| Label | The "error" was no error | Whoever maintains the test set |

## Patterns worth knowing

| You see | Look at |
|---|---|
| Errors from one day on | What was released that day: app, model, limits, SDK |
| Errors on one phone model | Beauty filter, camera choice, image rotation |
| Errors in the evening | Light, and the messages about light |
| Errors on the web only | Webcams, compression, virtual cameras |
| One model wrong, the others right | Its calibration, its crop, its weight in the [fusion](../models/fusion.md) |
| Attacks that pass on the third attempt | Retry rules and hidden hints |

## Choose the smallest fix

Work through this list from top to bottom. New training is the slowest and riskiest way.

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Can guidance prevent it?</strong>A clearer message, better light, automatic capture</div><div class="pb-exit pb-exit--ok" markdown="span">Days</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Can a rule prevent it?</strong>Quality check, limit on attempts, stricter band</div><div class="pb-exit pb-exit--ok" markdown="span">Days</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Can another control stop it?</strong>Injection check, duplicate search, review</div><div class="pb-exit pb-exit--info" markdown="span">Weeks</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Does the model need new data?</strong>Collect, train, calibrate, test</div><div class="pb-exit pb-exit--warn" markdown="span">Weeks to months</div></li>
</ol>

## A case record

```yaml
case: EA-0231
type: attack_accepted
attack: P8                 # ID from the attack catalogue
session: c-88120
versions: {app: "5.2", model: "2026.11", policy: onboarding-7}
scores: {texture: 74, context: 71, deepfake: 88}
quality: {blur: ok, light: dim}
device: {channel: android, camera: front}
cause: data                # no 27-inch monitors in training
fix: add monitor replays to training and challenge set
owner: ml-team
check: challenge set, monitors, before the next release
```

## Make it a habit

| When | What |
|---|---|
| Weekly during a [rollout](../operations/rollout.md) | All accepted attacks, 50 refused people |
| Monthly after that | New patterns, open fixes |
| Before each release | The same cases with the new version |

Reviewers see real faces. Limit access, hide names, and follow your [retention rules](../standards/privacy.md).

<div class="pb-next" markdown>
[Monitoring](../operations/monitoring.md)
[Model updates](../operations/model-updates.md)
[Data strategy](../models/data.md)
</div>
