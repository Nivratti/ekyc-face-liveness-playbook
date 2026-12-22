# Rollout

Let the new system watch before it decides. Then give it more traffic in small steps, each with a way back.

<ol class="pb-share" aria-label="Share of customers for whom the new system decides">
<li><span class="pb-share__label"><strong>Shadow mode</strong>Watches, decides nothing</span><span class="pb-share__track"><span style="--w:0%"></span></span><span class="pb-share__value">0%</span></li>
<li><span class="pb-share__label"><strong>Employees</strong>Real flow, friendly people</span><span class="pb-share__track"><span style="--w:1%"></span></span><span class="pb-share__value">Staff</span></li>
<li><span class="pb-share__label"><strong>First customers</strong>First real decisions</span><span class="pb-share__track"><span style="--w:5%"></span></span><span class="pb-share__value">5%</span></li>
<li><span class="pb-share__label"><strong>More customers</strong>Every phone and channel</span><span class="pb-share__track"><span style="--w:25%"></span></span><span class="pb-share__value">25%</span></li>
<li><span class="pb-share__label"><strong>Everybody</strong>The old route is off</span><span class="pb-share__track"><span style="--w:100%"></span></span><span class="pb-share__value">100%</span></li>
</ol>

The bars show for how many customers the new system decides. Each step takes as long as it needs to meet its exit rule. Two weeks per step is a common start.

## When to move on

| Step | What happens | Move on when |
|---|---|---|
| Shadow mode | The new system scores real sessions. The old rules still decide. | Scores look as they did in the tests, on every channel |
| Employees | Staff open test accounts at home, on their own phones | No broken flow, no open security finding |
| 5% | A random share of customers, one channel first | Refusals, retries and time are inside your limits for two weeks |
| 25% | All channels, all phones | No phone model or region stands out |
| 100% | The old route is switched off | One month without a stop |

Choose the 5% at random. A share made of new phones or one city tells you nothing about the rest.

## What shadow mode can tell you

| It can show | It cannot show |
|---|---|
| How many people the new limits would refuse | Whether those people were genuine |
| Phones and browsers with strange scores | How well it stops attacks that nobody tried |
| The real load and speed | How people react to new screens |
| Cases where the old and the new system disagree | Which of them is right, until somebody looks |

Review a sample of the disagreements by hand. They teach you more than any average.

## Write the stop rules first

Agree on them before the start. During an incident nobody has time to discuss.

| Signal | Example limit | Action |
|---|---|---|
| Confirmed attack that passed | 1 case | Pause, contain, [respond](incident-response.md) |
| Retry rate | More than 25% above the usual level for a day | Back to the previous step |
| People who give up | More than 10% above the usual level for a day | Back to the previous step |
| Time (95th percentile) | Twice the target for 15 minutes | Back to the previous step |
| Errors without a decision | More than 1% for 15 minutes | Switch off, hold the cases |
| One phone model or channel | Twice the average refusal rate | Exclude it, then investigate |

The limits are examples. One named person may press the button at any time without asking.

## Practise the way back

- [ ] The old version can be switched on again within minutes, without an app release
- [ ] The switch works for one channel or one phone model alone
- [ ] Sessions that are under way finish or restart cleanly
- [ ] The team has done it once in a test
- [ ] Model, calibration and limits go back [together](model-updates.md)

Going back must never mean "no liveness check". If neither version can be used, hold new cases.

## After 100%

| After | Look at |
|---|---|
| 30 days | Limits, retry texts, open errors |
| 60 days | Fraud cases found later, compared with the scores |
| 90 days | Targets of the [business case](../planning/business-case.md), next test round |

<div class="pb-next" markdown>
[Go-live checklist](go-live.md)
[Monitoring](monitoring.md)
[Model updates](model-updates.md)
</div>
