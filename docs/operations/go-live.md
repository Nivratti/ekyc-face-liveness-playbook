# Go-live checklist

Settle these points before the first customer. An open box is a decision to make: fix it, or let a named person accept the risk in writing.

## Security

- [ ] Each attack type was [tested](../testing/test-plan.md) with your own app, phones and limits
- [ ] [Injection checks](../attacks/injection.md) are active on every channel, including the web
- [ ] App and device attestation is verified on the server
- [ ] A capture can be used in one session only
- [ ] The app never receives scores or reasons
- [ ] Every error, timeout and unknown answer ends in "no decision"
- [ ] A [red team](../testing/red-team.md) has tested the complete flow, and serious findings are fixed
- [ ] An API security test is done

## Quality for genuine people

- [ ] The refusal rate after retries meets your target, with [enough people](../testing/test-plan.md#test-genuine-people-with-the-same-care)
- [ ] No phone, channel or [group of people](../testing/fairness.md) is far above the average
- [ ] Messages are tested with real people, in every language you offer
- [ ] There is an accessible route for people who cannot do the main one
- [ ] The 95th percentile of the waiting time meets your target on a slow network

## Decisions

- [ ] The [policy](../build/decisions.md#write-the-policy-down) is written down, has a version and an owner
- [ ] Limits come from your own data and were not copied from a document
- [ ] Attempts are limited per session, phone, account and ID
- [ ] The fallback is as strong as the main route
- [ ] Reviewers are trained and have enough time for the expected number of cases

## Privacy and rules

- [ ] A [data protection impact assessment](../standards/privacy.md) is done
- [ ] The notice says what you collect, why, and for how long
- [ ] Legal basis or consent is recorded, and a person can say no and use another route
- [ ] Images are deleted automatically after the agreed time, including in backups and at the vendor
- [ ] Storage location and transfers fit your [local rules](../standards/regulations.md)
- [ ] Test reports and letters are filed with the exact version numbers

## Operation

- [ ] [Dashboards and alerts](monitoring.md) work, and somebody receives them at night
- [ ] Every decision can be found again with its scores and versions
- [ ] A load test at twice the expected peak has passed
- [ ] The [way back](rollout.md#practise-the-way-back) was practised
- [ ] The [incident plan](incident-response.md) was rehearsed, with names and phone numbers
- [ ] Support can explain the three outcomes and knows what not to say

## Vendor

- [ ] The contract covers new attacks, response times and version changes. See [questions and clauses](../planning/vendors.md).
- [ ] You learn about a new model *before* it reaches your customers
- [ ] A contact for security incidents answers around the clock

## The first week

| Day | Do |
|---|---|
| 1 | Watch the first 100 sessions one by one |
| 2 | Compare refusals and retries per phone model |
| 3 | Look at every refused attack and every complaint |
| 5 | Check that images are deleted on time |
| 7 | Decide: continue, change or go back |

<div class="pb-next" markdown>
[Rollout](rollout.md)
[Monitoring](monitoring.md)
[Incident response](incident-response.md)
</div>
