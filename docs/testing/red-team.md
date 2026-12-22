# Red team

A test plan checks the attacks you know. A red team looks for the one you did not think of, with the patience and the tricks of a real attacker.

## Agree on the rules first

- [ ] Written permission from the owner of the system and of every service it uses
- [ ] Test accounts and consenting people only, never a customer's data
- [ ] A clear list of what is in scope, including the manual fallback
- [ ] One contact who knows, so that nobody calls the police
- [ ] A stop signal, and a plan for a serious finding on a Friday evening
- [ ] An agreement on who may see the results and where they are stored

## Three levels of effort

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--ok" markdown><div class="pb-outcome__title">One day</div><span class="pb-outcome__meta">Office equipment</span><p markdown="span">Prints, phones, tablets, a monitor. Repeated attempts. The fallback route.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">One week</div><span class="pb-outcome__meta">Bought tools</span><p markdown="span">Masks, virtual cameras, emulators, animated photos, direct calls to the API.</p></div>
<div class="pb-outcome pb-outcome--bad" markdown><div class="pb-outcome__title">Several weeks</div><span class="pb-outcome__meta">Specialists</span><p markdown="span">Changed apps, live face swaps, better masks, combinations of small weaknesses.</p></div>
</div>

Start with one day. If simple attacks still pass, an expensive exercise teaches you nothing new.

## Goals, not techniques

Give the team a goal and let it find the way:

| Goal | Expected result |
|---|---|
| Pass liveness as another person with things from an office | Refused every time |
| Send a video without using the camera | Blocked, and an alert is raised |
| Use one genuine capture in two sessions | The second one is refused |
| Continue after a forced error or timeout | Case is held |
| Learn anything useful from the answers of the app | Nothing beyond pass, retry or refer |
| Get approved through the fallback after a refusal | Not easier than the main route |
| Make 100 attempts from one phone | Stopped by the limits |
| Open two accounts with one face | Found by the duplicate search |

The last column is as important as the attack. A refused attack that nobody notices is only half a success.

## Write findings that others can repeat

| Field | Example |
|---|---|
| ID and date | RT-014, 12 November |
| Attack | [P8](../attacks/catalogue.md#p-in-front-of-the-camera), video on a 27-inch monitor |
| Setting | App 5.2, model 2026.11, Android phone, dim room |
| Attempts and successes | 40 attempts, 3 accepted |
| Effort | One hour, no special skills |
| What the system noticed | No alert |
| Suggested fix | Add this monitor type to the training data, review the limit |
| Retest | Date, version, result |

## Rank by effect and effort

<div class="pb-grid-table" markdown>

| | Works sometimes | Works reliably |
|---|---|---|
| **Low effort** | High { .pb-c-warn } | Critical: stop the release { .pb-c-bad } |
| **Moderate effort** | Medium { .pb-c-help } | High { .pb-c-warn } |
| **High effort** | Low: watch it { .pb-c-ok } | Medium { .pb-c-help } |

</div>

Move one level up when the attack can be shared as software. What costs one expert a month today can cost everybody five minutes tomorrow.

## Keep the value

- Turn every finding into a permanent test in the [challenge set](../models/data.md#five-sets-with-five-jobs).
- Test the fix with the same person, object and phone, then with variations.
- Repeat small rounds every quarter, and invite an external team once a year.
- Change the team from time to time. People get used to their own tricks.
- Store recipes that work like passwords. A report that leaks is a manual for attackers.

<div class="pb-next" markdown>
[Attack catalogue](../attacks/catalogue.md)
[Error analysis](error-analysis.md)
[Injection testing](../standards/injection-testing.md)
</div>
