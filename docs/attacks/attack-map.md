---
hide: [toc]
---

# Attack map

Every attack on a face check enters at one of five places. Find the place first, because it decides which control can help.

<ol class="pb-surface" markdown>
<li markdown>
<span class="pb-surface__icon" markdown="span">:lucide-user-round:</span>
<span class="pb-surface__name">In front of the camera</span>
<div class="pb-surface__attack" markdown="span"><b>Attack</b>Printed photo, screen replay, mask</div>
<div class="pb-surface__control" markdown="span"><b>Main control</b>[Liveness detection](presentation.md)</div>
</li>
<li markdown>
<span class="pb-surface__icon" markdown="span">:lucide-smartphone:</span>
<span class="pb-surface__name">Camera and device</span>
<div class="pb-surface__attack" markdown="span"><b>Attack</b>Virtual camera, emulator, changed app</div>
<div class="pb-surface__control" markdown="span"><b>Main control</b>[Injection detection](injection.md)</div>
</li>
<li markdown>
<span class="pb-surface__icon" markdown="span">:lucide-network:</span>
<span class="pb-surface__name">Network and API</span>
<div class="pb-surface__attack" markdown="span"><b>Attack</b>Replayed request, changed result, direct API call</div>
<div class="pb-surface__control" markdown="span"><b>Main control</b>[Session binding](../build/security.md)</div>
</li>
<li markdown>
<span class="pb-surface__icon" markdown="span">:lucide-brain-circuit:</span>
<span class="pb-surface__name">Model</span>
<div class="pb-surface__attack" markdown="span"><b>Attack</b>Score probing, crafted noise, stolen model</div>
<div class="pb-surface__control" markdown="span"><b>Main control</b>[Hide scores, limit attempts](model.md)</div>
</li>
<li markdown>
<span class="pb-surface__icon" markdown="span">:lucide-users:</span>
<span class="pb-surface__name">People and process</span>
<div class="pb-surface__attack" markdown="span"><b>Attack</b>Tricked customer, money mule, weak fallback</div>
<div class="pb-surface__control" markdown="span"><b>Main control</b>[Process rules](process.md)</div>
</li>
</ol>

Only the first column is a job for the liveness model. A team that buys a better model to stop virtual cameras solves the wrong problem.

## Which control stops which attack

**Main** is the control you rely on. **Helps** makes the attack harder. A dash means that the control does not see this attack.

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Attack | Liveness model | Random challenge | Injection checks | Session security | Face match | Process rules |
|---|---|---|---|---|---|---|
| Printed photo | Main { .pb-c-main } | Helps { .pb-c-help } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } |
| Screen replay | Main { .pb-c-main } | Helps { .pb-c-help } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } |
| Paper or silicone mask | Main { .pb-c-main } | Helps { .pb-c-help } | – { .pb-c-none } | – { .pb-c-none } | Helps { .pb-c-help } | – { .pb-c-none } |
| Recorded video, injected | – { .pb-c-none } | Helps { .pb-c-help } | Main { .pb-c-main } | Helps { .pb-c-help } | – { .pb-c-none } | – { .pb-c-none } |
| Live face swap, injected | Helps { .pb-c-help } | – { .pb-c-none } | Main { .pb-c-main } | Helps { .pb-c-help } | – { .pb-c-none } | – { .pb-c-none } |
| Replayed or changed API call | – { .pb-c-none } | Helps { .pb-c-help } | Helps { .pb-c-help } | Main { .pb-c-main } | – { .pb-c-none } | – { .pb-c-none } |
| Crafted noise or score probing | Helps { .pb-c-help } | – { .pb-c-none } | Helps { .pb-c-help } | Main { .pb-c-main } | – { .pb-c-none } | – { .pb-c-none } |
| Impostor with a stolen ID | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | Main { .pb-c-main } | Helps { .pb-c-help } |
| Blended photo on the ID | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | Main { .pb-c-main } |
| Tricked or forced customer | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | – { .pb-c-none } | Main { .pb-c-main } |

</div>

Read it by row. A row with a single *Main* has no second line of defence. The last two rows pass every technical check, so only your process can stop them. For a blended photo, [compare the ID photo with its source](deepfakes.md#a-blended-photo-on-the-id).

## Start with the cheap attacks

Attack effort matters more than attack fame. Test labs grade it by time, skill and equipment:

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--ok" markdown><div class="pb-outcome__title">Low effort</div><p markdown="span">Anyone, a few hours, home or office equipment. Prints, screens, simple paper masks.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">Moderate effort</div><p markdown="span">Some experience, a few days, bought materials. Latex and resin masks, 3D prints, virtual cameras.</p></div>
<div class="pb-outcome pb-outcome--bad" markdown><div class="pb-outcome__title">High effort</div><p markdown="span">Specialists, a week or more. Hyper-realistic masks, changed apps with live face swaps.</p></div>
</div>

Low effort attacks reach every public onboarding page, so they must fail almost every time. Software changes the scale: once a tool for injection exists, using it is cheap. That is why injection belongs in the first release, not in a later one.

[Lab tests and letters](../standards/lab-tests.md) shows how the levels are defined in formal tests.

<div class="pb-next" markdown>
[Presentation attacks](presentation.md)
[Injection attacks](injection.md)
[Browse the full catalogue](catalogue.md)
</div>
