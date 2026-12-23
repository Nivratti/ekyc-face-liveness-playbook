# Monitoring

After launch the phones, the light, the people and the attacks keep changing. Monitoring shows it before your customers or a fraudster do.

<figure class="pb-chart">
<p class="pb-chart__title">Sessions that needed a retry, per day</p>
<div class="pb-chart__plot">
--8<-- "drift.svg"
</div>
<figcaption>Simulated. A new app version broke the capture guidance on day 16. The model did not change at all.</figcaption>
</figure>

## You cannot see the real error rates

A dashboard with a live APCER or BPCER shows something that nobody knows. In production you do not know who was an attacker. Watch signals that move together with the errors, and measure the errors in other ways:

| Measure | How | How often |
|---|---|---|
| Known attacks that pass | Run a fixed set of attacks and genuine photos through the live system with test accounts | Every day |
| Refused genuine people | Trained reviewers check a random sample of refusals | Every week |
| Attacks that passed | Trace confirmed fraud back to its session and scores | With every case |

## What to watch

| Area | Signals |
|---|---|
| Customers | Completion, retries, people who give up, share in review |
| Scores | Middle value and lower end of the scores, share per band |
| Quality | Share that is blurred, dark or without a face |
| Attacks | Refusals as spoof, virtual cameras, failed attestation, repeated faces or backgrounds |
| Technology | Errors without a decision, 95th percentile of the time, camera errors |

Cut every chart by channel, phone model, app version, model version and policy version. A problem of one phone model disappears in the average.

## Alerts

Compare with the same weekday of the past weeks, not with a fixed number.

| Alert | Example limit | Look first at |
|---|---|---|
| Retry rate rises | 25% above usual for one day | New app version, quality reasons |
| Scores shift | Middle value moves by 5 points | New model, compression, phone update |
| Spoof refusals rise | Twice the usual level in one hour | An attack. Look for shared devices and backgrounds. |
| Spoof refusals fall to zero | None for one day | A broken check. Attacks never stop completely. |
| No decision | More than 1% for 15 minutes | Service, network, format |
| Daily attack set | Any attack that passes | Stop, find the change |

The fourth one is easy to forget. Silence is also a signal.

## One event per check

```json
{
  "request_id": "9f1c2e7a4b6d",
  "time": "2026-11-18T11:42:09Z",
  "flow": "onboarding",
  "channel": "android",
  "phone_model": "Pixel 9",
  "versions": {"app": "5.2", "model": "2026.11", "policy": "onboarding-7"},
  "attempt": 1,
  "quality": {"face_px": 412, "blur": "ok", "light": "dim"},
  "scores": {"liveness": 63.8, "deepfake": 88.1},
  "signals": {"attestation": "passed", "virtual_camera": false},
  "outcome": "challenge",
  "time_ms": 1288
}
```

No image, no name, no ID number. Link to them through the request ID, under stricter access.

## A simple rhythm

| When | Who | What |
|---|---|---|
| Every day | On-call engineer | Alerts, attack set, errors |
| Every week | Product and fraud | Refusal sample, new patterns, complaints |
| Every month | Everybody | Trends per phone and channel, open fixes |
| Every quarter | Risk | Limits, new attack types, [red team](../testing/red-team.md) |
| Every year | Management | Targets, fairness, vendor, rules |

## Not every change is a problem

| Change | Usual reason |
|---|---|
| Different phones | A campaign, a new region, holiday sales |
| Darker images | Winter evenings |
| More refusals on one day | A viral video about "hacking" your app |
| Slow, steady drift of scores | New phones enter the market. Plan a new calibration. |

Find the reason before you move a limit. A changed limit hides the symptom and keeps the cause.

<div class="pb-next" markdown>
[Troubleshooting](troubleshooting.md)
[Error analysis](../testing/error-analysis.md)
[Model updates](model-updates.md)
</div>
