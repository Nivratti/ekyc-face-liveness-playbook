# System architecture

Capture on the phone, decide on the server. This split fits most eKYC systems.

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">On the device</div><p markdown="span">Fast, and the image can stay on the phone. But the attacker owns the phone, so you cannot trust the result alone.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">On the server</div><p markdown="span">Full control, quick updates and one log. Every photo has to be uploaded before the person gets any feedback.</p></div>
<div class="pb-outcome pb-outcome--ok" markdown><div class="pb-outcome__title">Split</div><p markdown="span">Guidance and quality hints on the phone. Liveness, policy and audit on the server. **Start here.**</p></div>
</div>

## The parts

<div class="pb-layers" markdown>
<div class="pb-layer" markdown>
<span class="pb-layer__name">App or web page</span>

- Camera and guidance
- Quality hints
- Challenge
- Device signals

</div>
<div class="pb-layer pb-layer--accent" markdown>
<span class="pb-layer__name">Your backend</span>

- Session service
- Policy engine
- Audit record
- Limits and fraud signals

</div>
<div class="pb-layer" markdown>
<span class="pb-layer__name">Check services</span>

- Quality gate
- Liveness
- Injection and deepfake checks
- Face match, document check

</div>
</div>

The app talks only to your backend. API keys, scores and rules never leave it.

## One check, step by step

<div class="pb-seq">
<div class="pb-seq__lanes"><span>App</span><span>Your backend</span><span>Liveness service</span></div>
<ol class="pb-seq__msgs">
<li class="ab">Start a check</li>
<li class="ba">Session ID, one-time value, challenge</li>
<li class="a">Capture with guidance</li>
<li class="ab">Image, session ID, attestation</li>
<li class="b">Check session, one-time value and device</li>
<li class="bc">Image</li>
<li class="cb">Label, score, request ID</li>
<li class="b">Apply the policy, write the audit record</li>
<li class="ba">Pass, retry or refer. No score.</li>
</ol>
</div>

## Plan the waiting time

On a mobile network the upload is often slower than the model. File size divided by speed gives the time:

| File | At 1 Mbit/s | At 5 Mbit/s | At 20 Mbit/s |
|---|---|---|---|
| Photo, 300 KB | 2.4 s | 0.5 s | 0.1 s |
| Photo, 1 MB | 8 s | 1.6 s | 0.4 s |
| Video, 5 MB | 40 s | 8 s | 2 s |

- If your model works on one image, send one good photo and not a video.
- Give instant feedback on the phone, so that a poor photo is never uploaded.
- Measure the slow end (95th and 99th percentile), not the average.

## Plan the capacity

> Checks running at the same time = checks per second × seconds per check

Example: 3,000 checks in the busiest hour are 0.83 per second. At 1.2 seconds each, one check runs at a time on average. Arrivals come in bursts, so plan for three to five times the average and run a load test at twice your expected peak.

## Decide what happens when a part fails

| Failure | Do | Do not |
|---|---|---|
| Liveness service is down | Hold the case and tell the person when to come back | Continue without liveness |
| Timeout | Retry a few times with a growing delay | Count it as a pass |
| Face match is down | Keep the liveness result for this session only | Reuse it tomorrow |
| Attestation service is down | Use stricter limits or another route | Skip the device check silently |

<div class="pb-next" markdown>
[Design the capture](capture.md)
[Design the API](api.md)
[Harden it](security.md)
</div>
