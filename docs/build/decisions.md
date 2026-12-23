# Decisions and retries

A model returns a score. Your policy turns it into an action.

## Three outcomes

<div class="pb-bands" style="--pb-bands: 4fr 3fr 3fr" markdown>
<div class="pb-band pb-band--bad" markdown="span"><span class="pb-band__range">0 to 40</span><strong>Refuse</strong>Record the case. Review it if the value is high.</div>
<div class="pb-band pb-band--warn" markdown="span"><span class="pb-band__range">40 to 70</span><strong>Not sure</strong>One guided retry or a challenge.</div>
<div class="pb-band pb-band--ok" markdown="span"><span class="pb-band__range">70 to 100</span><strong>Pass</strong>Continue with the next check.</div>
</div>

The numbers are examples. Another model, or another version of the same model, needs [other limits](../models/calibration.md). A middle band is worth the effort, because "not sure" and "fraud" need different actions.

## Combine liveness and face match

<div class="pb-grid-table" markdown>

| | Strong match | Unclear match | No match |
|---|---|---|---|
| **Live** | Continue { .pb-c-ok } | New photo or review { .pb-c-warn } | Refuse { .pb-c-bad } |
| **Not sure** | Challenge first { .pb-c-warn } | Review { .pb-c-warn } | Refuse { .pb-c-bad } |
| **Spoof** | Refuse and record { .pb-c-bad } | Refuse and record { .pb-c-bad } | Refuse and record { .pb-c-bad } |

</div>

!!! warning "Never average the two scores"
    A perfect match with a weak liveness result is exactly what a photo of your customer produces. A strong match must not lift a weak liveness score.

## Match the strictness to the risk

| Action | If an attack passes | Start with |
|---|---|---|
| Sign in on a known phone | Limited damage, other factors exist | Passive, wide pass band |
| Open an account | A mule or fake account | Hybrid, injection checks |
| Large transfer, new payee | Direct loss | Challenge for everybody, match with the enrolled face |
| Recover an account | Complete takeover | Strictest rules, a second factor and a delay |

## Every retry helps both sides

A second try helps a genuine person in bad light. It also gives an attacker another chance.

<figure class="pb-chart">
<p class="pb-chart__title">Chance that an attacker passes at least once</p>
<div class="pb-chart__plot">
--8<-- "retries.svg"
</div>
<figcaption>Calculated as 1 − (1 − p)ⁿ for an acceptance rate p per attempt. Real attackers learn between attempts, so the true risk is higher.</figcaption>
</figure>

- **Quality problems:** allow about three guided attempts. Say exactly what to change.
- **Not sure:** one more attempt, or a challenge.
- **Spoof:** no new attempt in this session.
- **Count everything.** Set limits per session, phone, account and ID number, and per day.
- **Use a new session** for every liveness attempt.

More attempts help genuine people less than you may hope. The same dark room fails again, so a good hint is worth more than a fourth try.

## Build the fallback before launch

| Who arrives here | Route | Do not |
|---|---|---|
| Phone or camera does not work | Another phone, a branch or a kiosk | Skip the check |
| Cannot do the challenge | Video call with a trained agent | Lower the threshold |
| Fails twice, looks genuine | Review with the image and the document | Approve on the score alone |
| Refused as a spoof | Fraud team | Offer an easier route |

The fallback must be [as strong as the main route](../attacks/process.md#design-the-fallback-first).

## Write the policy down

```yaml
policy: onboarding-7
model: "2026.11"
bands:
  refuse_below: 40
  challenge_below: 70
attempts:
  quality: 3
  liveness: 2
  per_device_per_day: 6
on_error: hold
on_spoof: refuse_and_record
fallback: assisted_video
```

Store the policy name with every decision. When somebody asks in a year why a person was refused, you can answer.

<div class="pb-next" markdown>
[Choose the limits](../models/calibration.md)
[Handle errors](api.md#what-each-status-means)
[Test the policy](../testing/test-plan.md)
</div>
